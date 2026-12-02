"""Fit an actual whole space-time bridge between the two fixed-g0 Cauchy bands."""
import argparse
import math
import hashlib
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator,lsmr
from two_primary_cuffs import Family
from two_primary_splice import SavedPosition,CauchyMap
from two_primary_time import Nodes,splines
from two_primary_fine import curved

class BandNodes(Nodes):
    def __init__(self,carrier,t,y,u,spans,modes,ts):
        super().__init__(carrier,t,y,u,spans,modes,ts)
        start,end=11/32,59/64
        local=(y-start)/(end-start)
        self.B=splines(np.clip(local,0,1),spans,5,3,3)
        for d in range(3):
            self.B[d]/=(end-start)**d
            self.B[d][(local<=0)|(local>=1)]=0.

def load_carrier(raw,old,bands):
    f=CauchyMap.__new__(CauchyMap);f.raw=raw;f.old=old;f.modes=bands['modes']
    f.yknots=[bands['yt'+str(i)] for i in range(2)]
    f.time=[BSpline(bands['tt'+str(i)],bands['coeff'+str(i)],3) for i in range(2)]
    return f

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--parent',required=True);p.add_argument('--bands',required=True);p.add_argument('--output',required=True)
    p.add_argument('--spans',type=int,default=40);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--time',type=int,default=12);p.add_argument('--steps',type=int,default=14)
    p.add_argument('--lsmr',type=int,default=140)
    a=p.parse_args()
    carrier=load_carrier(Family(),SavedPosition(np.load(a.parent)),np.load(a.bands))
    grids=[]
    for ny,nu,nt,sh in ((67,29,13,.37),(101,37,17,.61),(137,47,21,.233),(149,49,26,.797)):
        t=np.unique(np.r_[0.,(np.arange(nt)+sh)/nt,.125,.25,.5,.75,1.])
        y=np.unique(np.r_[0.,(np.arange(ny)+sh)/ny,11/32,15/32,13/16,59/64,1.])
        u=2*np.pi/3*(np.arange(nu)+sh)/nu
        grids.append(BandNodes(carrier,t,y,u,a.spans,a.modes,a.time))
    shape=grids[0].shape;c=np.zeros(shape)
    def audit(x):
        lines=[]
        for n in grids:
            e=n.state(x)[3];ii=np.unravel_index(e.argmax(),e.shape)
            lines.append((float(e[ii]),*n.geometry(x),float(e[:,n.y<=11/32].max()),float(e[:,n.y>=59/64].max()),float(n.t[ii[0]]),float(n.y[ii[1]]),float(n.u[ii[2]])))
        return lines,max(v[0] for v in lines),max(v[1] for v in lines)
    lines,g,k=audit(c)
    for step in range(a.steps+1):
        sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()
        print('complete space-time bridge',step,c.size,sha,lines,flush=True)
        if step==a.steps:break
        ops=[]
        for n in [grids[step%2],grids[2+step%2]]:
            A,b=n.jac(c);ops.append((A,b,1/math.sqrt(len(b))))
        for n in grids:
            A,b,_=curved(n,c,7.40,100)
            if len(b):ops.append((A,b,.016/math.sqrt(len(b))))
        sizes=[len(b) for A,b,s in ops];split=np.cumsum(sizes)[:-1]
        def mv(v):return np.concatenate([s*(A@v) for A,b,s in ops])
        def rm(v):
            out=np.zeros(c.size)
            for vj,(A,b,s) in zip(np.split(v,split),ops):out+=s*(A.rmatvec(vj) if isinstance(A,LinearOperator) else A.T@vj)
            return out
        J=LinearOperator((sum(sizes),c.size),matvec=mv,rmatvec=rm,dtype=float)
        b=np.concatenate([s*b for A,b,s in ops])
        done=False
        for damp in (.002,.015,.06):
            dx=lsmr(J,-b,damp=damp,atol=2e-7,btol=2e-7,maxiter=a.lsmr)[0].reshape(shape)
            for h in (1,.5,.25,.125,.0625,.03125,.015625,.0078125):
                obs,ng,nk=audit(c+h*dx)
                if ng<g*(1-1e-7) and nk<=max(7.52,k+.0001):
                    c+=h*dx;lines,g,k=obs,ng,nk;done=True
                    print('physical bridge accepted',h,damp,flush=True);break
            if done:break
        if not done:
            print('no tested bridge update',flush=True);break
    np.savez(a.output,coeff=c,spans=a.spans,modes=a.modes,time=a.time)
if __name__=='__main__':main()
