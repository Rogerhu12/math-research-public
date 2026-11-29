"""Evaluate the explicit R938 finite-slope four-moment world and measure fixed-material sensitivity."""
import argparse
import hashlib
import json
from math import pi
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from r938_registered_whole_meridian_from_three_tangent_moments import WholeTurn,certificate_window


class FourMoments:
    def __init__(self,base,seed,epsilon):
        if base.blend!=1.:raise ValueError("select an angle of the true saturated sector")
        if not np.isfinite([seed,epsilon]).all() or abs(epsilon)>1/80:raise ValueError("invalid signed slope allowance")
        self.base=base;self.seed=float(seed);self.epsilon=float(epsilon)
        self.edges=np.unique(np.r_[base.edges,base.alpha+.1*(base.beta-base.alpha),base.beta-.1*(base.beta-base.alpha)])
        u=self.edges[:-1,None]+(self.edges[1:,None]-self.edges[:-1,None])*(1+base.nodes)/2
        w=(self.edges[1:,None]-self.edges[:-1,None])*base.weights/2
        u=u.ravel();w=w.ravel()
        v,b,_=self.weight(u)
        e=self.e3(u)
        C=self.C(u)
        f=self.seed*b*v
        log0=np.r_[base.logscale,base.eta]
        target=np.array([base.L0,1.,base.m])
        def data(a):
            B=(1-base.mask(u))*np.exp(e@a+f)
            return (w*(C+B))@e-target,(e.T*(w*B))@e,B
        for _ in range(50):
            r,G,_=data(log0)
            if np.max(abs(r))<2.e-13:break
            step=np.linalg.solve(G,-r)
            for j in range(25):
                candidate=log0+step/2**j
                if np.linalg.norm(data(candidate)[0])<np.linalg.norm(r):log0=candidate;break
            else:raise ArithmeticError("positive in-plane density normalization stalled")
        r,G,B=data(log0)
        if not np.isfinite(r).all() or max(abs(r))>2.e-11:raise ArithmeticError("three finite positive moments missed")
        self.log0=log0
        rho0=C+B;self.center=float((w*rho0*b)@v/((w*rho0)@b))
        if not -1<self.center<1:raise ArithmeticError("signed profile could not be centered")
        # Smooth angular taper supported strictly inside the sector.
        a=(base.angle-pi/2)/.055
        self.angular=max(0.,1-a*a)**4
        psi=b*(v-self.center)/50
        slope=epsilon*self.angular*psi
        E=np.column_stack((np.hypot(1.,slope),e[:,1:],psi))
        G=(E.T*(w*B))@E
        # Rationalized mass excess for tiny but nonzero transverse fields.
        delta=(w*rho0)@(slope**2/(np.hypot(1.,slope)+1))
        self.h=np.linalg.solve(G,np.array([delta,0.,0.,0.]))
        # Uniform analytical norm bound for e_epsilon at this fixed angle.
        # It is a floating diagnostic until its inputs have directed numerical enclosures.
        self.reserve=1-2.5*float(np.linalg.norm(self.h))
        if not np.isfinite(self.reserve) or self.reserve<=0:
            raise ArithmeticError("even the finite continuous-in-angle positivity sufficient test did not pass")
        self.prefix=[np.zeros(4)]
        for a,b in zip(self.edges,self.edges[1:]):
            self.prefix.append(self.prefix[-1]+self.integral(a,b))
        self.prefix=np.asarray(self.prefix)
        self.debit=self.prefix[-1]-np.array([base.L0,1.,base.m,0.])
        if not np.all(np.isfinite(self.debit)) or max(abs(self.debit))>8.e-11:raise ArithmeticError("four physical moments missed")

    def e3(self,u):return np.column_stack((np.ones_like(u),np.cos(u),np.sin(u)))

    def C(self,u):
        b=self.base
        return b.r+b.mask(u)*(b.rho0(u)-b.r)

    def weight(self,u):
        h=2.5/(self.base.beta-self.base.alpha)
        v=h*(u-self.base.alpha)-1.25
        z=np.maximum(0.,1-v*v)
        return v,z**4,-8*v*z**3*h

    def cartesian(self,u):
        u=np.atleast_1d(u)
        b=self.base;cos,sin=np.cos(u),np.sin(u)
        v,weight,dweight=self.weight(u)
        psi=weight*(v-self.center)/50
        psip=(dweight*(v-self.center)+weight*2.5/(b.beta-b.alpha))/50
        t=self.epsilon*self.angular*psi;tp=self.epsilon*self.angular*psip
        norm=np.hypot(1.,t)
        e=np.column_stack((norm,cos,sin,psi))
        B=(1-b.mask(u))*np.exp(self.e3(u)@self.log0+self.seed*weight*v)
        rho=self.C(u)+B*(1-e@self.h)
        return np.column_stack((rho*norm,rho*cos,rho*sin,rho*t)),t,tp,rho

    def integral(self,a,b):
        if a==b:return np.zeros(4)
        u=(a+b)/2+(b-a)/2*self.base.nodes
        return (b-a)/2*self.base.weights@self.cartesian(u)[0]

    def position(self,s):
        b=self.base
        if s<=b.s0 or s>=b.s1:return b.base.material(s)
        g=(s-b.s0)/b.H;i=int(np.searchsorted(self.prefix[:,0],g,side="right")-1)
        a,r=self.edges[i:i+2];old=self.prefix[i]
        j=brentq(lambda x:old[0]+self.integral(a,x)[0]-g,a,r,xtol=2.e-14)
        A,X,Z,Q=old+self.integral(a,j)
        m,t,_,_=self.cartesian(j);h=np.r_[b.horizontal,0.];normal=np.array([-h[1],h[0],0.])
        Y=b.p0+b.H*(X*h+np.r_[0.,0.,Z]+Q*normal)
        T=(np.cos(j)*h+np.r_[0.,0.,np.sin(j)]+t[0]*normal)/np.hypot(1.,t[0])
        return Y,T


