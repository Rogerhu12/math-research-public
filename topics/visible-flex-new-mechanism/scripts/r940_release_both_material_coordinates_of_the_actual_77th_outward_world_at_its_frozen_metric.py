"""Use two exact triangular material maps per layer on the actual nonround outward disk."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.special import expit
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
from r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter import World


def metric_profile(p,r,raw=False):
    nu=np.full_like(r,p.p);dn=np.zeros_like(r)
    for mask,v,sgn in [(r<p.peakleft,r,1.),(r>p.peakright,p.left+p.right-r,-1.)]:
        ld=v-p.left;off=mask&(ld<=0)
        nu[off]=0.;dn[off]=0.
        mid=mask&(ld>=p.eps)&(v<=p.peakleft-p.eps)
        nu[mid]=p.k*(ld[mid]-p.eps/2);dn[mid]=sgn*p.k
        for m,t,direct in [(mask&(ld>0)&(ld<p.eps),ld/p.eps,True),
                           (mask&(v>p.peakleft-p.eps),(p.peakleft-v)/p.eps,False)]:
            x=t[m]
            if not len(x):continue
            z=p.k*p.eps*p.primitive.sol(x)[0]
            nu[m]=z if direct else p.p-z
            dn[m]=sgn*p.k*expit(-1/x+1/(1-x))
    band=(r>=p.rl-p.blend)&(r<=p.rr+p.blend)
    for neg,sol in [(True,p.neg.sol),(False,p.pos.sol)]:
        m=band&((r<=p.r0) if neg else (r>p.r0))
        if not np.any(m):continue
        rr=r[m];x=np.log(rr/p.r0)/p.q0
        for _ in range(5):
            rr0,q,w=sol(x);x-=(rr0-rr)/(q*rr0)
        rr0,q,w=sol(x);g=np.hypot(1,w)
        n=w/g
        d=(x*x-p.A)*w/(q*q*rr0*g**3)
        if np.max(abs(rr0-rr))>3.e-12:raise ArithmeticError('radial inverse defect')
        cut=np.ones(len(rr));cd=np.zeros(len(rr))
        for part,t,sgn in [(rr<p.rl,(rr-p.rl+p.blend)/p.blend,1),
                           (rr>p.rr,(p.rr+p.blend-rr)/p.blend,-1)]:
            z=t[part];good=(z>0)&(z<1);qq=np.clip(z,1.e-14,1-1.e-14)
            S=expit(-1/qq+1/(1-qq))
            cut[part]=S;cd[part]=np.where(good,sgn*S*(1-S)*(1/qq**2+1/(1-qq)**2)/p.blend,0.)
        nu[m]=p.p+cut*(n-p.p);dn[m]=cd*(n-p.p)+cut*d
    if raw:return nu,dn
    E=1/(1-nu*nu)
    return E,2*nu*dn*E**2


class Layer:
    def __init__(self,spans,modes):
        edge=np.linspace(.0205,.997,spans+1)
        self.k=np.r_[[edge[0]]*3,edge,[edge[-1]]*3]
        self.n=len(self.k)-4;self.m=modes;self.j=np.arange(modes+1)
        self.spl=BSpline(self.k,np.eye(self.n),3,extrapolate=False)
        self.free=(self.n-6)*(modes+1)
    def parts(self,r,t,angular):
        R=np.nan_to_num(self.spl(r)[:,3:-3]);dR=np.nan_to_num(self.spl(r,1)[:,3:-3])
        arg=t[:,None]*self.j;cos=np.cos(arg);sin=np.sin(arg)
        if angular:
            a=sin;d=self.j*cos
            a[:,0]=1.
        else:a=cos;d=-self.j*sin
        return R,dR,a,d
    def field(self,r,t,c,angular):
        R,dR,a,d=self.parts(r,t,angular)
        cc=c.reshape(self.n-6,self.m+1)
        Rc=R@cc
        return (Rc*a).sum(axis=1),((dR@cc)*a).sum(axis=1),(Rc*d).sum(axis=1)
    def jac(self,r,t,angular):
        R,dR,a,d=self.parts(r,t,angular)
        def prod(x,y):return (x[:,:,None]*y[:,None,:]).reshape(len(r),-1)
        return prod(R,a),prod(dR,a),prod(R,d)
    def bound(self,co):
        f,g=np.split(co,2)
        F=np.zeros((self.n,self.m+1));F[3:-3]=f.reshape(self.n-6,-1)
        div=self.k[4:self.n+3]-self.k[1:self.n]
        radial=np.max((np.abs(3*np.diff(F,axis=0)/div[:,None])).sum(axis=1))
        angle=np.max((abs(g.reshape(self.n-6,-1))*self.j).sum(axis=1))
        return max(radial,angle)
    def apply(self,r,t,J,co):
        f,g=np.split(co,2)
        val,dr,dt=self.field(r,t,f,False)
        rr=r+val
        Lr=(1+dr[:,None])*J[:,0]+dt[:,None]*J[:,1]
        v,ds,da=self.field(rr,t,g,True)
        Lt=ds[:,None]*Lr+(1+da[:,None])*J[:,1]
        return rr,t+v,np.stack((Lr,Lt),axis=1)


def eigen(G,r,J,p):
    E,Er=metric_profile(p,r)
    H=E[:,None,None]*J[:,0,:,None]*J[:,0,None,:]+r[:,None,None]**2*J[:,1,:,None]*J[:,1,None,:]
    vals,V=np.linalg.eigh(H)
    if vals.min()<=0:raise ArithmeticError('target lost rank')
    inv=(V*vals[:,None,:]**-.5)@V.transpose(0,2,1)
    lam,vec=np.linalg.eigh(inv@G@inv);v=inv@vec
    return lam,v,E,Er


def actual(ref,pose,co,r,t,cfg):
    w=World(ref,r,t,cfg)
    T=w.evaluate(pose,co)[:,1:3,:]
    return T@T.transpose(0,2,1)

def main():
    cfgp,refp,worldp,marksp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    for p,k in [(worldp,'world_sha'),(marksp,'marks_sha')]:
        if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg[k]:raise ValueError(k)
    ref=core.FrozenProfile(refp,cfg['reference_parameters']);raw=np.load(worldp)
    pose,co=raw['pose'],raw['coefficients']
    old=np.load(marksp);mv=old['moving']
    mr=np.tile(old['r'][mv],2);mt=np.r_[old['t'][mv],old['t'][mv]+float(old['phase'])]
    r0,t0=ref.bank(cfg['radial'],cfg['angles'],.659)
    dense_r,dense_t=ref.bank(cfg['audit_radial'],cfg['audit_angles'],.757)
    G=actual(ref,pose,co,r0,t0,cfg);HG=actual(ref,pose,co,dense_r,dense_t,cfg)
    metric_check=np.unique(np.r_[ref.true.breakpoints,np.linspace(.0199,1.,711)])
    ee,ed=metric_profile(ref.true,metric_check)
    true=np.array([ref.true.at(z) for z in metric_check]);true_e=1/(1-true[:,0]**2)
    e0=max(abs(ee-true_e));e1=max(abs(ed-2*true[:,0]*true[:,1]*true_e**2))
    if e0>8.e-10 or e1>6.e-7:raise ArithmeticError(('radial evaluator',e0,e1))
    eye=np.eye(2)
    def identity(n):return np.repeat(eye[None],n,axis=0)
    rr,tt,J=r0.copy(),t0.copy(),identity(len(r0))
    ar,at,AJ=dense_r.copy(),dense_t.copy(),identity(len(dense_r))
    lm,vec,E,Er=eigen(G,rr,J,ref.true)
    baseline=max(lm[:,1].max()-1,1-lm[:,0].min())
    olderr=float(baseline);oldau=float(max(1-eigen(HG,ar,AJ,ref.true)[0][:,0].min(),eigen(HG,ar,AJ,ref.true)[0][:,1].max()-1))
    print('ZERO_LAYER_ACTUAL_PRICE',olderr,oldau,e0,e1,flush=True)
    basis=Layer(cfg['chart_spans'],cfg['chart_modes'])
    if len(mr):
        M1,_,_=basis.jac(mr,mt,False);M2,_,_=basis.jac(mr,mt,True)
        Aeq=np.vstack((np.c_[M1,np.zeros_like(M1)],np.c_[np.zeros_like(M2),M2]))
        Aeq=np.c_[Aeq,np.zeros(len(Aeq))]
        keep=np.linalg.norm(Aeq,axis=1)>1.e-12;Aeq=Aeq[keep]
    else:Aeq=np.zeros((0,2*basis.free+1))
    layers=[];history=[];oldids=[set(),set()]
    for it in range(cfg['layers']):
        val=np.c_[lm[:,1]-1,1-lm[:,0]]
        rows=[];rhs=[]
        labels=np.minimum(19,(r0*20).astype(int))*12+((t0%(2*np.pi)*12/(2*np.pi)).astype(int)%12)
        for z in range(2):
            ids=[max(np.flatnonzero(labels==g),key=lambda k:val[k,z]) for g in np.unique(labels)]
            ids=np.unique(np.r_[ids,np.argpartition(val[:,z],-140)[-140:],np.array(sorted(oldids[z]),dtype=int)])
            a=1-z;ix=ids
            u=np.einsum('nij,nj->ni',J[ix],vec[ix,:,a])
            v0,v1=u[:,0,None],u[:,1,None]
            F,Fs,Ft=basis.jac(rr[ix],tt[ix],False);T,Ts,Tt=basis.jac(rr[ix],tt[ix],True)
            A=(Er[ix,None]*v0**2+2*rr[ix,None]*v1**2)*F+2*E[ix,None]*v0*(Fs*v0+Ft*v1)
            B=2*rr[ix,None]**2*v1*(Ts*v0+Tt*v1)
            dw=-(1 if z==0 else -1)*lm[ix,a,None]*np.c_[A,B]
            rows.append(np.c_[dw,-np.ones(len(ix))]);rhs.append(-val[ix,z])
        n=basis.free;trust=cfg['chart_trust']
        lp=linprog(np.r_[np.zeros(2*n),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                   A_eq=Aeq if len(Aeq) else None,b_eq=np.zeros(len(Aeq)) if len(Aeq) else None,
                   bounds=[(-trust,trust)]*n+[(-trust*5,trust*5)]*n+[(0.,None)],method='highs',
                   options={'time_limit':100.})
        if not lp.success:print('MATERIAL_LP',lp.message,flush=True);break
        dx=lp.x[:-1];bound=basis.bound(dx)
        accepted=False;before=sum(map(len,oldids))
        for k in range(12):
            fac=min(1.,.60/max(bound,1.e-15))*(.60**k)
            step=fac*dx;r2,t2,J2=basis.apply(rr,tt,J,step)
            lm2,vec2,E2,Er2=eigen(G,r2,J2,ref.true)
            vv=np.c_[lm2[:,1]-1,1-lm2[:,0]]
            for z in range(2):oldids[z].update(map(int,np.argpartition(vv[:,z],-8)[-8:]))
            err=float(vv.max())
            if err>=olderr-1.e-7:continue
            r3,t3,J3=basis.apply(ar,at,AJ,step);ll=eigen(HG,r3,J3,ref.true)[0]
            au=float(max(1-ll[:,0].min(),ll[:,1].max()-1))
            if au>oldau+2.e-5:continue
            rr,tt,J,lm,vec,E,Er=r2,t2,J2,lm2,vec2,E2,Er2
            ar,at,AJ=r3,t3,J3;olderr,oldau=err,au
            layers.append(step);history.append([err,au,fac,basis.bound(step),np.linalg.det(J3).min()])
            print('TRUE_MATERIAL_LAYER',len(layers),history[-1],flush=True)
            accepted=True;break
        if not accepted and sum(map(len,oldids))==before:break
    rm,tm=mr.copy(),mt.copy();dm=identity(len(mr))
    for step in layers:rm,tm,dm=basis.apply(rm,tm,dm,step)
    maxmark=max(float(abs(rm-mr).max(initial=0)),float(abs(tm-mt).max(initial=0)))
    outp=out/'finite-invertible-comparison-layers-on-the-actual-77th-outward-world.npz'
    np.savez_compressed(outp,layers=np.array(layers).reshape(-1,2*basis.free),history=history,
                        knot=basis.k,modes=basis.m,world_sha=cfg['world_sha'],maxmark=maxmark)
    print('FINAL_MATERIAL_PAIR',len(layers),len(G),len(HG),olderr,oldau,maxmark,float(np.linalg.det(AJ).min()),hashlib.sha256(outp.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main()
