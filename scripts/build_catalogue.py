#!/usr/bin/env python3
import argparse,csv,json,unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path
from country_labels import normalize

def key(s): return unicodedata.normalize('NFC',s.strip()).casefold()
def build(path):
    with path.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f,strict=True))
    if not rows or any(not r.get(k,'').strip() for r in rows for k in ('id','rank','artist','country','category','snapshot','submitted_at')): raise ValueError('Missing data')
    if len({r['id'] for r in rows})!=len(rows) or sorted(int(r['rank']) for r in rows)!=list(range(1,len(rows)+1)): raise ValueError('Invalid ranks or IDs')
    stamps={r['snapshot'] for r in rows}
    if len(stamps)!=1: raise ValueError('Mixed timestamps')
    stamp=stamps.pop(); datetime.strptime(stamp,'%Y-%m-%d_%H-%M-%S')
    dates=Counter(datetime.fromisoformat(r['submitted_at'].replace('Z','+00:00')).date().isoformat() for r in rows)
    countries=Counter(r['country'].strip() for r in rows); cats=Counter(r['category'] for r in rows)
    normalized=Counter()
    for label,n in countries.items(): normalized[normalize(label)]+=n
    artists=Counter(key(r['artist']) for r in rows)
    return dict(schema_version=1,snapshot=stamp,tracks=len(rows),artist_names=len(artists),country_labels=len(countries),countries=dict(countries.most_common()),normalized_countries=dict(normalized.most_common()),geographic_labels=len(normalized)-int('Unresolved / other' in normalized),categories=dict(cats.most_common()),daily_submissions=dict(sorted(dates.items())),single_track_artist_names=sum(v==1 for v in artists.values()))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('csv',type=Path);p.add_argument('--out',type=Path,default=Path('data/catalogue.json'));a=p.parse_args();d=build(a.csv);a.out.parent.mkdir(parents=True,exist_ok=True);tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(a.out);print(d['tracks'],d['artist_names'],d['country_labels'])
