"""Build the group-wide report from the fixed v3 PBIX and its extended native model image."""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build_p7_v2 import literal as L, string as S, color, run, paragraphs
from verify_p7_v2 import OVERVIEW, MOVEMENT, PAGES_DIR

BASE_SHA = '1fe620948bdab6f8a41b06842481c7c072cab0c408e099eecb7cc89e15999b51'
TX, CASES, RULE, LENS = 'TRANSACTIONS', 'Review cases', 'Review threshold', 'Review lens'
NAVY, INK, TEAL, RUST, GOLD = '#193C50', '#203B49', '#12685E', '#92432E', '#784B12'
MINT, WARM, AMBER, PALE, WHITE = '#E2F0EC', '#F8E9E1', '#FFF1D5', '#EDF2F5', '#FFFFFF'
LIST_ID, SLIDER, BATCH, MERCHANT, POSTS = '1e3baddaa2b8f1c80cdb','9d9c7b422d05fd789ab7','65f8406814a7878a56c8','f01b14fb7e8d5ea897c2','036a51b3fe51844b9572'
STATE, CITY, DONUT = '9965ad688e0f971925aa','56f9d5c2949fb3eb01cd','5680f254ae4830677b92'
SHARE, TOP, SCOPE, COUNT = '8fe262fd2ec15b63972e','41c09560c2aa956f19e6','be40284299c23cca9f70','d7100000000000000001'
APR, OTHER, COHORT = 'd7100000000000000002','d7100000000000000003','d7100000000000000004'
P7A, P7B = 'ea7cad33200d0d1b5b8d','cfbc40f976a3ae12b6e6'
BRIDGE, LEDGER, SPLIT, RECEIPT = '11017fbe02d5d20322c0','9eb936fd96617fb4eeab','f68e7255a6ba88399028','d7200000000000000001'
NAV1,NAV2='f12da10f9dfe568bf37e','231225c286851f8fc39d'
QUEUE='ReportSectionce71d85d36734170bedd'
DETAIL='ReportSectioneb7d2a3f30584192b879'


def named(text):
    return hashlib.sha256(text.encode()).hexdigest()[:20]


def props(obj, name):
    return obj.setdefault(name,[{'properties':{}}])[0]['properties']


def vp(doc):
    return doc['visual']


def obj(doc):
    return vp(doc).setdefault('objects',{})


def container(doc):
    return vp(doc).setdefault('visualContainerObjects',{})


def heading(doc, txt, bg=PALE, fg=INK, size=10, align='left'):
    props(container(doc),'title').update(show=L('true'),text=S(txt),background=color(bg),fontColor=color(fg),
        bold=L('true'),fontSize=L(f'{size}D'),fontFamily=S('Arial'),alignment=S(align))


def tip(doc, text):
    c=container(doc)
    props(c,'general')['altText']=S(text)
    props(c,'visualHeader').update(show=L('true'),showTooltipButton=L('true'),showOptionsMenu=L('true'))
    props(c,'visualHeaderTooltip').update(type=S('Default'),text=S(text),titleFontColor=color(INK),background=color(WHITE),
                                            fontFamily=S('Arial'),fontSize=L('11D'))
    if vp(doc)['visualType']=='actionButton':
        action=props(c,'visualLink')
        action.update(tooltip=S(text),enabledTooltip=S(text))
        if action.get('type')==S('Drillthrough'):
            action['disabledTooltip']=S('Select one transaction in the queue, then open its evidence.')


def place(doc,x,y,w,h):
    doc['position'].update(x=x,y=y,width=w,height=h)
    return doc


def field(entity,prop,kind='Column',alias=None):
    return {kind:{'Expression':{'SourceRef':{'Source':alias} if alias else {'Entity':entity}},'Property':prop}}


def proj(entity,prop,caption=None,kind='Column'):
    return {'field':field(entity,prop,kind),'queryRef':f'{entity}.{prop}','displayName':caption or prop}


def measure(name,caption=None,entity=CASES):
    return proj(entity,name,caption,'Measure')


def fact(name,caption=None):
    return proj(TX,name,caption)


def metric(name,caption=None):
    return measure(name,caption,TX)


def state(**roles):
    return {k:{'projections':v} for k,v in roles.items()}


def order(d, columns):
    vp(d)['query']['sortDefinition']={'sort':[{'field':copy.deepcopy(c['field']),'direction':direction} for c,direction in columns]}


def sumonly(d):
    return vp(d)['query']['queryState']['Values']['projections']


def clone(template,vs,slug,x,y,w,h):
    d=copy.deepcopy(template)
    d['name']=named(slug)
    vs[d['name']]=place(d,x,y,w,h)
    return d


def wipe_filters(d):
    d.pop('filterConfig',None)


def set_table(d,title,cols,widths,total=False,bg=PALE):
    v=vp(d);v['query']={'queryState':state(Values=cols)}
    o=obj(d)
    heading(d,title,bg)
    o['columnWidth']=[{'properties':{'value':L(f'{w}D')},'selector':{'metadata':a['queryRef']}} for a,w in zip(cols,widths,strict=True)]
    props(o,'columnHeaders').update(fontSize=L('9D'),fontColor=color(INK),backColor=color('#F0F5F5'),wordWrap=L('true'))
    props(o,'values').update(fontSize=L('9D'),fontColorPrimary=color(INK),wordWrap=L('false'))
    props(o,'total').update(totals=L('true' if total else 'false'),label=S('Total'))
    return d


