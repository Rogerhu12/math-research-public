"""Full true-cuff velocity trace lift with nested seventh-degree free physical splines."""
import argparse,hashlib,json
import math
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator,lsmr
from accurate_shell import AccurateShell
from cuff_velocity_traces import Trace
from initial_velocity import VelocityGrid
from window_fixed_fit import angular

def envelope(t,width,k):
    z=(t/width-.30)/.70;p=Polynomial([1,0,0,0,-35,84,-70,20])
    on=(z>0)&(z<1);chi=np.where(z<=0,1.,0.);c1=np.zeros_like(t);c2=c1.copy()
    chi[on]=p(z[on]);c1[on]=p.deriv()(z[on])/(.70*width);c2[on]=p.deriv(2)(z[on])/(.70*width)**2
    n=math.factorial(k);q=t**k/n;q1=k*t**(k-1)/n;q2=k*(k-1)*t**(k-2)/n
    return [q*chi,q1*chi+q*c1,q2*chi+2*q1*c1+q*c2]

def lift(tr,y,u,widths):
    result=[np.zeros((len(y),len(u),3)) for _ in range(6)]
    for side,ww in enumerate(widths):
        t=y if not side else 1-y;sg=1-2*side
        src=[tr.eval(side,u,d) for d in range(3)];ws=[envelope(t,ww,k) for k in (3,4,5)]
        for row,(dy,du) in zip(result,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            for j in range(3):row+=sg**dy*ws[j][dy][:,None,None]*src[du][None,:,j,:]
    return result

class LiftedGrid(VelocityGrid):
    def __init__(self,f,y,u,spans,modes,tr,widths):
        super().__init__(f,y,u,spans,modes);self.original_force=self.force.copy()
        self.knots=np.r_[np.zeros(8),np.arange(1,spans)/spans,np.ones(8)]
        sp=BSpline(self.knots,np.eye(len(self.knots)-8),7)
        self.B=[sp(y,nu=i)[:,5:-5] for i in range(3)];self.shape=(2,self.B[0].shape[1],len(self.desc))
        self.mask=np.ones(self.shape[1:],dtype=bool);vert=np.array([c==2 for _,c,_ in self.desc])
        self.mask[[0,-1]]=~vert
        self.lift=lift(tr,y,u,widths)
        self.force=self.original_force+self.variation(self.lift[1],self.lift[2])
    def observe(self,c):
        r=self.force+self.jvp(c);a,b,d=np.moveaxis(r,-1,0);norm=abs(a+d)/2+np.hypot((a-d)/2,b/np.sqrt(2))
        ij=np.unravel_index(norm.argmax(),norm.shape);values=[]
        for k,(dy,du) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            v=self.lift[k]+self.corr(c,dy,du);values.append(float(np.max(np.linalg.norm(v,axis=2))))
        return dict(peak=float(norm[ij]),rms=float(np.sqrt(np.mean(r*r))),where=[float(self.y[ij[0]]),float(self.u[ij[1]])],
                    C0=values[0],C1=max(values[1:3]),C2=max(values[3:]),ends=float(max(norm[0].max(),norm[-1].max())))

def project(raw,g,tr,widths):
    # Match the previous velocity in ordinary native-amplitude L2; endpoint higher jets are imposed exactly.
    y=np.unique(np.r_[np.linspace(0,1,385),np.geomspace(1e-6,.1,32),1-np.geomspace(1e-6,.1,32)])
    u=2*np.pi*np.arange(144)/144;desc,wa=angular(u,int(raw['desc'][:,0].max()//3));assert np.array_equal(raw['desc'],desc)
    co=BSpline(raw['knots'],np.pad(raw['coeff'],((3,3),(0,0))),5)(y)
    old=np.einsum('yk,ukc->yuc',co,wa[0],optimize=True)
    target=(old-lift(tr,y,u,widths)[0]).reshape(len(y),-1);ang=angular(u,int(max(m for m,_,_ in g.desc)//3))[1][0]
    W=ang.transpose(0,2,1).reshape(-1,len(g.desc));a=np.linalg.lstsq(W,target.T,rcond=None)[0].T
    B=BSpline(g.knots,np.eye(len(g.knots)-8),7)(y)[:,5:-5];c=np.zeros(g.shape[1:])
    for j in range(c.shape[1]):
        mask=g.mask[:,j];c[mask,j]=np.linalg.lstsq(B[:,mask],a[:,j],rcond=1e-12)[0]
    return c

def run(a):
    f=AccurateShell(a.source,a.parent,768);tr=Trace(f,a.trace_order)
    rules=[(53,57,.37,.19),(71,66,.61,.29),(93,81,.43,.71)]
    grids=[];widths=(a.inner,a.outer)
    for ny,nu,sy,su in rules:
        tails=np.geomspace(1e-5,.099,18)+(sy-.37)*3e-6
        yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.,tails,1-tails]);uu=(np.arange(nu)+su)*2*np.pi/nu
        grids.append(LiftedGrid(f,yy,uu,a.spans,a.modes,tr,widths))
    train=grids[:2];g=train[0];shape=g.shape[1:];mask=g.mask
    x=project(np.load(a.initial),g,tr,widths) if a.initial else np.zeros(shape)
    def observe(c):return [g.observe(c) for g in grids]
    print('origin',shape,int(mask.sum()),'widths',widths,'observations',json.dumps(observe(x)),flush=True)
    diag=np.zeros(shape)
    for h in train:
        w0=(h.A[0]**2).mean((0,2));w1=(h.A[1]**2).mean((0,2))
        diag+=((h.B[1]**2*(h.beta**2).mean(1)[:,None]).mean(0)[:,None]*w0+
              (h.B[0]**2*(h.gamma**2+(h.alpha*h.beta)**2).mean(1)[:,None]).mean(0)[:,None]*w1)/len(train)
    scale=1/np.sqrt(np.maximum(diag,1e-9));number=int(mask.sum())
    for it in range(a.passes):
        base=[g.force+g.jvp(x) for g in train];old=max(q['peak'] for q in observe(x)[:2]);ww=[];ns=[]
        for rr in base:
            s,b,v=np.moveaxis(rr,-1,0);n=abs(s+v)/2+np.hypot((s-v)/2,b/np.sqrt(2));ww.append(np.sqrt((1+(n/(.30*old))**2)/(len(train)*n.size))[:,:,None]);ns.append(rr.size)
        def piece(z):
            v=np.zeros(shape);v[mask]=z*scale[mask];return v
        def fw(z):return np.concatenate([(g.jvp(piece(z))*w).ravel() for g,w in zip(train,ww)])
        def bw(z):
            v=np.zeros(shape);i=0
            for g,r,w,n in zip(train,base,ww,ns):v+=g.adjoint(z[i:i+n].reshape(r.shape)*w);i+=n
            return (v*scale)[mask]
        op=LinearOperator((sum(ns),number),matvec=fw,rmatvec=bw,dtype=float)
        fit=lsmr(op,-np.concatenate([(r*w).ravel() for r,w in zip(base,ww)]),damp=a.ridge,atol=1e-8,btol=1e-8,maxiter=a.iterations)
        dx=piece(fit[0])
        for t in 2.**(-np.arange(10)):
            trial=x+t*dx;rows=observe(trial)
            if max(q['peak'] for q in rows[:2])<old:
                x=trial;print('accept',it+1,t,fit[2],hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),json.dumps(rows),flush=True);break
        else:print('unaccepted',it+1,flush=True);break
        np.savez(a.output,coeff=x,knots=g.knots,desc=g.desc,widths=np.asarray(widths),trace_order=a.trace_order,degree=7)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--initial',type=Path);p.add_argument('--output',type=Path,default='velocity-lifted.npz');p.add_argument('--spans',type=int,default=48)
    p.add_argument('--modes',type=int,default=8);p.add_argument('--trace-order',type=int,default=1536)
    p.add_argument('--inner',type=float,default=.05);p.add_argument('--outer',type=float,default=.035);p.add_argument('--ridge',type=float,default=.003)
    p.add_argument('--iterations',type=int,default=100);p.add_argument('--passes',type=int,default=3);run(p.parse_args())
