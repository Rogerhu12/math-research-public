"""Directed initial tetrahedron velocity on the three genuine upper marker circles.

For a full embedded shell with the registered C2,1 complement this tests strict
unlabelled image noncongruence. The test uses the actual marked points of the
upper disk and the geometric parameter on the first physical time segment.
"""
from fractions import Fraction as F
from itertools import combinations
import numpy as np
from r940b_directed_material_displacement_upper_over_the_entire_positive_frame_trajectory import (
    exact,exp_neg,sqrt_bounds,down,up)
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import CAP,R,MARKS
from r912_displaced_circular_meridian_and_folded_sheet import TOP
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def mul(a,b):
    x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]
    return down(min(x)),up(max(x))


def add(a,b):return down(a[0]+b[0]),up(a[1]+b[1])


def scale(a,q):return mul(a,(q,q))


def divided(a,b):
    if b[0]<=0:raise ArithmeticError('nonpositive width or radius in marked disk')
    return mul(a,(1/b[1],1/b[0]))


def spline(x,knots,count):
    K=[F.from_float(float(v)) for v in knots]
    b=[F(int(a<=x<c)) for a,c in zip(K[:-1],K[1:],strict=True)]
    for d in (1,2,3):
        b=[(0 if K[i+d]==K[i] else (x-K[i])*b[i]/(K[i+d]-K[i]))
           +(0 if K[i+d+1]==K[i+1] else (K[i+d+1]-x)*b[i+1]/(K[i+d+1]-K[i+1])) for i in range(len(b)-1)]
    return b[:count]


def scalar_value(x,y,zinterval,d,fields):
    zero=(F(0),F(0));one=(F(1),F(1));r=F.from_float(1.13);az=F.from_float(.12)
    vals=[zero]*(fields.spaces[0][1]*(1+2*fields.spaces[0][2]))
    sp,n,m,limit=fields.spaces[1]
    if m!=2:raise ValueError('upper spatial harmonics changed')
    xx=x*x+y*y;v=xx+r*r*az*az;root=sqrt_bounds(v)
    harmonics=(one,divided((x,x),root),divided((y,y),root),((x*x-y*y)/v,)*2,(2*x*y/v,)*2)
    basis=spline(xx/(r*r),sp.t,n)
    for a in harmonics:vals.extend(scale(a,b) for b in basis)
    if len(vals)!=fields.count:raise ValueError('native scalar column count changed')
    orig=exact(d['coordinate_origin']);D=F.from_float(float(d['scale']));zl,zh=zinterval
    vals.extend((one,((x-orig[0])/D,)*2,((y-orig[1])/D,)*2,((zl-orig[2])/D,(zh-orig[2])/D)))
    for c,w in zip(exact(d['ambient_centres']),exact(d['ambient_widths']),strict=True):
        xy=(x-c[0])**2+(y-c[1])**2;fl=zl-c[2];fh=zh-c[2]
        low=0 if fl<=0<=fh else min(fl*fl,fh*fh)
        lo=exp_neg((xy+max(fl*fl,fh*fh))/(2*w*w))[0];hi=exp_neg((xy+low)/(2*w*w))[1]
        vals.append((lo,hi))
    return vals


def area(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


@measured('B11_directed_nonplanar_marked_tetrahedron_velocity_for_the_actual_first_arc')
def certify(d,fields,nodes,motion=None):
    if np.any(nodes[0]):raise ValueError('requires the same untwisted first position')
    derivative=(len(nodes)-1)*exact(nodes[1][:,2])
    first=[] if motion is None else (motion.first_generators if hasattr(motion,'first_generators') else [(motion.gain,motion.a)])
    for strength,op in first:
        if not strength:continue
        model=motion.model;c=exact(model.from0).ravel()
        if hasattr(op,'matrix'):
            velocity=exact(op.matrix)@c
        elif hasattr(op,'e'):
            e,h=exact(op.e),exact(op.h);angle=F.from_float(op.angle)
            velocity=angle*((e@c)*h-(h@c)*e)
        else:raise ValueError('missing first generator')
        derivative+=F.from_float(float(strength))*(exact(model.lift)@velocity.reshape(-1,3)[:,2])
    directions=((F(1),F(0)),(F(0),F(1)),(-F(1),F(0)),(F(0),-F(1)),(F(3,5),F(4,5)),(-F(4,5),F(3,5)))
    radius=F.from_float(.002);labels=[];vals=[]
    bounds=[F.from_float(float(TOP))+F.from_float(float(CAP+R-TOP)),F.from_float(float(TOP+(CAP+R-TOP)))]
    # In each interpretation the upper support at its threshold is exactly on the plane.
    for cx,cy,k in MARKS:
        if k==4:continue
        for u,v in directions:labels.append((F.from_float(cx)+radius*u,F.from_float(cy)+radius*v,k,u,v))
    for x,y,_,_,_ in labels:
        B=scalar_value(x,y,(min(bounds),max(bounds)),d,fields)
        vals.append((down(sum(min(a*q,b*q) for (a,b),q in zip(B,derivative,strict=True))),
                     up(sum(max(a*q,b*q) for (a,b),q in zip(B,derivative,strict=True)))))
    best=None;num=0
    for ids in combinations(range(len(labels)),4):
        pp=[labels[i] for i in ids]
        cof=[(-1)**i*area(*[p for j,p in enumerate(pp) if j!=i]) for i in range(4)]
        if all(q==0 for q in cof):continue
        V=(F(0),F(0))
        for i,w in zip(ids,cof,strict=True):V=add(V,scale(vals[i],w))
        low=max(V[0],-V[1]);num+=1
        if low>0 and (best is None or low>best[0]):best=(low,ids,cof,V)
    out=dict(strict_velocity=best is not None,number_of_distinct_true_boundary_labels=len(labels),quadruples=num,
             geometric_parameter_after_original_smoothstep=True,positive_global_embedding_verified=False)
    if best is not None:
        _,ids,w,V=best;out.update(material_xy_circle_direction=[[str(v) for v in labels[i]] for i in ids],
                     signed_coplanar_cofactors=list(map(str,w)),signed_first_volume_interval=list(map(str,V)))
    return out
