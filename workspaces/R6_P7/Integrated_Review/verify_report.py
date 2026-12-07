"""Verify the integrated report's official answers, layout, language and interaction contract."""
import argparse
import json
import math
import re
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import build_report as b
from verify_p7 import count_english_words, extract_textbox_text
from verify_p7_v2 import require, semantic_query, digest

HERE=Path(__file__).resolve().parent
HAN=re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")

def value(objects,name,prop):
    return objects.get(name,[{}])[0].get('properties',{}).get(prop,{}).get('expr',{}).get('Literal',{}).get('Value')

def check(path):
    with ZipFile(HERE.parent/'v3_P7.pbix') as z:
        old_meta,old=b.read_base(z)
    with ZipFile(path) as z:
        require(z.testzip() is None,'Corrupt package')
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate package entries')
        meta,pages=b.read_base(z)
        require(meta['pageOrder']==old_meta['pageOrder']+[b.QUEUE,b.DETAIL],'Official pages or order changed')
        require(meta['activePageName']==old_meta['pageOrder'][0],'Startup page is not P1')
        model_sha=digest(z.read('DataModel'))
        for name in z.namelist():
            if name.startswith('Report/definition/') and name.endswith('.json'):
                require(not HAN.search(z.read(name).decode('utf-8')),'Chinese authored canvas text: '+name)
    rows=[];types={};total_labels=0;prose={}
    for pid,(page,vs) in pages.items():
        boxes={};tabs=set()
        for vid,d in vs.items():
            v=d['visual'];kind=v['visualType'];types[kind]=types.get(kind,0)+1
            require(kind.lower() not in ('map','filledmap','azuremap','shapemap'),'Disallowed map')
            p=d['position'];x,y,w,h=(p[k] for k in ('x','y','width','height'))
            require(all(math.isfinite(t) for t in (x,y,w,h)) and min(x,y)>=0 and min(w,h)>0,'Invalid bounds')
            require(x+w<=page['width']+.01 and y+h<=page['height']+.01,'Outside page: '+vid)
            require(p['tabOrder'] not in tabs,'Repeated tab order');tabs.add(p['tabOrder'])
            boxes[vid]=(x,y,x+w,y+h)
            c=v.get('visualContainerObjects',{})
            desc=value(c,'visualHeaderTooltip','text')
            require(desc and len(desc)>15,'Missing meaningful hover help: '+vid)
            require(value(c,'visualHeader','showTooltipButton')=='true','Help icon disabled: '+vid)
            require(value(c,'general','altText')==desc,'Accessible description differs: '+vid)
            if kind=='actionButton':
                a=c['visualLink'][0]['properties']
                mode=value(c,'visualLink','type')
                key='drillthroughSection' if mode=="'Drillthrough'" else 'navigationSection'
                dest=a[key]['expr']['Literal']['Value'].strip("'")
                require(dest in pages,'Broken navigation target')
                require(value(c,'visualLink','tooltip')==desc,'Missing button tooltip')
            if kind=='tableEx' and value(v.get('objects',{}),'total','totals')=='true':
                require(value(v['objects'],'total','label')=="'Total'",'Automatic total caption');total_labels+=1
            if kind=='textbox':
                prose[pid]=prose.get(pid,0)+count_english_words(extract_textbox_text(v))
        for (a,(x,y,r,bot)),(q,(xx,yy,rr,bb)) in combinations(boxes.items(),2):
            require(min(r,rr)-max(x,xx)<=.01 or min(bot,bb)-max(y,yy)<=.01,'Overlap: '+a+' / '+q)
        pairs={}
        for i in page.get('visualInteractions',[]):
            key=(i['source'],i['target'])
            require(all(k in vs for k in key) and key[0]!=key[1] and key not in pairs,'Invalid interaction')
            pairs[key]=i['type']
        rows.append({'page':page['displayName'],'visuals':len(vs),'textbox_words':prose.get(pid,0)})
    # Native measures and the original tables/scatter remain the official answers.
    for pid in old_meta['pageOrder'][:6]:
        page,vs=pages[pid]
        require(page.get('filterConfig')==old[pid][0].get('filterConfig'),'Official page filter changed')
        for vid,prior in old[pid][1].items():
            if prior['visual']['visualType']=='textbox':continue
            now=vs[vid]
            require(semantic_query(now['visual'])==semantic_query(prior['visual']),'Official answer query changed: '+vid)
            require(now.get('filterConfig')==prior.get('filterConfig'),'Official visual filter changed: '+vid)
    p6=old_meta['pageOrder'][5]
    p7_ids=[b.OVERVIEW,b.MOVEMENT,b.QUEUE,b.DETAIL]
    require(prose[p6]<=600 and sum(prose.get(k,0) for k in p7_ids)<=600,'Explanation word limit exceeded')
    for pid in p7_ids:
        vs=pages[pid][1]
        text=[d for d in vs.values() if d['visual']['visualType']=='textbox' and d['position']['x']>980]
        require(len(text)==1,'Expected one right analysis panel')
        edge=text[0]['position']['x']
        require(all(d['position']['x']+d['position']['width']<=edge+.01 for d in vs.values() if d is not text[0]),'Visual crosses into analysis')
    pv=pages[b.OVERVIEW][1]
    require(sum(v['visual']['visualType']=='tableEx' for v in pv.values())==2,'Procurement table overload')
    require(pv[b.MERCHANT]['visual']['visualType']=='clusteredBarChart','Merchant ranking must be a chart')
    require('TRANSACTIONS.Posting batch' in json.dumps(pv[b.BATCH]),'Missing year-month batching')
    require(pv[b.SLIDER]['position']['height']>=100,'Date slider too short')
    for src,targets in [(b.SLIDER,[b.BATCH,b.MERCHANT,b.POSTS,b.SCOPE]),(b.BATCH,[b.MERCHANT,b.POSTS,b.SCOPE])]:
        edges={(e['source'],e['target']):e['type'] for e in pages[b.OVERVIEW][0]['visualInteractions']}
        require(all(edges[src,t]=='DataFilter' for t in targets),'Missing time interaction')
        require(all(edges[src,t]=='NoFilter' for t in (b.APR,b.OTHER,b.STATE,b.CITY)),'Fixed baseline was filtered')
    dp=pages[b.DETAIL][0]
    require(dp['visibility']=='HiddenInViewMode' and dp['pageBinding']['type']=='Drillthrough','Case drillthrough unavailable')
    require(dp['pageBinding']['parameters'][0]['fieldExpr']==b.field(b.CASES,'Txn ID'),'Wrong drill key')
    result={'status':'PASS','pbix_sha256':digest(path.read_bytes()),'model_sha256':model_sha,'pages':rows,
            'visuals':sum(types.values()),'visual_types':types,'hover_help':sum(types.values()),
            'english_total_labels':total_labels,'p6_words':prose[p6],
            'p7_including_review_words':sum(prose.get(k,0) for k in p7_ids)}
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--pbix',type=Path,default=HERE/'GroupNo_dataanalytics_Enhanced_Candidate.pbix')
    ap.add_argument('--json',type=Path)
    a=ap.parse_args();out=check(a.pbix)
    if a.json:a.json.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))
