"""Vary the true initial meridian, solve its closed kernel, then freeze it for each cubic test."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.linalg import lstsq
from scipy.optimize import brentq

import r939_solve_the_second_variation_and_project_the_third_onto_the_true_closed_mode_of_a_thick_two_cap_sphere as old


class Meridian(old.Sphere):
    def __init__(self,x,delta,tau,mu):
        self.x=x;self.delta=delta;self.tau=tau;self.mu=mu
        self.left=x-delta;self.right=x+delta;self.bend=.72*x
        self.center=(1+tau*tau)*x
        self.S=tau*np.sqrt(1+(1+tau*tau)*x*x)
        self.top=self.S+self.center;self.solved={}
        self.join=BPoly.from_derivatives([self.left,self.right],[self.hyp(self.left),self.cap(self.right)])
        self.join_first=self.join.derivative();self.join_second=self.join.derivative(2)

    def hyp(self,z):
        t=np.asarray(z)/self.bend
        a=np.maximum(0.,1-t*t)
        F=t*t*a**4
        F1=2*t*a**4-8*t**3*a**3
        F2=2*a**4-40*t*t*a**3+48*t**4*a**2
        rho=np.hypot(1,z)
        b=self.mu*self.bend**2
        return self.tau*(rho+b*F),self.tau*(z/rho+b/self.bend*F1),self.tau*(1/rho**3+self.mu*F2)

    def cap(self,z):
        r=np.sqrt((self.top-z)*(self.S+z-self.center))
        return r,(self.center-z)/r,-self.S**2/r**3

    def waist_solution(self,z,n):
        if self.mu==0:
            y=super().waist_solution(z,n)
            y[...,1]*=self.tau
            return y
        if n not in self.solved:
            def f(z,y):
                R,p,_=self.hyp(z);u,h=y
                a=((1-n*n)*p*u-n*n*h)/R
                return (a,-p*a)
            y=solve_ivp(f,(0,self.left),(1.,0.),method='DOP853',rtol=5.e-13,atol=1.e-14,
                        max_step=self.left/18,dense_output=True)
            if not y.success:raise ValueError(y.message)
            self.solved[n]=y.sol
        return self.solved[n](z).T

    def normal_cap_solution(self,z,n):
        R=self.cap(z)[0];c=(z-self.center)/self.S
        s=R/self.S;t=s/(1+c)
        return np.stack((n*s*t**n,(1+n*c)*t**n),axis=-1)

    def mismatch(self,n):
        y=self.collar_for(n).y[:,-1];c=(self.right-self.center)/self.S;s=self.cap(self.right)[0]/self.S
        return (1+n*c)*y[0]-n*s*y[1]

def design(tau,mu,delta):
    fun=lambda x:Meridian(x,delta,tau,mu).mismatch(2)
    z=np.array([.12,.20,.30,.40,.52,.64,.78,.91])
    ys=[fun(float(x)) for x in z]
    intervals=[i for i in range(len(z)-1) if ys[i]*ys[i+1]<0]
    if not intervals:raise ValueError('No closed kernel in the prescribed meridian range')
    j=intervals[0]
    x=brentq(fun,z[j],z[j+1],xtol=3e-15)
    return Meridian(x,delta,tau,mu)

def read(obj,counts,cfg,phi):
    borders=np.array([0.,(obj.bend/obj.top)**2,(obj.left/obj.top)**2,(obj.right/obj.top)**2,1.])
    breaks=np.unique(np.concatenate([np.linspace(borders[i],borders[i+1],counts[i]+1) for i in range(4)]))
    basis=old.Basis(breaks,borders,cfg['degree']);q,w=old.samples(breaks,cfg['fit_order'])
    gg=old.grid(obj,q);X=old.angular(old.field(obj,q),2,phi);sol={};ranks=[]
    for n in (0,4):
        rhs=old.scaled(old.forcing(X,X,phi,n,False),gg)
        M=old.operator(basis.basis(q,n),n,gg)
        scale=np.sqrt(w*np.maximum(.001,np.cos(q)))
        mat=(scale[:,None,None]*M).reshape(-1,M.shape[-1])
        col=np.linalg.norm(mat,axis=0);col[col==0]=1
        coef,_,rank,_=lstsq(mat/col,(scale[:,None]*rhs).ravel(),cond=1e-13,lapack_driver='gelsd')
        sol[n]=coef/col;ranks.append([int(rank),len(coef)])
    qh,wh=old.samples(breaks,cfg['held_order'])
    cubes,err,blob=old.evaluate(obj,basis,sol,qh,wh,phi)
    z=np.r_[np.linspace(0,obj.left,2048),np.linspace(obj.left,obj.right,2049),np.linspace(obj.right,obj.top*.999999,2048)]
    R,p,d=obj.profile(z);K=max(np.max(abs(d/np.hypot(1,p)**3)),np.max(1/(R*np.hypot(1,p))))
    D=max(obj.top,np.max(np.hypot(R,z)))*2
    data=dict(tau=obj.tau,mu=obj.mu,seam=obj.x,cap_radius=obj.S,top=obj.top,mode2=obj.mismatch(2),
              mode4=obj.mismatch(4),cubic=float(cubes.sum()),components=cubes.tolist(),second_error=err,
              finite_k=float(K),finite_D=float(D),ranks=ranks)
    return data,dict(**blob,knots=basis.knots,co0=sol[0],co4=sol[4])

def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    rec={'designs':[],'brackets':[],'frozen_checks':[]}
    cache={};phi=2*np.pi*np.arange(48)/48
    def stage(p,tau,mu,level):
        key=(float(tau),float(mu),level)
        if key in cache:return cache[key]
        s=design(key[0],key[1],cfg['width'])
        f,packed=read(s,cfg['grids'][level],cfg,phi)
        name='design-'+str(len(rec['designs']))+'.npz'
        np.savez_compressed(out/name,**packed)
        f.update(stage=p,level=level,fields=name)
        rec['designs'].append(f);cache[key]=f
        (out/'designs.json').write_text(json.dumps(rec,indent=2)+'\n')
        print('NEW_FIXED_INITIAL_PROFILE',json.dumps(f),flush=True)
        return f

    for tau,mu in cfg['new_designs']:stage('independent meridian',tau,mu,0)
    # The baseline at (1,0) has already been evaluated in the earlier run.
    # Use it for sign selection only; it is never counted among the new solves.
    known=[(1.,0.,cfg['old_cubic'])]+[(f['tau'],f['mu'],f['cubic']) for f in rec['designs']]
    candidates=[]
    for axis in (0,1):
        for same in sorted(set(f[1-axis] for f in known)):
            branch=sorted((f for f in known if f[1-axis]==same),key=lambda z:z[axis])
            for a,b in zip(branch,branch[1:]):
                if a[2]*b[2]<0:candidates.append((abs(b[axis]-a[axis]),axis,same,a[axis],b[axis]))
    candidates.sort()
    for _,axis,same,lo,hi in candidates[:cfg['max_brackets']]:
        def at(a,l,tag):
            tau,mu=(a,same) if axis==0 else (same,a)
            if tau==1. and mu==0.:return {'tau':tau,'mu':mu,'cubic':cfg['old_cubic'],'restored_prior_result':True}
            return stage(tag,tau,mu,l)
        pair=[at(lo,1,'sign after refinement'),at(hi,1,'sign after refinement')]
        if pair[0]['cubic']*pair[1]['cubic']>=0:continue
        y=brentq(lambda v:at(float(v),1,'profile selection')['cubic'],lo,hi,xtol=2.0e-7)
        chosen=at(float(y),1,'profile selection')
        frozen=at(float(y),2,'independent frozen reference')
        rec['brackets'].append(dict(axis=axis,other=same,left=lo,right=hi,root=y,selected=chosen['cubic'],
                                   fixed_fine=frozen['cubic']))
        print('COUPLED_PROFILE_CHOSEN',json.dumps(rec['brackets'][-1]),flush=True)
    if not rec['brackets']:
        best=min(rec['designs'],key=lambda f:abs(f['cubic']))
        rec['frozen_checks'].append(stage('closest whole reference',best['tau'],best['mu'],2))
    (out/'designs.json').write_text(json.dumps(rec,indent=2)+'\n')

if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
