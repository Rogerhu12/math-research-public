"""Bound the marked angular systole by one explicit initial circle and a closed end one-form."""
import argparse
from collections import deque
from fractions import Fraction as Q
from importlib import import_module
from pathlib import Path
import json
import numpy as np

Y=import_module("3f95_r262_c493_period_endpoint_boxes")
W=import_module("3f95_r262_directed_period_energy")
S,I,T,rat=Y.S,Y.I,Y.T,Y.rat


def average(interval):
    return W.sum_axis(interval,-1)/int(interval.l.shape[-1])


def endpoint(shape,j,sub,half,n,end,points=False):
    az,caz,cn,sn=shape.angular(n,half,points)
    v,u,q,qp=shape.raw(j,sub,az,cn,sn)
    cv,cu=shape.correction(shape.correct,q,qp,caz,end)
    rv=list(Y.plus(v,cv));ru=list(Y.plus(u,cu))
    mv,mu=shape.marker(j,sub,half,n,end,points)
    rv[2]=rv[2]+mv;ru[2]=ru[2]+mu
    return rv,ru


def lower(v,u):
    E=S.norm2(v)
    p=u[1]
    # |proj_v^perp u| >= sqrt(p^2-F^2/E) on a positively oriented angular coordinate.
    if np.any(E.l<=0) or np.any(p.l<=0):return None
    debt=S.dot(v,u).square()/E
    w=p.square()-debt
    if np.any(w.l<=0):return None
    return p-debt/(p+w.sqrt())


def near(shape,half,n,x0,window):
    a,b=window
    sub=[(a+(b-a)*i/32,a+(b-a)*(i+1)/32) for i in range(32)]
    az,caz,cn,sn=shape.angular(n,half,False)
    native,qs,qp,qpp,_=shape.native(2,sub,az,cn,sn)
    ct=shape.correct.temporal(1,0)
    c,cs,css=[T.stack(z) for z in zip(*(shape.correct.radial(q,ct) for q in qs))]
    qp,qpp=Y.N.expand(qp),Y.N.expand(qpp)
    delta=T.jets((c,cs*qp,css*qp.square()+cs*qpp),caz)
    v,u=[Y.plus(native[k],delta[k]) for k in (1,2)]
    E=S.norm2(v);p=u[1];F=S.dot(v,u);debt=F.square()/E
    # Native inner radius is axisymmetric. h_t(v0)+h_t'(xi)(v-v0)
    # is the correction alone, so its mixed derivative carries no native slope.
    v0=S.rows([S.box(x0,x0)])
    r0,dr0,*_=S.physical(v0,I(0),I(0),False,False)
    rsecond=native[3][0]
    if np.min(rsecond.l)<=0 or np.min(p.l)<=0:raise ValueError("inner convexity window fails")
    slope2=(dr0+delta[4][1]).square()
    radial_loss=slope2/(2*I(float(np.min(rsecond.l))))
    f_loss=debt/(p+(p.square()-debt).sqrt())
    gain=(u[0].square()+u[2].square())/(S.norm2(u).sqrt()+p)
    # The mean-value slope and local F loss may attain their suprema on different radial cells.
    return I(np.max(radial_loss.h,axis=0,keepdims=True))+I(np.max((f_loss-gain).h,axis=0,keepdims=True))


