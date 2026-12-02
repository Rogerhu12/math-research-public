"""Evaluate one complete, genuinely angle-dependent frozen metric through the actual phase."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from window_fixed_fit import angular
from phase_kinematics import FrozenShell,spin
from reference_audit import dot

class PhaseGrid:
    def __init__(self,f,y,u,s,spans=48,modes=8):
        self.y,self.u,self.s=y,u,s;self.time=np.array([2*s*(1-s),s*s])
        knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
        spline=BSpline(knots,np.eye(len(knots)-6),5);self.B=[spline(y,nu=d)[:,3:-3] for d in range(3)]
        self.desc,self.A=angular(u,modes);self.shape=(2,self.B[0].shape[1],len(self.desc))
        self.base=[np.empty((len(y),len(u),3)) for _ in range(6)]
        self.alpha=np.empty((len(y),len(u)));self.beta=self.alpha.copy();self.gamma=self.alpha.copy()
        self.E=self.alpha.copy();self.F=self.alpha.copy();self.G=self.alpha.copy();self.K0=self.alpha.copy();self.H0=self.alpha.copy();self.inverse=0.
        for i,v in enumerate(y):
            ring=f.ring(float(v));init=f.physical(float(v),u);jets,e=f.material_jets(float(v),u,s*np.pi/3,ring)
            self.inverse=max(self.inverse,e)
            for a,b in zip(self.base,jets):a[i]=b
            E,F,G=dot(init[1],init[1]),dot(init[1],init[2]),dot(init[2],init[2])
            self.E[i],self.F[i],self.G[i]=E,F,G
            nn=np.cross(init[1],init[2]);det=dot(nn,nn);nn/=np.sqrt(det)[:,None]
            aa,bb,cc=[dot(nn,q) for q in init[3:6]]
            self.K0[i]=(aa*cc-bb*bb)/det;self.H0[i]=(aa*G-2*bb*F+cc*E)/(2*det)
            self.alpha[i]=F/G;self.beta[i]=1/np.sqrt(E-F*F/G);self.gamma[i]=1/np.sqrt(G)
    def corr(self,c,dy,du):
        return np.einsum('yk,ukc->yuc',self.B[dy]@c,self.A[du],optimize=True)
    def coordinates(self,dy,du):
        p=(dy-du*self.alpha[:,:,None])*self.beta[:,:,None];q=du*self.gamma[:,:,None]
        return p,q
    def state(self,c,second=False):
        z=self.time@c.reshape(2,-1);z=z.reshape(self.shape[1:])
        v=self.base[1]+self.corr(z,1,0);w=self.base[2]+self.corr(z,0,1);p,q=self.coordinates(v,w)
        sa=dot(p,p)-1;sb=dot(p,q);sc=dot(q,q)-1;norm=abs(sa+sc)/2+np.hypot((sa-sc)/2,sb)
        r=np.stack((sa,np.sqrt(2)*sb,sc),axis=-1)
        o=dict(phase=float(self.s),peak=float(norm.max()),rms=float(np.sqrt(np.mean(r*r))),inverse=self.inverse)
        if second:
            a,b,cc=[self.base[k]+self.corr(z,j,i) for k,(j,i) in zip((3,4,5),((2,0),(1,1),(0,2)))]
            n=np.cross(v,w);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
            E,F,G=dot(v,v),dot(v,w),dot(w,w);A,B,C=dot(n,a),dot(n,b),dot(n,cc)
            K=(A*C-B*B)/det;H=(A*G-2*B*F+C*E)/(2*det)
            gap=np.sqrt(np.maximum(0,H*H-K));pos=self.K0>1e-5
            o.update(focal=float(np.max(abs(H)+gap)),area=float(np.sqrt(det).min()),
                     gauss=float(np.max(abs(K-self.K0))),pos_wrong=int(np.sum(pos&(gap-np.sign(self.H0)*H>1e-5))),
                     positive_points=int(pos.sum()),
                     F0rel=float(np.max(abs(self.F)/np.sqrt(self.E*self.G))),
                     circ_E0_rel=float(np.max(np.ptp(self.E,axis=1)/self.E.mean(1))))
        return r,p,q,norm,o
    def forward(self,c,P,Q):
        z=(self.time@c.reshape(2,-1)).reshape(self.shape[1:])
        p,q=self.coordinates(self.corr(z,1,0),self.corr(z,0,1))
        return np.stack((2*dot(P,p),np.sqrt(2)*(dot(Q,p)+dot(P,q)),2*dot(Q,q)),axis=-1)
    def reverse(self,r,P,Q):
        p=2*r[:,:,0,None]*P+np.sqrt(2)*r[:,:,1,None]*Q;q=np.sqrt(2)*r[:,:,1,None]*P+2*r[:,:,2,None]*Q
        v=p*self.beta[:,:,None];w=q*self.gamma[:,:,None]-v*self.alpha[:,:,None]
        g=self.B[1].T@np.einsum('yuc,ukc->yk',v,self.A[0],optimize=True)+self.B[0].T@np.einsum('yuc,ukc->yk',w,self.A[1],optimize=True)
        return self.time[:,None,None]*g

def run(a):
    f=FrozenShell(a.source,a.parent,a.order);y=np.unique(np.r_[0.,(np.arange(a.ny)+.37)/a.ny,.4,.5,1.]);u=(np.arange(a.nu)+.19)*2*np.pi/a.nu
    for s in a.phases:
        grid=PhaseGrid(f,y,u,s);x=np.zeros(grid.shape);r,P,Q,norm,o=grid.state(x,True)
        rng=np.random.default_rng(933);dy=rng.normal(size=grid.shape);dy/=np.linalg.norm(dy);w=rng.normal(size=r.shape);w/=np.linalg.norm(w)
        if s:
            J=grid.forward(dy,P,Q);delta=1e-7
            fd=(grid.state(x+delta*dy)[0]-grid.state(x-delta*dy)[0])/(2*delta)
            o.update(jvp=float(np.linalg.norm(fd-J)/np.linalg.norm(J)),
                    adjoint=float(abs((J*w).sum()-(dy*grid.reverse(w,P,Q)).sum())/max(abs((J*w).sum()),1e-20)))
        print(json.dumps(o),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--order',type=int,default=768);p.add_argument('--ny',type=int,default=21);p.add_argument('--nu',type=int,default=39)
    p.add_argument('--phases',nargs='+',type=float,default=[0,.25,.5,.75,1]);run(p.parse_args())
