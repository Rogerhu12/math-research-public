"""Match the whole positive graph receiver to the original physical endpoints and price its exact rationals."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,sys
def load(p,n,h):
    b=p.read_bytes();assert len(b)==n and sha256(b).hexdigest()==h
    return json.loads(b)
w,p=map(Path,sys.argv[1:])
a=load(w/'grid-39-first10-positive-admitted.json',10462,'e3bfc2e8a769e0f29a66c12c0f7f00ffd9c2bef5cca559becc47648e54f5893e')
assert a['source']=='99d9f677e195e199873d3aa819653d6c7a4159c2176ab917ed04a69f6fc9228f'
v=load(p/'r308-whole-physical-positive.json',10068,'82114f9dd358efe355c818b12e8016db3da2af74f2b09700b2e07212f41dc17a')
assert v['source']=='216cccc8bedf2697c99007d6910f171eddcf8efbfc9fe87a5669ab7c8a2a0e59'
for job,h in v['new_jobs']:
    d=a['jobs'][str(job)]
    assert d['side']=='positive_state_192' and d['sha256']==h
    assert d['terminal']['run']=='46647515267' and d['terminal']['attempt']=='1'
names=['weak','joint','WPL','each_mean','raw_Iu']
for cut,g in [(96,['6.289','99.671','49.238','51.063','66.968']),(100,['.00072859','.011549','.005705','.005917','.007760'])]:
    for k,fee in zip(names,g,strict=True):assert F(v['full'][str(cut)][k])<F(fee)
for cut,fee in [(101,'.001867'),(102,'.000015679'),(103,'.000009068'),(104,'.000001300'),(105,'5.796e-8'),(106,'9.704e-9'),(107,'5.298e-10'),(108,'4.022e-11')]:
    assert F(v['full'][str(cut)]['joint'])<F(fee)
print('accepted',len(v['new_jobs']),'original job endpoints and 18 exact decimal comparisons',v['ordinary_column_cells_post32'])
