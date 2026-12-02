"""Directed tube tests on every stationary inner-wall, flat and marked material point after the three-sector bend."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

src=Path(__file__).with_name('3f95_short_waist_outer_free_family.py')
spec=importlib.util.spec_from_file_location('static',src);S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
I,F=S.I,S.rat
zero=I(0);one=I(1)
def upper(q):return float(np.max(q.h))
def lower(q):return float(np.min(q.l))
def ab(q):return I(np.zeros_like(q.h),np.maximum(-q.l,q.h))
def bound(x):return I(0,x)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def distortion(radius,d,flat):
    # Up to radius 51/50 at most one sector and one height slab is active.
    k=F(Q(float(.004)));t=I(np.zeros_like(radius.h),np.maximum(0,(radius-F(Q(51,100))).h))
    th=k*S.powi(t,3);v=3*k*t.square();a=6*k*t
    # The literal primitive keeps powers through theta^18 and theta^19.
    # For theta<.001 and |theta'|<.004 the omitted primitive and its first
    # two meridian derivatives each have Euclidean norm below 10^-40.
    pad=F(Q(1,10**40))
    move=k*S.powi(t,4)/4+ab(d)*th+pad
    grad=2*th+ab(d)*v+pad
    hess=3*v+ab(d)*(a+v.square())+pad
    if flat:
        return move,grad,hess
    distance=ab(d).h
    off=(d.l>F(Q(4,25)).h)|(d.h<-F(Q(4,25)).h)
    front=distance>=F(Q(2,25)).l
    first=F(Q(15,8)*Q(25,2))*I(np.asarray(front,dtype=float))
    second=F(6*Q(25,2)**2)*I(np.asarray(front,dtype=float))
    live=I(np.asarray(~off,dtype=float))
    return move*live,(grad+move*first)*live,(hess+2*grad*first+move*second)*live


def evaluate(r,z,k,old_support,horiz_tangent,flat=False):
    R=F(Q('.36976'));axis=F(S.axis)
    d=z-F(S.c*S.fz)+I(-1e-13,1e-13)
    w,l,h=distortion(r,d,flat)
    nerr=2*l/(1-l)
    curv=((1+l)*k+h)/(1-l).square()
    rr=r-w
    # Normalized horizontal direction is 1/min|x| Lipschitz on this
    # particular segment because every intermediate radial norm is >=r-|w|.
    werr=w*(1+axis/rr)
    oldW=((r-axis).square()+z.square()).sqrt()
    support=old_support-werr-oldW*nerr
    offset=axis*(horiz_tangent+r*nerr+w).square()/S.powi(rr-R,3)
    return [upper(curv),lower(support),upper(offset),lower(rr),upper(w),upper(l),upper(h)]


def run(o):
    # Inputs explicitly identify native, reference and a291 parent. On all
    # stationary points the overlay is identically zero by its material mask.
    expected=['257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f',
              '275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5',
              'f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6']
    got=[digest(x) for x in (o.native,o.reference,o.overlay)]
    if got!=expected:raise ValueError('different physical inputs')
    edges=sorted({S.d}|{Q(j,o.rad) for j in range(o.rad+1)})
    vals=[]
    for early in [True,False]:
        sub=[(l,h) for l,h in zip(edges,edges[1:]) if (h<=S.d)==early]
        v=S.rows([S.box(l,h) for l,h in sub]);r,rv,rvv,z,zv,zvv,*_=S.physical(v,zero,zero,False,early)
        speed=(rv.square()+zv.square()).sqrt();nr=zv/speed;nz=-rv/speed
        km=(rvv*nr+zvv*nz)/speed.square();ka=nr/r
        k=I(np.zeros_like(km.h),np.maximum(ab(km).h,ab(ka).h));support=(r-F(S.axis))*nr+z*nz
        vals.append(evaluate(r,z,k,support,zero))
    wall=[(min if i in [1,3] else max)(r[i] for r in vals) for i in range(len(vals[0]))]
    # The stationary strips and the four true marked graphs lie over the
    # planar radial interval [1,51/50]. The existing material graph bounds
    # are valid also where the bump is identically zero.
    r=S.box(Q(1),Q(51,50));z=F(S.c*S.fz)+S.box(-Q(3,10**6),Q(3,10**6))
    old_support=F(Q('1.19'));horiz=r*F(Q('.00049'))
    flat=evaluate(r,z,F(Q('2.24')),old_support,horiz,True)
    checks=[(v[0]<1/.36976-1e-9 and v[1]>.369760001 and v[2]<2 and v[3]>.369760001) for v in (wall,flat)]
    result=dict(physical='e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5',
                metric='89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178',inputs=got,
                radial_panels=o.rad,radius='.36976',keys=['abs_K_upper','support_lower','ordering_upper','rho_lower','displacement_upper','derivative_upper','hessian_upper'],
                inner=wall,marked_and_flat=flat,passed=checks,source=digest(__file__))
    print(json.dumps(result),flush=True);o.out.write_text(json.dumps(result))
    if not all(checks):raise ArithmeticError('not all stationary gates passed')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','overlay','out'):p.add_argument(n,type=Path)
    p.add_argument('--rad',type=int,default=2048);run(p.parse_args())
