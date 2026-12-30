"""Offline lookups. Only explicit maintenance commands scan the released records."""
import argparse, datetime as dt, json, math, re, sys, unicodedata
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1] / 'data' / 'assays'
UNITS = {'water': {'ng/L','µg/L','mg/L'}, 'chocolate': {'mg/kg','µg/kg','ppm'}}
def check(ok, label):
    if not ok:
        raise ValueError(label)
def validate(d):
    check(set(d)==set('category id brand product market scope lot publisher lab funding url locator watch checked review results'.split()),'schema')
    check(d['category'] in UNITS and re.fullmatch('[a-z0-9-]+',d['id']), 'key')
    for k in ('brand','product','publisher','locator'):
        check(isinstance(d[k],str) and d[k].strip(), k)
    for k in ('lab','lot','funding','market'):
        check(d[k] is None or isinstance(d[k],str) and d[k].strip(),k)
    check(d['market'] is None or re.fullmatch('[A-Z]{2}',d['market']), 'market')
    check(d['scope'] in ('survey','composition','sample','annual','lot'),'scope')
    check(bool(d['lot']) == (d['scope']=='lot'),'lot')
    for k in ('url','watch'):
        u=urlsplit(d[k])
        check(u.scheme=='https' and u.hostname and not u.username,k)
    check(dt.date.fromisoformat(d['review'])>dt.date.fromisoformat(d['checked']),'dates')
    seen=set()
    check(isinstance(d['results'],list) and d['results'],'empty')
    for r in d['results']:
        check(set(r)==set('period sample analyte op value unit'.split()),'fields')
        check(r['unit'] in UNITS[d['category']], 'unit')
        check(r['period'] is None and d['scope']=='composition' or isinstance(r['period'],str) and re.match(r'^\d{4}',r['period']),'period')
        check(isinstance(r['analyte'],str) and r['analyte'].strip(),'analyte')
        v=r['value']
        check(r['op']=='ND' and v is None or r['op'] in ('eq','lt','below_loq') and type(v) in (float,int) and math.isfinite(v) and v>=0 and (v>0 or r['op']=='eq'),'result')
        key=(r['period'],r['sample'],r['analyte'].lower())
        check(key not in seen,'duplicate')
        seen.add(key)
    return d

def load(path):
    return validate(json.loads(path.read_text(encoding='utf8')))
def lookup(cat,key,market=None,lot=None,analyte=None,today=None):
    today=today or dt.date.today()
    norm=unicodedata.normalize('NFKD',key).encode('ascii','ignore').decode().lower()
    slug=re.sub('[^a-z0-9]+','-',norm).strip('-')
    folder=ROOT/cat
    f=folder/(slug+'.json')
    if not slug or not f.is_file():
        choices=sorted(x.stem for x in folder.glob(slug+'-*.json'))[:12] if slug else []
        return {'status':'choose' if choices else 'not_indexed','ids':choices}
    d=load(f)
    check(d['id']==slug and d['category']==cat,'path')
    if market and market.upper()!=d['market']:
        return {'status':'market_unconfirmed'}
    if lot is not None and lot!=d['lot']:
        return {'status':'lot_unconfirmed'}
    rows=[r for r in d['results'] if not analyte or r['analyte'].lower()==analyte.lower()]
    if not rows:
        return {'status':'analyte_not_indexed'}
    return dict(status='review_due' if today.isoformat()>=d['review'] else 'reference_only' if not lot else 'lot_match',
                **{k:d[k] for k in ('product','market','scope','lot','publisher','lab','url','locator','checked')},results=rows)

def audit():
    docs=[]
    for f in sorted(ROOT.glob('*/*.json')):
        d=load(f)
        check(f==ROOT/d['category']/(d['id']+'.json'),'file mismatch')
        docs.append(d)
    check(docs,'empty pilot')
    return docs
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['water','chocolate','validate','due','candidate','list'])
    parser.add_argument('key',nargs='?')
    for k in ('market','lot','analyte','as-of'):
        parser.add_argument('--'+k)
    a=parser.parse_args()
    if a.action in UNITS:
        if not a.key: parser.error('specify product id')
        return lookup(a.action,a.key,a.market,a.lot,a.analyte)
    if a.action=='candidate':
        d=validate(json.load(sys.stdin))
        prev=ROOT/d['category']/(d['id']+'.json')
        changes=[k for k,v in load(prev).items() if v!=d[k]] if prev.exists() else ['new']
        return dict(id=d['id'],changes=changes,review_required=True,written=False)
    docs=audit()
    if a.action=='list':
        return [d['id'] for d in docs if not a.key or d['category']==a.key]
    if a.action=='due':
        date=dt.date.fromisoformat(a.as_of) if a.as_of else dt.date.today()
        return sorted({d['watch'] for d in docs if d['review']<=date.isoformat()})
    return dict(records=len(docs),results=sum(len(d['results']) for d in docs),
                sources=len({d['url'] for d in docs}),watch=len({d['watch'] for d in docs}))
if __name__=='__main__':
    print(json.dumps(main(),ensure_ascii=False))
