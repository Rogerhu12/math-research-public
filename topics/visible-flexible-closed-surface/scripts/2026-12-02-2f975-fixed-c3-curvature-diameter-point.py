"""Directed labelled diameter chord and pointwise principal-curvature/Gram tests on a literal five-time C3 field."""
import argparse
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

Z=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-ring-proof')
P,M=Z.P,Z.M
I=P.I

def trig(q,k,cos):
    return P.trig(np.array([q.numerator],dtype=np.int64),q.denominator,k,cos)

def tab(q,ks,odd=False):
    pairs=[(trig(q,int(k),True),trig(q,int(k),False)) for k in ks];layers=[]
    for b in range(3):
        cc=[];ss=[]
        for k,(c,s) in zip(ks,pairs,strict=True):
            c,s=((c,s),(-s,c),(-c,-s),(s,-c))[b+int(odd)]
            cc.append(c*int(k)**b);ss.append(s*int(k)**b)
        layers.append(P.T.stack([I(np.array([int(b==0 and not odd)]))]+cc+ss))
    return trig(q,1,True)[None,:],trig(q,1,False)[None,:],layers

def row(e,chart,x,w,h):
    upper=chart==0
    if chart not in (0,5):raise ValueError('the receipt uses outer curved charts')
    v=1-x if upper else x;sub=[(v,v)]
    ph=P.C.parts(e.root,sub,upper,False,v<P.S.d)
    ro=e.r436;tb,tc=tab(w,ro.orig.ks),tab(w,ro.corr.ks)
    cor=ro.jet(sub,ph,upper,False,tb,tc);cs,sn=trig(w,3,True),trig(w,3,False)
    V,U,A,B,D=P.K.jets(ph,cor,cs,sn)
    r,rv,rvv,z,zv,zvv,b,bv,bvv,g,gv,gvv=ph
    ep=P.ratio(P.S.eps)
    pos=[p+t for p,t in zip((r-3*ep*b*cs,ep*b*sn,z+ep*g*cs),cor[0],strict=True)]
    base=P.warp((pos,V,U,A,B,D),tb[0],tb[1],trig(h,1,True),trig(h,1,False),P.ratio(Q(e.f.base.k)))
    ta,to=tab(w,e.f.s.ks),tab(w,e.f.s.ks,True)
    wt=(I(1),trig(h,3,True),trig(h,3,False),trig(h,6,True),trig(h,6,False))
    out=[list(k) for k in base]
    for i,co in enumerate(e.parts):
        arr=P.T.jets(co.params(sub,ph,upper,False),to if i%2 else ta)
        for a in range(6):
            for j in range(3):out[a][j]=out[a][j]+wt[i//2]*arr[a][j]
    cu,su=trig(w+h,1,True),trig(w+h,1,False)
    x0,x1,x2=out[0];point=(x0*cu-x1*su,x0*su+x1*cu,x2)
    ref=P.T.jets(ro.ref.params(sub,ph,upper,False),P.K.R.table(384,ro.ref.ks))
    Vr,Ur,*_=P.K.jets(ph,ref,P.K.R.trig(384,3,True),P.K.R.trig(384,3,False))
    E=P.K.R.even_mean(P.S.norm2(Vr));G=P.K.R.even_mean(P.S.norm2(Ur))
    _,v,u,a,b,d=out;cross=P.S.cross(v,u);area=P.S.norm2(cross).sqrt();normal=[t/area for t in cross]
    speed=P.S.norm2(v).sqrt();aa=I(1)/speed;bb=-P.S.dot(v,u)/(speed*area);dd=speed/area
    l,m,z=(P.S.dot(normal,t) for t in (a,b,d))
    k0=l*aa.square();k1=aa*(l*bb+m*dd);k2=l*bb.square()+2*m*bb*dd+z*dd.square()
    k=((k0+k2).square().sqrt()+((k0-k2).square()+4*k1.square()).sqrt())/2
    er=P.S.norm2(v)/E-1;gr=P.S.norm2(u)/G-1;fr=P.S.dot(v,u)/(E*G).sqrt()
    err=((er+gr).square().sqrt()+((er-gr).square()+4*fr.square()).sqrt())/2
    return point,k,err

def bounds(x):
    return [float(x.l.min()),float(x.h.max())]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','field','out'):p.add_argument(n,type=Path)
    p.add_argument('--arc',type=int,default=16384)
    a=p.parse_args();f=M.load(a.native,a.reference,a.overlay,a.field)
    targets=[(0,Q(56085,100000),Q(1,6),Q(0)),(5,Q(46903,100000),Q(2,3),Q(0)),
             (5,Q(4889522,100000000),Q(202555,1000000),Q(101915,1000000)),
             (0,Q(97443285,100000000),Q(149134,1000000),Q(1,6))]
    with TemporaryDirectory() as temp:
        e=Z.Circle(f,a.native,a.reference,a.overlay,a.arc,Path(temp))
        jets=[row(e,*s) for s in targets]
    chord=P.S.norm2([p-q for p,q in zip(jets[0][0],jets[1][0],strict=True)]).sqrt()
    curv=jets[2][1];err=jets[3][2];product=chord*curv
    record=dict(field=f.physical,archive=M.S.sha(a.field),source=M.S.sha(__file__),metric=f.metric_id,arc=a.arc,
                sites=[[j,str(x),str(w),str(h)] for j,x,w,h in targets],
                diameter_chord=bounds(chord),absolute_curvature=bounds(curv),curvature_times_chord=bounds(product),
                Gram=bounds(err),reach_threshold_excluded=bool(product.l.min()>10))
    a.out.write_text(json.dumps(record));print(json.dumps(record),flush=True)
if __name__=='__main__':main()
