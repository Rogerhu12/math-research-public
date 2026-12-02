"""Rational controls for global C2 embedding, material ratio and noncongruence after an R436 overlay change."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import importlib
import json

import numpy as np

P=importlib.import_module('2026-12-02-2f975-fixed-directed-flat-ring')
F=P.R.F
R=P.R

def controls(path):
    R.threefold(path)
    with np.load(path,allow_pickle=False) as z:
        n=int(z['spans']);m=len(z['ks']);mu=int(z['equator_multiplicity']) if 'equator_multiplicity' in z else 1
        raw=z['c'].reshape(n+mu-2,2*m+1,3)
        live=np.zeros((len(raw),m+1))
        for k in range(m+1):live[:,k]=raw[:,k,2 if k%3==0 else 0]
        full=np.pad(live,((3,3),(0,0)))
        arr=[[Q(float(v)) for v in row] for row in full]
        knots=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(mu-1))
        return arr,knots
def bounds(rows,knots):
    size=len(rows[0]);height=[Q(0)]*size;der=[Q(0)]*size
    for i,row in enumerate(rows):
        for k,v in enumerate(row):height[k]=max(height[k],abs(v))
        if i+1==len(rows):break
        h=knots[i+6]-knots[i+1]
        for k,(a,b) in enumerate(zip(row,rows[i+1])):der[k]=max(der[k],abs(5*(a-b)/h))
    return height,der
def sha(x):return hashlib.sha256(Path(x).read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('reference','original','field','out'):p.add_argument(name,type=Path)
    a=p.parse_args()
    if sha(a.reference)!='275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5' or sha(a.original)!='b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8':
        raise ValueError('requires the actual certified second R436 and fixed 53d reference')
    with np.load(a.original) as x,np.load(a.field) as y:
        for k in ('spans','ks','eps','roots','equator_multiplicity','physical','identity','remap'):
            if not np.array_equal(x[k],y[k]):raise ValueError(('different R436 background or grid',k))
        cfg=json.loads(str(x['identity']))
        cap=Q(float.fromhex(cfg['cap_hex']))
    arc=P.T.Arc(256);L=Q(float(arc.L.l))
    scale=L-2*(cap-Q('1.02'))
    if L<=1 or scale<=1 or not -(Q(3,4))<Q(P.S.F.lo):raise ValueError('bare meridian radius/length')
    ref,rk=controls(a.reference);orig,ok=controls(a.original);new,nk=controls(a.field)
    if ok!=nk:raise ValueError('nonidentical knots')
    diff=[[v-u for u,v in zip(rx,ry,strict=True)] for rx,ry in zip(orig,new,strict=True)]
    for i,co in enumerate(diff):
        if ok[i]<=Q(1,2)<=ok[i+6] and any(co):raise ValueError('material equator moved')
    h,ds=bounds(diff,ok);r,rs=bounds(ref,rk)
    eps=Q('0.000056664')
    # Angular means of the radial and vertical components after rotating to
    # the local cylindrical frame consist only of k=1 and k=0, respectively.
    mer=1-(rs[0]+rs[1])/L
    az=Q('1.02')-r[1]
    if min(mer,az)<=0:raise ValueError('reference tangent lower')
    sup=sum(h);sv=sum(ds)/scale;su=sum(k*v for k,v in enumerate(h))
    intrinsic=(sv/mer+su/az)/(1-eps)
    rad=Q('.370');diam=Q('3.69317385')+2*sup
    mat=Q(185220032082396606602181,10**24)
    # R436's minimum distance from its marked-frame test to the terminal
    # sheet exceeds sqrt(.02598725); .16 is a strict rational lower bound.
    witness=Q('.16')-2*sup
    if not (2*intrinsic<1 and 2*sup<rad and witness>0 and mat/diam>Q(1,20)):
        raise ArithmeticError('global transfer bounds did not meet the claim')
    def pack(v):return dict(rational=str(v),decimal=float(v))
    record=dict(original=sha(a.original),reference=sha(a.reference),field=sha(a.field),source=sha(__file__),
                mer=pack(mer),az=pack(az),bare_length_lower=pack(L),trimmed_length_lower=pack(scale),
                sup=pack(sup),sv=pack(sv),su=pack(su),intrinsic=pack(intrinsic),
                diameter_upper=pack(diam),material_over_D_lower=pack(mat/diam),image_test=pack(witness))
    a.out.write_text(json.dumps(record));print(json.dumps(record),flush=True)

if __name__=='__main__':main()
