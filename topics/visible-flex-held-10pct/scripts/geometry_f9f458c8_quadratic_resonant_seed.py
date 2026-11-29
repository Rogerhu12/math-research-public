#!/usr/bin/env python3
"""Add the forced second physical harmonic to the original slow36 resonant seed."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from geometry_f9f458c8_low_g_resonant_seed import resonant_seed


def quadratic_seed(model, physical_delta=.07491260457701587, nodes=401):
    x,y,p,scale,first = resonant_seed(model,physical_delta,nodes)
    G = first['physical_positive_gauge']
    flow = model.flow(p[0])
    s,_ = model.chart(x,p[0])
    s=np.asarray(s,float).copy()
    s[0],s[-1]=0.,flow.end
    ray=flow.backward_line()
    stops=np.asarray([item[1] for item in ray.segments])
    m=3
    K=m-1/m

    def quantities(t):
        t=np.atleast_1d(np.asarray(t,float))
        fg=np.empty((2,len(t)))
        index=np.minimum(np.searchsorted(stops,t,side='right'),len(stops)-1)
        for jj in np.unique(index):
            lo,hi,sol,logscale=ray.segments[int(jj)]
            hit=index==jj
            fg[:,hit]=sol(np.clip(t[hit],lo,hi))*math.exp(logscale-ray.logscale)/ray.core[0]
        f,g=fg
        a,v,_=flow.profile(t)
        b=np.sqrt(1-v*v)
        df=(-8*v*f-9*b*g)/a
        dg=-v*df/b
        A,B=K*f,m*g
        P=(A*A+B*B)/(4*a)
        dP=(K*A*df + m*B*dg)/(2*a)-v/a*P
        S2=(df*df*(1-1/9)+dg*dg)/2
        S0=(df*df*(1+1/9)+dg*dg)/2
        force=dP-(v*P+m*(A*df+B*dg))/a
        return a,v,b,P,dP,S2,S0,force

    def ode(t,w):
        a,v,b,P,dP,S2,S0,force=[float(q[0]) for q in quantities(t)]
        R,Z,r,z,_=w
        Rd=(-35*v*R-36*b*Z)/a+force
        rd=(-35*v*r-36*b*z)/a
        return [Rd,(-v*Rd-S2/2)/b,rd,-v*rd/b,(v*dP-S0/2)/b]

    breaks=np.unique(np.clip(np.r_[0.,flow.breakpoints,flow.prefix_end+flow.bridge.breakpoints,flow.end],0.,flow.end))
    state=np.array([K*K/4,0.,1.,0.,0.])
    fields=np.empty((5,len(s)))
    assigned=np.zeros(len(s),dtype=bool)
    for j,(lo,hi) in enumerate(zip(breaks[:-1],breaks[1:])):
        if hi-lo<=0:continue
        sol=solve_ivp(ode,(lo,hi),state,method='DOP853',rtol=2e-12,atol=3e-14,
                      dense_output=True,max_step=min(hi-lo,.01))
        if not sol.success or not np.isfinite(sol.y[:,-1]).all():
            raise RuntimeError('The physical second-order forced transfer failed')
        hit=(s>=lo)&((s<hi) if j+2!=len(breaks) else (s<=hi))
        if np.any(hit):fields[:,hit]=sol.sol(s[hit]);assigned[hit]=True
        state=sol.y[:,-1]
    if not assigned.all():raise ValueError('Original radial mesh is not fully assigned')
    slope=model.bridge.sigma*float(model.port['linearSlope'][1])/math.sqrt(float(model.port['cut']['E']))
    dq=ode(flow.end,state)
    denominator=dq[3]-slope*state[3]
    if not np.isfinite(denominator) or denominator==0:
        raise FloatingPointError('The second harmonic has a singular terminal line')
    alpha=-(dq[1]-slope*state[1])/denominator
    p[1]=alpha*G*G/scale[0]
    inlet=np.asarray(model.initial(p)).copy()
    summary=model._core.summary()
    physical=np.asarray(summary['coefficients'],float)
    if not np.all(physical[2:]==0) or abs(physical[1]-alpha*G*G)>3e-15:
        raise ValueError('The original physical second control did not read back')
    flow=model.flow(p[0])
    a,v,b,P,dP,S2,S0,force=quantities(s)
    R=fields[0]+alpha*fields[2]
    Z=fields[1]+alpha*fields[3]
    T=(P-R)/6
    angular=max(2048,128*model.M)
    basis=flow.basis(angular)[0]
    for j in range(0,len(s),8):
        sl=slice(j,j+8)
        theta=flow.geo(s[sl],angular)['theta']
        co,sn=np.cos(theta),np.sin(theta)
        er=np.stack((co,sn,np.zeros_like(co)),axis=-1)
        et=np.stack((-sn,co,np.zeros_like(co)),axis=-1)
        w=(-P[sl,None]+R[sl,None]*np.cos(6*theta))[...,None]*er
        w+= (T[sl,None]*np.sin(6*theta))[...,None]*et
        w[:,:,2]+=fields[4,sl,None]+Z[sl,None]*np.cos(6*theta)
        y[:,sl]+= (G*G/model.q)*flow.project(w,basis)
    correction=inlet-y[:,0]
    cutoff=(flow.Tu if flow.direction=='outward' else flow.Td)/2
    y+=correction[:,None]*np.maximum(0.,1.-s/cutoff)[None,:]**3
    y[:,0]=inlet
    bc=model.bc(y[:,0],y[:,-1],p)
    return x,y,p,scale,dict(first_order=first,physical_delta=physical_delta,gauge=G,
        actual_port_D6=float(model.port['linearSlope'][1]),physical_a2=physical[1],alpha=alpha,
        homogeneous_terminal_functional=float(denominator),cut_mean_second_height=float(state[4]),
        extra_physical_inlet_correction_inf=float(model.q*np.max(abs(correction))),
        physical_terminal_rows=(bc[model.n:]*model.bcweights).tolist(),
        weighted_terminal_inf=float(np.max(abs(bc[model.n:]))),inlet_inf=float(np.max(abs(bc[:model.n]))),
        accepted_original_bvp=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('options',type=Path)
    p.add_argument('outdir',type=Path)
    p.add_argument('--physical-delta',type=float,default=.07491260457701587)
    args=p.parse_args()
    from resume_f9f458c8_newton import make_model
    model=make_model(json.loads(args.options.read_text())['options'])
    x,y,pv,scale,report=quadratic_seed(model,args.physical_delta)
    args.outdir.mkdir(parents=True,exist_ok=False)
    dst=args.outdir/'unaccepted-quadratic-resonance-seed.npz'
    np.savez_compressed(dst,x=x,y=y,p=pv,pscale=scale)
    report['seed_sha256']=hashlib.sha256(dst.read_bytes()).hexdigest()
    path=args.outdir/'quadratic-resonance-seed.json'
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(report,allow_nan=False))


if __name__=='__main__':
    main()
