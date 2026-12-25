#!/usr/bin/env python3
import csv,json,tempfile,time,urllib.request,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
from build_catalogue import build
OUT=Path('data/catalogue.json')
BASE='https://nextsoundawards.com/api/v1/rankings'

def collect(fetch):
    rows=[]; seen=set(); stamp=datetime.now(timezone.utc).strftime('%Y-%m-%d_%H-%M-%S')
    for _ in range(150):
        batch=fetch(len(rows))
        if not isinstance(batch,list) or len(batch)>100: raise ValueError('Invalid batch')
        if not batch:
            if not rows: raise ValueError('Empty catalogue')
            return rows
        for t in batch:
            ident=t['id']
            if ident in seen: raise ValueError('Duplicate ID: unstable pagination')
            seen.add(ident)
            rows.append(dict(id=ident,rank=len(rows)+1,artist=t['artist'],country=t['country'],category=t['category'],snapshot=stamp,submitted_at=t['submittedAt']))
    raise ValueError('Request limit reached')

def fetch(offset):
    if offset: time.sleep(1)
    url=BASE+'?'+urllib.parse.urlencode(dict(sort='top-rated',category='ALL',limit=100,offset=offset))
    req=urllib.request.Request(url,headers={'User-Agent':'NEXT-SOUND-Explorer-Statistics/0.1','Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=20) as r:
        data=json.loads(r.read(4_000_000))
    return data['tracks']

def refresh(fetcher=fetch,out=OUT):
    rows=collect(fetcher)
    with tempfile.TemporaryDirectory() as folder:
        p=Path(folder)/'snapshot.csv'
        with p.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        d=build(p)
    old=json.loads(out.read_text())
    if d['tracks']<old['tracks']: raise ValueError('Catalogue shrank; manual review required')
    d['update_mode']='automated';d['timezone']='UTC'
    tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(out)
    print('Validated tracks:',d['tracks'])

if __name__=='__main__': refresh()
