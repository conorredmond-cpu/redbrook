"""Inventory and acquire public DOR Final NAL source files; never infer buildings."""
import argparse
import concurrent.futures
import csv
import hashlib
import io
import json
import re
import sys
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = 'https://www.floridarevenue.com'
NAL_ROOT = '/property/dataportal/Documents/PTO Data Portal/Tax Roll Data Files/NAL'
REQUIRED_COLUMNS = {'CO_NO','PARCEL_ID','FILE_T','ASMNT_YR','DOR_UC','JV',
    'CONST_CLASS','EFF_YR_BLT','ACT_YR_BLT','TOT_LVG_AREA','NO_RES_UNTS',
    'PHY_ADDR1','PHY_ADDR2','PHY_CITY','PHY_ZIPCD','RS_ID'}

def now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')

def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix+'.tmp')
    temporary.write_text(json.dumps(value, indent=2)+'\n', encoding='utf-8', newline='\n')
    temporary.replace(path)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def external_directory(path):
    path=path.resolve()
    if path.is_relative_to(ROOT.parent):
        raise ValueError('Evidence and property files must be outside the corporate checkout')
    path.mkdir(parents=True, exist_ok=True)
    return path

def fetch_directory(folder, evidence_dir):
    encoded=urllib.parse.quote("'"+folder+"'", safe="'/")
    url=HOST+'/property/dataportal/_api/web/GetFolderByServerRelativeUrl('+encoded+")?$expand=Folders,Files"
    request=urllib.request.Request(url,headers={'Accept':'application/json;odata=verbose','User-Agent':'Redbrook-public-data-inventory/0.1'})
    with urllib.request.urlopen(request, timeout=45) as response:
        raw=response.read()
    sha=hashlib.sha256(raw).hexdigest()
    snapshot=evidence_dir/'directory-snapshots'/(sha+'.json')
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    if not snapshot.exists(): snapshot.write_bytes(raw)
    content=json.loads(raw)['d']
    # An incomplete expanded collection must never be interpreted as a coverage gap.
    for collection in ('Folders','Files'):
        if content[collection].get('__next'):
            raise ValueError('Paginated listing requires explicit follow-up; refusing incomplete inventory')
    return content, url, sha, now()

def classify_files(files, counties, year):
    grouped={code:[] for code in counties}
    rejected=[]
    for item in files:
        name=item['Name']
        if name.startswith('~'): continue  # Same visibility rule as the public file browser.
        match=re.fullmatch(r'(.+) (\d{2}) Final NAL (\d{4})\.zip',name)
        if not match or int(match[3])!=year or match[2] not in counties:
            rejected.append(name)
            continue
        code=match[2]
        names={counties[code].casefold()}
        if code=='23': names.add('dade')
        if match[1].casefold() not in names:
            rejected.append(name)
            continue
        expected_prefix=NAL_ROOT+f'/{year}F/'
        if not item['ServerRelativeUrl'].startswith(expected_prefix):
            rejected.append(name)
            continue
        grouped[code].append(item)
    return grouped,rejected

