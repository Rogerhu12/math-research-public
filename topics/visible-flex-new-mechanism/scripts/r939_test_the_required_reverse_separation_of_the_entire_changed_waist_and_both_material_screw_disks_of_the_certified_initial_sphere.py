"""Find and enclose actual terminal cap-waist distances against the reverse intrinsic obstruction."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree
import r939_enclose_the_two_moving_screw_caps_and_their_rolling_centers_at_every_time_of_the_new_equal_perimeter_waist_motion as bound


def positions(omega,fit):
    S=1.10;h=fit['h'];l=fit['pitch']/S;q=fit['q']
    u,v=q[8:10];M=np.array([[0,-u,0],[u,0,v],[0,-v,0]])
    mat=np.eye(3)+M+M@M/(1+np.sqrt(1-u*u-v*v))
    w=np.vstack((omega,[0.,0.,1.]))@mat.T
    eta=-np.arcsin(w[:,1]);v=np.arctan2(w[:,0],w[:,2])
    s,z=np.polynomial.legendre.leggauss(18)
    d=np.cos(eta[:,None]*(s+1)/2)**2
    g=np.sqrt(1-l*l/d-h*h*(1-d))
    zz=S*eta*(g@(z/2))+S*l*v
    ang=v/h+eta*((-l*g/(h*(d-l*l)))@(z/2))
    r=S*h*np.sqrt(np.cos(eta)**2-l*l)
    X=np.array([zz,r*np.sin(ang),r*np.cos(ang)-S*h*np.sqrt(1-l*l)]).T
    for dim,j in ((2,5),(1,3),(0,4)):
        i,k=((1,2),(2,0),(0,1))[dim];c,s=np.cos(q[j]),np.sin(q[j])
        a,b=X[:,i].copy(),X[:,k].copy();X[:,i],X[:,k]=c*a-s*b,s*a+c*b
    return X[:-1]-X[-1]+q[:3]


def run(a,c):
    start=time.perf_counter();ctx.prec=150;AR=bound.ar
    r=AR(Q(29627,100000));k=(AR(Q(1000001,999999))).sqrt()
    # Use the smaller, certainly retained true material disk of angular radius .83.
    # The bound with .832 applies to its entire true open collar as well.
    initial=AR(float(1.44))-AR(float(1.10))*AR(float(.69))*(1-(AR(Q(832,1000))/AR(float(.69))).cos())-AR(float(.01))
    assert initial>k*arb.pi()*r
    poses=json.loads((a.input/'poses.json').read_bytes())['poses']
    conf=[]
    with np.load(a.input/'waists.npz') as ar:
        for pose in poses:
            ph=Q(pose['phase']);key=f"{pose['template']}_{ph.numerator}_{ph.denominator}"
            L,H=ar['lo_'+key],ar['hi_'+key];C=(L+H)/2;tree=cKDTree(C)
            M,N=18,192;j,m=np.meshgrid(np.arange(M+1),np.arange(N),indexing='ij')
            angle=.83*j.ravel()/M;u=2*np.pi*m.ravel()/N
            W=np.c_[np.sin(angle)*np.sin(u),-np.sin(angle)*np.cos(u),np.cos(angle)]
            for n,fit in enumerate(pose['fits']):
                X=positions(W,fit);ds,ii=tree.query(X)
                stage=bound.Time(arb(1),fit);best=None
                for k0 in np.argsort(ds)[:36]:
                    ja,mu=divmod(int(k0),N);i=int(ii[k0]);aa=AR(Q(83*ja,100*M));uu=2*arb.pi()*mu/N
                    sn=aa.sin();Y,_=stage.local(sn*uu.sin(),-sn*uu.cos(),aa.cos())
                    Y=[a0+b for a0,b in zip(stage.orient([x-y for x,y in zip(Y,stage.pole)]),stage.P)]
                    X0=[bound.interval(float(L[i,k]),float(H[i,k])) for k in range(3)]
                    d=sum(bound.sq(x-y) for x,y in zip(Y,X0)).sqrt()
                    item=dict(waist_mark=i,cap_radial_fraction=[ja,M],cap_angle_fraction=[mu,N],upper=bound.hi(d),lower=bound.lo(d))
                    if best is None or item['upper']<best['upper']:best=item
                eg=float(np.min(ds))
                record=dict(template=pose['template'],phase=pose['phase'],fit=n,nominal_min=eg,certified_witness=best,
                         excluded=bool(AR(best['upper'])<2*r),cap=h_summary(fit))
                if record['excluded']:
                    U=2*r*(AR(best['upper'])/(2*r)).asin()
                    ratio=(initial**2-U**2)/(initial**2+U**2)
                    record['initial_path_lower']=bound.lo(initial);record['terminal_path_upper']=bound.hi(U)
                    record['metric_epsilon_lower']=bound.lo(ratio)
                conf.append(record)
    obj=dict(start_distance_lower=bound.lo(initial),necessary_radius=bound.lo(r),pi_r_k_upper=bound.hi(k*arb.pi()*r),
       two_r='0.59254',reports=conf,seconds=time.perf_counter()-start)
    (a.out/'summary.json').write_text(json.dumps(obj,allow_nan=False)+'\n')


def h_summary(f):
    return dict(h=f['h'],pitch=f['pitch'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in ('input','out','config'):p.add_argument('--'+v,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
