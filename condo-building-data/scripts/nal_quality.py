"""Full-row NAL checks and source controls; does not create a production master."""
import argparse
from collections import Counter
import concurrent.futures
import csv
from decimal import Decimal
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from nal_sources import ROOT, REQUIRED_COLUMNS, digest, external_directory, now, save_json

VERSION='nal-quality-0.1.0'
PROFILE_FIELDS={
    'NO_RES_UNTS':'integer','JV':'decimal','TOT_LVG_AREA':'decimal',
    'ACT_YR_BLT':'year','EFF_YR_BLT':'year','CONST_CLASS':'construction',
    'PHY_ADDR1':'text','PHY_ADDR2':'text','PHY_CITY':'text','PHY_ZIPCD':'zip',
}
ROW_METRICS=[
    'row_count','candidate_row_count','excluded_row_count','quarantined_row_count',
    'condo_row_count','cooperative_row_count','common_area_row_count',
    'row_width_error_count','county_mismatch_count','year_mismatch_count',
    'file_type_mismatch_count','missing_parcel_id_count','invalid_use_code_count',
    'submission_mismatch_count','duplicate_key_count','duplicate_extra_row_count',
    'normalized_use_code_count',
]
FIELD_METRICS=['row_count','missing_value_count','invalid_value_count','valid_value_count',
    'zero_value_count','valid_value_sum','valid_value_min','valid_value_max']

def normalize_use_code(raw):
    text=raw.strip()
    if not re.fullmatch(r'[0-9]{1,3}',text) or int(text)>99: return None
    return text.zfill(3)

def field_state(raw,kind,year):
    value=raw.strip()
    if not value: return 'missing',None,False
    numeric=bool(re.fullmatch(r'[0-9]+(?:\.[0-9]+)?',value))
    zero=numeric and Decimal(value)==0
    if kind=='text': return 'valid',None,False
    if kind=='zip': return ('valid' if re.fullmatch(r'[0-9]{5}',value) and value!='00000' else 'invalid'),None,False
    if kind=='construction': return ('valid' if value in {'1','2','3','4','5'} else 'invalid'),None,zero
    if kind=='year':
        if re.fullmatch(r'[0-9]{4}',value) and 0<int(value)<=year: return 'valid',Decimal(value),zero
        return 'invalid',None,zero
    if kind=='integer':
        return ('valid',Decimal(value),zero) if re.fullmatch(r'[0-9]+',value) else ('invalid',None,zero)
    return ('valid',Decimal(value),zero) if numeric else ('invalid',None,zero)

def new_field_stats():
    return dict(row_count=0,missing_value_count=0,invalid_value_count=0,
        valid_value_count=0,zero_value_count=0,valid_value_sum=Decimal(0),
        valid_value_min=None,valid_value_max=None)

def update_field(stats,raw,kind,year):
    stats['row_count']+=1
    state,value,zero=field_state(raw,kind,year)
    stats[state+'_value_count']+=1
    stats['zero_value_count']+=int(zero)
    if state=='valid' and value is not None:
        if kind in {'integer','decimal'}: stats['valid_value_sum']+=value
        stats['valid_value_min']=value if stats['valid_value_min'] is None else min(stats['valid_value_min'],value)
        stats['valid_value_max']=value if stats['valid_value_max'] is None else max(stats['valid_value_max'],value)
    return state

def finalize_field(stats,kind):
    result=dict(stats)
    if kind not in {'integer','decimal'} or not result['valid_value_count']:
        result['valid_value_sum']=None
    for key in ['valid_value_sum','valid_value_min','valid_value_max']:
        if result[key] is not None: result[key]=format(result[key],'f')
    assert result['row_count']==sum(result[k] for k in ['missing_value_count','invalid_value_count','valid_value_count'])
    return result

