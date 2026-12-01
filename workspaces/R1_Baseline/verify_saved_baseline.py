"""Compare saved baseline with coursework original; requires pbixray 0.15.5."""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--libs', help='Optional directory containing installed pbixray dependencies')
args = parser.parse_args()
if args.libs:
    sys.path.insert(0, args.libs)
from pbixray import PBIXRay

out = Path(__file__).resolve().parent
original = out.parents[1] / 'Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix'
saved = out / 'v0_Baseline_Inspected.pbix'
models = [PBIXRay(str(p)) for p in (original, saved)]
frames = [m.get_table('TRANSACTIONS').sort_values('TRANSACTION NUMBER (T#)').reset_index(drop=True) for m in models]
measures = [m.dax_measures.sort_values(list(m.dax_measures.columns)).reset_index(drop=True) for m in models]
with zipfile.ZipFile(saved) as z:
    pages = [json.loads(z.read(n)) for n in z.namelist() if n.endswith('/page.json')]
    visuals = [json.loads(z.read(n)) for n in z.namelist() if n.endswith('/visual.json')]
checks = {
    'saved_shape_49008_by_11': frames[1].shape == (49008, 11),
    'all_original_cells_unchanged': frames[0].equals(frames[1]),
    'three_scatter_measures_unchanged': len(measures[1]) == 3 and measures[0].equals(measures[1]),
    'power_query_unchanged': models[0].power_query.equals(models[1].power_query),
    'eight_pages_preserved': len(pages) == 8,
    'original_page_names_preserved': {p['displayName'] for p in pages} == {'Problem 1','Problem 2','Problem 3','Problem 4','Problem 5','Problem 6 Analysis','Problem 7 Your own dashboard','Problem 7 (if needed)'},
    'no_map_visuals': all('map' not in v.get('visual',{}).get('visualType','').lower() for v in visuals),
    'temporary_count_table_absent': len(visuals) == 4 and sorted(v['visual']['visualType'] for v in visuals) == ['scatterChart','textbox','textbox','textbox'],
    'usa_rows_47791': int((frames[1]['COUNTRY']=='USA').sum()) == 47791,
}
cols = models[1].tmschema_columns
cols = cols[cols.TableName=='TRANSACTIONS']
checks['identifier_no_summarization'] = all(cols[cols.Name.isin(['EMPID','TRANSACTION NUMBER (T#)','ZIP'])].SummarizeBy == 2)
tax = cols[cols.Name=='TAX'].to_dict(orient='records')
checks['tax_display_format_0_00'] = len(tax) == 1 and tax[0].get('FormatString') == '0.00'
cols.to_csv(out/'Baseline_Summary_Exports/09_Saved_Column_Metadata.csv',index=False,encoding='utf-8-sig')
result = {
    'method':'PBIXRay re-extraction of saved closed PBIX and original; exact sorted DataFrame comparison, DAX and Power Query comparison; static report-definition inspection. Desktop USA count evidence is separately in Evidence/11-13.',
    'files': {label:{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for label,p in [('original',original),('saved',saved)]},
    'checks':checks,
    'row_sha256': [hashlib.sha256(f.to_csv(index=False).encode()).hexdigest() for f in frames],
    'saved_measures':measures[1].to_dict(orient='records'),
    'saved_tax_metadata':tax,
    'pages':[p['displayName'] for p in pages],
    'limitations':['Does not constitute M8 independent second-machine acceptance.','Does not validate future M5/M6 chart interactions or M6 final country scope.'],
}
(out/'Saved_Baseline_Verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
print(json.dumps({'checks':checks,'files':result['files']},ensure_ascii=False,indent=2))
if not all(checks.values()):
    raise SystemExit('Saved baseline comparison failed')
