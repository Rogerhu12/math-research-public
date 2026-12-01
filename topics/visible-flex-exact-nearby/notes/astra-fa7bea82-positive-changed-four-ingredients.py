"""Read the individual signed strong columns and the whole original ordinary charges for R319."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import gzip,json,sys
w,p=map(Path,sys.argv[1:])
def check(path,h):
    b=path.read_bytes();assert sha256(b).hexdigest()==h;return b
def canon(z):return (json.dumps(z,sort_keys=True,separators=(',',':'))+'\n').encode()
r308=json.loads(check(p/'r308-whole-physical-positive.json','82114f9dd358efe355c818b12e8016db3da2af74f2b09700b2e07212f41dc17a'))
previous=json.loads(check(w/'grid-37-prices.json','6a404b557781fa4f1bf506578447c28fa75021f4a7088b13ae7260a8237447e4'))
ramp=json.loads(check(w/'positive-ramp.json','2931c84e93b2f7117ae2a3904b077a048c43fcbea199a4cc51fed69ef6da3796'))
stable=json.loads(check(p/'r288-complete-root.json','cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d'))
price=check(p/'r316-selected-amplitude.txt','21f31b67fbadaa39b3c547d3031ea0dd7e8f51545fd77b0602c81a876c1365b1')
assert F(price.decode().splitlines()[-1].split()[-1])<F('1.374329')
r279=json.loads(check(w.parent/'physical-input/R279.log','2a457577aa77a29337659f693b7bd212293b07ff4a481653a45d82237c7ce4aa'))
r271=json.loads(check(w.parent/'physical-input/R271.log','6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a'))
assert r271['signed_keys']==['beta','tA','tB','tB_over_tA']
seen=[set() for _ in range(4)];squares=[F(0)]*4
for job,hh in r308['new_jobs']:
    raw=gzip.decompress((w/'grid-logs'/(str(job)+'.log.gz')).read_bytes());assert sha256(raw).hexdigest()==hh
    for line in raw.splitlines():
        mark=b' WAIST_POSGRID_GROUP '
        if mark not in line:continue
        g=json.loads(line.split(mark,1)[1]);r=g['receipt']
        assert len(canon(r))==g['bytes'] and sha256(canon(r)).hexdigest()==g['sha256']
        a,b=g['columns'];l,h=g['range']
        for c in range(max(a,96),min(b,100)):
            assert not (seen[c-96]&set(range(l,h)))
            seen[c-96].update(range(l,h));squares[c-96]+=F(r['individual']['ordinary_square'][c-a])
w4=[]
for i,x in enumerate(squares,96):
    assert seen[i-96]==set(range(864,ramp['selected_positive_cuts'][i]))
    scale=2**112
    root=F(isqrt(x.numerator*scale**2//x.denominator)+1,scale)
    w4.append(str(F(previous['channels']['weak'][i],previous['denominator'])+F('19.464492')*(root+F(ramp['per_column_upper'][i])/208)))
S=F('.000005625435221')*F('.73524916')/F('7.83')+F('4.759415492e-8')
T=[[stable[str(j)]['t97_192'][i] for j in range(97,101)] for i in range(4)]
ta=[[str(F(float(q))) for q in r271['signed'][str(j)][1][0]] for j in range(97,101)]
g={k:str(F(float(z['primitive'][1]))) for k,z in r279['special'].items() if int(k)<=256}
data={'w':w4,'S':str(S),'signed_t':T,'signed_tA':ta,'special_caps':g,'above_32':r279['above_1_over_32_to_2240'],'remaining_weak':r308['full']['100']['weak']}
raw=canon(data);out=p/'r319-physical-ingredients.json';out.write_bytes(raw)
print('accepted complete 8 jobs and four columns',len(raw),sha256(raw).hexdigest())
