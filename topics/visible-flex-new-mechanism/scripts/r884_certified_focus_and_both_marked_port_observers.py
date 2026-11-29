"""Outward rational no-focus tests and full labelled endpoint comparisons."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np


def packed(q):
    return [q.numerator,q.denominator]


def lower_root(q):
    if q<0:
        raise ValueError("square-root interval is negative")
    scale=1<<92
    return Q(isqrt(q.numerator*scale*scale//q.denominator),scale)


def as_q(x):
    return Q(*x) if isinstance(x,(tuple,list)) else Q(x)


def upper_abs(x):
    lo,hi=map(as_q,x)
    if lo>hi:raise ValueError("reversed enclosure")
    return max(abs(lo),abs(hi))


def mul(x,y):
    corners=[a*b for a in x for b in y]
    return min(corners),max(corners)


def divide(x,y):
    if y[0]<=0<=y[1]:raise ZeroDivisionError("interval straddles zero")
    return mul(x,(1/y[1],1/y[0]))


def square(x):
    return (0 if x[0]<=0<=x[1] else min(a*a for a in x),max(a*a for a in x))


def cover(source,port_id,side,material,d0,d1,slope):
    """Every incoming leaf is a closed interval of a turn; c,q,c',q' are actual full-cell bounds."""
    D0,D1,U=as_q(d0),as_q(d1),as_q(slope)
    if min(D0,D1)<=0 or U==0:raise ValueError("invalid cone chart")
    if side not in ("left","right") or material!="R877-a1over25-w6over25-fixed-two-angle-shoulder-v1":
        raise ValueError("different cone endpoint or true material")
    cursor=Q(0);out=[]
    for row in source:
        a,b=map(as_q,row["turn"])
        if a!=cursor or b<=a or b>1:
            raise ValueError("missing or duplicated angular enclosure")
        cursor=b
        lower,upper=map(as_q,row["c"])
        if upper<lower:raise ValueError("reversed c interval")
        cmin=max(lower,-upper)
        z=dict(turn=[packed(a),packed(b)],source=row)
        if cmin<=0:
            z.update(available=False,reason="angular curvature interval includes zero")
        else:
            q=tuple(map(as_q,row["q"]));qp=tuple(map(as_q,row["qprime"]));cp=tuple(map(as_q,row["cprime"]))
            if any(v[0]>v[1] for v in (q,qp,cp)):raise ValueError("reversed signed input interval")
            w=divide((-q[1],-q[0]),(lower,upper))
            wc=mul(w,cp);wp=divide((-qp[1]-wc[1],-qp[0]-wc[0]),(lower,upper))
            z.update(w=[packed(i) for i in w],wprime=[packed(i) for i in wp])
            r0=D0/abs(U);r1=D1/abs(U);d=r1*r1-r0*r0
            term=mul((d,d),square(w));disc=(r1*r1+term[0],r1*r1+term[1])
            if disc[0]<=0:
                z.update(available=False,reason="radial ruling discriminant unresolved",
                         final_discriminant=[packed(i) for i in disc],
                         strict_radial_turn_before_target=bool(disc[1]<0))
            else:
                low=lower_root(disc[0]);top=lower_root(disc[1])+Q(1,1<<92)
                h=(abs(U)*low,abs(U)*top)
                if h[0]<=0:
                    z.update(available=False,reason="positive radial square root unresolved at stored precision")
                    out.append(z);continue
                e=1 if U>0 else -1
                lam=divide((e*d,e*d),(r0+low,r0+top))
                # For each actual marker lambda/H is monotone in lambda, from zero to its end value.
                end_change=mul(divide(lam,h),wp)
                delta=min(1,1+end_change[0]);polar=min(r0,r0+min(e*x for x in lam))
                z.update(available=bool(delta>0 and polar>0),min_discriminant=packed(min(r0*r0,disc[0])),
                         min_H=packed(min(D0,h[0])),min_mark_derivative=packed(delta),min_polar_component=packed(polar),
                         final_mark_derivative=[packed(1+i) for i in end_change],strict_mark_fold_before_target=bool(1+end_change[1]<0))
                if not z["available"]:z["reason"]="angular fold or lower no-focus/polar margin unresolved"
        out.append(z)
    if cursor!=1:raise ValueError("incomplete periodic material turn")
    return dict(identity=port_id,side=side,material=material,available=all(z["available"] for z in out),
                all_angular_cells=out)


def exact_oval(d0,d1):
    # Enclosures use analytic bounds from R884 on the full turn (every phase |a|<=.04).
    D0,D1=map(as_q,(d0,d1));U=Q(-3,4)
    if D1<D0:raise ValueError("explicit witness starts at the right cone circle")
    B=(D1-D0)/abs(U)
    if not Q(867,1000)<D0<Q(972,1000) or B>=Q(149,100):
        raise ValueError("outside the established R877 full-width range")
    C=D0;ratio=1-Q(35,100)*B/D0
    wide= D0-Q(24,100)/Q(62,100)*(abs(U)*(1+Q(176,1000)**2)+Q(35,100))
    curvature=Q(721,1000)*(1+Q(176,1000)**2)/wide
    return dict(C_physical_ge=packed(C),angle_jacobian_lower=packed(ratio),C_extended_ge=packed(wide),
                extended_max_abs_curvature=packed(curvature),continuous_self_ball_radius=[3,25],
                both_orders=True,both_normal_signs=True)


def outgoing(body,d):
    f,p,t,pp,pt,tt=np.moveaxis(body,0,0)
    cross=np.cross(p,t);area=np.linalg.norm(cross,axis=-1)
    if np.any(area<=0):raise ValueError("degenerate finite material cut")
    n=cross/area[...,None]
    return dict(position=f,P=p,T=t/d,N=n,six=body,c=np.sum(tt*n,axis=-1)/d,q=np.sum(pt*n,axis=-1),
                three_gram=np.stack((np.sum(p*p,axis=-1)-1,np.sum(p*t,axis=-1)/d,
                                      np.sum(t*t,axis=-1)/d**2-1),axis=-1))


def compare_ports(first,second,phase_id,cut_id):
    if first.shape!=second.shape or first.shape[0]!=6:
        raise ValueError("six fixed-label cut derivatives are required")
    diff=first-second
    return dict(cut=cut_id,phase=phase_id,difference=diff,individual_sup=np.max(np.linalg.norm(diff,axis=-1),
                axis=tuple(range(1,diff.ndim-1))))
