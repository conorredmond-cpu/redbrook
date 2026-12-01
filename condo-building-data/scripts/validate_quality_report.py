"""Check saved all-row controls against frozen acquisition manifests and field wikis."""
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
from nal_sources import ROOT, digest
from nal_quality import PROFILE_FIELDS, ROW_METRICS, VERSION


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))


def main():
    report='reports/2026-nal-quality/'
    counties=read(report+'county-controls.json')
    fields=read(report+'field-controls.json')
    uses=read(report+'use-code-counts.json')
    run=read(report+'run.json')
    documented={f['id'] for f in read('schemas/fields.json')['fields']}
    assets=read('sources/acquired-assets.json')['assets']
    asset_map={(r['county_code'],r['roll_stage']):r for r in assets}
    errors=[]

    def check(ok,message):
        if not ok:errors.append(message)

    check(len(asset_map)==len(assets),'Duplicate acquired county/stage inputs')
    check(len(counties)==len(assets),'County control count differs from acquired assets')
    check(Counter(r['roll_stage'] for r in counties)==Counter({'F':66,'P':1}),'Unexpected Final/Preliminary coverage')
    check({(r['county_code'],r['roll_stage']) for r in counties}==set(asset_map),'County coverage differs from acquired assets')
    check({r['county'] for r in counties if r['roll_stage']=='P'}=={'DeSoto'},'Unexpected Preliminary cohort')
    check(run['rule_version']==VERSION+'; script_sha256='+digest(Path(__file__).with_name('nal_quality.py')),'Run does not match the recorded scanner version/hash')
    check(set(run)<=documented,'Undocumented run field')
    check(run['review_status']=='pending','This QA packet has not received G1 approval')
    for records,label in [(counties,'county'),(fields,'field'),(uses,'use')]:
        check(len({r['record_key'] for r in records})==len(records),f'Duplicate {label} record key')
        for r in records:
            check(set(r)<=documented,f'Undocumented {label} field')
            check(not ({'parcel_id','parcel_ids','raw_address','street_address','row_number'} & set(r)),f'Private locator in public {label} control')
            key=(r['county_code'],r['roll_stage'])
            source=asset_map.get(key)
            check(source is not None,f'Unknown source for {key}')
            if source:
                for name in ['assessment_year','county','source_uri','source_sha256','source_version']:
                    check(r[name]==source[name],f'Source lineage mismatch: {key} {name}')
            check(r['run_id']==run['run_id'] and r['rule_version']==VERSION,'Inconsistent report run/version')
            check(r['review_status']=='pending','Report claims unrecorded human approval')

    for row in counties:
        key=(row['county_code'],row['roll_stage'])
        check(row['qa_status']=='complete',f'Failed scan: {key}; do not use partial coverage')
        if row['qa_status']!='complete':continue
        check(all(isinstance(row[m],int) and row[m]>=0 for m in ROW_METRICS),f'Invalid row counter: {key}')
        check(row['row_count']==row['candidate_row_count']+row['excluded_row_count']+row['quarantined_row_count'],f'Partition mismatch: {key}')
        check(row['candidate_row_count']==row['condo_row_count']+row['cooperative_row_count'],f'Candidate mismatch: {key}')
        use_rows=[r for r in uses if (r['county_code'],r['roll_stage'])==key]
        counts={r['source_use_code']:r['row_count'] for r in use_rows}
        check(len(counts)==len(use_rows),f'Duplicate use-code cohort: {key}')
        check(sum(counts.values())==row['row_count']-row['quarantined_row_count'],f'Use-code reconciliation: {key}')
        for code,metric in [('004','condo_row_count'),('005','cooperative_row_count'),('009','common_area_row_count')]:
            check(counts.get(code,0)==row[metric],f'Use-code count mismatch: {key} {code}')
        profiles=[r for r in fields if (r['county_code'],r['roll_stage'])==key]
        expected={(code,column) for code in ['004','005','009'] for column in PROFILE_FIELDS}
        check(len(profiles)==len(expected) and {(r['source_use_code'],r['source_column']) for r in profiles}==expected,f'Incomplete field profiles: {key}')
        for p in profiles:
            check(p['row_count']==counts.get(p['source_use_code'],0),f'Profile cohort count mismatch: {key}')
            check(p['row_count']==sum(p[m] for m in ['missing_value_count','invalid_value_count','valid_value_count']),f'Field partition mismatch: {key}')
            check(0<=p['zero_value_count']<=p['row_count'],f'Invalid zero counter: {key}')
            summable=PROFILE_FIELDS[p['source_column']] in {'integer','decimal'}
            check((p['valid_value_sum'] is not None)==(summable and p['valid_value_count']>0),f'Null/zero sum mismatch: {key}')
            if p['valid_value_sum'] is not None:
                total=Decimal(p['valid_value_sum']);n=p['valid_value_count']
                check(Decimal(p['valid_value_min'])*n<=total<=Decimal(p['valid_value_max'])*n,f'Numeric control outside range: {key}')
    if errors:raise SystemExit('\n'.join('ERROR: '+e for e in errors))
    print(f'PASS: {len(counties)} county controls, {len(fields)} field profiles, {len(uses)} use-code cohorts; lineage, coverage and partitions reconcile.')
    print('Checks the saved source-control packet. Does not verify physical facts, independently recount source files or approve G1.')


if __name__=='__main__':main()