def scan_stream(text,meta,exception_writer=None):
    """All source rows are counted; duplicates are flagged, never silently removed."""
    csv.field_size_limit(10*1024*1024)
    reader=csv.reader(text,strict=True)
    headers=next(reader)
    if len(headers)!=len(set(headers)): raise ValueError('Duplicate headers')
    absent=REQUIRED_COLUMNS-set(headers)
    if absent: raise ValueError('Missing required columns: '+repr(sorted(absent)))
    pos={h:i for i,h in enumerate(headers)}
    controls={k:0 for k in ROW_METRICS}
    profiles={(code,field):new_field_stats() for code in ['004','005','009'] for field in PROFILE_FIELDS}
    seen=set(); duplicate_keys=set()
    use_counts=Counter()

    def exception(number,parcel,code,reason,field=None):
        if exception_writer:
            # Identifiers and row locators stay in the external evidence store.
            exception_writer.write(json.dumps(dict(row_number=number,parcel_id=parcel,source_use_code=code,reason=reason,source_column=field))+'\n')

    for number,row in enumerate(reader,start=2):
        controls['row_count']+=1
        if len(row)!=len(headers):
            controls['row_width_error_count']+=1
            controls['quarantined_row_count']+=1
            exception(number,None,None,'row_width_error')
            continue
        get=lambda field:row[pos[field]].strip()
        parcel=get('PARCEL_ID')
        use=normalize_use_code(row[pos['DOR_UC']])
        reasons=[]
        for field,wanted,metric in [
            ('CO_NO',meta['county_code'],'county_mismatch_count'),
            ('ASMNT_YR',str(meta['assessment_year']),'year_mismatch_count'),
            ('FILE_T','R','file_type_mismatch_count'),
            ('RS_ID',meta['source_version'],'submission_mismatch_count')]:
            if not get(field) or get(field)!=wanted:
                controls[metric]+=1; reasons.append(metric)
        if not parcel:
            controls['missing_parcel_id_count']+=1; reasons.append('missing_parcel_id')
        if use is None:
            controls['invalid_use_code_count']+=1; reasons.append('invalid_use_code')
        elif use!=row[pos['DOR_UC']]: controls['normalized_use_code_count']+=1
        if reasons:
            controls['quarantined_row_count']+=1
            for reason in reasons:exception(number,parcel,use,reason)
            continue
        if parcel in seen:
            duplicate_keys.add(parcel)
            controls['duplicate_extra_row_count']+=1
            exception(number,parcel,use,'duplicate_parcel_key_requires_group_review')
        else: seen.add(parcel)
        use_counts[use]+=1
        if use in {'004','005'}:
            controls['candidate_row_count']+=1
            controls['condo_row_count' if use=='004' else 'cooperative_row_count']+=1
        else:
            controls['excluded_row_count']+=1
        if use=='009':controls['common_area_row_count']+=1
        if use in {'004','005','009'}:
            for field,kind in PROFILE_FIELDS.items():
                state=update_field(profiles[(use,field)],row[pos[field]],kind,meta['assessment_year'])
                if state=='invalid':exception(number,parcel,use,'invalid_field_value',field)
    controls['duplicate_key_count']=len(duplicate_keys)
    assert controls['row_count']==controls['candidate_row_count']+controls['excluded_row_count']+controls['quarantined_row_count']
    assert controls['candidate_row_count']==controls['condo_row_count']+controls['cooperative_row_count']
    assert sum(use_counts.values())==controls['row_count']-controls['quarantined_row_count']
    fields=[dict(source_use_code=code,source_column=field,**finalize_field(stats,PROFILE_FIELDS[field])) for (code,field),stats in profiles.items()]
    return controls,fields,use_counts,headers

def scan_asset(job):
    meta,archive_dir,private_dir,run_id=job
    asset=Path(archive_dir)/meta['source_file_name']
    common={k:meta[k] for k in ['county_code','county','assessment_year','roll_stage','source_uri','source_sha256','source_version']}
    common.update(record_key=meta['record_key']+'-quality',rule_version=VERSION,run_id=run_id,review_status='pending',evidence_status='verified')
    try:
        if digest(asset)!=meta['source_sha256']:raise ValueError('Input SHA-256 differs from acquired manifest')
        with zipfile.ZipFile(asset) as archive:
            members=[n for n in archive.namelist() if n.lower().endswith('.csv')]
            if len(members)!=1:raise ValueError('Expected exactly one CSV member')
            exception_path=Path(private_dir)/(meta['record_key']+'-exceptions.jsonl')
            with archive.open(members[0]) as stream,io.TextIOWrapper(stream,encoding='utf-8-sig',errors='strict',newline='') as text,exception_path.open('w',encoding='utf-8',newline='\n') as exception_file:
                controls,fields,uses,headers=scan_stream(text,meta,exception_file)
        common['source_locator']=members[0]+'; all logical CSV data records; mapped by header name'
        common['validation_summary']='Input hash matched; complete strict UTF-8 CSV scan and ZIP CRC-on-read; row partitions reconciled. Candidate counts and controls retain duplicate rows for explicit review. No production/G1 approval.'
        row=dict(common,qa_status='complete',**controls)
        field_rows=[dict(common,record_key=common['record_key']+'-'+s['source_use_code']+'-'+s['source_column'],**s) for s in fields]
        use_rows=[dict(common,record_key=common['record_key']+'-use-'+code,source_use_code=code,row_count=count) for code,count in sorted(uses.items())]
        save_json(Path(private_dir)/(meta['record_key']+'-headers.json'),headers)
        return row,field_rows,use_rows
    except Exception as error:
        # Do not publish partial counts as a successful full-file scan.
        return dict(common,qa_status='failed',validation_summary=f'{type(error).__name__}: {error}',**{k:None for k in ROW_METRICS}),[],[]

