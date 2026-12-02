"""Forced first variation at the exact initial embedding of the full nonradial metric."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from phase_kinematics import FrozenShell
from moving_g0_probe import PhaseGrid
from reference_audit import rot,dot

class VelocityGrid(PhaseGrid):
    def __init__(self,f,y,u,spans,modes):
        super().__init__(f,y,u,0.,spans,modes);x,v,w,a,b,c=self.base
        grads=[]
        for n,q in enumerate(y):
            U,Uu,Uy,Uyy,Uyu,Uuu=f.ring(float(q)).evaluate(u);L=1/Uu
            Ly=-Uyu/Uu**2;Lu=-Uuu/Uu**2
            grads.append((b[n]*L[:,None]+w[n]*Ly[:,None]-rot(v[n]),c[n]*L[:,None]+w[n]*Lu[:,None]-rot(w[n])))
        dy,du=(np.stack([g[k] for g in grads]) for k in (0,1))
        self.P,self.Q=self.coordinates(v,w);self.force=self.variation(dy,du)
    def variation(self,v,w):
        p,q=self.coordinates(v,w)
        return np.stack((2*dot(self.P,p),np.sqrt(2)*(dot(self.Q,p)+dot(self.P,q)),2*dot(self.Q,q)),axis=-1)
    def jvp(self,c):return self.variation(self.corr(c,1,0),self.corr(c,0,1))
    def adjoint(self,r):
        p=2*r[:,:,0,None]*self.P+np.sqrt(2)*r[:,:,1,None]*self.Q
        q=np.sqrt(2)*r[:,:,1,None]*self.P+2*r[:,:,2,None]*self.Q
        v=p*self.beta[:,:,None];w=q*self.gamma[:,:,None]-v*self.alpha[:,:,None]
        return self.B[1].T@np.einsum('yuc,ukc->yk',v,self.A[0],optimize=True)+self.B[0].T@np.einsum('yuc,ukc->yk',w,self.A[1],optimize=True)
    def observe(self,x):
        r=self.force+self.jvp(x);a,b,c=np.moveaxis(r,-1,0);norm=abs(a+c)/2+np.hypot((a-c)/2,b/np.sqrt(2))
        im=np.unravel_index(norm.argmax(),norm.shape)
        return dict(peak=float(norm[im]),where=[float(self.y[im[0]]),float(self.u[im[1]])],
                    rms=float(np.sqrt(np.mean(r*r))),c0=float(np.max(np.linalg.norm(self.corr(x,0,0),axis=2))),
                    c1=float(max(np.max(np.linalg.norm(self.corr(x,1,0),axis=2)),np.max(np.linalg.norm(self.corr(x,0,1),axis=2)))),
                    c2=float(max(np.max(np.linalg.norm(self.corr(x,a,b),axis=2)) for a,b in ((2,0),(1,1),(0,2)))))
def run(a,factory=FrozenShell):
    f=factory(a.source,a.parent,a.order)
    rules=[(53,57,.37,.19),(71,66,.61,.29),(93,81,.43,.71)]
    grids=[]
    for ny,nu,sy,su in rules:
        yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.]);uu=(np.arange(nu)+su)*2*np.pi/nu
        grids.append(VelocityGrid(f,yy,uu,a.spans,a.modes))
    train=grids[:2];shape=grids[0].shape[1:];x=np.zeros(shape)
    if a.initial:
        raw=np.load(a.initial)
        from window_fixed_stream import embed
        knots=np.r_[np.zeros(6),np.arange(1,a.spans)/a.spans,np.ones(6)]
        x,_=embed(a.initial,knots,a.modes)
    initial=[g.observe(x) for g in grids]
    print('initial',shape,json.dumps(initial),flush=True)
    diag=np.zeros(shape)
    for g in train:
        w0=(g.A[0]**2).mean((0,2));w1=(g.A[1]**2).mean((0,2))
        diag+=((g.B[1]**2*(g.beta**2).mean(1)[:,None]).mean(0)[:,None]*w0
          +(g.B[0]**2*(g.gamma**2+(g.alpha*g.beta)**2).mean(1)[:,None]).mean(0)[:,None]*w1)/len(train)
    scale=1/np.sqrt(np.maximum(diag,1e-8))
    for step in range(a.passes):
        base=[g.force+g.jvp(x) for g in train];old=max(g.observe(x)['peak'] for g in train)
        weights=[];nrows=[]
        for r in base:
            a0,b,c=np.moveaxis(r,-1,0);norm=abs(a0+c)/2+np.hypot((a0-c)/2,b/np.sqrt(2))
            weights.append(np.sqrt((1+(norm/(.4*old))**2)/(len(train)*norm.size))[:,:,None]);nrows.append(r.size)
        def mv(v):
            z=v.reshape(shape)*scale
            return np.concatenate([(g.jvp(z)*w).ravel() for g,w in zip(train,weights)])
        def rmv(v):
            out=np.zeros(shape);i=0
            for g,w,n,r in zip(train,weights,nrows,base):out+=g.adjoint(v[i:i+n].reshape(r.shape)*w);i+=n
            return (out*scale).ravel()
        op=LinearOperator((sum(nrows),x.size),matvec=mv,rmatvec=rmv,dtype=float)
        rhs=-np.concatenate([(r*w).ravel() for r,w in zip(base,weights)])
        fit=lsmr(op,rhs,damp=a.ridge,atol=1e-8,btol=1e-8,maxiter=a.iterations)
        direction=fit[0].reshape(shape)*scale
        for t in 2.**(-np.arange(10)):
            z=x+t*direction;rows=[g.observe(z) for g in grids]
            if max(r['peak'] for r in rows[:2])<old:
                x=z;print('accepted',step+1,float(t),fit[2],hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),json.dumps(rows),flush=True);break
        else:print('unaccepted',step+1,flush=True);break
    knots=np.r_[np.zeros(6),np.arange(1,a.spans)/a.spans,np.ones(6)]
    np.savez(a.output,coeff=x,knots=knots,desc=np.asarray(grids[0].desc),reference_order=a.order)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--parent',type=Path,required=True);a.add_argument('--order',type=int,default=768)
    a.add_argument('--spans',type=int,default=24);a.add_argument('--modes',type=int,default=5);a.add_argument('--output',type=Path,default='velocity24.npz');a.add_argument('--initial',type=Path)
    a.add_argument('--iterations',type=int,default=70);a.add_argument('--passes',type=int,default=2);a.add_argument('--ridge',type=float,default=.003);run(a.parse_args())