def read(args):
    data=args.certificate.read_bytes()
    if hashlib.sha256(data).hexdigest()!="099c9c768313160bff54d5b8f3faabbdc64075f520f01d8663dbebc51f8686d3":
        raise ValueError("different public R938 entire-domain result")
    window=certificate_window(json.loads(data))
    out=[]
    for k in range(args.angles):
        phi=pi/2+.054*(2*k/(args.angles-1)-1)
        mesh=WholeTurn(phi,1.,window,args.order)
        curve=FourMoments(mesh,args.seed,args.epsilon)
        rows=[]
        for s in np.linspace(mesh.s0,mesh.s1,args.radial):
            pos,tan=curve.position(s);rows.append([float(s),pos.tolist(),tan.tolist()])
        out.append(dict(phi=phi,in_plane_seed=args.seed,signed_slope_amplitude=args.epsilon,
                        moment_coefficients=curve.h.tolist(),positive_reserve_diagnostic=curve.reserve,
                        signed_endpoint_debit=curve.debit.tolist(),states=rows))
    result=dict(states=out,independent_of_the_full_R938_shell_solver=True,finite_quadrature_only=True,
                cover_sha256=hashlib.sha256(data).hexdigest(),whole_shell_qualified=False)
    args.output.write_text(json.dumps(result,allow_nan=False,separators=(',',':'))+'\n')
    print('R938_FOUR_MOMENT_STATES',len(out),hashlib.sha256(args.output.read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--certificate',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    p.add_argument('--seed',type=float,default=.25);p.add_argument('--epsilon',type=float,default=1/160)
    p.add_argument('--angles',type=int,default=7);p.add_argument('--order',type=int,default=32)
    p.add_argument('--radial',type=int,default=21)
    a=p.parse_args()
    if a.angles<2 or a.radial<2:p.error('at least two physical samples per variable are required')
    read(a)
