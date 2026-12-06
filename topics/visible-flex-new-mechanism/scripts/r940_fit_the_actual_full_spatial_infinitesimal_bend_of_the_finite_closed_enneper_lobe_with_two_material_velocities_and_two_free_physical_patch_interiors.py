"""Fit the material and normal-inclusive physical velocities of the finite closed radial-clock lobe."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from clock import RadialClockGraph
from ribbon import forms
from numpy.polynomial import Polynomial
MODES=4
CUT=Polynomial([0,0,0,64,-192,192,-64])
def periodic(u,m,d):
    k=np.arange(1,m+1);z=u[:,None]*k+d*np.pi/2
    return np.column_stack([np.ones(len(u)) if d==0 else 0*u,k**d*np.cos(z),k**d*np.sin(z)])
def product(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
def bump(s,l,w,j):
    t=(s-l)/w;p=CUT.deriv(j)(np.clip(t,0.,1.))/w**j
    return np.where((t>0)&(t<1),p,0)
class Fields:
    def __init__(self,w):
        self.w=w
        knots=np.unique(np.r_[w.X,w.X[:-1]+.5*w.W[1:]]);knots=np.r_[[0.]*5,knots,[knots[-1]]*5]
        self.rr=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5)
        self.inner=[]
        for i in range(1,6):
            for left,span in [(0,3*w.near[i]),(0,w.hr[i]),(.04*w.W[i],.24*w.W[i])]:
                self.inner.append((w.X[i-1]+left,span))
        self.physical=[]
        for i in (2,4):
            width=w.W[i]
            for start,length in ((.015,.97),(.025,.5),(.44,.53)):
                self.physical.append((w.X[i-1]+start*width,length*width))
        a,b,p=self.basis(w.X[:1],np.zeros(1),0,0)
        self.sizes=(a.shape[1],b.shape[1],p.shape[1])
    def basis(self,x,u,j,k):
        trig=periodic(u,MODES,k);smooth=product(self.rr(x,j),trig)
        local=np.column_stack([h*bump(x,l,h,j) for l,h in self.inner])
        aa=np.column_stack([smooth,product(local,trig)])
        physical=product(np.column_stack([bump(x,l,h,j) for l,h in self.physical]),trig)
        return aa,smooth,physical
    def split(self,c):
        a,b,k=self.sizes
        return c[:a],c[a:a+b],c[a+b:].reshape(k,3)
    def size(self):a,b,k=self.sizes;return a+b+3*k
    def functions(self,x,u,c,j=0,k=0):
        A,B,Q=self.basis(x,u,j,k);a,b,f=self.split(c)
        return A@a,B@b,Q@f

def curvature_matrix(y):
    T=y[:,1:3];G=T@T.swapaxes(1,2);ch=np.linalg.inv(np.linalg.cholesky(G))
    return ch,G
def design(f,x,u,y,ray):
    e,v=ray.T;T=e[:,None]*y[:,1]+v[:,None]*y[:,2]
    TS=e[:,None]*y[:,3]+v[:,None]*y[:,4];TU=e[:,None]*y[:,4]+v[:,None]*y[:,5]
    dot=lambda a,b:(a*b).sum(1)
    A,B,P=f.basis(x,u,0,0);ax,bx,px=f.basis(x,u,1,0);au,bu,pu=f.basis(x,u,0,1)
    j=lambda a,b:e[:,None]*a+v[:,None]*b
    da=2*(A*dot(T,TS)[:,None]+j(ax,au)*dot(T,y[:,1])[:,None])
    db=2*(B*dot(T,TU)[:,None]+j(bx,bu)*dot(T,y[:,2])[:,None])
    dp=(2*j(px,pu)[:,:,None]*T[:,None,:]).reshape(len(x),-1)
    return np.column_stack([da,db,dp]),2*dot(T,TU)
def strain_chunk(f,x,u,y,c):
    a,b,W=f.functions(x,u,c);as_,bs,Ws=f.functions(x,u,c,1,0);au,bu,Wu=f.functions(x,u,c,0,1)
    # An ambient rigid rotation cancels identically in the metric differential.
    Vs=(1+b)[:,None]*y[:,4]+a[:,None]*y[:,3]+as_[:,None]*y[:,1]+bs[:,None]*y[:,2]+Ws
    Vu=(1+b)[:,None]*y[:,5]+a[:,None]*y[:,4]+au[:,None]*y[:,1]+bu[:,None]*y[:,2]+Wu
    D=np.stack([Vs,Vu],axis=1)
    Z=y[:,1:3]@D.swapaxes(1,2);ch,g=curvature_matrix(y)
    E=ch@(Z+Z.swapaxes(1,2))@ch.swapaxes(1,2)
    vals,vec=np.linalg.eigh(E);rays=ch.swapaxes(1,2)@vec
    normal=forms(y)[1]
    return vals,rays,np.column_stack([a,b,np.linalg.norm(W,axis=1),(W*normal).sum(1)])
def read(f,layout,c):
    x,u,y=layout;parts=[]
    for i in range(0,len(x),800):
        sl=slice(i,i+800);parts.append(strain_chunk(f,x[sl],u[sl],y[sl],c))
    return tuple(np.concatenate([v[j] for v in parts]) for j in range(3))
def load_layout(w,src,label):
    allx=[];allu=[];ally=[]
    for i,index in enumerate((0,0,0,1,2),1):
        fn=next(src.rglob(f'new-clock-{i}-{index}-{label}.npz'))
        with np.load(fn) as b:
            allx.append(w.X[i-1]+b['x']);allu.append(b['u']);ally.append(b['actual'])
    return tuple(map(np.concatenate,[allx,allu,ally]))
def profile(f,layout,c):
    x,u,y=layout;v,ray,motion=read(f,layout,c);i,j=np.unravel_index(abs(v).argmax(),v.shape)
    return dict(norm=float(abs(v).max()),rms=float(np.sqrt(np.mean(v*v))),location=[float(x[i]),float(u[i])],
        actual_normal_speed=float(np.max(abs(motion[:,3]))),physical_change=float(motion[:,2].max()),
        radial_velocity=float(abs(motion[:,0]).max()),added_angular_velocity=float(abs(motion[:,1]).max()))
def solve(f,layouts,out,physical):
    x,u,y=layouts[0];a,b,p=f.sizes;n=f.size();zero=np.zeros(n);c=zero.copy()
    base=[profile(f,ly,zero) for ly in layouts]
    label='normal-and-material' if physical else 'material-only'
    # Seed the finite cone with real metric-normalized directions at every selected radial station.
    ids=np.arange(0,len(x),9);ch,_=curvature_matrix(y[ids]);Ar=[];br=[]
    for phi in (0,np.pi/4,np.pi/2,3*np.pi/4):
        ray=ch.swapaxes(1,2)@np.broadcast_to([np.cos(phi),np.sin(phi)],(len(ids),2))[:,:,None]
        J,r=design(f,x[ids],u[ids],y[ids],ray[:,:,0]);Ar.append(J);br.append(r)
    hist=[];previous=base[1]['norm'];best=zero.copy();best_score=previous
    for it in range(4):
        J=np.vstack(Ar);r=np.concatenate(br)
        # Epigraph for the two signs; scale each row without changing the physical residual.
        scale=np.maximum(1.,np.max(abs(J),axis=1)/20)
        top=csr_matrix(np.column_stack([J/scale[:,None],-1/scale]))
        bottom=csr_matrix(np.column_stack([-J/scale[:,None],-1/scale]))
        from scipy.sparse import vstack
        bounds=[(-1.1,1.1)]*a+[(-1.1,1.1)]*b+[(-.55,.55) if physical else (0,0)]*(3*p)+[(0.,None)]
        res=linprog(np.r_[np.zeros(n),1.],A_ub=vstack([top,bottom]),b_ub=np.r_[-r/scale,r/scale],bounds=bounds,
                    method='highs',options={'time_limit':230,'primal_feasibility_tolerance':1e-8})
        if not res.success:hist.append(dict(status=int(res.status),message=res.message));break
        c=res.x[:-1];obs=[profile(f,ly,c) for ly in layouts]
        hist.append(dict(rows=2*len(r),minimax=float(res.fun),actual=obs))
        if max(s['norm'] for s in obs)<best_score:best=c.copy();best_score=max(s['norm'] for s in obs)
        print('INFINITESIMAL_BOTH_LAYOUTS',label,it,json.dumps(hist[-1]),flush=True)
        # Add the truly active directions from each of the two layouts. Both labels remain exact material samples.
        for ly in layouts:
            xx,uu,yy=ly;v,rays,_=read(f,ly,c);i,j=np.unravel_index(np.argsort(abs(v).ravel())[-160:],v.shape)
            M,r=design(f,xx[i],uu[i],yy[i],rays[i,:,j]);Ar.append(M);br.append(r)
    output={}
    for i,ly in enumerate(layouts):
        v,r,m=read(f,ly,best)
        output[f'layout{i}_x']=ly[0];output[f'layout{i}_u']=ly[1];output[f'layout{i}_strain']=v
        output[f'layout{i}_directions']=r;output[f'layout{i}_physical_and_material_velocity']=m
    np.savez_compressed(out/(label+'.npz'),coefficients=best,**output)
    rec=dict(type=label,initial=base,history=hist,retained=[profile(f,l,best) for l in layouts])
    (out/(label+'.json')).write_text(json.dumps(rec,allow_nan=False))
    return rec
def main(config,src,out,mode):
    out.mkdir(exist_ok=True,parents=True);w=RadialClockGraph(json.loads(config.read_text()));f=Fields(w)
    first=load_layout(w,src,'work');held=load_layout(w,src,'independent')
    # Independent layouts keep full wings, all original physical junctions and both one-sided traces.
    counts=[len(first[0]),len(held[0])]
    print('TRUE_INITIAL_SHOULDER',counts,f.sizes,flush=True)
    solve(f,[first,held],out,mode=='space')
if __name__=='__main__':main(*map(Path,sys.argv[1:4]),sys.argv[4])
