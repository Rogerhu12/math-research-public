"""Complete the true remaining supports of the axial repair using angular tiles."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py');s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


L=load('2f975-closure-r436-local-tube');U,F,C,T,S,I=L.U,L.F,L.C,L.T,L.S,L.I
D=load('3f95_strong_waist_rich_revolution_tube_tiles');D.C=C;D.T=T;D.S=S;D.I=I


def coeff(f,l,h,side,flat,root):
    sub=[(l,h)];ph=C.parts(root,sub,side,flat,h<=S.d)
    co=f.orig.params(sub,ph,side,flat);t=F.clip((ph[0]-C.rat(f.cap))/f.width);trace=f.traces[side]
    v=[sum(F.expand(a)*b for a,b in zip(F.patch_weights(t,d,f.width),trace)) for d in range(3)]
    r1=F.expand(ph[1]);r2=F.expand(ph[2])
    return ph,[co[0]+v[0],co[1]+v[1]*r1,co[2]+v[2]*r1.square()+v[1]*r2],f.correction(sub,ph,side,flat)


def run(o):
    base=json.loads(o.coarse.read_text());ids=base['identity'];R=Q(ids['radius']);S.tube=R;S.ceiling=1/R
    if [ids[k] for k in ['native','reference','original','archive','source']]!=[F.sha(p) for p in [o.native,o.reference,o.original,o.field,L.__file__]]:raise ValueError('foreign source')
    L.changed(o.original,o.field);T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.field,o.arc);root=S.F.Bound()
    best=base['best'];paid=Q(base['changed_paid']);ident=Q(base['unchanged']);hist=[]
    rows=[(a,b,c,Q(l),Q(h),Q(0),Q(1)) for a,b,c,l,h in base['pending']]
    identity=dict(coarse=F.sha(o.coarse),source=F.sha(__file__),arc=o.arc,angles=o.angles,tile=o.tile)
    if o.out.exists():
        ans=json.loads(o.out.read_text())
        if ans['identity']!=identity:raise ValueError('foreign tile checkpoint')
        best=ans['best'];paid=Q(ans['changed_paid']);hist=ans['history'];rows=[(a,b,c,Q(l),Q(h),Q(x),Q(y)) for a,b,c,l,h,x,y in ans['pending']]
    for n in o.angles[len(hist):]:
        if not rows:break
        groups={}
        for side,flat,half,l,h,x,y in rows:
            if (x*n).denominator!=1 or (y*n).denominator!=1:raise ValueError('incompatible angular subdivision')
            for low in range(int(x*n),int(y*n),o.tile):
                hi=min(low+o.tile,int(y*n));groups.setdefault((half,low,hi),[]).append((side,flat,l,h))
        cache=lru_cache(maxsize=220)(lambda a,b,l,h:coeff(f,l,h,a,b,root))
        pending=[];count=0
        for (half,low,hi),pieces in groups.items():
            ang,tbs=D.tables(n,half,low,hi,[f.orig.ks,f.corr.ks])
            for side,flat,l,h in pieces:
                count+=1;ph,op,cp=cache(side,flat,l,h);orig=T.jets(op,tbs[0]);corr=T.jets(cp,tbs[1]);y=[[u+v for u,v in zip(a,b)] for a,b in zip(orig,corr)]
                s=U.G.one(ph,-1 if side else 1,ang,[I(0)]*3,y,y[0]);v=[s[0],s[1],s[2],s[6],s[7]]
                if min(v[0],v[1]-float(R)-1e-10,2-v[2],v[3]-float(R)-1e-10,v[4]-.8625000001)>0:
                    paid+=(h-l)*Q(hi-low,n);best=[(max if i==2 else min)(a,b) for i,(a,b) in enumerate(zip(best,v))]
                else:
                    x,y=Q(low,n),Q(hi,n);pending.extend([(side,flat,half,l,(l+h)/2,x,y),(side,flat,half,(l+h)/2,h,x,y)])
        cache.cache_clear();rows=pending
        if ident+paid+sum(((h-l)*(y-x) for _,_,_,l,h,x,y in rows),Q(0))!=8:raise ValueError('broken joint coverage')
        hist.append(dict(angles=n,checked=count,pending=len(rows),changed_paid=str(paid),best=best));print(json.dumps(hist[-1]),flush=True)
        ans=dict(identity=identity,unchanged=str(ident),changed_paid=str(paid),best=best,history=hist,whole=not rows,pending=[[a,b,c,str(l),str(h),str(x),str(y)] for a,b,c,l,h,x,y in rows])
        temp=o.out.with_suffix('.tmp');temp.write_text(json.dumps(ans));temp.replace(o.out)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','original','field','coarse','out'):p.add_argument(n,type=Path)
    p.add_argument('--arc',type=int,default=32768);p.add_argument('--angles',type=int,nargs='+',default=[6144,12288,24576])
    p.add_argument('--tile',type=int,default=384);run(p.parse_args())
