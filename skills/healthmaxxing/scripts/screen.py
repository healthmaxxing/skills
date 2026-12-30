"""Offline phrase leads only. Each input is an ingredient list, not a medical verdict."""
import re, json, sys, unicodedata
rules={'OIL':['sunflower oil','huile de tournesol','soybean oil','huile de soja','rapeseed oil','canola oil','huile de colza'],'ADD':['e330','e 330','citric acid','acide citrique','e415','e 415','xanthan gum','gomme xanthane']}
def scan(s):
    s=' '.join(unicodedata.normalize('NFKC', s).casefold().split())
    return {k:[v for v in vs if re.search(r'(?<!\w)'+re.escape(v)+r'(?!\w)',s)] for k,vs in rules.items() if any(re.search(r'(?<!\w)'+re.escape(v)+r'(?!\w)',s) for v in vs)}
if __name__=='__main__':
    items=json.load(sys.stdin)
    if not isinstance(items,list) or not all(isinstance(s,str) for s in items): raise ValueError('Expected array of strings')
    print(json.dumps([scan(s) for s in items]))
