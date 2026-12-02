"""Actual material-time position solve after adding the unique nonlinear full-phase cuff traces."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator,lsmr
from accurate_shell import AccurateShell
from cuff_velocity_traces import Trace
from finite_cuff_phase import PhaseSource
from lifted_velocity import lift
from moving_g0_probe import PhaseGrid
from window_fixed_fit import angular

class CachedSource(PhaseSource):
    def __init__(self,tr,h):
        super().__init__(tr,h);self.cache={}
    def values(self,side,u):
        key=(side,u.tobytes())
        if key not in self.cache:self.cache[key]=super().values(side,u)
        return self.cache[key]

class Grid(PhaseGrid):
    def __init__(self,f,y,u,s,spans,modes,src,widths):
        super().__init__(f,y,u,s,spans,modes)
        self.knots=np.r_[np.zeros(8),np.arange(1,spans)/spans,np.ones(8)]
        sp=BSpline(self.knots,np.eye(len(self.knots)-8),7)
        self.B=[sp(y,nu=d)[:,5:-5] for d in range(3)];self.shape=(2,self.B[0].shape[1],len(self.desc))
        self.mask=np.ones(self.shape,dtype=bool)
        for j,(_,c,_) in enumerate(self.desc):
            if c==2:self.mask[:,[0,-1],j]=False
        for b,v in zip(self.base,lift(src,y,u,widths)):b+=v

def project(raw,g,sources,widths):
    prev=raw['coeff'];kn=np.r_[np.zeros(6),np.arange(1,48)/48,np.ones(6)]
    y=np.unique(np.r_[np.linspace(0,1,257),np.geomspace(1e-5,.07,31),1-np.geomspace(1e-5,.07,31)])
    u=2*np.pi*np.arange(96)/96;desc,ang=angular(u,8);_,new=angular(u,int(max(m for m,_,_ in g.desc)//3))
    W=new[0].transpose(0,2,1).reshape(-1,len(g.desc));B=BSpline(g.knots,np.eye(len(g.knots)-8),7)(y)[:,5:-5];out=[]
    for s in (.5,1.):
        t=(2*s*(1-s)*prev[0]+s*s*prev[1]);v=BSpline(kn,np.pad(t,((3,3),(0,0))),5)(y)
        X=np.einsum('yk,ukc->yuc',v,ang[0],optimize=True)-lift(sources[s],y,u,widths)[0]
        A=np.linalg.lstsq(W,X.reshape(len(y),-1).T,rcond=None)[0].T;c=np.zeros(g.shape[1:])
        for j in range(c.shape[1]):
            m=g.mask[0,:,j];c[m,j]=np.linalg.lstsq(B[:,m],A[:,j],rcond=1e-12)[0]
        out.append(c)
    return np.stack((2*out[0]-.5*out[1],out[1]))

def run(a):
    f=AccurateShell(a.source,a.parent);tr=Trace(f,a.trace_order);widths=(a.inner,a.outer)
    rules=[(21,39,.37,.19,[0.,.25,.5,.75,1.]),(35,54,.53,.37,[.125,.375,.625,.875,1.])]
    if a.fine:rules.append((65,87,.41,.59,[.0625,.1875,.3125,.4375,.5625,.6875,.8125,.9375]))
    all_s=sorted({s for *_,ss in rules for s in ss});sources={s:CachedSource(tr,s*np.pi/3) for s in all_s}
    grids=[]
    for ny,nu,sy,su,ss in rules:
        z=np.array([.05,.17,.3,.43,.57,.686,.79,.90,1.])
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.,z*widths[0],1-z*widths[1]])
        u=(np.arange(nu)+su)*2*np.pi/nu
        for s in ss:
            if s:grids.append(Grid(f,y,u,s,a.spans,a.modes,sources[s],widths))
    gs=grids[0];mask=gs.mask;shape=gs.shape
    if a.parent_lifted:
        z=np.load(a.parent_lifted);assert np.array_equal(z['knots'],gs.knots) and np.array_equal(z['widths'],widths)
        c=z['coeff'].copy()
    else:c=project(np.load(a.initial),gs,sources,widths)
    def obs(c):
        o=[g.state(c,True)[-1] for g in grids];return o,max(v['peak'] for v in o),max(v['focal'] for v in o),max(v['gauss'] for v in o)
    o,peak,k0,kg0=obs(c)
    print('origin',shape,int(mask.sum()),'widths',widths,'peak/focal/gauss',peak,k0,kg0,'phases',[v['peak'] for v in o],flush=True)
    d=np.zeros(shape)
    for g in grids:
        w0=(g.A[0]**2).mean((0,2));w1=(g.A[1]**2).mean((0,2));t=(g.B[1]**2*(g.beta*g.beta).mean(1)[:,None]).mean(0)[:,None]*w0
        t+=(g.B[0]**2*((g.gamma*g.gamma)+(g.alpha*g.beta)**2).mean(1)[:,None]).mean(0)[:,None]*w1
        d+=g.time[:,None,None]**2*t/len(grids)
    scale=1/np.sqrt(np.maximum(d,1e-9))
    def piece(z):x=np.zeros(shape);x[mask]=z*scale[mask];return x
    for step in range(a.steps):
        st=[g.state(c) for g in grids];ww=[np.sqrt((1+(s[3]/(.25*peak))**2)/(s[3].size*len(st)))[:,:,None] for s in st]
        ns=[s[0].size for s in st]
        def mv(x):
            z=piece(x);return np.concatenate([(g.forward(z,s[1],s[2])*w).ravel() for g,s,w in zip(grids,st,ww)])
        def rmv(x):
            z=np.zeros(shape);i=0
            for g,s,w,n in zip(grids,st,ww,ns):
                z+=g.reverse(x[i:i+n].reshape(s[0].shape)*w,s[1],s[2]);i+=n
            return (z*scale)[mask]
        op=LinearOperator((sum(ns),int(mask.sum())),matvec=mv,rmatvec=rmv,dtype=float)
        fit=lsmr(op,-np.concatenate([(s[0]*w).ravel() for s,w in zip(st,ww)]),damp=a.ridge,maxiter=a.iterations,atol=1e-7,btol=1e-7)
        dx=piece(fit[0]);ok=False
        for alpha in 2.**(-np.arange(13)):
            q=c+alpha*dx;o,p,k,kg=obs(q)
            if p<peak and k<=max(7.8,1.005*k0) and kg<=1.1*kg0:
                c=q;peak=p;ok=True
                np.savez(a.output,coeff=c,knots=gs.knots,desc=gs.desc,widths=widths,trace_order=a.trace_order)
                print('accepted',step+1,alpha,fit[2],p,k,kg,'sha',hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),'peaks',[v['peak'] for v in o],flush=True);break
        if not ok:print('unaccepted',step+1,p,k,kg,flush=True);break
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--initial',type=Path,default='moving01.npz');p.add_argument('--parent-lifted',type=Path);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--spans',type=int,default=48);p.add_argument('--modes',type=int,default=8);p.add_argument('--trace-order',type=int,default=1536)
    p.add_argument('--inner',type=float,default=.025);p.add_argument('--outer',type=float,default=.012)
    p.add_argument('--steps',type=int,default=3);p.add_argument('--iterations',type=int,default=70);p.add_argument('--ridge',type=float,default=.009);p.add_argument('--fine',action='store_true')
    run(p.parse_args())
