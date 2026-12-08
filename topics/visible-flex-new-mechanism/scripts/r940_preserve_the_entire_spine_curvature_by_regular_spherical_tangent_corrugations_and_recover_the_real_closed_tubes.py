"""Compute actual regular curvature-preserving spatial spines and all Frenet
surface six-jets after a whole-period spherical corrugation and true speed clock."""
import json
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
import r940_keep_the_entire_spine_curvature_profile_while_unwinding_a_thick_closed_torus_and_measure_the_only_remaining_shear as sc
import r940_transport_an_actual_parallel_normal_frame_around_both_redistributed_spines_and_price_every_registered_meridian as bs
TAU=2*np.pi
def periodic(grid,Y,t):
    return CubicSpline(grid,np.concatenate((Y,Y[:1])),bc_type='periodic')(t)
def base(P,h):
    raw,grid,s,L,ell,C,kap,dk,s0p,ell0=P
    T,N,B,sp,kg,w=sc.tangent(raw,h,-.495*h);cum=sc.integ(sp);ratio=cum[-1]/C
    turn_grid=grid*C/TAU;t=CubicSpline(cum,grid)(turn_grid[:-1]*ratio)
    T,N,B,_,kg,_=sc.tangent(t,h,-.495*h);dkg=bs.deriv(kg,C)
    return T,N,B,kg,dkg,ratio
def surface(axis,T,N,B,kap,dk,tau,dtau,nu):
    u=TAU*np.arange(nu)/nu;c=np.cos(u)[None,:,None];sn=np.sin(u)[None,:,None]
    C=c*N[:,None]+sn*B[:,None];E=-sn*N[:,None]+c*B[:,None]
    TT=T[:,None];kk=kap[:,None,None];tt=tau[:,None,None];aa=1-kk*c
    xs=aa*TT+tt*E;su=kk*sn*TT-tt*C
    ss=-dk[:,None,None]*c*TT+aa*kk*N[:,None]+dtau[:,None,None]*E+tt*su
    return np.stack((axis[:,None]+C,xs,E,ss,su,-C),axis=-2)
def state(P,base_data,k,h):
    t,grid,s,L,ell,C,kap,dk,_,ell0=P;T,N,B,kg,dkg,rho=base_data
    n=k*TAU/C;wave=np.cos(k*t);coef=np.mean(kg*wave)/np.mean(kg*kg)
    f=wave-coef*kg;fp=-n*np.sin(k*t)-coef*dkg
    def value(d):
        eta=d*f/n;v1=rho*(np.cos(eta)-kg*np.sin(eta));v2=d*fp/n
        return np.hypot(v1,v2).mean()-1
    if h==0:d=0.
    else:
        if value(0)>3e-11:return None
        distances=[0.,.01,.02,.035,.05,.075,.1,.15,.22,.32,.45,.65,.9,1.2,1.6,2.,2.6,3.3,4.2]
        vals=[value(z) for z in distances];i=next((i for i in range(len(vals)-1) if vals[i]<=0<=vals[i+1]),None)
        if i is None:return None
        d=brentq(value,distances[i],distances[i+1],xtol=3e-15,rtol=8e-16+1e-15)
    eta=d*f/n;co=np.cos(eta);si=np.sin(eta);tt=co[:,None]*T+si[:,None]*B
    pt=(rho*(co-kg*si))[:,None]*N+(d*fp/n)[:,None]*(-si[:,None]*T+co[:,None]*B)
    sp=np.linalg.norm(pt,axis=1)
    if sp.min()<1e-7:return None
    nn=pt/sp[:,None];bb=np.cross(tt,nn);el_cum=sc.integ(sp)*(C/TAU)
    oldp=CubicSpline(ell0,grid)(np.clip(el_cum[:-1],0,C));old=sc.tangent(oldp,0,0)
    k0=old[3]/(bs.S*old[-1]);pos=sc.integ(tt*(sp/k0)[:,None])*(C/TAU)
    closure=np.linalg.norm(pos[-1]);pos-=np.linspace(0,1,len(pos))[:,None]*pos[-1]
    pos-=pos[[0,len(t)//4,len(t)//2,3*len(t)//4]].mean(0)
    q=CubicSpline(el_cum,grid)(ell);x=periodic(grid,pos[:-1],q)
    T1=periodic(grid,tt,q);T1/=np.linalg.norm(T1,axis=1)[:,None]
    N1=periodic(grid,nn,q);N1-=T1*(T1*N1).sum(1)[:,None];N1/=np.linalg.norm(N1,axis=1)[:,None];B1=np.cross(T1,N1)
    g=(np.cross(tt,pt)*bs.deriv(pt,C)).sum(1)/sp**3;tau=kap*periodic(grid,g,q)
    return (x,T1,N1,B1,tau),dict(d=float(d),min_speed=float(sp.min()),turn_error=float(abs(el_cum[-1]-C)),
              closure=float(closure),coefficient=float(coef),bracket_slope=float((value(d+1e-5)-value(d-1e-5))/2e-5),
              max_clock_shift=float(abs(el_cum-grid*C/TAU).max()))
def main():
    reports=[];fields={};nu=32
    for ns,nq,nt in ((560,4096,29),(1120,8192,57)):
        P=bs.prep(ns,nq);raw,grid,s,L,ell,C,kap,dk,_,ell0=P
        hs=np.linspace(0,.70,nt);base_data=[base(P,h) for h in hs]
        for k in (2,6,10,14,22,34,50):
            rows=[];lo=None;hi=None;marks=None
            for j,h in enumerate(hs):
                z=state(P,base_data[j],k,h)
                if z is None:rows.append(dict(j=j,failed='no bounded root or angular rank'));break
                (x,T,N,B,tau),reps=z
                u=np.arange(128)*TAU/128
                ids=[ns//8,5*ns//8]
                pts=x[ids,None]+N[ids,None]*np.cos(u)[None,:,None]+B[ids,None]*np.sin(u)[None,:,None]
                ds=np.linalg.norm(pts[0]-pts[1],axis=1)
                if marks is None:marks=ds.copy();lo=tau.copy();hi=tau.copy()
                lo=np.minimum(lo,tau);hi=np.maximum(hi,tau)
                log=float(np.max(2*np.arcsinh((hi-lo)/(2*(1-kap)))))
                far,feet=bs.far(P,(x,T));diam=sc.diameter(x)+2
                rows.append(dict(j=j,h=float(h),macro=float(abs(ds-marks).max()/2),diam=diam,image=(diam-66/7)/2,
                      far=far,feet=feet,pair_log=log,max_abs_torsion=float(abs(tau).max()),**reps))
                if nq==8192 and j in (0,nt//2,nt-1):
                    fields['six_k%d_j%d'%(k,j)]=surface(x,T,N,B,kap,dk,tau,bs.deriv(tau,L),nu)
            reports.append(dict(ns=ns,nq=nq,k=k,rows=rows))
    with open('complete-corrugated-spherical-turn-and-spatial-torus-audit.json','w') as f:json.dump(reports,f)
    np.savez_compressed('whole-turn-matched-regular-spine-torus-fields.npz',**fields)
    print('RESULT '+json.dumps([dict(ns=r['ns'],k=r['k'],end=r['rows'][-1],min_far=min((a['far'] for a in r['rows'] if 'far'in a),default=None),
            min_speed=min((a['min_speed'] for a in r['rows'] if 'min_speed'in a),default=None)) for r in reports],separators=(',',':')))
if __name__=='__main__':main()
