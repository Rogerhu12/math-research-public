"""A directed initial diameter of the actual rotational core before the released-sector displacements."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(n):
    p=Path(__file__).with_name(n+'.py');s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

M=load('2f975-closure-three-sector-angle-time');A,F,C,T,S,I=M.A,M.F,M.C,M.T,M.S,M.I
D=load('3f95_r262_fixed_waist_directional_diameter');D.S=S;D.I=I;D.rat=C.rat
Rim=load('2f975-closure-moving-shoulder-tube');Rim.S=S;Rim.I=I;Rim.C=C;Rim.D=F.D


def evals(f,root,sub,side,flat,early,ang,tabs):
    ph=C.parts(root,sub,side,flat,early)
    corr=f.jet(sub,ph,side,flat,tabs[0],tabs[1]);return A.parent_six(ph,side,ang,corr)


def run(o):
    ids=[F.sha(q) for q in (o.native,o.reference,o.overlay)]
    if ids!=['257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f','275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5','f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6']:raise ValueError('foreign rotation family')
    T.Arc=lru_cache(maxsize=1)(T.Arc);f=F.Family(o.native,o.reference,o.overlay,o.arc);root=S.F.Bound();half=o.half;N=2*half
    pointang=[C.trig(N,k,c) for k,c in ((3,True),(3,False),(1,True),(1,False))]
    pointtb=[C.table(N,ks) for ks in (f.orig.ks,f.corr.ks)]
    full=[M.Tile.tables(half,k,0,half,[f.orig.ks,f.corr.ks]) for k in (0,1)]
    edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v});panels=list(zip(edges,edges[1:]));cloud=[];labels=[];err=0.;central=0.
    def radial_bound(x):return float(S.norm2(x).sqrt().h.max())
    v=S.rows([C.box(l,r) for l,r in panels]);O=I(0)
    for early in [True,False]:
        cells=[(l,r) for l,r in panels if (r<=S.d)==early];w=S.rows([C.box(l,h) for l,h in cells]);p=S.physical(w,O,O,False,early);central=max(central,radial_bound([p[0],p[3]]))
    central=max(central,radial_bound([C.rat(Q(51,50)),C.rat(S.c*S.fz)+C.rat(Q(3,10**6))]))
    for side in (False,True):
        rc=Rim.shoulder(f,side,[(l,r) for l,r in panels if r<=f.v]);central=max(central,radial_bound(rc[0]))
        for ang,tbs in full:
            cells=[(l,r) for l,r in panels if l>=f.v]
            for i in range(0,len(cells),o.batch):
                sub=cells[i:i+o.batch];y=evals(f,root,sub,side,True,False,ang,tbs);central=max(central,radial_bound(y[0]))
        for early in [True,False]:
            cells=[(l,r) for l,r in panels if (r<=S.d)==early]
            for i in range(0,len(cells),o.batch):
                sub=cells[i:i+o.batch];nodes=sorted({l for l,r in sub}|{r for l,r in sub});p=evals(f,root,[(l,l) for l in nodes],side,False,early,pointang,pointtb)[0]
                cx,sx=pointang[2:];w=[p[0]*cx-p[1]*sx,p[0]*sx+p[1]*cx,p[2]]
                box=np.stack([np.stack(np.broadcast_arrays(*[getattr(a,k) for a in w]),axis=-1).reshape(-1,3) for k in ('l','h')]);cloud.append(box);labels.extend([[0 if side else 5,str(v0),int(j)] for v0 in nodes for j in range(N)])
                dw=S.rows([C.rat(h-l) for l,h in sub]);az=S.D.PI/half
                for ang,tbs in full:
                    y=evals(f,root,sub,side,False,early,ang,tbs);rad2=S.norm2(y[3]).sqrt();az2=S.norm2(y[5]).sqrt();err=max(err,float(((dw.square()*rad2+az.square()*az2)/8).h.max()))
    cloud=np.concatenate(cloud,axis=1);R=I(cloud[0],cloud[1]);amax=np.maximum(abs(R.l),abs(R.h));outer=float((S.norm2([I(amax[:,j]) for j in range(3)]).sqrt()+I(err)).h.max())
    cert=D.diameter(cloud,labels,err,o.cap,o.mesh,o.levels);diam=max(cert['initial_diameter_upper'],float((I(central)+I(max(outer,central))).h));res=dict(archive=ids[-1],inputs=ids,source=F.sha(__file__),arc=o.arc,rad=o.rad,half_azimuth=half,other_origin_radius=central,outer_origin_radius=outer,outer_diameter=cert,full_initial_diameter=diam)
    o.out.write_text(json.dumps(res));print(json.dumps(res),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','overlay','out'):p.add_argument(n,type=Path)
    for n,v in [('arc',4096),('rad',100),('half',96),('batch',6),('mesh',6),('levels',5)]:p.add_argument('--'+n,type=int,default=v)
    p.add_argument('--cap',type=Q,default=Q('3.668'));run(p.parse_args())
