"""Enclose unprescribed terminal material points using distances and ordered balls at retained native anchors."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import ctx
from scipy.optimize import linprog

import r939_release_the_two_scaled_polar_disk_poses_at_smaller_waist_advances_and_compare_all_three_retained_native_circles_on_the_actual_contracted_spindles as calc

v,I=calc.v,calc.I
SCALE=calc.SCALE
R=v.f.wrap(Q(887,3125))


def cat(*terms):
    return I(np.concatenate([a.l for a in terms]),np.concatenate([a.h for a in terms]))


def unit(x):
    h=v.vdot(x,x).sqrt().h
    return x/I(np.asarray(h)[...,None])


def data(wide,q):
    old=[];new=[];normals=[]
    for j in (0,12,23):
        u,_=v.hard_native(wide,j,48,Q(0))
        a,n=v.hard_native(wide,j,48,Q(int(q),240))
        old.append(u);new.append(a);normals.append(n)
    def both(a):return cat(*a,*[p*I(calc.SIG) for p in a])
    return both(old),both(new),both(normals)


class Anchored:
    def __init__(self,Y,B,NB,U,j,anchor_ids,base,K,normal):
        A=B[base];ab=A-B[anchor_ids]
        upper=K*I(U[j,anchor_ids])/SCALE
        radius=K*I(float(U[j,base]))/SCALE
        dc=v.vdot(Y[j]-Y[anchor_ids],Y[j]-Y[anchor_ids]).sqrt()
        # All arguments in [0,1.55]; positive alternating Taylor bound
        # on sin, after comparing the terminal chord below 2r.
        theta=dc/(2*R*K)
        t=I(np.minimum(1.55,theta.l))
        t2=t.sq()
        sn=t*(1+t2*(I(-1)/6+t2*(I(1)/120-t2/5040)))
        lower=I(np.maximum(0,(2*R*sn).l))
        sq=v.vdot(ab,ab)
        mats=[2*ab,-2*ab];rhs=[upper.sq()-sq,sq+radius.sq()-lower.sq()]
        if normal:
            n=NB[anchor_ids];z=v.vdot(n,ab)
            mats.extend([n,-n]);rhs.extend([upper.sq()/(2*R)-z,upper.sq()/(2*R)+z])
        # Tangent half-spaces to the exact enclosing Euclidean balls.
        pred=B[j].mid();dv=pred-B[anchor_ids].mid()
        valid=np.linalg.norm(dv,axis=1)>1.e-9
        rays=unit(I(dv[valid]))
        if valid.all():
            mats.append(rays);rhs.append(upper-v.vdot(rays,ab))
        self.a=cat(*mats);self.b=cat(*rhs);self.radius=radius
        self.A=A;self.j=j;self.base=base;self.anchors=anchor_ids

    def support(self,w):
        aa=self.a.mid();bb=self.b.mid()
        E=np.column_stack((aa.T,np.eye(3),-np.eye(3)))
        cost=np.r_[bb,np.full(6,float(self.radius.h))]
        lp=linprog(cost,A_eq=E,b_eq=w.mid(),bounds=[(0.,100.)]*len(aa)+[(0.,None)]*6,method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        lam=np.maximum(lp.x[:len(aa)],0.)
        ids=np.flatnonzero(lam>1.e-12);remainder=w;charge=I(0.)
        for j in ids:
            gain=I(float(lam[j]));charge+=gain*self.b[j];remainder=remainder-gain*self.a[j]
        res=charge+self.radius*v.vdot(remainder,remainder).sqrt()
        return res,dict(row=self.j,base=self.base,active=ids.tolist(),weight=lam[ids].tolist(),
                        upper=float(res.h),residual_norm=float(v.vdot(remainder,remainder).sqrt().h))


def witness(points,U,pair,retained,normal,levels,epsilon):
    Y,B,N=points;K=v.f.wrap((1+epsilon)/(1-epsilon)).sqrt()
    a,b=pair
    i,j=96+a,96+b
    A=a+48*retained;D=b+48*retained
    ids=np.concatenate([48*g+np.arange(48) for g in levels])
    u=Anchored(Y,B,N,U,i,ids,A,K,normal)
    vj=Anchored(Y,B,N,U,j,ids,D,K,normal)
    # Use the shifted row-23 chord only to suggest a unit covector. Its
    # endpoints take no part as constraints on a candidate terminal image.
    w=unit(I(B[j].mid()-B[i].mid()))
    hi,d1=u.support(w);hj,d2=vj.support(-w)
    low=v.vdot(w,vj.A-u.A)-hi-hj
    old=K*I(float(U[i,j]))/SCALE
    return dict(pair=[a,b],levels=levels,normals=normal,epsilon=str(epsilon),initial_integer=int(U[i,j]),
                required_upper=float(old.h),forced_lower=float(low.l),excess_lower=float((low-old).l),
                direction=w.mid().tolist(),support=[d1,d2])


def run(a,c):
    ctx.prec=160
    raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    op=c['free_terminal'];tic=time.perf_counter();doc=dict(status='running',bodies=[])
    full=np.r_[np.arange(144),192+np.arange(144)]
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    points={q:data(wide,q) for q in op['shifts']}
    for file in op['tables']:
        with np.load(a.input/'three_rims'/file) as ar:
            assert int(ar['scale'])==SCALE
            U=ar['upper'][np.ix_(full,full)]
        rec=dict(field=file,tests=[]);doc['bodies'].append(rec)
        for q in op['shifts']:
            for retain,levels,normal in op['anchor_sets']:
                cand=[witness(points[q],U,pair,retain,normal,levels,Q(1,1000000)) for pair in op['pairs']]
                win=max(cand,key=lambda m:m['excess_lower'])
                out=dict(shift=q,retained=retain,levels=levels,normals=normal,best=win)
                if win['excess_lower']>0:
                    for ep in (Q(1,10000),Q(1,1000),Q(3,1000),Q(1,200),Q(1,100)):
                        extra=witness(points[q],U,win['pair'],retain,normal,levels,ep)
                        if extra['excess_lower']<=0:break
                        out['larger_error']=extra
                rec['tests'].append(out)
            flush()
    doc['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
