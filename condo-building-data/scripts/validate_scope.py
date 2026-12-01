"""Validate the scope/dictionary contract without downloading any data."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
def require(condition, message):
    if not condition:
        errors.append(message)
def read_json(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))

config = read_json('config/project.json')
dictionary = read_json('schemas/fields.json')['fields']
sources = read_json('sources/catalog.json')['sources']
backlog = read_json('config/backlog.json')['items']
counties = read_json('config/counties.json')['county_lookup']
ids = [f['id'] for f in dictionary]
source_ids = {s['id'] for s in sources}

require(len(ids) == len(set(ids)), 'Duplicate dictionary field ID')
require(len(sources) == len(source_ids), 'Duplicate source ID')
require(config['assessment_year'] == 2026 and config['roll_stage'] == 'F', 'Initial release must use 2026 Final')
require(set(config['inclusion_use_codes']) == {'004','005'}, 'Condo/cooperative inclusion codes changed')
require(config['wind_regions'] == ['HVHZ','WBDR','None','Unknown'], 'Wind Region must preserve Unknown and HVHZ precedence')
require(set(config['evidence_statuses']) == {'verified','explicit carrier rule','code-based assumption','unknown'}, 'Evidence categories changed')
require(config['reference_standard'] == 'ASCE 7-22', '2023 reference requires the specified standard')
require(config['default_risk_category'] is None, 'Risk category must not silently default')
require(len(counties) == 67 and set(counties) == {str(x) for x in range(11,78)}, 'County lookup must contain 67 DOR county codes')
require(all('county' not in name.lower() for name in counties.values()), 'County names must omit County')

original = {'construction_type','year_built','stories','roof_cover','roof_deck_attachment',
    'wind_speed_standard','wind_speed','secondary_water_resistance','opening_protection',
    'terrain','roof_shape','roof_to_wall_attachment'}
require(original <= set(ids), 'One or more original mitigation fields are missing')
opening = {'asce_opening_protection_statement','opening_protection_required_2023',
    'opening_protection_required_permit_era','assumed_opening_protection',
    'opening_protection','opening_protection_credit'}
require(opening <= set(ids), 'Opening-protection evidence layers must stay separate')

headings = ['## Definition','## Source and locator','## Derivation',
    '## Evidence, missing values and review','## Worked example','## Implementation and history']
index = (ROOT/'docs/field-wiki.md').read_text(encoding='utf-8')
for f in dictionary:
    for key in ['label','type','definition','source_locator','derivation','review_gate','example','method_version']:
        require(bool(f.get(key)), f"{f['id']}: missing {key}")
    require(set(f['source_ids']) <= source_ids, f"{f['id']}: unknown source ID")
    require(f['review_gate'] in config['gates'], f"{f['id']}: unknown review gate")
    page = ROOT/f['wiki']
    require(page.is_file(), f"{f['id']}: missing wiki")
    if page.is_file():
        content = page.read_text(encoding='utf-8')
        require(all(h in content for h in headings), f"{f['id']}: incomplete wiki sections")
        require(f"`{f['id']}`" in content, f"{f['id']}: wiki ID mismatch")
        require(f['derivation'] in content, f"{f['id']}: dictionary and wiki derivation differ")
    require(f"fields/{f['id']}.md" in index, f"{f['id']}: missing wiki index link")
require({p.stem for p in (ROOT/'docs/fields').glob('*.md')} == set(ids), 'Orphan/missing field wiki')

task_map = {t['key']:t for t in backlog}
require(len(task_map) == len(backlog), 'Duplicate backlog key')
visited, active = set(), set()
def visit(key):
    if key in active:
        errors.append(f'Backlog dependency cycle at {key}')
        return
    if key in visited:
        return
    active.add(key)
    for dep in task_map[key]['depends_on']:
        require(dep in task_map, f'{key}: missing dependency {dep}')
        if dep in task_map:
            visit(dep)
    active.remove(key)
    visited.add(key)
for key, task in task_map.items():
    require(bool(task['acceptance']), f'{key}: missing acceptance criteria')
    require(task['gate'] in config['gates'], f'{key}: invalid gate')
    visit(key)

for page in ROOT.rglob('*.md'):
    text = page.read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if target.startswith(('https://','http://','mailto:','#')):
            continue
        path = unquote(target.split('#',1)[0]).strip('<>')
        require((page.parent/path).is_file(), f'{page.relative_to(ROOT)}: broken link {target}')
    for line in text.splitlines():
        require(not re.search(r'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})', line), f'{page}: possible credential')

require(not (ROOT/'.git').exists(), 'Corporate subdirectory must not contain a nested Git repository')
inventory_path = ROOT/'sources/inventories'/f"{config['assessment_year']}-final"/'counties.json'
if inventory_path.exists():
    final_rows=json.loads(inventory_path.read_text(encoding='utf-8'))
    require(len(final_rows)==67 and {r['county_code'] for r in final_rows}==set(counties), 'Final inventory must account for all 67 counties')
    require(all(r['roll_stage']=='F' and r['assessment_year']==config['assessment_year'] for r in final_rows), 'Preliminary/other-year evidence leaked into Final inventory')
    all_rows=[]
    for manifest in (ROOT/'sources/inventories').glob('*/counties.json'):
        rows=json.loads(manifest.read_text(encoding='utf-8'))
        for row in rows:
            require(set(row)<=set(ids), f'{manifest}: undocumented source-audit field')
            if row['acquisition_status']=='acquired_validated':
                require(bool(re.fullmatch(r'[a-f0-9]{64}',row['source_sha256'] or '')), 'Acquired archive missing SHA-256')
                require(row['source_file_bytes']>0 and bool(row['validation_summary']), 'Acquired archive missing size/check evidence')
                require(f"/{row['assessment_year']}{row['roll_stage']}/" in row['source_uri'], 'Source URL does not match declared year/stage')
                all_rows.append(row)
    require(len(all_rows)==config['source_files_acquired'], 'Acquisition count disagrees with manifests')
    indexed=read_json('sources/acquired-assets.json')['assets']
    require(len(indexed)==len(all_rows), 'Asset register count disagrees with detailed manifests')
    require({(r['record_key'],r['source_sha256']) for r in indexed}=={(r['record_key'],r['source_sha256']) for r in all_rows}, 'Asset register checksum crosswalk differs from manifests')
if errors:
    print('\n'.join('ERROR: '+e for e in errors))
    sys.exit(1)
print(f'PASS: {len(dictionary)} field wikis, {len(backlog)} backlog items, 67 counties, source references, dependency graph and local links.')
print('Scope checks only; property data and production gates are not validated by this script.')