def run(shape,x0,halfwidth,n,maxdepth):
    win=(x0-halfwidth,x0+halfwidth)
    if not S.d<win[0]<win[1]<1 or n<32 or maxdepth < -1:raise ValueError("invalid cover")
    diffs=[];extras=[];upper=[];mass=Q();leaves=0;missing=0
    for half in (0,1):
        v0,u0=endpoint(shape,2,[(x0,x0)],half,n,0)
        vl,ul=endpoint(shape,2,[(x0,x0)],half,n,1)
        # Only the common inner axisymmetric native angular tangent is large.
        # Mean of the FIRST-order tangential difference is exactly its finite
        # Fourier zero mode. The native inner term cancels at identical v.
        _,cz,_,_=shape.angular(n,half,True)
        az,_,cn,sn=shape.angular(n,half,True)
        _,_,qs,qp=shape.raw(2,[(x0,x0)],az,cn,sn)
        _,du=shape.correction(shape.difference,qs,qp,cz,0)
        if 2*n<=int(max(shape.correct.ks))+1:raise ValueError("angular mean alias")
        diffs.append(average(du[1]))
        if np.min(u0[1].l)<=0:raise ValueError("reference tangent orientation")
        upper.append(average(S.norm2(u0).sqrt()))
        initial_loss=(u0[0].square()+u0[2].square())/(2*u0[1])
        debt=near(shape,half,n,x0,win)
        cost=initial_loss+debt
        print(json.dumps(dict(half=half,anchor_gain=float(average(du[1]).l.item()),
            initial_transverse_cost=float(average(initial_loss).h.item()),
            terminal_radial_slope_and_cross_cost=float(average(debt).h.item()))),flush=True)
        extras.append(average(cost))
        if maxdepth<0:continue
        # On the convex window, the normalized closed comparison one-form is
        # (U_theta(v0,theta) - loss(theta)) dtheta. Outside it we prove even
        # the unsubtracted upper tangential coefficient is dominated.
        for j in range(8):
            edges={Q(0),S.d,Q(1),*(S.d*k/16 for k in range(1,16)),*(Q(k,64) for k in range(1,64))}
            if j in (0,1,4,5):edges.update(a for a,b,pc,pm in shape.root.pieces)
            if j==2:edges.update(win)
            queue=deque((a,b,0) for a,b in zip(sorted(edges),sorted(edges)[1:]))
            piece=Q()
            while queue:
                group=[]
                while queue and len(group)<16:
                    a,b,k=queue.popleft()
                    if j==2 and win[0]<=a and b<=win[1]:
                        piece+=b-a;continue
                    if group and (group[-1][1]<=S.d)!=(b<=S.d):
                        queue.appendleft((a,b,k));break
                    group.append((a,b,k))
                if not group:continue
                try:
                    v,u=endpoint(shape,j,[(a,b) for a,b,_ in group],half,n,1)
                    test=lower(v,u)
                except (ArithmeticError,AssertionError):
                    test=None
                if test is None:good=np.zeros(len(group),dtype=bool)
                else:good=np.all(test.l>(ul[1]-I(debt.h)).h,axis=-1)
                for (a,b,k),ok in zip(group,good,strict=True):
                    if ok:piece+=b-a;leaves+=1
                    elif k>=maxdepth:missing+=1
                    else:
                        m=(a+b)/2
                        queue.extend(((a,m,k+1),(m,b,k+1)))
            mass+=piece
            print(json.dumps(dict(half=half,chart=j,mass=str(piece),leaves=leaves,unpaid=missing)),flush=True)
    gain=(diffs[0]+diffs[1]-extras[0]-extras[1])*S.D.PI
    source_upper=(upper[0]+upper[1])*S.D.PI
    ratio=(1+gain/source_upper).square()-1
    print(json.dumps(dict(physical=shape.physical,field_archive=shape.field,initial_metric=shape.initial,
        angular_half_cells=n,near=[str(x) for x in win],latitude=str(x0),
        integral_positive_term=float(((diffs[0]+diffs[1])*S.D.PI).l.item()),
        upper_penalty=float(((extras[0]+extras[1])*S.D.PI).h.item()),
        length_gain_lower=float(gain.l.item()),source_length_upper=float(source_upper.h.item()),
        whole=mass==16 and missing==0,unpaid=missing,radial_mass=str(mass),
        fixed_initial_epsilon_lower=float(ratio.l.item()) if mass==16 and gain.l.item()>0 else None)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for s in ("factory","field","exterior","reference"):p.add_argument("--"+s,type=Path,required=True)
    p.add_argument("--arc",type=int,default=4096);p.add_argument("--angle-half",type=int,default=128)
    p.add_argument("--latitude",type=Q,default=Q(76447,100000));p.add_argument("--halfwidth",type=Q,default=Q(1,100))
    p.add_argument("--depth",type=int,default=12)
    a=p.parse_args();shape=Y.EndpointShape(a.factory,a.field,a.exterior,a.reference,a.arc)
    run(shape,a.latitude,a.halfwidth,a.angle_half,a.depth)
