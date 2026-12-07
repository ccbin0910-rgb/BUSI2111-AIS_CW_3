"""Independently recalculate the review rules from M1's frozen transaction export."""
import csv
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify_p7 import M1, CSV_PATH, CSV_SHA
from verify_p7_v2 import digest, require


def source():
    data = subprocess.check_output(['git','-C',str(HERE),'show',f'{M1}:{CSV_PATH}'])
    require(digest(data)==CSV_SHA, 'M1 data hash changed')
    return [(r['TRANSACTION NUMBER (T#)'],r['EMPID'],date.fromisoformat(r['DATE'][:10]),r['MERCHANT'],Decimal(r['AMOUNT']))
            for r in csv.DictReader(io.StringIO(data.decode('utf-8-sig')))]


def recalculate():
    rows=source()
    keys=Counter((e,d,m,a) for _,e,d,m,a in rows if a>0)
    duplicates={i for i,e,d,m,a in rows if a>0 and keys[e,d,m,a]>1}
    credits={i for i,_,_,_,a in rows if a<0}
    grid=[]
    for cut in range(500,10001,500):
        charges=[r for r in rows if r[4]>cut]
        flagged={r[0] for r in charges}
        grid.append(dict(threshold=cut,charges=len(charges),employees=len({r[1] for r in charges}),
                         charge_usd=f'{sum(r[4] for r in charges):.2f}',queue=len(credits|duplicates|flagged),
                         duplicates=len(duplicates),credits=len(credits),both=len(duplicates&flagged)))
    by_owner=defaultdict(list)
    for row in rows:
        if row[4]>0:
            by_owner[row[1],row[3]].append(row)
    checks=[]
    for i,e,d,m,a in rows:
        if a>=0:
            continue
        cover=sorted((r for r in by_owner[e,m] if 0 < (d-r[2]).days <= 365 and r[4]>=-a),
                     key=lambda r:(r[4],-r[2].toordinal(),int(r[0])))
        best=cover[0] if cover else None
        checks.append(dict(credit_id=i,candidates=len(cover),suggested_id=best[0] if best else '',
                           residual=f'{best[4]+a:.2f}' if best else '',days=(d-best[2]).days if best else ''))
    examples={'duplicate_groups':sum(n>1 for n in keys.values()),
              'duplicate_example':sorted((sorted((r[0] for r in rows if (r[1],r[2],r[3],r[4])==k),key=int)
                                          for k,v in keys.items() if v>=4),key=lambda x:int(x[0]))[0],
              'refund_examples':[next(r for r in checks if r['credit_id']=='36198'),
                                 next(r for r in checks if r['residual'] and Decimal(r['residual'])>0),
                                 next(r for r in checks if r['candidates']==0)]}
    return grid,checks,examples


def main():
    grid,checks,examples=recalculate()
    for name,expected in [('threshold_tests.csv',grid),('refund_tests.csv',checks)]:
        path=HERE/'Evidence'/name
        if '--write' in sys.argv:
            with path.open('w',encoding='utf-8',newline='') as f:
                wr=csv.DictWriter(f,fieldnames=list(expected[0]),lineterminator='\n')
                wr.writeheader();wr.writerows(expected)
        with path.open(encoding='utf-8',newline='') as f: got=list(csv.DictReader(f))
        require(got==[{k:str(v) for k,v in row.items()} for row in expected],f'{name} does not match original transactions')
    print(json.dumps({'default':grid[4],'higher':grid[9],'minimum':grid[0],'maximum':grid[-1],'examples':examples},ensure_ascii=False))

if __name__=='__main__':
    main()
