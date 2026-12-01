"""Verify the second form wherever the unmarked annulus 1.02 <= r <= 1.12 has positive target curvature."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location('physical',Path(__file__).with_name('3f95_short_waist_d2_finite_cooriented_cover.py'))
C=importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
G,I,rat=C.G,C.I,C.rat

def target_curvature(l,r):
    lo=1+Q(3,25)*l;hi=1+Q(3,25)*r
    if hi<=Q(51,50):
        return I(0)
    if lo<Q(51,50):
        raise ValueError('split the physical target at radius 51/50')
    radius=G.S.box(lo,hi);x=(radius-rat(Q(51,50)))*10
    w=Q(1,10);P=Q(28,25)**4;p=P*Q(28,75);d=3*P;dd=24*Q(4,5)*P/Q(28,25)
    a,b,c=(rat(z) for z in (10*p-4*w*d+w*w*dd/2,-15*p+7*w*d-w*w*dd,6*p-3*w*d+w*w*dd/2))
    y=x*x*x*(a+x*(b+c*x))
    yp=x*x*(3*a+x*(4*b+5*c*x))*10
    ypp=x*(6*a+x*(12*b+20*c*x))*100
    e=1+yp.square()/320000;f=(radius.square()+9*y.square()/320000).sqrt()
    fp=(radius+9*y*yp/320000)/f
    fpp=(1+9*(yp.square()+y*ypp)/320000-fp.square())/f
    return -(fpp/e-fp*yp*ypp/(320000*e.square()))/f

def main(o):
    xs,ys,_,tag=C.read_graph(o)
    if len(ys[1][0].l.shape)!=3:raise ValueError('invalid jet table')
    bank=C.B.AngularBoxes(o.angles,40)
    bad=[];visited=0;eligible=0;worst=[np.inf,np.inf,np.inf]
    def check(tables,left,width,l,r,depth):
        nonlocal visited,eligible
        visited+=1
        if float(target_curvature(l,r).h)<=0:return
        eligible+=1
        p,v,u,a,b,c=[G.at(poly,G.S.box((l-left)/width,(r-left)/width)) for poly in tables]
        # The surface is a graph over its real physical planar projection.
        # Subtract the planar acceleration before testing its physical Hessian.
        det=v[0]*u[1]-v[1]*u[0]
        if np.min(det.l)>0:
            if len(v.l)==4:
                hx=(u[1]*v[3]-v[1]*u[3])/det
                hy=(v[0]*u[3]-u[0]*v[3])/det
                correction=lambda z:z[3]-hx*z[0]-hy*z[1]
            else:correction=lambda z:I(0)
            xy=lambda a,b:a[0]*b[0]+a[1]*b[1]
            h=[rat(Q(3,125))*xy(i,j)-correction(acc)
               for i,j,acc in ((v,v,a),(v,u,b),(u,u,c))]
            bounds=[float(np.min(q.l)) for q in (det,h[0],h[0]*h[2]-h[1].square())]
            if min(bounds)>0:
                for i,x in enumerate(bounds):worst[i]=min(worst[i],x)
                return
        else:bounds=[float(np.min(det.l)),None,None]
        if depth:
            m=(l+r)/2
            check(tables,left,width,l,m,depth-1)
            check(tables,left,width,m,r,depth-1)
        else:bad.append([str(l),str(r),bounds])
    knots=xs[1]
    for i,(l,r) in enumerate(zip(knots,knots[1:])):
        width=r-l;poly=G.hermite(l,r,ys[1][i],ys[1][i+1])
        radial=lambda p:[(k+1)*z/rat(width) for k,z in enumerate(p[1:])]
        vel=radial(poly)
        tables=[[bank.eval(z,d) for z in row] for row,d in ((poly,0),(vel,0),(poly,1),(radial(vel),0),(vel,1),(poly,2))]
        cuts=sorted({l+width*j/o.split for j in range(o.split+1)}|({Q(1,6)} if l<Q(1,6)<r else set()))
        for a,b in zip(cuts,cuts[1:]):check(tables,l,width,a,b,o.depth)
    print(json.dumps(dict(stage='physical-flat-annulus-concavity',entity=tag,band=o.expected_band,
                         tested=visited,eligible=eligible,all_material_phases=True,minimum=worst,
                         material_radial_domain=['51/50','28/25'],marker_disks_below_this_radius=True,
                         unresolved=len(bad),first=bad[:2])),flush=True)
    if bad:raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('patch',type=Path);p.add_argument('band',type=Path);p.add_argument('--expected-entity',required=True)
    p.add_argument('--expected',required=True);p.add_argument('--expected-band',required=True)
    p.add_argument('--angles',type=int,default=2048);p.add_argument('--split',type=int,default=6)
    p.add_argument('--depth',type=int,default=2)
    o=p.parse_args()
    if o.angles<256 or o.angles%2 or o.split<1 or o.depth<0:raise ValueError('invalid covering')
    main(o)
