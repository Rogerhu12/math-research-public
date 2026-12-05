"""A new initial sphere obtained by an ambient radial expansion restricted to a short horizontal slab.

Every product on a native rectangular material cell is outward-rounded. Only
the old constant vertical tangent and the old zero radial acceleration are
used to divide out the vanishing radial factor.
"""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r939_certify_the_sign_of_the_gauss_curvature_of_every_original_native_shoulder_cell_with_the_flat_waist_factor_removed_exactly as sign

native=sign.native
I=native.I
ar=native.ar


def pack(xy,z):
    return native.stack((xy[...,0],xy[...,1],z),axis=-1)


def first_fields(w,j,z0):
    c,ref,ds,du=native.controls2(w,0,j)
    S,U,As,Ms,B=sign.data(w,0,j)
    V=c[...,2]+ref[...,2]-I(z0)
    # Its entire zero edge is the horizontal reference waist. Divide the
    # Bernstein control net at that edge by the normalized material radius.
    if np.any(w.table[0,:,0,0,2]!=z0) or np.any(w.table[0,:,0,1:,2]!=0):
        raise ArithmeticError('Entry circle has nonconstant height')
    deg=V.l.shape[0]-1
    V=native.stack([deg*V[k+1]/(k+1) for k in range(deg)])
    return c+ref,S,U,As,Ms,B,V


def check(fields,lo,hi,H,gamma):
    X,S,U,As,Ms,B,V=map(native.hull,fields)
    if np.any(V.l<=0):raise ArithmeticError('Positive height difference not enclosed at waist')
    t=I(float(lo),float(hi));v=t*V
    q=I(np.clip((v/H).l,0.,1.),np.clip((v/H).h,0.,1.))
    f=gamma*H**3*q*q*q*(1-q)*(1-q)*(1-q)
    df=3*gamma*H**2*q.sq()*(1-q).sq()*(1-2*q)
    Ft=3*gamma*V*v*(1-q).sq()*(1-2*q)
    Ftt=6*gamma*V*(1-q)*(1-5*q+5*q.sq())
    # Ft=f'(v)/t and Ftt=f''(v)/t also in a cell crossing the cutoff,
    # since the polynomial factors multiplying V vanish at q=1.
    def tangent(T):
        z=T[...,2];return pack((1+f)[...,None]*T[...,:2]+(df*z)[...,None]*X[...,:2],z)
    def scaled_second(A,T,U):
        z=A[...,2];p=T[...,2];y=U[...,2]
        h=(1+f)[...,None]*A[...,:2]+(Ft*p)[...,None]*U[...,:2]+(Ft*y)[...,None]*T[...,:2]
        return pack(h+(Ftt*p*y+df*z)[...,None]*X[...,:2],z)
    def second(A,T,U):
        z=A[...,2];p=T[...,2];y=U[...,2]
        h=(1+f)[...,None]*A[...,:2]+(df*p)[...,None]*U[...,:2]+(df*y)[...,None]*T[...,:2]
        return pack(h+(t*Ftt*p*y+df*z)[...,None]*X[...,:2],z)
    s,u=tangent(S),tangent(U);A=scaled_second(As,S,S);M=scaled_second(Ms,S,U);C=second(B,U,U)
    n=ar.cross(u,s);N=ar.dot(n,C);L=ar.dot(n,A);m=ar.dot(n,M)
    return L*N-t*m.sq(),N,ar.dot(n,n)


def calc(a,c):
    start=time.perf_counter();ctx.prec=144
    raw=native.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    w=native.yaw.receiver.old.ports.world.Wide(raw,2)
    z0=float(w.table[0,0,0,0,2]);H=Q(1,512)
    bound=None
    for i in range(1,23):
        j=np.arange(w.count);C,ref,ds,du=native.controls2(w,i,j)
        lower=float((native.hull(C)[...,2]+ref[...,2]-I(z0)).l.min())
        bound=lower if bound is None else min(bound,lower)
    if Q.from_float(bound)<=H:raise ArithmeticError(('Another native cell meets the new slab',bound))
    out=dict(original_unchanged_ring_lower=bound,z0=z0,H=str(H),trials=[])
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for gamma in map(Q,('1/32','1/16','1/8','1/4','1/2')):
        # The transfer estimate is used only on the convex hull of the old sphere.
        # There |X_h|<1.5. At every point |f'| <= (3/50)H² gamma,
        # |f''| <= (3/2)H gamma. These rational upper bounds include both
        # mirror slabs and the unchanged region outside their union.
        P=Q(3,2);df=Q(3,50)*H**2*gamma;F=gamma*H**3/64
        al=F+P*df;be=2*df+P*Q(3,2)*H*gamma
        R=Q(2979,10000);D=Q('2.962799')*(1+al)
        certified_r=(1-al)**2*R/(1+al+R*be)
        row=dict(gamma=str(gamma),alpha_upper=str(al),beta_upper=str(be),new_reach_lower=str(certified_r),
                 new_diameter_upper=str(D),relative_reference_metric_operator=float(2*al+al**2),
                 accepts_diameter_target=certified_r>D/10,mass='0',accepted_boxes=0,unresolved=0,
                 max_negative=None,minimum_abs_N=None,minimum_area_squared=None)
        out['trials'].append(row);mass=Q(0);pending_worst=-1e10
        for j0 in range(0,w.count,48):
            js=np.arange(j0,min(j0+48,w.count));fields=first_fields(w,js,z0)
            queue=[(fields,js,Q(0),Q(1),Q(0),Q(1),0)]
            while queue:
                fs,j,l,h,v,z,depth=queue.pop()
                val,N,area=check(fs,l,h,float(H),float(gamma));n=np.maximum(N.l,-N.h)
                ok=(val.h<0)&(n>0)&(area.l>0)
                if np.any(ok):
                    mass+=int(ok.sum())*(h-l)*(z-v);row['accepted_boxes']+=int(ok.sum())
                    for key,y,fun in [('max_negative',val.h[ok].max(),max),('minimum_abs_N',n[ok].min(),min),
                                      ('minimum_area_squared',area.l[ok].min(),min)]:
                        row[key]=float(y) if row[key] is None else fun(float(y),row[key])
                if ok.all():continue
                j=j[~ok];fs=tuple(f[:,:,~ok] for f in fs)
                if depth==13:
                    row['unresolved']+=len(j);pending_worst=max(pending_worst,float(val.h[~ok].max()));continue
                if depth%3!=2:
                    p,q=zip(*(native.halfway(vv) for vv in fs));mid=(l+h)/2
                    queue.extend(((p,j,l,mid,v,z,depth+1),(q,j,mid,h,v,z,depth+1)))
                else:
                    p,q=zip(*(native.split_angular(vv) for vv in fs));mid=(v+z)/2
                    queue.extend(((p,j,l,h,v,mid,depth+1),(q,j,l,h,mid,z,depth+1)))
        row['mass']=str(mass/w.count);row['unresolved_maximum']=None if not row['unresolved'] else pending_worst
        save()
        if mass==w.count and row['accepts_diameter_target']:break
    out['complete']=bool(out['trials'][-1]['mass']=='1' and out['trials'][-1]['accepts_diameter_target']);save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);calc(a,json.loads(a.config.read_bytes()))
