"""Admit the four complete original positive prefix jobs and verify every old channel."""
import argparse
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
parser=argparse.ArgumentParser()
parser.add_argument('--work',required=True,type=Path)
w=parser.parse_args().work
pins=[(142624774714,405402,'0cdcd8fb2ac4399269d60cd119903e3bb2ac14b2345f99f0fb958ab3125bf6a5',(256,288,96,128)),(142624775179,388074,'5ad56b2ad5f6b9b9b3d12c417874bae31eeef7381a857b7cabd3504c3be1d57e',(1536,1568,0,32)),(142624775212,65150,'452b04fbf45c1c422497af5b6027fb8dd4ce7781ffbb81755c67f44cf6cde28d',(4384,4416,0,2)),(142624775241,134469,'8902178c3700912d09754789b47a782160890d2dc6abd098e2aab4bbdf3afe0b',(32,40,0,32))]
sha=lambda x:hashlib.sha256(x).hexdigest()
canon=lambda s:(json.dumps(s,separators=(',',':'),sort_keys=True)+'\n').encode()
for job,nb,d,(a,b,j,k) in pins:
 raw=(w/f'positive-pilot-{job}.log').read_bytes();assert len(raw)==nb and sha(raw)==d
 lines=raw.decode('utf-8-sig').splitlines()
 def get(tag): return [l.split(' '+tag+' ',1)[1] for l in lines if ' '+tag+' ' in l]
 rows=[json.loads(x) for x in get('WAIST_POSITIVE_ROW')]
 t,=map(json.loads,get('WAIST_POSITIVE_TERMINAL')); r=t['receipt']; rb=canon(r)
 assert t['run']=='46642429524' and t['attempt']=='1' and t['event']=='55938e5784272e390d3e74b353530feafd883e8a' and t['slice']==[a,b,j,k] and t['source_sha256']=='50ab093b5aef31cc84f7604f9f29ec38b1ccbcad291d00ba72bc56d942ac7260' and t['bytes']==len(rb) and t['sha256']==sha(rb)
 assert [x['cell'] for x in rows]==list(range(a,b)) and all(x['columns']==[j,k] for x in rows)
 allr=b''.join(canon(x) for x in rows); assert sha(allr)==r['whole_partial_log_sha256'] and r['columns']==[j,k] and r['range']==[a,b]
 p=w/f'positive-pilot-{job}.jsonl';p.write_bytes(allr);p.with_suffix('.receipt.json').write_bytes(rb)
 s={name:[F(0)]*(k-j) for name in r['individual']}
 for row in rows:
  l,rr=map(F,row['r']); width=rr-l
  assert not row['collar']
  for c,(low,high,m,tent,whole) in enumerate(zip(*(map(F,row['source'][n]) for n in ('low64','high65','mean','tent','whole')))):
   s['dual_square'][c]+=width*((F('2.88918')*high)**2+(F('4.62436')*low+F('.84164')*m)**2)
   s['ordinary_square'][c]+=width*whole**2;s['direct'][c]+=width*tent
 assert r['individual']=={n:list(map(str,v)) for n,v in s.items()}
 print(job,len(allr),sha(allr),len(rb),sha(rb),flush=True)