def native_card(d,title,pr,bg=PALE,fg=INK,precision=0,size=20):
    wipe_filters(d)
    vp(d)['query']={'queryState':state(Values=[pr])}
    heading(d,title,bg,fg,10,'center')
    props(container(d),'background').update(show=L('true'),color=color(bg),transparency=L('0D'))
    props(obj(d),'labels').update(color=color(fg),fontSize=L(f'{size}D'),labelPrecision=L(f'{precision}L'),labelDisplayUnits=L('1D'))
    return d


def bar(d,title,category,measures,colors,tooltips=(),horizontal=True,labels=False):
    wipe_filters(d)
    v=vp(d);v['visualType']='clusteredBarChart' if horizontal else 'clusteredColumnChart'
    v['query']={'queryState':state(Category=[dict(category,active=True)],Y=measures)}
    if tooltips:v['query']['queryState']['Tooltips']={'projections':list(tooltips)}
    v['objects']={}
    o=obj(d)
    props(o,'categoryAxis').update(showAxisTitle=L('false'),fontSize=L('9D'),fontColor=color(INK))
    props(o,'valueAxis').update(showAxisTitle=L('false'),fontSize=L('8D'),labelDisplayUnits=L('1D'))
    props(o,'legend').update(show=L('true' if len(measures)>1 else 'false'),showTitle=L('false'),position=S('Top'),fontSize=L('9D'))
    props(o,'labels').update(show=L('true' if labels else 'false'),labelDisplayUnits=L('1D'),labelPrecision=L('0L'),fontSize=L('8D'))
    o['dataPoint']=[{'properties':{'fill':color(c)},'selector':{'metadata':m['queryRef']}} for m,c in zip(measures,colors,strict=True)]
    if len(measures)==1:o['dataPoint'].insert(0,{'properties':{'defaultColor':color(colors[0])}})
    heading(d,title,MINT)
    return d


def textbox(d,lines):
    paragraphs(d,[[run(txt,size,fg,bold)] for txt,size,fg,bold in lines])
    return d


def titleline(d,title,sub):
    paragraphs(d,[[run(title,16,NAVY,True),run('    '+sub,8,INK)]])
    return d


def link(d,label,destination,mode='PageNavigation',warm=False):
    wipe_filters(d)
    objects=obj(d)
    for n in objects['text']:
        if 'text' in n['properties']:
            n['properties'].update(text=S(label),fontColor=color(GOLD if warm else TEAL),fontSize=L('10D'))
    for n in objects['fill']:
        if 'fillColor' in n['properties']:n['properties']['fillColor']=color(AMBER if warm else MINT)
    v=props(container(d),'visualLink')
    v.clear();v.update(show=L('true'),type=S(mode))
    if mode in ('PageNavigation','Drillthrough'):
        v['navigationSection' if mode=='PageNavigation' else 'drillthroughSection']=S(destination)
    return d


def filter_measure(d,entity,name):
    f=field(entity,name,'Measure',alias='t')
    d['filterConfig']={'filters':[{'name':named(d['name']+name),'field':field(entity,name,'Measure'),'type':'Advanced',
        'filter':{'Version':2,'From':[{'Name':'t','Entity':entity,'Type':0}],
                  'Where':[{'Condition':{'Comparison':{'ComparisonKind':0,'Left':f,'Right':{'Literal':{'Value':'1L'}}}}}]}}]}


def interactions(page,vs,allowed):
    # Author selections explicitly so fixed baselines and case drill selections keep their denominators.
    sources=[i for i,d in vs.items() if vp(d)['visualType'] not in ('card','cardVisual','textbox','actionButton')]
    targets=[i for i,d in vs.items() if vp(d)['visualType'] not in ('textbox','actionButton')]
    page['visualInteractions']=[{'source':s,'target':t,'type':'DataFilter' if t in allowed.get(s,set()) else 'NoFilter'}
                                for s in sources for t in targets if s!=t]


def decorate(doc, desc):
    tip(doc,desc)


def read_base(z):
    meta=json.loads(z.read(PAGES_DIR+'pages.json'))
    pages={}
    for pg in meta['pageOrder']:
        base=PAGES_DIR+pg+'/'
        pages[pg]=(json.loads(z.read(base+'page.json')),
                   {k.split('/')[-2]:json.loads(z.read(k)) for k in z.namelist() if k.startswith(base+'visuals/') and k.endswith('/visual.json')})
    return meta,pages


