"""Joint material angle and material time continuation of the deformed sector certificate."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import importlib.util
import json
from pathlib import Path

import numpy as np


def load(n):
    p=Path(__file__).with_name(n+'.py');s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

J=load('2f975-closure-three-sector-physical-jets');A=J.A;F,C,T,S,I=A.F,A.C,A.T,A.S,A.I
Tile=load('3f95_strong_waist_rich_revolution_tube_tiles');Tile.C=C;Tile.T=T;Tile.S=S;Tile.I=I
Rad=load('2f975-closure-r436-local-tiles');Rad.F=F;Rad.C=C;Rad.T=T;Rad.S=S;Rad.I=I


def run(o):
    base=json.loads(o.precursor.read_text());bi=base['identity']
    if [bi[k] for k in ('native','reference','original','overlay','source')]!=[F.sha(p) for p in (o.native,o.reference,o.original,o.overlay,A.__file__)]:raise ValueError('foreign precursor')
    su=A.ranges(o.original,o.overlay);T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.overlay,o.arc);root=S.F.Bound();R=C.rat(Q('.36976'))
    ident=dict(parent=F.sha(o.precursor),source=F.sha(__file__),jet=F.sha(J.__file__),arc=o.arc,angles=o.angles,phase=o.phase,tile=o.tile)
    exact=Q(base['shoulder']);paid=Q(base['paid']);hist=[]
    rows=[(s,fl,hh,Q(l),Q(h),Q(0),Q(1),Q(0),Q(1)) for s,fl,hh,l,h in base['pending']]
    if o.out.exists():
        rec=json.loads(o.out.read_text())
        if rec['identity']!=ident:raise ValueError('foreign joint checkpoint')
        paid=Q(rec['paid']);hist=rec['history'];rows=[(s,fl,hh,Q(l),Q(h),Q(a),Q(b),Q(t),Q(u)) for s,fl,hh,l,h,a,b,t,u in rec['pending']]
    for index in range(len(hist),len(o.angles)):
        n=o.angles[index];nt=o.phase[index]
        if not rows:break
        groups={}
        for s,fl,hh,l,h,al,br,tl,tr in rows:
            if any((v*d).denominator!=1 for v,d in ((al,n),(br,n),(tl,nt),(tr,nt))):raise ValueError('incompatible subdivided cell')
            for i in range(int(al*n),int(br*n),o.tile):
                groups.setdefault((hh,i,min(i+o.tile,int(br*n))),[]).append((s,fl,l,h,int(tl*nt),int(tr*nt)))
        cache=lru_cache(maxsize=256)(lambda s,fl,l,h:Rad.coeff(f,l,h,s,fl,root))
        pending=[];block_count=0;direct_count=0;worst=None
        for (hh,a,b),rr in groups.items():
            ang,tb=Tile.tables(n,hh,a,b,[f.orig.ks,f.corr.ks]);azA,azB=Q(a,n),Q(b,n)
            for s,fl,l,h,lo,hi in rr:
                ph,op,cp=cache(s,fl,l,h);co=T.jets(op,tb[0]);ov=T.jets(cp,tb[1])
                ex=[[x+y for x,y in zip(X,Y)] for X,Y in zip(co,ov)]
                ch=A.L.active(f,s,fl,l,h,su);ok,*_=A.classify(ph,s,ang,ex,R,ch)
                measure=(h-l)*(azB-azA);block_count+=1
                if ok:
                    paid+=measure*Q(hi-lo,nt);continue
                raw=A.parent_six(ph,s,ang,ex)
                ts=[Q(k,nt) for k in range(lo,hi+1)]
                yy=J.world_warp(raw,ang,ts[:-1],ts[1:]);gates=J.gates(yy,s,R)
                # Retain a separate proof for every angular cell and time cell.
                # Consolidate consecutive failed angular cells within a time slab.
                margin=np.minimum.reduce(np.broadcast_arrays(*gates))[0];good=margin>0;direct_count+=int(good.size)
                for it in range(hi-lo):
                    mask=~good[:,it];passed=int(good.shape[0]-np.count_nonzero(mask));paid+=(h-l)*Q(passed,n*nt)
                    runs=np.flatnonzero(np.diff(np.r_[False,mask,False].astype(int))).reshape(-1,2)
                    for left,right in runs:
                        u,v=Q(a+int(left),n),Q(a+int(right),n);t0=Q(lo+it,nt);t1=Q(lo+it+1,nt)
                        w=float(np.min(margin[left:right,it]))
                        if worst is None or w<worst[0]:worst=[w,s,fl,hh,float(l),float(h),float(u),float(v),float(t0),float(t1)]
                        pending.extend([(s,fl,hh,l,(l+h)/2,u,v,t0,t1),(s,fl,hh,(l+h)/2,h,u,v,t0,t1)])
        cache.cache_clear();rows=pending
        miss=sum(((h-l)*(b-a)*(tr-tl) for _,_,_,l,h,a,b,tl,tr in rows),Q(0))
        if exact+paid+miss!=8:raise ValueError(('joint coverage',str(exact+paid+miss)))
        hist.append(dict(angles=n,phase=nt,blocks=block_count,direct=direct_count,pending=len(rows),missing=str(miss),paid=str(paid),worst=worst))
        rec=dict(identity=ident,shoulder=str(exact),paid=str(paid),history=hist,whole=not rows,pending=[[s,fl,hh,str(l),str(h),str(a),str(b),str(t),str(u)] for s,fl,hh,l,h,a,b,t,u in rows])
        dst=o.out.with_suffix('.tmp');dst.write_text(json.dumps(rec));dst.replace(o.out);print(json.dumps(hist[-1]),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','original','overlay','precursor','out'):p.add_argument(n,type=Path)
    p.add_argument('--arc',type=int,default=32768);p.add_argument('--angles',nargs='+',type=int,default=[1536,3072,6144,12288])
    p.add_argument('--phase',nargs='+',type=int,default=[8,16,32,64]);p.add_argument('--tile',type=int,default=96);run(p.parse_args())
