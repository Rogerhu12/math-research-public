"""Construct one signed meridian radius from two registered world curves and compare their entire quarter frames."""
import numpy as np
from scipy.interpolate import BSpline,PPoly
from scipy.spatial.transform import Rotation
from scipy.optimize import linprog
import r938_fit_both_mirror_headings_and_the_full_polar_disk_scale_under_world_normal_ball_constraints as donor

G,W=np.polynomial.legendre.leggauss(12)
Q=np.pi/2

def radial_nodes(s):
    b=BSpline(s['knots'],s['controls'].T,3)
    zeros=[]
    for i in range(2):
        p=PPoly.from_spline((s['knots'],s['controls'][i],3)).derivative()
        zeros.extend(t for t in p.roots(extrapolate=False) if np.isfinite(t) and 0<t<1)
    return b,np.unique(np.round(np.r_[np.linspace(0,1,25),s['knots'],zeros],14))

def hats(nodes,x):
    j=np.clip(np.searchsorted(nodes,x,'right')-1,0,len(nodes)-2)
    v=(x-nodes[j])/(nodes[j+1]-nodes[j])
    return (1-v[...,None])*np.eye(len(nodes))[j]+v[...,None]*np.eye(len(nodes))[j+1]

class Target:
    def __init__(self,s,o,n):
        self.s=s;self.L=float(s['parameters'][4]);self.B=1/o['radius']
        self.p0,self.v0,self.k0=o['left']
        b,q,h,H=s['parameters'][:4];self.p1=b/h*np.sin(h*q);self.v1=-np.cos(h*q);self.k1=(h/b)**2
        self.heading,self.knots=radial_nodes(s);self.x=np.unique(np.r_[np.linspace(0,1,n),self.knots])
        x=self.x;self.H=hats(self.knots,x)
        self.turn=-self.heading(x,1).T/self.L;self.theta=self.heading(x).T
        t=x[:-1,None]+np.diff(x)[:,None]*(1+G)/2;dx=np.diff(x)[:,None]*W/2
        N=-self.heading(t,1)/self.L
        raw=hats(self.knots,t)*(N[:,:,0]*N[:,:,1])[:,:,None]
        def integral(weights):return np.vstack((np.zeros(len(self.knots)),np.cumsum(np.einsum('ng,ngb->nb',weights,raw),axis=0)))
        I=integral(dx);J=integral(dx*t)
        self.dV=-self.L*I;self.dP=-self.L**2*(x[:,None]*I-J)
        points=np.array([t0[None,:]+self.L*np.vstack((np.zeros(2),np.cumsum(
            np.einsum('ng,ngj->nj',dx,donor.tangent(self.heading(t)[:,:,i])),axis=0))) for i,t0 in enumerate(s['hard_left'][:,:2])])
        self.world=np.zeros((2,len(x),3));self.tan=self.world.copy();self.norm=self.world.copy()
        for i in range(2):
            self.world[i,:,i]=points[i,:,0];self.world[i,:,2]=points[i,:,1]
            for field,vec in ((self.tan,donor.tangent(self.theta[i])),(self.norm,donor.normal(self.theta[i]))):
                field[i,:,i]=vec[:,0];field[i,:,2]=vec[:,1]
        self.DX=np.diff(self.world,axis=0)[0];self.DN=np.diff(self.norm,axis=0)[0];self.DT=np.diff(self.tan,axis=0)[0]
        frames=[]
        for i,angle in enumerate((0.,Q)):
            e=np.broadcast_to(np.array([-np.sin(angle),np.cos(angle),0.]),self.world[i].shape)
            frames.append(np.stack((e,self.tan[i],self.norm[i]),axis=-1))
        self.F0,self.F1=frames
        self.lb=np.full(len(self.knots),-16.);self.ub=-self.lb
        mid=(self.knots[:-1]+self.knots[1:])/2
        for j in np.flatnonzero(np.prod(self.heading(mid,1),axis=1)<0):self.lb[j:j+2]=0.
        self.ends=[self.p0*self.k0/np.prod(self.turn[:,0]),self.p1*self.k1/np.prod(self.turn[:,-1])]
        self.lb[[0,-1]]=self.ends;self.ub[[0,-1]]=self.ends
    def data(self,w):
        p=self.p0+self.L*self.v0*self.x+self.dP@w;v=self.v0+self.dV@w
        Wv=self.H@w;f=Wv*np.prod(self.turn,axis=0)
        K=f/p;ell=self.turn[::-1]*Wv/p
        return p,v,K,ell
    def affine(self):
        x=self.x;p=self.p0+self.L*self.v0*x;P=self.dP;B=self.B
        # Demands are in units of physical meridian radius.
        A=[];c=[]
        for n in self.turn:
            for sign in (-1,1):A.append(sign*n[:,None]*self.H/B-P);c.append(-p)
        for r in (np.linalg.norm(self.DX,axis=1)/Q,2*np.max(np.abs(self.world[:,:,[0,1]]),axis=(0,2))/np.pi,np.full(len(x),.13)):
            A.append(-P);c.append(r-p)
        E=np.vstack((self.dP[-1],self.dV[-1]));target=np.array([self.p1-p[-1],self.v1-self.v0])
        return np.vstack(A),np.concatenate(c),E,target
    def gates(self,p,v,K):
        good=K>1e-10;B=self.B
        a=np.where(good,np.sign(self.turn[0])*(B+K/B)/2,0.)
        d=np.where(good,(B-K/B)/2,B)
        om=np.stack((np.zeros_like(p),p*a,-v),axis=1)
        turn=Rotation.from_rotvec(Q*om).as_matrix()
        right=self.F1@np.swapaxes(turn,1,2);delta=right-self.F0
        speed=np.linalg.norm(om,axis=1);a1=np.array([1.,0.,0.]);v1=np.cross(om,a1)
        def U(t):
            w=speed[:,None]*t
            return (np.sinc(w/np.pi)*t)[:,:,None]*a1+(np.sinc(w/(2*np.pi))**2*t*t/2)[:,:,None]*v1[:,None,:]
        points=U((1+G)*Q/2);mean=np.einsum('j,ijk->ik',W/2,points)
        sd=np.sqrt(np.einsum('j,ij->i',W/2,np.sum((points-mean[:,None])**2,axis=2)))
        fourth=(self.DX/p[:,None]-(right@U(np.array([Q]))[:,0,:,None])[:,:,0]+(delta@mean[:,:,None])[:,:,0])/sd[:,None]
        ext=np.concatenate((delta,fourth[:,:,None]),axis=2);scalar=np.linalg.svd(ext,compute_uv=False)[:,0]
        norm=np.linalg.norm(self.DN-a[:,None]*self.DX,axis=1);tang=np.linalg.norm(self.DT-v[:,None]*self.DX/p[:,None],axis=1)
        err=Rotation.from_matrix(np.swapaxes(self.F0,1,2)@right).magnitude()
        return np.stack([norm/(Q*p)-d,tang/(Q*p)-d,err/(Q*p)-d,scalar/(Q*p)-d])
    def report(self,w):
        p,v,K,ell=self.data(w);g=self.gates(p,v,K);ids=g.argmax(axis=1)
        return dict(minimum_P=float(p.min()),maximum_abs_K=float(abs(K).max()),endpoint_p=float(p[-1]-self.p1),
             endpoint_v=float(v[-1]-self.v1),end_K=[float(K[0]-self.k0),float(K[-1]-self.k1)],max_ell=abs(ell).max(axis=1).tolist(),
             overshoots=g.max(axis=1).tolist(),sites=self.x[ids].tolist(),positive_samples=int((K>1e-10).sum()))
    def fit(self,o):
        A,c,E,t=self.affine();nw=len(self.knots);bounds=list(zip(self.lb,self.ub))
        def lp(aa,cc,bd,eq,goal):
            return linprog(np.r_[np.zeros(nw),1.],A_ub=np.column_stack((aa,-np.ones(len(cc)))),b_ub=-cc,
                A_eq=np.column_stack((eq,np.zeros(len(goal)))),b_eq=goal,bounds=bd+[(0,None)],method='highs')
        sol=lp(A,c,bounds,E,t)
        if not sol.success:return dict(status='bounded-physical-radius-lp-infeasible',message=sol.message),None
        w=sol.x[:nw];r0=self.report(w);log=[];trust=1.
        def merit(q):
            p,v,k,_=self.data(q)
            if min(p)<.07:return 100.+abs(p.min())
            return max(float((A@q+c).max()),float(self.gates(p,v,k).max()),0.)
        for it in range(o['new_steps']):
            p,v,K,ell=self.data(w);base=self.gates(p,v,K);f=merit(w)
            if f<1e-7:break
            jx=[];eps=1e-5;wh=self.H@w
            for j in range(nw):
                dp=self.dP[:,j];dv=self.dV[:,j];dk=(self.H[:,j]*np.prod(self.turn,axis=0)-K*dp)/p
                # Signs/centers of positive components are frozen locally, including exact n=0 stations.
                ka=K+eps*dk;kb=K-eps*dk;sg=K>1e-10
                ka=np.where((ka>1e-10)!=sg,K,ka);kb=np.where((kb>1e-10)!=sg,K,kb)
                jx.append((self.gates(p+eps*dp,v+eps*dv,ka)-self.gates(p-eps*dp,v-eps*dv,kb))/(2*eps))
            D=np.moveaxis(np.asarray(jx),0,-1).reshape(-1,nw)
            aa=np.vstack((A,D));cc=np.r_[A@w+c,base.ravel()]
            bd=list(zip(np.maximum(self.lb-w,-trust),np.minimum(self.ub-w,trust)))
            ss=lp(aa,cc,bd,E,t-E@w)
            if not ss.success:log.append(dict(iteration=it,error=ss.message));break
            trials=[(merit(w+f0*ss.x[:nw]),f0) for f0 in (1.,.65,.35,.15,.07)]
            value,fac=min(trials);log.append(dict(iteration=it,current=f,trial=value,amplitude=fac,trust=trust))
            if value<f-1e-8:w+=fac*ss.x[:nw];trust=min(3.,trust*1.3)
            else:
                trust*=.4
                if trust<.012:break
        return dict(status='constructed-one-radius',initial_slack=float(sol.x[-1]),initial=r0,final=self.report(w),log=log),w
