"""Actual four normalized stable directions on the selected common exterior sections."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import json,sys,struct
def sha(p):return sha256(p).hexdigest()
def upper_root(v):
    k=1<<150;z=v.numerator*k*k;q=v.denominator
    f=isqrt(z//q)
    return F(f+int(f*f*q!=z),k)
root,sections=map(Path,sys.argv[1:])
s=root.read_bytes();assert sha(s)=='cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d'
d=json.loads(s);T=[[tuple(map(F,y)) for y in d[str(j)]['t97_192'][:32]] for j in range(97,101)]
ixraw=(sections/'index.json').read_bytes()
assert sha(ixraw)=='47e3bd72edc58ff51ac5cd3ee388bcc9b1c2ddb4636cf7758e416b3807b3f7c4'
ix=json.loads(ixraw)
for sec,gate in [(1216,'0.100'),(1248,'.00176'),(1280,'.00000707'),(1312,'.0000000106')]:
    buf=(sections/(str(sec)+'.bin')).read_bytes()
    assert len(buf)==394240 and sha(buf)==ix[str(sec)]
    h2=[F(0)]*4;g2=h2.copy()
    for r,row in enumerate(struct.iter_unpack('<128d',buf)):
        m=4*(r+1) if r<192 else 4*(r-192)
        row=list(map(F,row[96:]))
        for k,col in enumerate(T):
            lower=sum(x*(a if x>=0 else b) for x,(a,b) in zip(row,col))
            upper=sum(x*(b if x>=0 else a) for x,(a,b) in zip(row,col))
            v=max(abs(lower),abs(upper))**2;h2[k]+=v;g2[k]+=m*m*v
    bound=[]
    for j,qh,qg in zip(range(97,101),h2,g2):
        Sj=[2830,2869,2909,2948][j-97]
        assert (1+(4*j)**2)**2<Sj**3
        Y,G=upper_root(qh),upper_root(qg)
        f=32*Y+upper_root(F(1,3072))*(1100*Y+172*G)
        bound.append(F('15.85')*F('19.464492')*Sj*f)
    all4=F('1.019')*upper_root(sum(x*x for x in bound))
    assert all4<F(gate)
    print(sec,'all four joint <',gate,'per-column',*[float(x) for x in bound],flush=True)
