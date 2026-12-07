"""Compare live Desktop exports with the frozen M1 transactions and independent rules."""
import argparse
import csv
import io
import json
import subprocess
from collections import Counter,defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile
from verify_review_data import recalculate,HERE
from verify_p7 import M1,CSV_PATH,CSV_SHA,facts_fingerprint
from verify_p7_v2 import require,digest
import review_model

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def cents(x):return Decimal(x).quantize(Decimal('.01'))

def verify(folder,base_model,opened_pbix):
    raw=subprocess.check_output(['git','-C',str(HERE),'show',f'{M1}:{CSV_PATH}'])
    require(digest(raw)==CSV_SHA,'Fixed M1 source differs')
    source=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    expected=facts_fingerprint(raw)
    require(facts_fingerprint((folder/'facts.csv').read_bytes(),check_label=True)==expected,'Original fields or labels changed')
    grid,refund,examples=recalculate()
    actual=read(folder/'threshold.csv');want={str(r['threshold']):r for r in grid}
    require(len(actual)==len(want),'Threshold row count')
    for r in actual:
        for k in ('charges','employees','charge_usd','queue'):
            require(cents(r[k])==cents(want[r['Value']][k]),'Threshold mismatch '+str(r))
    actual=read(folder/'refund.csv');want={r['credit_id']:r for r in refund}
    require(len(actual)==len(want),'Refund coverage')
    for r in actual:
        target=want[r['Txn ID']]
        for k in ('candidates','suggested_id','residual','days'):
            require((cents(r[k])==cents(target[k])) if r[k] and str(target[k]) else str(r[k])==str(target[k]),'Refund mismatch '+str(r))
    keys=Counter((r['EMPID'],r['DATE'][:10],r['MERCHANT'],Decimal(r['AMOUNT'])) for r in source if Decimal(r['AMOUNT'])>0)
    rows={r['TRANSACTION NUMBER (T#)']:r for r in source}
    duplicate_ids={i for i,r in rows.items() if Decimal(r['AMOUNT'])>0 and keys[r['EMPID'],r['DATE'][:10],r['MERCHANT'],Decimal(r['AMOUNT'])]>1}
    projected=read(folder/'review_rows.csv')
    require(len(projected)==len({r['Txn ID'] for r in projected})==len(rows),'Review rows are not one-to-one')
    for r in projected:
        src=rows[r['Txn ID']]
        require((r['Employee'],r['Posted'],r['Merchant'],cents(r['Signed USD']))==
                (src['EMPID'],src['DATE'][:10],src['MERCHANT'],cents(src['AMOUNT'])),'Review projection changed a source value')
        copies=keys[src['EMPID'],src['DATE'][:10],src['MERCHANT'],Decimal(src['AMOUNT'])]
        require(int(r['Copies'] or 0)==(copies if r['Txn ID'] in duplicate_ids else 0),'Duplicate group size')
    actual=read(folder/'handoff.csv')
    require(len(actual)==len(rows),'Handoff coverage')
    for r in actual:
        amount=Decimal(rows[r['Txn ID']]['AMOUNT']);dup=r['Txn ID'] in duplicate_ids
        reason='Possible repeat + high charge' if dup and amount>2500 else 'Possible repeat' if dup else 'Credit to reconcile' if amount<0 else 'Above test threshold' if amount>2500 else 'Outside the current rules'
        request='Itemised invoices, orders and approvals' if dup else 'Original receipt and refund advice' if amount<0 else 'Invoice and purchase approval'
        action='Compare order references for each same-day posting.' if dup else 'Compare the proposed charge with the issuer reference.' if amount<0 else 'Confirm the purchase purpose and authorised approver.'
        require((r['reason'],r['request'],r['next_action'])==(reason,request,action),'Wrong handoff for '+r['Txn ID'])
    default=grid[4]
    lenses={r['Lens']:int(r['rows']) for r in read(folder/'lenses.csv')}
    require(lenses=={'All signals':default['queue'],'Potential duplicates':default['duplicates'],'Credits':default['credits'],'Above threshold':default['charges']},'Review lenses')
    require({r['TRANSACTION NUMBER (T#)'] for r in read(folder/'peers.csv')}==set(examples['duplicate_example'])-{'279'},'Same-day related postings')
    groups=defaultdict(list)
    for r in source:groups[r['CATEGORY']].append(Decimal(r['AMOUNT']))
    cats=read(folder/'categories.csv');require(len(cats)==len(groups)==220,'Category coverage')
    for r in cats:
        amounts=groups[r['CATEGORY']]
        require(int(r['postings'])==len(amounts) and cents(r['net_usd'])==sum(amounts),'Category totals')
        require(abs(Decimal(r['average_usd'])-sum(amounts)/len(amounts))<Decimal('.000001'),'Category average')
    subset=[r for r in source if '2018-07-11'<=r['DATE'][:10]<='2018-11-30']
    sums=defaultdict(Decimal)
    for r in subset:sums[r['MERCHANT']]+=Decimal(r['AMOUNT'])
    top=sum(sorted(sums.values(),reverse=True)[:5]);net=sum(sums.values())
    range_row=read(folder/'ranges.csv')[0]
    require(int(range_row['postings'])==len(subset) and cents(range_row['net_usd'])==net and cents(range_row['top_five'])==top,'Date range numbers')
    require(abs(Decimal(range_row['share'])-top/net)<Decimal('.000001'),'Date range share')
    md=json.loads((folder/'model_definition.json').read_text(encoding='utf-8-sig'))['model']
    old=json.loads(base_model.read_text(encoding='utf-8-sig'))['model']
    actual_tables={t['name']:t for t in md['tables']}
    old_measures=0
    for t in old['tables']:
        a=actual_tables[t['name']]
        require(t.get('partitions')==a.get('partitions'),'Original data partition changed')
        cols={c['name']:c for c in a['columns']}
        for c in t['columns']:
            semantic=lambda x:{k:v for k,v in x.items() if k not in ('lineageTag','modifiedTime')}
            require(semantic(c)==semantic(cols[c['name']]),'Original column definition changed: '+c['name'])
        measures={m['name']:m for m in a.get('measures',[])}
        for m in t.get('measures',[]):
            require(m==measures[m['name']],'Original measure changed: '+m['name']);old_measures+=1
    require(old.get('relationships')==md.get('relationships'),'Original relationships changed')
    for v in review_model.measures:
        a=next(m for m in actual_tables[v['table']]['measures'] if m['name']==v['name'])
        expr=a['expression'];expr='\n'.join(expr) if isinstance(expr,list) else expr
        require(expr.strip()==v['expression'].strip(),'Compiled review DAX differs: '+v['name'])
    candidate=HERE/'GroupNo_dataanalytics_Enhanced_Candidate.pbix'
    with ZipFile(opened_pbix) as z:tested_model=digest(z.read('DataModel'))
    with ZipFile(candidate) as z:require(digest(z.read('DataModel'))==tested_model,'Tested model differs from delivery')
    return {'status':'PASS','pbix_sha256':digest(candidate.read_bytes()),'tested_copy_sha256':digest(opened_pbix.read_bytes()),
        'model_sha256':tested_model,'original_source':expected,'original_measures_preserved':old_measures,
        'review_projection_rows':len(projected),'handoff_rows_checked':len(actual),'category_rows_checked':len(cats),
        'threshold_cases':len(grid),'refund_cases':len(refund),'duplicate_groups':examples['duplicate_groups'],
        'duplicate_postings':len(duplicate_ids),'date_range':range_row,'lenses':lenses,
        'native_export_files':{p.name:digest(p.read_bytes()) for p in folder.glob('*.csv')}}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--export-dir',type=Path,required=True)
    p.add_argument('--baseline-model',type=Path,required=True)
    p.add_argument('--opened-pbix',type=Path,required=True)
    p.add_argument('--json',type=Path)
    a=p.parse_args();r=verify(a.export_dir,a.baseline_model,a.opened_pbix)
    if a.json:a.json.write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(r,indent=2))
