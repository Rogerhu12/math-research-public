"""Directed diameter and Hausdorff transfer from a genuinely anchored polar triangle net."""
from math import isqrt
import numpy as np

UNIT=1<<24
WINDOW=1/1000


def cloud(x):
    y=np.rint(np.asarray(x,dtype=float)*UNIT).astype(np.int64)
    if np.max(abs(y))>8*UNIT:raise ValueError('integer dot products budget')
    return y


def squared(v):
    return np.einsum('...k,...k->...',v,v)


def amax(x,y):
    return (x+y+abs(x-y))/2


def upper_root(n):
    i=isqrt(int(n))
    return i+int(i*i<int(n))


def diameter(x):
    # 16-unit coordinate differences, 3 integer squares below 2^58.
    zz=squared(x)
    best=0
    for lo in range(0,len(x),128):
        d=zz[lo:lo+128,None]+zz[None,:]-2*x[lo:lo+128]@x.T
        best=max(best,int(d.max()))
    return isqrt(best),upper_root(best)


def transfer(X,Y,s,u,poles,reglower):
    """Assumptions are the retained negative disk, 0.001 true marked vertex radii, reach >= D0/10 and sphere topology."""
    from r939_register_the_true_two_spindle_world_by_one_fixed_polar_arclength_gauge_before_spatial_metric_installation import b
    ns=len(np.unique(s));na=len(np.unique(u));rr=np.unique(s)
    # S=a/CAP_RAD; 1.003<S<1.008, 6<POLE<7 follow from the original elementary cap and elbow integrals.
    # Use the actual dyadic grids; generous errors in S or POLE cannot enter the directed arc bounds below.
    if not np.array_equal(s,np.repeat(rr,na)):raise ValueError('different grid topology')
    S=b.A/b.el.CAP_RAD
    if not (1.003<S<1.008 and 6.<b.POLE<7.):raise ValueError(('different hard disk',S,b.POLE))
    i=int(np.argmin(abs((rr+b.POLE)/S-.34)))
    # Only apply to the true negative polar metric disk and to a uniform full angular net with this many sites.
    # The chosen row and its neighboring rows are rigorously in rho<.60 since POLE is bounded using
    # the elementary estimates below independent of floating cap quadrature.
    # CAP_RAD= integral_0^Q sin(angle) dq: [eps,Q] contributes cos(eps/2);
    # on [0,eps] its contribution is between 0 and eps^2/2. Hence CAP_RAD in (.999999,1.000001).
    # The posed material radius is independent of all Cartesian changes on the retained cap.
    from flint import arb,ctx
    ctx.prec=140
    A=arb(1005)/1000;R=arb(204)/100;beta=arb(214)/100;E=arb(48)/1000
    eps=arb(1)/1000
    capR=arb(1,arb('0.000001'))
    St=A/capR
    # CAP_LENGTH=Q for the radius-one reference.
    Q=arb.pi()/2+eps/2
    pole=A+1+arb(12)/1000-R*beta.sin()-arb(3)/10*beta.cos()+R*beta/(1-E)+arb(3)/10+St*Q
    er=lambda a:arb(float(a))
    if not (abs(er(b.el.E)-E)<arb('1e-13') and abs(pole-er(b.POLE))<arb('0.000005') and abs(St-er(S))<arb('0.000002')):
        raise ValueError(('uninitialized or different true donor',b.el.E,b.POLE,str(pole),S,str(St)))
    rho=er(rr[i])+pole
    if not (rho>0 and rho<arb('.60') and rho/St<arb('.69')):raise ValueError(('hard cap cut',rho))
    arc=2*arb.pi()*St*(rho/St).sin()/na
    gaps=np.diff(rr[:i+1])
    mx=er(np.max(gaps))+arb('1e-13') if len(gaps) else arb(0)
    radial_gap=amax(mx,er(rr[0])+pole)
    # True coordinates move by <=.001 from each archived binary64 point; dyadic rounding adds <1/UNIT.
    err=arb(1)/1000+arb(1)/UNIT
    z=cloud(np.vstack([X,poles[0][1],poles[0][0]]))
    zp=cloud(np.vstack([Y,poles[1][1],poles[1][0]]))
    dlo,dhi=diameter(z);endlo,_=diameter(zp)
    ray=(arb(dlo)/UNIT-2*err)/10
    ids=np.arange(ns*na).reshape(ns,na);cyc=np.roll(ids,-1,axis=1)
    a=ids[i:-1];c=ids[i+1:];v=cyc[i:-1];w=cyc[i+1:]
    tri=np.concatenate([np.stack([a,v,c],-1).reshape(-1,3),np.stack([c,v,w],-1).reshape(-1,3),
                        np.stack([ids[-1],cyc[-1],np.full(na,len(X))],-1)])
    face=z[tri];squares=np.stack([squared(face[:,(k+1)%3]-face[:,k]) for k in range(3)])
    dd=max(upper_root(squares.max()),0)
    d=amax(arb(dd)/UNIT+2*err,arc)
    if not d<ray:raise ValueError(('face diameter',d,ray))
    e=ray-(ray*ray-d*d/3).sqrt()
    pmax=St*(rho/St).sin();da=2*arb.pi()/na
    # On every hard parallel, |X_uu| <= P sqrt(P'^2+(P/r)^2). On a true radial
    # geodesic |X_ss| <= 1/r. For a C2 curve with second derivative <= K,
    # its linear chord interpolant differs by at most K*length_parameter^2/8.
    circle_sag=da*da*pmax*(1+(pmax/ray)**2).sqrt()/8
    cover=circle_sag+radial_gap**2/(8*ray)
    # The distance from the hard pole to every point of a triangle is at least
    # the farthest vertex-to-pole distance minus its diameter. Local normalization keeps the anchor wide.
    norm=squared(face-z[-1]);d2=squares.max(axis=0)
    sep_i=min(isqrt(int(v))-upper_root(q) for v,q in zip(norm.max(axis=1),d2))
    sep=arb(sep_i)/UNIT-4*err
    rim_sq=squared(z[ids[i]]-z[-1])
    rim=arb(isqrt(int(rim_sq.min())))/UNIT-2*err-arc
    # The ruled strips joining each true boundary arc to its chord have diameter at most arc and share a true endpoint.
    if not (sep>e and rim>e):return dict(ok=False,face_sep=str(sep),rim_sep=str(rim),radial_error=str(e))
    # Every projected facet point lies e from its corresponding spatial triangle. The strip lies
    # within arc of an endpoint, and the complete cap lies within cover of a stored native vertex.
    # An upper diameter from all retained vertices follows by convexity. The spherical arc itself
    # lies within arc/2 of a stored endpoint, as does any point on a ruling to its chord up to convexification.
    up=arb(dhi)/UNIT+2*err+2*amax(cover,e+circle_sag)
    he=(arb(endlo)/UNIT-2*err-up)/2
    mark=arb(str(reglower))-2*arb('.001')-arb('1e-8')
    return dict(ok=True,face_sep=str(sep),rim_sep=str(rim),reach_lower=str(ray),edge=str(d),face_projection=str(e),
                cap_cover=str(cover),cap_sag=str(circle_sag),radial_gap=str(radial_gap),analytic_POLE=str(pole),operational_POLE=float(b.POLE),boundary_arc=str(arc),initial_upper=str(up),hausdorff_lower=str(he),
                material_lower=str(mark),thirty_percent_margin=str(mark-3*up/10),
                vertex_diameter_units=[dlo,dhi,endlo],unit=UNIT,per_vertex_true_error='.001')
