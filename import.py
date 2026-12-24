import json, os, urllib.request, gzip, unicodedata
from collections import defaultdict
root=os.environ.get('DATA_DIR','/data'); os.makedirs(root,exist_ok=True)
for lang,name in [('fr','French'),('en','English'),('es','Spanish')]:
 dest=f'{root}/{lang}.v3.json'
 if os.path.exists(dest): continue
 url=os.environ.get('DICT_'+lang.upper(),f'https://kaikki.org/dictionary/{name}/kaikki.org-dictionary-{name}.jsonl.gz')
 print('Import',lang,url,flush=True); out=defaultdict(list)
 def add(w,lemma,tags,pos,glosses=()):
  w=unicodedata.normalize('NFC',w).upper(); tags=set(tags)
  if not 5<=len(w)<=9 or not w.isalpha():return
  a=dict(glosses=list(dict.fromkeys(g for g in glosses if isinstance(g,str) and g))[:5],pos=pos,lemma=lemma.upper(),conjugated=pos=='verb' and ('form-of' in tags or bool(tags&{'first-person','second-person','third-person','past','present','future','imperative','subjunctive','indicative'})) and 'infinitive' not in tags,participle=bool(tags&{'participle','past-participle','present-participle'}) or pos=='participle',proper=pos=='name',plural='plural' in tags,gender=bool(tags&{'feminine','masculine'}) and 'form-of' in tags)
  if a not in out[w]:out[w].append(a)
 with urllib.request.urlopen(url,timeout=120) as response:
  source=gzip.GzipFile(fileobj=response) if url.endswith('.gz') else response
  for line in source:
   e=json.loads(line); w=e.get('word',''); pos=e.get('pos','');
   for s in e.get('senses',[]):
    tags=s.get('tags',[]); forms=s.get('form_of',[]); lemma=forms[0].get('word',w) if forms else w
    add(w,lemma,tags+(['form-of'] if forms else []),pos,s.get('glosses',[]))
   for f in e.get('forms',[]):
    tags=f.get('tags',[])
    if not set(tags)&{'table-tags','class','romanization','canonical','alternative'}:add(f.get('form',''),w,tags+['form-of'],pos,[g for sense in e.get('senses',[]) for g in sense.get('glosses',[])])
 if not out:raise RuntimeError('Empty dictionary '+lang)
 with open(dest+'.tmp','w') as f:json.dump(out,f,ensure_ascii=False,separators=(',',':'))
 os.replace(dest+'.tmp',dest);print(lang,len(out),flush=True)