def inventory(year, evidence_dir):
    counties=json.loads((ROOT/'config/counties.json').read_text())['county_lookup']
    listing, uri, sha, retrieved=fetch_directory(NAL_ROOT, evidence_dir)
    matches=[x for x in listing['Folders']['results'] if x['Name']==f'{year}F']
    if len(matches)>1: raise ValueError('Ambiguous target directory')
    exists=bool(matches)
    if exists:
        listing,uri,sha,retrieved=fetch_directory(matches[0]['ServerRelativeUrl'], evidence_dir)
    grouped,rejected=classify_files(listing['Files']['results'] if exists else [],counties,year)
    if rejected: raise ValueError('Unrecognized or conflicting files require review: '+repr(rejected))
    rows=[]
    run_id='nal-inventory-'+retrieved.replace(':','').replace('.','')
    for code, county in counties.items():
        candidates=grouped[code]
        selected=candidates[0] if len(candidates)==1 else None
        status='candidate_found' if selected else ('multiple_candidates' if candidates else 'not_listed')
        reason=('One current publisher-listed Final candidate; header, archive integrity and source hash require acquisition validation.' if selected else
            'Multiple candidates: no automatic revision selection.' if candidates else
            f'No {year} Final file for this county in the checked DOR directory. No substitution selected.')
        rows.append(dict(record_key=f'nal-{year}-F-{code}',county_code=code,county=county,
            assessment_year=year,roll_stage='F',source_availability=status,candidate_count=len(candidates),
            source_file_name=selected['Name'] if selected else None,
            source_file_bytes=int(selected['Length']) if selected else None,
            source_modified_at=selected['TimeLastModified'] if selected else None,
            source_uri=HOST+urllib.parse.quote(selected['ServerRelativeUrl'],safe='/') if selected else None,
            source_locator=f"DOR public NAL/{year}F directory; county {code}",
            source_version=None,source_sha256=None,retrieved_at=None,
            evidence_status='verified' if selected else 'unknown',
            acquisition_status='not_acquired',validation_summary=None,
            review_status='pending',decision_reason=reason,run_id=run_id,
            rule_version='nal-sources-0.1.0'))
    folder=ROOT/'sources/inventories'/f'{year}-final'
    save_json(folder/'counties.json',rows)
    # Safe directory-level evidence; no parcel/owner data is included.
    save_json(folder/'listing-evidence.json',dict(record_key=run_id,source_uri=uri,
        source_locator='Folders.results / Files.results; public browser excludes tilde-prefixed names',
        source_sha256=sha,retrieved_at=retrieved,source_version=f'{year}F directory listing',
        evidence_status='verified',decision_reason='Publication timestamps are not final-certification dates; G1 remains pending.'))
    write_report(year,rows)
    return rows

def validate_archive(path, row):
    if path.stat().st_size!=row['source_file_bytes']:
        raise ValueError('Downloaded bytes differ from the publisher listing; reinventory before proceeding')
    with zipfile.ZipFile(path) as archive:
        bad=archive.testzip()
        if bad: raise ValueError('ZIP CRC failure: '+bad)
        members=[n for n in archive.namelist() if n.lower().endswith('.csv') and not n.endswith('/')]
        if len(members)!=1: raise ValueError('Expected exactly one CSV member, found '+str(len(members)))
        # No extraction: archive member paths cannot write files outside the evidence store.
        with archive.open(members[0]) as raw:
            text=io.TextIOWrapper(raw,encoding='utf-8-sig',errors='strict',newline='')
            reader=csv.DictReader(text)
            headers=reader.fieldnames or []
            if len(headers)!=len(set(headers)): raise ValueError('Duplicate CSV columns')
            if not REQUIRED_COLUMNS.issubset(headers): raise ValueError('Missing expected NAL columns: '+repr(sorted(REQUIRED_COLUMNS-set(headers))))
            first=next(reader,None)
            if first is None: raise ValueError('Empty NAL file')
            if first['CO_NO'].strip()!=row['county_code']: raise ValueError('First record county mismatch')
            if first['ASMNT_YR'].strip()!=str(row['assessment_year']): raise ValueError('First record year mismatch')
            if first['FILE_T'].strip()!='R': raise ValueError('FILE_T must be R for real property, not F')
            version=first['RS_ID'].strip() or None
    return version,f"ZIP CRC passed; {len(headers)} unique columns; required column names present; first record county/year/FILE_T match; CSV={members[0]}. All-row validation and inclusion reconciliation remain pending."

