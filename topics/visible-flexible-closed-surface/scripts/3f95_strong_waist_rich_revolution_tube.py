"""Complete normal-offset coverage for a literal compatible rotational waist and its overlay."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m

F=load('3f95_strong_waist_rich_revolution_gram')
C,T,S,I=F.C,F.T,F.S,F.I
G=load('3f95_short_waist_child_full_bounds')
G.T=T;G.S=S;G.I=I;G.rat=C.rat
D=F.D

def rim(polys,sub,top,point_r,vc):
    e,g,p,_=polys
    v=S.rows([C.box(a,b) for a,b in sub])
    evalp=lambda f:D.value(f,v)
    E,G,P=map(evalp,(e,g,p));root=E.sqrt()
    f=G.sqrt();f1=evalp(D.diff(g))/(2*f)
    f2=evalp(D.diff(D.diff(g)))/(2*f)-f1.square()/f
    rad=(P/G).sqrt()
    z1=v.square()*rad
    z2=2*v*rad+v.square()*(evalp(D.diff(p))-P*evalp(D.diff(g))/G)/(2*G*rad)
    # The genuine branch is monotone: an interval enclosing the whole height
    # excursion suffices for support and diameter on either orientation.
    full=S.powi(C.rat(vc),3)/3*I(.1)
    h=C.rat(S.c*S.fz)+I(0,full.h)
    # The integrand after division by v² is checked below against .1, to
    # validate this common height interval across the entire radial partition.
    if rad.h.max()>.1:raise ValueError('height primitive bound')
    nx=-z1/root;nz=f1/root
    l=nx*f2+nz*z2;n=-nx*f
    k=C.rat(S.ceiling)
    syl=[]
    for sign in (-1,1):
        aa=k*E+sign*l;dd=k*G+sign*n
        syl.extend([aa.l,(aa*dd).l])
    support=(f-C.rat(S.axis))*nx+h*nz
    # Both the lower sheet and its outward meridian normal are vertical mirrors.
    difference=point_r-f
    dist=difference.square()
    return [min(float(np.min(q)) for q in syl),float(support.l.min()),0.,float((G+h.square()).h.max()),
            float(dist.l.min()),0.,float(f.l.min()),float(f.l.min())]


def main():
    p=argparse.ArgumentParser()
    for n in ('native','reference','field','report'):p.add_argument(n,type=Path)
    p.add_argument('--rad',type=int,default=256);p.add_argument('--angles',type=int,nargs='+',default=[192,256,512,768,1024])
    p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--checkpoint',type=Path);o=p.parse_args()
    if o.checkpoint:
        from functools import lru_cache
        T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.field,o.arc)
    polys={side:D.flat(f.ref,side) for side in (True,False)}
    root=S.F.Bound();base=C.rat(S.R+S.a)+C.box(S.F.lo,S.F.hi)
    _,av=root.enclose(Q(1),Q(1));waist=base+3*C.rat(S.eps*S.c*S.p*S.fz)*C.box(*av)
    point=[I(0),I(0),I(0)]
    for tensor in (f.orig,f.corr):
        half=tensor.cell(I(.5))[0]
        for coord in range(3):point[coord]+=sum(half[i,coord] for i in range(len(tensor.ks)+1))
    point[0]+=waist
    point_r=S.norm2(point[:2]).sqrt()
    static_gap=float((point_r-C.rat(F.r0)).l)
    if static_gap<=0:raise ValueError('point-to-static gap')
    edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    pending=[(side,flat,half,l,h) for side in (True,False) for flat in (True,False)
             for half in (0,1) for l,h in zip(edges,edges[1:])]
    best=[float('inf'),float('inf'),0.,0.,float('inf'),0.,float('inf'),float('inf')]
    paid=Q(0);history=[]
    ids=dict(native=F.sha(o.native),reference=F.sha(o.reference),archive=F.sha(o.field),
             source=F.sha(__file__),rad=o.rad,arc=o.arc,angles=o.angles)
    if o.checkpoint and o.checkpoint.exists():
        state=json.loads(o.checkpoint.read_text())
        if state['identity']!=ids:raise ValueError('foreign geometry checkpoint')
        best=state['best'];paid=Q(state['paid']);history=state['history']
        pending=[(a,b,c,Q(l),Q(h)) for a,b,c,l,h in state['pending']]
    for n in o.angles[len(history):]:
        if paid+sum((h-l for _,_,_,l,h in pending),Q(0))!=8:raise ArithmeticError('invalid checkpoint cover')
        if not pending:break
        missed=[];started=len(pending)
        for half in (0,1):
            ang=[S.D.trig_table(n,k,cs)*((-1)**(half*k)) for k,cs in ((3,True),(3,False),(1,True),(1,False))]
            tabs=[T.angle_table(n,z.ks,half,h) for h in (0,1) for z in (f.orig,f.corr)]
            for side in (True,False):
                for flat in (True,False):
                    for inside in ((True,False) if flat else (False,)):
                        for early in (True,False):
                            rows=[(l,h) for a,b,c,l,h in pending if (a,b,c)==(side,flat,half) and
                                  (flat and h<=f.v)==inside and (h<=S.d)==early]
                            for ix in range(0,len(rows),3):
                                sub=rows[ix:ix+3]
                                if inside:val=rim(polys[side],sub,side,point_r,f.v)
                                else:
                                    ph=C.parts(root,sub,side,flat,early)
                                    y=f.jet(sub,ph,side,flat,tabs[0],tabs[1])
                                    other=f.jet(sub,ph,side,flat,tabs[2],tabs[3])[0]
                                    val=G.one(ph,-1 if side else 1,ang,point,y,other)
                                # delta_E requires positive true image separation only;
                                # material motion has a separate labelled triangle proof.
                                if (min(val[0],val[4])>0 and val[1]>.37000000001 and val[2]<2 and
                                    val[3]<3.4224999999 and val[6]>.37000000001 and val[7]>.86250000001):
                                    paid+=sum((h-l for l,h in sub),Q(0))
                                    for i,x in enumerate(val):best[i]=(min if i in (0,1,4,6,7) else max)(best[i],x)
                                else:missed.extend((side,flat,half,l,h) for l,h in sub)
        if paid+sum((h-l for _,_,_,l,h in missed),Q(0))!=8:raise ValueError('forest coverage')
        history.append(dict(angles=n,rows=started,unpaid=len(missed),paid=str(paid),bounds=best[:]))
        print(json.dumps(history[-1]),flush=True)
        pending=[(a,b,c,x,y) for a,b,c,l,h in missed for x,y in ((l,(l+h)/2),((l+h)/2,h))]
        if o.checkpoint:
            temp=o.checkpoint.with_suffix('.tmp')
            temp.write_text(json.dumps(dict(identity=ids,best=best,paid=str(paid),history=history,
                pending=[(a,b,c,str(l),str(h)) for a,b,c,l,h in pending])))
            temp.replace(o.checkpoint)
    result=dict(parent=F.sha(o.native),metric=f.ref.sha,field=f.corr.sha,archive=F.sha(o.field),base=f.amp,
                whole=not pending,static_gap=static_gap,history=history,radius='.370',squared_diameter_limit='13.69')
    o.report.write_text(json.dumps(result));print(json.dumps(result),flush=True)

if __name__=='__main__':main()
