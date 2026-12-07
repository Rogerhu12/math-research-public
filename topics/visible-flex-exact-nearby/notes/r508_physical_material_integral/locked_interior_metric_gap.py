"""Exact-rational lower distance from degeneracy on the physical ray interior."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys

def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def mul(x,y):
    vals=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1])
    return min(vals),max(vals)

def polynomial(coeff,remainder,X):
    v=(F(0),F(0))
    for a,b in reversed(coeff):
        l,r=mul(v,X);v=(l+F(a),r+F(b))
    e=F(remainder)
    return v[0]-e,v[1]+e

def up(x):
    return -((-x.numerator*10**11)//x.denominator)/10**11

def interior(directory,cut):
    fp=directory/'metric.ndjson';rp=directory/'roots.json'
    if file_hash(fp)!='ae8823bc76ff19d9a6b483fbdc94400c6a004cf5779ce0cf24422e81c9635ab2' or file_hash(rp)!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':
        raise ValueError("different physical metric")
    turns=json.loads(rp.read_text())
    lo=F(turns[0]['root'][0])+cut;hi=F(turns[1]['root'][1])-cut
    here=lo; cap=F(0); top=-F(10)**9; bottom=F(0); leaves=0;parents=0;umax=F(0)
    for l in fp.open():
        row=json.loads(l);a,b=F(row['l']),F(row['r'])
        p,q=max(lo,a),min(hi,b)
        if p>=q:continue
        if p!=here:raise ValueError("radial gap")
        here=q;parents+=1
        def walk(p,q,depth=0):
            nonlocal top,bottom,cap,leaves,umax
            X=((2*p-a-b)/(b-a),(2*q-a-b)/(b-a))
            kl,kh=polynomial(row['k'],row['remainder'][1],X)
            if kh>=-2*cut:
                if depth>=30:raise ArithmeticError("insufficient negative metric gap")
                m=(p+q)/2;walk(p,m,depth+1);walk(m,q,depth+1);return
            kp=polynomial(row['kp'],row['remainder'][2],X)
            ub=polynomial(row['u'],row['remainder'][0],X)
            top=max(top,kh);bottom=min(bottom,kl);cap=max(cap,*map(abs,kp))
            umax=max(umax,*map(abs,ub));leaves+=1
        walk(p,q)
    if here!=hi:raise ValueError("upper endpoint missing")
    return dict(distanceToEitherPhysicalRoot=str(cut),parents=parents,leaves=leaves,
                kLower=-up(-bottom), kUpper=up(top), absKPrime=up(cap),absU=up(umax),
                metricSha256=file_hash(fp),rootSha256=file_hash(rp))

if __name__=='__main__':
    print(json.dumps(interior(Path(sys.argv[1]),F('0.000001')),indent=2))