def acquire_one(row,evidence_dir):
    if row['source_availability']!='candidate_found': return row
    result=dict(row)
    archive_dir=evidence_dir/'archives'
    archive_dir.mkdir(parents=True,exist_ok=True)
    target=archive_dir/row['source_file_name']
    try:
        if target.exists():
            # Never replace an existing evidence asset with changed bytes.
            if row.get('source_sha256') and digest(target)!=row['source_sha256']:
                raise ValueError('Existing evidence checksum differs from manifest')
        else:
            partial=target.with_suffix('.zip.part')
            request=urllib.request.Request(row['source_uri'],headers={'User-Agent':'Redbrook-public-data-acquisition/0.1'})
            with urllib.request.urlopen(request,timeout=90) as response,partial.open('wb') as output:
                while block:=response.read(1024*1024): output.write(block)
            if partial.stat().st_size!=row['source_file_bytes']:
                raise ValueError('Transfer size mismatch; partial retained for diagnosis')
            partial.replace(target)
        version,summary=validate_archive(target,row)
        result.update(source_sha256=digest(target),source_version=version,
            retrieved_at=row.get('retrieved_at') or now(),acquisition_status='acquired_validated',validation_summary=summary)
    except Exception as error:
        result.update(acquisition_status='failed',validation_summary=f'{type(error).__name__}: {error}')
    return result

def write_report(year,rows):
    available=[r for r in rows if r['source_availability']=='candidate_found']
    acquired=[r for r in rows if r['acquisition_status']=='acquired_validated']
    missing=[r['county'] for r in rows if r['source_availability']!='candidate_found']
    lines=[f'# {year} Final NAL source inventory','',
        f'{len(available)} of {len(rows)} counties have one current publisher-listed Final candidate. {len(acquired)} archives have been acquired and checked. Listed compressed bytes: {sum(r["source_file_bytes"] for r in available):,}.',
        '',f'Coverage gaps: {", ".join(missing) or "None in this listing"}. No preliminary or alternate-year replacements are selected.',
        '', 'The directory is a retrieval-time snapshot of the latest publisher-listed files. Publication modification times do not prove certification dates or inclusion of all subsequent VAB amendments. Archived bytes and hashes freeze the selected inputs. Full-row validation, coverage/inclusion approval and G1 remain pending.',
        '', '[Directory evidence](listing-evidence.json) · [County inventory and acquisition manifest](counties.json) · [Field wiki](../../../docs/field-wiki.md)',
        '', '| County | Availability | Acquisition | Bytes | Publisher modified (UTC) |','| --- | --- | --- | --- | --- |']
    lines += [f"| {r['county']} | {r['source_availability']} | {r['acquisition_status']} | {r['source_file_bytes'] if r['source_file_bytes'] is not None else 'Unknown'} | {r['source_modified_at'] or 'Unknown'} |" for r in rows]
    out=ROOT/'sources/inventories'/f'{year}-final'/'README.md'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['inventory','acquire'])
    parser.add_argument('--year',type=int,required=True)
    parser.add_argument('--evidence-dir',type=Path,required=True)
    args=parser.parse_args()
    evidence=external_directory(args.evidence_dir)
    path=ROOT/'sources/inventories'/f'{args.year}-final'/'counties.json'
    if args.action=='inventory':
        if path.exists(): raise ValueError('Inventory exists: preserve it before creating a new snapshot')
        rows=inventory(args.year,evidence)
    else:
        rows=json.loads(path.read_text())
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            futures={pool.submit(acquire_one,row,evidence):i for i,row in enumerate(rows)}
            for future in concurrent.futures.as_completed(futures):
                i=futures[future]; rows[i]=future.result()
                save_json(path,rows)
                print(rows[i]['county']+': '+rows[i]['acquisition_status'],flush=True)
        write_report(args.year,rows)
    print(json.dumps({'counties':len(rows),'candidates':sum(r['source_availability']=='candidate_found' for r in rows),'acquired':sum(r['acquisition_status']=='acquired_validated' for r in rows),'failed':sum(r['acquisition_status']=='failed' for r in rows)}))
    if any(r['acquisition_status']=='failed' for r in rows): sys.exit(1)

if __name__=='__main__': main()