def write_summary(path,rows,field_rows):
    lines=['# 2026 NAL full-row validation and source controls','',
        'These are source-row controls, not distinct buildings or independently verified dwelling-unit counts. Final and Preliminary results are separate. Candidate financial/area/unit sums retain source values and any duplicate rows; they are not a rated exposure or replacement-cost total. G1 remains pending.','']
    for stage,title in [('F','Final inputs'),('P','Preliminary supplement')]:
        selected=[r for r in rows if r['roll_stage']==stage]
        complete=[r for r in selected if r['qa_status']=='complete']
        lines += ['## '+title,'',f'{len(complete)} of {len(selected)} acquired files scanned completely. Failed files are never treated as zero records.','',
            '| Source control | Count |','| --- | --- |']
        for metric in ROW_METRICS:
            lines.append(f'| {metric} | {sum(r[metric] for r in complete):,} |')
        lines+=['','| County | Rows | Condo candidates | Cooperative candidates | Quarantined | Duplicate extra rows | Status |','| --- | --- | --- | --- | --- | --- | --- |']
        for r in selected:
            lines.append('| '+' | '.join(str(r[k]) if r[k] is not None else 'Unknown' for k in ['county','row_count','condo_row_count','cooperative_row_count','quarantined_row_count','duplicate_extra_row_count','qa_status'])+' |')
        lines+=['']
    lines+=['## Evidence and limits','','[County controls](county-controls.json) · [Field controls](field-controls.json) · [Use-code counts](use-code-counts.json) · [Run provenance](run.json).',
        '', 'Every source row is accounted for as candidate, excluded use, or quarantined structural/key metadata. Field-level missing or invalid values remain attached to candidate rows; they do not erase risks. Duplicate keys are flagged rather than automatically removed. Use 009 is excluded from the residential candidate count and retained for relationship review. Public counts cannot reveal condos/cooperatives miscoded by the assessor; county coding exceptions remain a separate review task.',
        '', 'Parcel-level exception locators and source archives remain in external evidence storage. No owner names, parcel IDs or street addresses are included in these public aggregate reports.']
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--final-evidence-dir',type=Path,required=True)
    parser.add_argument('--supplemental-evidence-dir',type=Path,required=True)
    parser.add_argument('--private-output-dir',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=2)
    args=parser.parse_args()
    if not 1<=args.workers<=3:raise ValueError('Use 1-3 workers')
    private=external_directory(args.private_output_dir)
    output=args.output_dir.resolve();output.mkdir(parents=True,exist_ok=True)
    if (output/'county-controls.json').exists():raise ValueError('Output exists; preserve the previous run instead of overwriting')
    run_id='nal-quality-'+now().replace(':','').replace('.','')
    started=now()
    jobs=[]
    for folder,evidence,stage in [('2026-final',args.final_evidence_dir,'F'),('2026-preliminary-supplemental',args.supplemental_evidence_dir,'P')]:
        manifest=json.loads((ROOT/'sources/inventories'/folder/'counties.json').read_text(encoding='utf-8'))
        for row in manifest:
            if row['acquisition_status']=='acquired_validated':
                if row['assessment_year']!=2026 or row['roll_stage']!=stage:raise ValueError('Manifest year/stage mismatch')
                jobs.append((row,str(evidence/'archives'),str(private),run_id))
    rows=[];fields=[];uses=[]
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures={pool.submit(scan_asset,job):job[0]['county'] for job in jobs}
        for future in concurrent.futures.as_completed(futures):
            row,field_rows,use_rows=future.result()
            rows.append(row);fields.extend(field_rows);uses.extend(use_rows)
            save_json(output/'county-controls.json',sorted(rows,key=lambda x:(x['roll_stage'],x['county_code'])))
            print(f"{row['county']} {row['roll_stage']}: {row['qa_status']}; rows={row['row_count']}; candidates={row['candidate_row_count']}; quarantined={row['quarantined_row_count']}",flush=True)
            if row['qa_status']=='failed':print(row['validation_summary'],flush=True)
    rows.sort(key=lambda x:(x['roll_stage'],x['county_code']))
    fields.sort(key=lambda x:(x['roll_stage'],x['county_code'],x['source_use_code'],x['source_column']))
    uses.sort(key=lambda x:(x['roll_stage'],x['county_code'],x['source_use_code']))
    save_json(output/'field-controls.json',fields);save_json(output/'use-code-counts.json',uses)
    save_json(output/'run.json',dict(record_key=run_id,run_id=run_id,rule_version=VERSION+'; script_sha256='+digest(Path(__file__)),retrieved_at=started,effective_at=now(),review_status='pending',decision_reason='Full-row validation and aggregate source controls only; Final/Preliminary isolated. No gate approval or building resolution.'))
    write_summary(output/'README.md',rows,fields)
    print(json.dumps({'files':len(rows),'complete':sum(r['qa_status']=='complete' for r in rows),'failed':sum(r['qa_status']=='failed' for r in rows)}))
    if any(r['qa_status']=='failed' for r in rows):sys.exit(1)

if __name__=='__main__':main()
