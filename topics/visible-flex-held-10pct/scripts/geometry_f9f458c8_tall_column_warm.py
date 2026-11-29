"""Finite 48-mode S=.36 warm start from the actual accepted lambda=.256 core."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq

SEED=Path(__file__).with_name('geometry_f9f458c8_short_endpoint_seed.json')


def window(u,S):
    t=np.clip((u-S)/.3,0,1)
    v=np.minimum(t,1-t)
    w=v**5*(126+v*(-420+v*(540+v*(-315+70*v))))
    return np.where(t>.5,1-w,w)


def solve(a,N,*,old_halfwidth=.675,old_lambda=.256,new_halfwidth=.36):
    L=np.pi/3
    x=np.linspace(0,L,N+1)
    dx=L/N
    j=np.arange(1,len(a)+1)
    n=3*j
    factor=(-1.)**j*(1-n**2)
    def support(c,t):
        angle=t[:,None]*n
        return t+np.sin(angle)@(factor*c/n),1+np.cos(angle)@(factor*c)
    def primitive(y):
        p=np.zeros(N+1)
        p[2::2]=np.cumsum(dx/3*(y[:-2:2]+4*y[1::2]+y[2::2]))
        p[1::2]=p[:-2:2]+dx/12*(5*y[:-2:2]+8*y[1::2]-y[2::2])
        return p
    def integ(y):
        return dx/3*(y[0]+y[-1]+4*np.sum(y[1::2])+2*np.sum(y[2:-1:2]))
    u,rho=support(a,x)
    cold=1-window(u,old_halfwidth)
    mold=old_halfwidth+.15
    oldbeta=(integ(cold)-.5*mold)/(L-mold)
    target=1+old_lambda*(cold*(.5*rho-1)+oldbeta*(1-cold)*rho)
    chi=1-window(u,new_halfwidth)
    def invert(lam):
        d=1-lam*chi
        b0=(target-lam*.5*chi*rho)/d
        b1=(1-chi)*rho/d
        beta=(integ(b0)-L)/(lam*integ(b1))
        der=b0-lam*beta*b1
        phi=primitive(der)
        q=integ(rho*np.cos(3*phi))/(4*L)
        return q,der,phi,beta
    bracket=None
    left=old_lambda
    stops=(.35,.45,.55,.65,.75,.85,.95)
    if (old_halfwidth,old_lambda,new_halfwidth)!=(.675,.256,.36):
        left=old_lambda*.5
        stops=sorted({old_lambda,old_lambda*1.25,old_lambda*1.5,.15,.20,.256,*stops})
    for right in stops:
        if right <= left or right >= 1:
            continue
        if (invert(left)[0]-a[0])*(invert(right)[0]-a[0])<=0:
            bracket=(left,right)
            break
        left=right
    if not bracket:
        raise ArithmeticError('Primary gauge did not cross')
    lam=brentq(lambda b:invert(b)[0]-a[0],*bracket,xtol=1e-15)
    q,der,phi,beta=invert(lam)
    c=np.asarray([2*(-1)**int(k)/(1-9*k*k)/L*integ(rho*np.cos(3*k*phi)) for k in j])
    c[0]=a[0]
    weighted=float(np.abs((1-n*n)*c).sum())
    if weighted>=1 or np.min(der/rho)<=0:
        raise ArithmeticError('Extracted base outside positive sampled domain')
    xx=phi.copy()
    for _ in range(5):
        uu,rr=support(c,xx)
        xx-=(uu-u)/rr
    uu,rr=support(c,xx)
    m=new_halfwidth+.15
    bc=(integ(chi*rho/rr)-.5*m)/(L-m)
    f=rho*((1-lam*chi)/rr+lam*(.5*chi+(1-chi)*bc))
    def curve(v):
        ph=primitive(v)
        return (integ(rho*np.cos(L-ph))/np.sin(L)+primitive(-rho*np.sin(ph))
                +1j*primitive(rho*np.cos(ph)))
    p0,p1=curve(target),curve(f)
    dphi=primitive(f)-primitive(target)
    j2=np.abs(f/rho*np.exp(1j*dphi)-target/rho)
    return dict(nodes=N,new_lambda=lam,gauge_at_solution=q,inverse_beta=beta,
                extracted_weighted_norm=weighted,sampled_inverse_min_base=float(np.min(der/rho)),
                sampled_inverse_max_base=float(np.max(der/rho)),
                sampled_position_error=float(np.abs(p1-p0).max()),
                sampled_second_material_jet_error=float(j2.max()),
                sampled_angular_inverse_error=float(np.abs(uu-u).max())),list(c)


def main():
    b=SEED.read_bytes()
    if sha256(b).hexdigest()!='bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7':
        raise ValueError('Unexpected M48 source seed')
    inp=json.loads(b)
    a=np.asarray(inp['seed_normal_support_coefficients'])
    rows=[]
    for N in (512,2048,8192):
        row,c=solve(a,N)
        rows.append(row)
    print(json.dumps(dict(halfwidth_binary64=.36,source_run_sha256=inp['source_run_sha256'],
        seed_delta=inp['seed_frozen_delta'],new_lambda=rows[-1]['new_lambda'],
        normal_support_coefficients=c,accepted_prefix=False,
        support_vector_units='48 physical unscaled base normal-support coefficients including the primary q',
        original_accepted_radial_state_included=False,levels=rows),indent=2))


if __name__=='__main__':
    main()