def serial(data):
    return (json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8')

def procurement(page,vs,templates):
    for obsolete in ('ce7ee9a37d7529308f21','f3518b712fe4efd834b8'):
        del vs[obsolete]
    h=vs['34264be35e46044b1911'];place(h,12,5,643,35)
    titleline(h,'Procurement concentration','21 posting months  ·  net pre-tax USD')
    nav=link(clone(templates['button'],vs,'procure-review',658,7,142,28),'Review queue →',QUEUE,warm=True)
    place(vs[NAV1],808,7,168,28)
    place(vs[LIST_ID],12,48,105,105)
    place(vs[SLIDER],125,48,265,105);heading(vs[SLIDER],'Posting date range',MINT)
    props(obj(vs[SLIDER]),'slider').update(show=L('true'),color=color(TEAL))
    for i,x,w in ((SHARE,398,148),(TOP,554,140),(SCOPE,702,157),(COUNT,867,109)):
        place(vs[i],x,48,w,105)
    trend=place(vs[BATCH],12,165,641,161);wipe_filters(trend)
    batch=fact('Posting batch','Posting month')
    query=vp(trend)['query']
    query['queryState']['Category']={'projections':[dict(batch,active=True)]}
    order(trend,[(batch,'Ascending')])
    heading(trend,'Monthly net spend (USD)  ·  select a month to inspect its postings',MINT)
    props(obj(trend),'categoryAxis').update(axisType=S('Categorical'),fontSize=L('9D'))
    props(obj(trend),'lineStyles').update(strokeWidth=L('3D'),markerSize=L('5D'))
    place(vs[COHORT],665,165,311,31)
    textbox(vs[COHORT],[('Do the same five merchants persist?',11,TEAL,True)])
    for i,x,w in ((APR,665,149),(OTHER,823,153)):place(vs[i],x,204,w,122)
    merch=vs[MERCHANT];place(merch,12,340,427,165)
    net=metric('Scattersumamount','Net spend (USD)')
    bar(merch,'Merchant ranking  ·  select a bar for receipts',fact('MERCHANT','Statement merchant'),[net],[TEAL],
        [metric('ScatterNumberTransactions','Postings'),metric('P7 Merchant share of scope','Share of scope')])
    order(merch,[(net,'Descending')]);props(obj(merch),'categoryAxis')['maxMarginFactor']=L('44L')
    trail=place(vs[POSTS],450,340,526,165);cols=sumonly(trail)
    set_table(trail,'Posting detail  ·  receipt lookup',cols,[67,91,237,98],True)
    order(trail,[(cols[-1],'Descending')])
    place(vs[STATE],12,519,250,183);place(vs[CITY],271,519,422,183)
    place(vs[DONUT],704,519,272,183);heading(vs[DONUT],'Country share of net spend')
    tiptext={
      h['name']:'Scope is based on the bank posting date and signed pre-tax amount. Use the range or click a monthly point.',
      nav['name']:'Open transaction screening, including possible repeats and credits.',NAV1:'Open the fixed April-to-June spending comparison.',
      LIST_ID:'Select INT or USA. Clear the country selection to include both. The city and state views always use the full US baseline.',
      SLIDER:'Drag either handle or type a posting date. The range filters the monthly chart, merchant list, receipt table, country mix and live cards.',
      SHARE:'Top five statement merchants by signed net spend divided by total net spend in the selected scope.',
      TOP:'Sum of the five largest statement-merchant net balances in the current country and time selection.',
      SCOPE:'Signed pre-tax USD for all postings in the selection. It includes credits.',
      COUNT:'Distinct transaction IDs in the live selection. Clear the date and country filters to see 49,008.',
      BATCH:'Each point is a distinct year and month, ordered across 21 posting months. Click a point for that batch, or click it again to clear.',
      COHORT:'The two cards keep the five April 2018 international merchant names fixed across both periods.',
      APR:'Five merchants each posted once in April 2018. Their $3,491.53 is divided by $4,188.69 of international net spend.',
      OTHER:'The same five merchants account for $3,189.09 of $245,795.79 across the other 20 posting months.',
      MERCHANT:'Bars rank statement merchants by net spend. Scroll for further merchants and select a bar to filter the receipt table.',
      POSTS:'Inspect transaction ID, posting date, merchant and signed amount. A selected month, country or merchant narrows these records.',
      STATE:'Compare each state’s share of full-period US postings and US net spend. Select a state to filter the city table.',
      CITY:'Counts and amounts are for US merchant cities. Percentages use the whole US population even after selecting a state.',
      DONUT:'Shares use signed net spend within the selected dates. Hover a segment for spending, transaction count and average value.',
      P7A:'Read the three findings against the live merchant ranking, fixed April cohort and full-period US geography.'}
    for k,d in vs.items():tip(d,tiptext[k])
    dynamic={SHARE,TOP,SCOPE,COUNT,MERCHANT,POSTS,DONUT}
    behavior={LIST_ID:dynamic|{BATCH},SLIDER:dynamic|{BATCH},BATCH:dynamic,
              MERCHANT:{POSTS},STATE:{CITY},DONUT:{SHARE,TOP,SCOPE,COUNT,MERCHANT,POSTS,BATCH}}
    interactions(page,vs,behavior)


def spending(page,vs,templates):
    title=place(vs['ba216c0015473a0eebe2'],12,5,643,35)
    titleline(title,'Spending drivers','April versus June 2018  ·  net pre-tax USD')
    go=link(clone(templates['button'],vs,'spend-review',658,7,142,28),'Review queue →',QUEUE,warm=True)
    place(vs[NAV2],808,7,168,28)
    hero={'ddf745319aea85534f28':(12,236),'f4094c0b3aa0154062cc':(258,228),
          '3708ba02a47d35d5f9be':(496,227),'d7200000000000000002':(733,243)}
    for k,(x,w) in hero.items():place(vs[k],x,48,w,69)
    wf=place(vs[BRIDGE],12,130,630,232)
    heading(wf,'Net spend bridge (USD)  ·  teal rises, rust falls, navy totals',MINT)
    props(obj(wf),'labels').update(fontSize=L('8D'),labelPrecision=L('2L'))
    props(obj(wf),'categoryAxis').update(fontSize=L('8D'),maxMarginFactor=L('36L'))
    comp=clone(templates['bar'],vs,'charges-and-credits',653,130,323,232)
    parts=copy.deepcopy(sumonly(vs[SPLIT]))
    c1=metric('Positive charges USD','Charges');c2=metric('Signed credits USD','Credits')
    bar(comp,'Charges and credits (USD)',parts[0],[c1,c2],[TEAL,RUST],
        [metric('Credit postings','Credit postings'),metric('Scattersumamount','Net USD')])
    comp['filterConfig']=copy.deepcopy(wf['filterConfig']);order(comp,[(parts[0],'Ascending')])
    # Auto bounds expose negative credits. A manual zero lower bound would hide them.
    place(vs[LEDGER],12,375,964,165)
    split=place(vs[SPLIT],12,551,531,151)
    chosen=[parts[i] for i in (0,1,2,4,5,6)]
    set_table(split,'Selected scope  ·  postings and credits',chosen,[84,73,65,60,105,112],True)
    order(split,[(chosen[0],'Ascending')])
    rec=place(vs[RECEIPT],554,551,422,151)
    raw=copy.deepcopy(sumonly(rec));shown=[raw[i] for i in (0,1,2,6)]
    set_table(rec,'Receipt check  ·  signed $13,000 entries',shown,[57,83,145,99],False,MINT)
    order(rec,[(shown[1],'Ascending')])
    texts={
       title['name']:'This page compares the two company-wide endpoints in April and June 2018. It includes both countries.',
       go['name']:'Go to the review queue. Transaction 36198 is the $13,000 credit discussed here.',
       NAV2:'Return to procurement concentration and its retained month and country choices.',
       'ddf745319aea85534f28':'June net spend minus April net spend, including every signed posting.',
       'f4094c0b3aa0154062cc':'Sum of the negative category changes. Offsetting positive changes are shown separately.',
       '3708ba02a47d35d5f9be':'Sum of positive category changes. These gains narrow the company-wide net fall.',
       'd7200000000000000002':'Counterfactual company change excluding only June credit IDs 36198 and 36908. This is a sensitivity test.',
       BRIDGE:'Month totals are navy. Signed steps are the five largest absolute category movements and all other categories combined. Choose a step to see its postings and charge/credit mix.',
       comp['name']:'Charges are positive and credits are negative. Select a category or a bridge step to compare posting composition between April and June.',
       LEDGER:'Select a merchant category to update the posting table and companion chart. Sort Change USD to compare increases and decreases.',
       SPLIT:'This table counts charges and credits and shows signed credits and net spend for the selected category. Clear the selection for the whole company.',
       RECEIPT:'All-period check on exactly +$13,000 and −$13,000. The entries share employee 30 and United Airlines. Source documents are needed before linking them.',
       P7B:'Read the company decline, the two-credit sensitivity test and the limits of linking two postings with the same absolute value.'}
    for k,d in vs.items():tip(d,texts[k])
    interactions(page,vs,{BRIDGE:{SPLIT,comp['name']},LEDGER:{SPLIT,comp['name']},comp['name']:{SPLIT}})


def original_pages(order_ids,pages,t):
    for idx,pid in enumerate(order_ids[:6],1):
        pg,vs=pages[pid]
        if idx<=5:
            head=next(v for v in vs.values() if vp(v)['visualType']=='textbox')
            # Keep the official question scope, with compact titles beside a common review action.
            place(head,24,14,1045,48)
            titleline(head,*[
                ('Overall P-Card summary','March 2017–November 2018  ·  pre-tax USD'),
                ('Spend by merchant category','220 categories  ·  ranked by net spend  ·  pre-tax USD'),
                ('Category activity and average spend','220 categories  ·  ranked by postings  ·  pre-tax USD'),
                ('Airline credit review','Three or more refunds  ·  select a cardholder'),
                ('Annual spend above $50,000','FY2017/18  ·  July 2017–June 2018  ·  pre-tax USD')
            ][idx-1])
            nav=link(clone(t['button'],vs,f'official-{idx}-queue',1080,18,176,30),'Open review queue →',QUEUE,warm=True)
            tip(nav,'Open transaction screening with an adjustable charge threshold and an exportable case handoff.')
            tip(head,[
                'Company totals across the original dataset, March 2017 to November 2018. Amounts are signed and pre-tax.',
                'All 220 merchant categories are available in the table. A chart selection filters the table.',
                'All merchant categories are ordered by number of transactions. Compare volume with average transaction value.',
                'Select a cardholder with at least three airline credits to see the underlying transaction IDs.',
                'The official annual limit is $50,000 for July 2017 to June 2018. The review simulator tests individual postings separately.'
            ][idx-1])
        if idx==1:
            cards=[v for v in vs.values() if vp(v)['visualType']=='cardVisual']
            cards.sort(key=lambda d:(d['position']['y'],d['position']['x']))
            for k,(d,desc) in enumerate(zip(cards,[
                'Distinct source posting IDs across both countries and all dates.',
                'Sum of signed pre-tax amounts. Credits reduce the net balance.',
                'Distinct employee IDs across the full reporting period.',
                'Signed net spend divided by the transaction count. This figure includes credits.'],strict=True)):
                place(d,24+k*310,91,295,134)
                data=vp(d)['query']['queryState']['Data']['projections'][0]
                data['displayName']=['Total postings','Net spend (USD)','Cardholders','Avg. posting (USD)'][k]
                props(container(d),'background').update(show=L('true'),color=color(MINT if k==1 else PALE),transparency=L('0D'))
                tip(d,desc)
            month=clone(t['trend'],vs,'overall-month',24,252,742,414);wipe_filters(month)
            batch=fact('Posting batch','Posting month');vp(month)['query']['queryState']['Category']={'projections':[dict(batch,active=True)]}
            order(month,[(batch,'Ascending')]);heading(month,'Net spend by posting month (USD)',MINT)
            tip(month,'All 21 months are shown in date order. Hover for the month’s net spend, count and mean amount. The four cards remain full-period totals.')
            sw=clone(t['donut'],vs,'overall-country',790,252,466,414);heading(sw,'Net spend by country')
            tip(sw,'USA and INT are the categories recorded on the statement. Hover a segment for its share, posting count and average spend.')
            interactions(pg,vs,{})
        elif idx in (2,3):
            tab=next(v for v in vs.values() if vp(v)['visualType']=='tableEx');place(tab,24,82,791,610)
            cols=sumonly(tab)
            for pr,caption in zip(cols,['Merchant category','Net USD'] if idx==2 else ['Merchant category','Postings','Net USD','Mean USD'],strict=True):
                pr['displayName']=caption
            o=obj(tab);widths=([530,207] if idx==2 else [353,105,137,142])
            o['columnWidth']=[{'properties':{'value':L(f'{w}D')},'selector':{'metadata':pr['queryRef']}} for pr,w in zip(cols,widths,strict=True)]
            tip(tab,'The full sorted table includes 220 categories. Select or clear a chart bar to inspect a particular category. Use More options to export.')
            m=metric('Scattersumamount','Net USD') if idx==2 else metric('ScatterNumberTransactions','Postings')
            c=clone(t['bar'],vs,'official-ranking-'+str(idx),834,82,422,610)
            bar(c,'Ranked by '+('net spend (USD)' if idx==2 else 'posting count'),fact('CATEGORY','Merchant category'),[m],[TEAL],
                [metric('ScatterAverageAmount','Average USD'),metric('ScatterNumberTransactions' if idx==2 else 'Scattersumamount','Postings' if idx==2 else 'Net USD')])
            props(obj(c),'categoryAxis')['maxMarginFactor']=L('48L');order(c,[(m,'Descending')])
            tip(c,'Select a bar for its full category record in the table. Scroll to see further categories. Hover for supporting measures.')
            interactions(pg,vs,{c['name']:{tab['name']}})
        elif idx==4:
            em=vs['737e01532b2fd17fa0cd'];det=vs['718ff78ae6dd111907f0']
            heading(em,'Select cardholder  ·  ≥3 airline credits',AMBER,GOLD,10)
            heading(det,'Airline credits  ·  transaction evidence',MINT,INK,11)
            tip(em,'Select employee 348, 362 or 198. Counts are negative airline postings. Select the row again to restore all eligible employees.')
            tip(det,'The selected employee filters these records. Amounts are signed credits. Use the transaction ID to request the original refund advice.')
            interactions(pg,vs,{em['name']:{det['name']}})
        elif idx==5:
            tab=vs['26a29c524825f077042c'];place(tab,24,82,717,610);cols=sumonly(tab)
            obj(tab)['columnWidth']=[{'properties':{'value':L(f'{w}D')},'selector':{'metadata':c['queryRef']}}
                                      for c,w in zip(cols,[146,238,232],strict=True)]
            heading(tab,'Cardholders exceeding the fixed FY limit',AMBER,GOLD,11)
            tip(tab,'This official table uses the fixed $50,000 annual limit and descending excess spend. The transaction-level simulator does not change it.')
            c=clone(t['bar'],vs,'official-limit-excess',760,82,496,610)
            v=metric('OVERSPENT','Excess USD')
            bar(c,'Excess above the annual limit (USD)',fact('EMPID','Employee'),[v],[RUST],[metric('FY17_18 Total Spent','FY net USD')],labels=True)
            if 'filterConfig' in tab:c['filterConfig']=copy.deepcopy(tab['filterConfig'])
            order(c,[(v,'Descending')]);tip(c,'Each bar is an employee’s excess over $50,000 for the fiscal year. Select one to inspect their official total.')
            interactions(pg,vs,{c['name']:{tab['name']}})
        else:
            for d in vs.values():
                tip(d,('Points are merchant categories with at least 100 transactions. Red indicates higher total spend and yellow lower spend. Hover a point for its measures.'
                       if vp(d)['visualType']=='scatterChart' else 'Two observations compare purchasing frequency, average value and total spend. Use all three measures when choosing an audit sample.'))

def select_value(d,entity,prop,value):
    condition={'In':{'Expressions':[field(entity,prop,alias='s')],'Values':[[{'Literal':{'Value':value}}]]}}
    props(obj(d),'general')['filter']={'filter':{'Version':2,'From':[{'Name':'s','Entity':entity,'Type':0}],
                                               'Where':[{'Condition':condition}]}}


def numeric_slicer(d):
    wipe_filters(d)
    v=vp(d);v['query']={'queryState':state(Values=[dict(proj(RULE,'Value','Test threshold'),active=True)])}
    v['objects']={}
    props(obj(d),'data').update(mode=S('Single'),numericStart=L('2500D'),numericEnd=L('2500D'))
    props(obj(d),'slider').update(show=L('true'),color=color(TEAL))
    props(obj(d),'header')['show']=L('false')
    props(obj(d),'numericInputStyle')['textSize']=L('12D')
    select_value(d,RULE,'Value','2500L')
    heading(d,'Test charge threshold (USD)',AMBER,GOLD)
    return d


def cases_slicer(d,entity,prop,title,selected=None):
    wipe_filters(d)
    v=vp(d);v['query']={'queryState':state(Values=[dict(proj(entity,prop),active=True)])}
    v['objects']={}
    props(obj(d),'data')['mode']=S('VerticalList')
    props(obj(d),'selection').update(singleSelect=L('true'),selectAllCheckboxEnabled=L('false'))
    props(obj(d),'header')['show']=L('false')
    props(obj(d),'items')['textSize']=L('9D')
    if selected:select_value(d,entity,prop,"'"+selected+"'")
    heading(d,title,MINT)
    return d


def analysis(d,title,sections):
    lines=[(title,16,NAVY,True)]
    for header,body in sections:
        lines += [(' ',6,INK,False),(header,11,TEAL,True),(body,10.5,INK,False)]
    textbox(d,lines)


def review_pages(pages,t):
    pg=copy.deepcopy(pages[OVERVIEW][0])
    pg.update(name=QUEUE,displayName='Review queue');pg.pop('pageBinding',None)
    vs={};pages[QUEUE]=(pg,vs)
    head=clone(t['title'],vs,'review-heading',12,5,619,35)
    titleline(head,'Transactions to review','All dates  ·  screening rules')
    home=link(clone(t['button'],vs,'queue-procurement',809,7,167,28),'Procurement →',OVERVIEW)
    open_case=link(clone(t['button'],vs,'queue-detail',643,7,156,28),'Open case evidence →',DETAIL,'Drillthrough',True)
    cut=numeric_slicer(clone(t['slicer'],vs,'charge-threshold',12,48,260,104))
    mode=cases_slicer(clone(t['slicer'],vs,'review-lens',282,48,220,104),LENS,'Lens','Review signal','All signals')
    kpis=[]
    for key,title,x,w,pr in [
        ('charges','Charges above',512,145,measure('Charge count above')),
        ('employees','Employees above',667,143,measure('Employees above')),
        ('usd','Charge amount USD',820,156,measure('Charge USD above'))]:
        card=clone(t['card'],vs,'review-'+key,x,48,w,104)
        native_card(card,title,pr,AMBER,GOLD,2 if key=='usd' else 0,18);kpis.append(card['name'])
        tip(card,{'charges':'Number of positive postings strictly greater than the selected charge threshold.',
                  'employees':'Distinct employees with at least one positive posting strictly greater than the selected threshold.',
                  'usd':'Total positive USD above the selected threshold. The three cards measure threshold impact across the complete dataset.'}[key])
    queue_card=native_card(clone(t['card'],vs,'queue-total',12,162,202,59),'Rows in review queue',
                           measure('Queue count'),NAVY,WHITE,0,20)
    hint=clone(t['title'],vs,'queue-instructions',226,162,750,59)
    textbox(hint,[('Select a row for evidence. Export its handoff below.',11,INK,True),
                  ('Amber controls  ·  teal drill and filter actions.',9,TEAL,False)])
    listing=clone(t['table'],vs,'queue-records',12,233,964,289)
    columns=[proj(CASES,'Txn ID'),proj(CASES,'Posted'),proj(CASES,'Employee'),proj(CASES,'Merchant'),
             proj(CASES,'Signed USD'),measure('Reason to review','Review reason'),measure('Review priority','Priority')]
    set_table(listing,'Review queue  ·  select a transaction',columns,[65,90,74,200,105,195,159],False)
    filter_measure(listing,CASES,'Case passes lens')
    order(listing,[(columns[-1],'Ascending'),(columns[4],'Descending')])
    hand=clone(t['table'],vs,'queue-handoff',12,534,964,168)
    cols=[proj(CASES,'Txn ID'),measure('Reason to review','Review reason'),measure('Evidence to request','Request'),
          measure('Next review action','Next action')]
    set_table(hand,'Selected transaction  ·  exportable handoff',cols,[65,170,265,388],False,AMBER)
    filter_measure(hand,CASES,'Selected case flag')
    right=clone(t['analysis'],vs,'review-analysis',989.5108259823577,0,290.4891740176423,678.4923817161186)
    analysis(right,'Review rationale',[
        ('Can the workload be reduced?','At a $2,500 charge threshold, 88 postings involving 53 employees total $369,834.50. Move the slider to compare workload.'),
        ('What should be checked first?','The dataset contains 1,241 same-day positive-amount groups, covering 3,862 postings. Match employee, merchant and amount, then compare invoices. Credits add 898 reconciliation items.'),
        ('How does a case move forward?','Choose a row for the evidence request. The exported handoff identifies the posting and next check. Record a decision after checking source documents.')])
    desc={head['name']:'Screen the full dataset using adjustable signals. A review flag identifies a record for human verification.',
          home['name']:'Return to the procurement dashboard.',
          open_case['name']:'Select one queue transaction, then use this button to drill into its case and possible related postings.',
          cut['name']:'Test positive charges strictly greater than a chosen amount between $500 and $10,000 in $500 steps. The initial value is $2,500.',
          mode['name']:'Choose all signals, potential same-day duplicates, negative credits or charges above the test threshold.',
          queue_card['name']:'Distinct queued transactions satisfying the chosen lens. A transaction with two signals appears once.',
          hint['name']:'Amber controls change review assumptions. Teal controls filter data or open a more detailed view.',
          listing['name']:'Rows carry the source ID, date, employee, merchant, signed amount, reason and review order. The same transaction appears once.',
          hand['name']:'Select a queue row to fill this table. Export through the table’s More options menu. Request the listed documents before recording a decision.',
          right['name']:'Counts are screening evidence. Source invoices and issuer references are needed to decide each case.'}
    for key,d in vs.items():
        if key in desc:tip(d,desc[key])
    dependencies={cut['name']:set(kpis)|{queue_card['name'],listing['name'],hand['name']},
                  mode['name']:{queue_card['name'],listing['name'],hand['name']},
                  listing['name']:{hand['name']}}
    interactions(pg,vs,dependencies)

    dp=copy.deepcopy(pg);dp.update(name=DETAIL,displayName='Case evidence',visibility='HiddenInViewMode')
    bound=named('case-bound-filter')
    dp['pageBinding']={'name':named('case-drill-binding'),'type':'Drillthrough','acceptsFilterContext':'Default',
                      'parameters':[{'name':named('case-id-parameter'),'boundFilter':bound,'fieldExpr':field(CASES,'Txn ID')}]}
    dp['filterConfig']={'filters':[{'name':bound,'field':field(CASES,'Txn ID'),'type':'Categorical'}]}
    dv={};pages[DETAIL]=(dp,dv)
    title=clone(t['title'],dv,'evidence-title',12,5,619,35)
    titleline(title,'Transaction evidence','Original and related postings')
    bk=link(clone(t['button'],dv,'case-back',809,7,167,28),'Back to review queue',QUEUE)
    counter=native_card(clone(t['card'],dv,'case-id',12,48,227,75),'Selected posting',measure('Case heading'),NAVY,WHITE,0,16)
    status=native_card(clone(t['card'],dv,'case-status',249,48,727,75),'Review route',measure('Match label'),AMBER,GOLD,0,18)
    source=clone(t['table'],dv,'case-source',12,136,964,120)
    cols=[fact('TRANSACTION NUMBER (T#)','Txn ID'),fact('DATE','Posted'),fact('EMPID','Employee'),fact('MERCHANT','Merchant'),
          metric('Scattersumamount','Signed USD'),fact('CATEGORY','Category')]
    set_table(source,'Selected source posting',cols,[72,90,70,245,104,315],False)
    filter_measure(source,CASES,'Source row visible')
    candidates=clone(t['table'],dv,'case-candidates',12,269,964,198)
    cols=[fact('TRANSACTION NUMBER (T#)','Txn ID'),fact('DATE','Posted'),fact('MERCHANT','Merchant'),
          metric('Scattersumamount','Charge USD'),measure('Related days earlier','Days earlier')]
    set_table(candidates,'Possible related postings  ·  compare source documents',cols,[90,112,420,132,148],False,MINT)
    filter_measure(candidates,CASES,'Related posting')
    order(candidates,[(cols[-1],'Ascending')])
    cards=[]
    for name,label,pr,x,w in [
        ('count','Covering charges',measure('Candidate label'),12,191),
        ('suggest','Suggested charge ID',measure('Matched ID label'),213,240),
        ('days','Posting interval',measure('Gap label'),463,236),
        ('residual','Uncredited USD',measure('Residual label'),709,267)]:
        c=native_card(clone(t['card'],dv,'case-'+name,x,479,w,70),label,pr,PALE,INK,0,18);cards.append(c['name'])
        tip(c,{'count':'Number of earlier positive charges with the same employee and merchant, within 365 days, large enough to cover this credit.',
               'suggest':'The candidate with the smallest uncredited amount, then latest prior date, then lowest transaction ID. It is a proposed document check.',
               'days':'Days from the proposed original posting to the credit. Same-day charges are excluded from refund matching.',
               'residual':'Proposed original charge minus this credit’s absolute amount. Other credits against that charge have not been allocated.'}[name])
    hand=clone(t['table'],dv,'case-export',12,562,964,140)
    cols=[proj(CASES,'Txn ID'),measure('Evidence to request','Documents'),measure('Next review action','Next action')]
    set_table(hand,'Case handoff  ·  export through More options',cols,[84,370,467],False,AMBER)
    filter_measure(hand,CASES,'Selected case flag')
    right=clone(t['analysis'],dv,'evidence-analysis',989.5108259823577,0,290.4891740176423,678.4923817161186)
    analysis(right,'Matching limits',[
        ('How is a charge proposed?','For a credit, compare earlier positive postings for the same employee and merchant within 365 days. Prefer the smallest covering charge, then the latest date.'),
        ('What can the data establish?','Credit 36198 has a possible $13,000 match to posting 15923, 259 days earlier. A shared amount alone cannot establish the link. Check the issuer reference.'),
        ('What remains for review?','Split refunds, later credits and reused candidates require manual allocation. For possible duplicates, compare the same-day peer postings and their order references.')])
    desc={title['name']:'The source transaction is identified by a review queue drillthrough selection.',
          bk['name']:'Return to the review queue and its existing threshold and lens.',
          counter['name']:'The transaction ID received from the review queue. Open the queue and select a row to populate this page.',
          status['name']:'A possible match is a proposed document comparison. Each case needs human validation.',
          source['name']:'Original posting fields from TRANSACTIONS for the selected review ID. These values remain tied to the source data.',
          candidates['name']:'For a credit, this table lists all covering charges for the same employee and merchant in the preceding 365 days. For a possible duplicate it lists same-day equal-amount peers.',
          hand['name']:'Export the selected case ID, documents to request and next action. Reviewer assignment and completion are recorded outside the offline report.',
          right['name']:'The selected matching rule is a documented assumption. No original payment-to-refund reference exists in this dataset.'}
    for k,d in dv.items():
        if k in desc:tip(d,desc[k])
    interactions(dp,dv,{})


def build(model_bytes,output):
    source=HERE.parent/'v3_P7.pbix'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==BASE_SHA
    with ZipFile(source) as z:
        meta,pages=read_base(z);original=list(meta['pageOrder'])
        a=pages[OVERVIEW][1]
        t={k:copy.deepcopy(a[v]) for k,v in [('button',NAV1),('table',POSTS),('card',SHARE),('slicer',SLIDER),
                                            ('trend',BATCH),('donut',DONUT),('bar',STATE),('title','34264be35e46044b1911'),('analysis',P7A)]}
        original_pages(original,pages,t)
        procurement(*pages[OVERVIEW],t)
        spending(*pages[MOVEMENT],t)
        review_pages(pages,t)
        meta['pageOrder'] += [QUEUE,DETAIL]
        meta['activePageName']=original[0]
        resources={n:z.read(n) for n in z.namelist() if not n.startswith(PAGES_DIR)}
        resources['DataModel']=model_bytes
        resources[PAGES_DIR+'pages.json']=serial(meta)
        for pid,(page,vs) in pages.items():
            for i,v in enumerate(sorted(vs.values(),key=lambda v:(v['position']['y'],v['position']['x']))):
                v['position'].update(z=i*1000,tabOrder=i*1000)
            resources[PAGES_DIR+pid+'/page.json']=serial(page)
            for key,v in vs.items():resources[PAGES_DIR+pid+'/visuals/'+key+'/visual.json']=serial(v)
        with ZipFile(output,'w',ZIP_DEFLATED) as out:
            for n,data in resources.items():
                zi=ZipInfo(n,(2026,12,7,12,0,0));zi.compress_type=ZIP_DEFLATED
                out.writestr(zi,data)
    print(output,output.stat().st_size,hashlib.sha256(output.read_bytes()).hexdigest())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    model_input=parser.add_mutually_exclusive_group(required=True)
    model_input.add_argument('--model-image',type=Path,help='A compiled native DataModel image')
    model_input.add_argument('--model-pbix',type=Path,help='Reuse the compiled model from an existing PBIX')
    parser.add_argument('--output',type=Path,default=HERE/'GroupNo_dataanalytics_Enhanced_Candidate.pbix')
    args=parser.parse_args()
    if args.model_pbix:
        with ZipFile(args.model_pbix) as model_source:
            model_bytes=model_source.read('DataModel')
    else:
        model_bytes=args.model_image.read_bytes()
    build(model_bytes,args.output)
