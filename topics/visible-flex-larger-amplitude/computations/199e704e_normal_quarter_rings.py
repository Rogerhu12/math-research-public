"""Build physical closed circles at every radial slice of a fixed-profile mixed GC field."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import PPoly,CubicSpline
from scipy.integrate import cumulative_simpson

import importlib
from scipy.interpolate import BSpline,BPoly
from c9e73f4a_native_cartesian import Frame
gc=importlib.import_module('199e704e_normal_gc_bvp')
rc=importlib.import_module('199e704e_normal_curvature_retune')

def install(path,scale):
    data=np.load(path,allow_pickle=False)
    extra=BSpline(data['knots'],data['c']*scale,3,extrapolate=False)
    edges=np.asarray([float(x) for x in rc.EDGES])
    old=BSpline(np.r_[[edges[0]]*3,edges,[edges[-1]]*3],np.asarray(rc.COEFF)/1.e10,3,extrapolate=False)
    token=dict(parent=rc.KEY,knots=[float(x).hex() for x in extra.t],coefficients=[float(x).hex() for x in extra.c])
    key=hashlib.sha256((json.dumps(token,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()
    class Shoulder(gc.GC):
        target_key=key
        extra_knots=np.unique(extra.t)
        def profile(self,v):
            A,r,Av,p,K=super().profile(v);r=r.copy();p=p.copy();K=K.copy();v=np.atleast_1d(v)
            for spline in (old,extra):
                ix=(v>=spline.t[3])&(v<=spline.t[-4])
                if ix.any():
                    w=v[ix];a=A[ix];orig=r[ix].copy()
                    z,d,dd=[spline(w,i) for i in range(3)]
                    r[ix]+=z;p[ix]-=d/a
                    K[ix]=(K[ix]*orig-dd/a**2+d*Av[ix]/a**3)/r[ix]
            return A,r,Av,p,K
    return Shoulder

def audit(d,g,nq,off,frac):
 v=d['knots'];coeff=d['jet_coefficients'];ng=2*(coeff.shape[2]-1);ks=np.arange(ng//2+1)
 bp=BPoly.from_derivatives(v,[[*row] for row in coeff]);p=2*np.pi*(np.arange(nq)+off)/nq
 e=np.exp(1j*ks[:,None]*p);e[1:-1]*=2
 def ang(z,j):return np.einsum('...kc,kp,k->...pc',z,e,(1j*ks)**j,optimize=True).real
 def six(w):
  z,zv=bp(w),bp(w,1)
  return np.stack((ang(z,0),ang(zv,0),ang(z,1),ang(bp(w,2),0),ang(zv,1),ang(z,2)))
 peak=0.;cur=0.;rad=0.;where=[];wv=np.sort(np.r_[v[0],v[:-1]+frac*np.diff(v),v[-1]])
 for i in range(0,len(wv),8):
  w=wv[i:i+8];S=six(w);A,r,_,_,_=g.profile(w);W=np.zeros((len(w),len(p),2,2))
  W[...,0,0]=1/A[:,None];W[...,1,1]=1/r[:,None];ev,kap,rho=Frame.values(S,W)
  if np.max(abs(ev))>peak:
   peak=np.max(abs(ev));j=np.unravel_index(abs(ev).argmax(),ev.shape);where=[w[j[-2]],p[j[-1]]]
  cur=max(cur,float(kap.max()));rad=max(rad,float(rho.max()))
 print(json.dumps(dict(points=[len(wv),nq],offset=off,fraction=frac,peak=peak,curvature=cur,radius=rad,where=where)),flush=True)
 return bp

def solve(a):
    d=np.load(a.fields);f=PPoly(d['coeff'],d['knots']);j=int(d['j'])
    model=gc.base.Collar(Path('continuation-inputs'));g=install(a.correction,1.)(model,j,int(d['spectral']),np.ones(1))
    if d['target'].item()!=g.target_key:raise ValueError('field/metric identity')
    lo,hi=d['knots'][[0,-1]]
    e=np.unique(np.r_[lo,hi,g.extra_knots,model.ch.R.t,np.array([float(x) for x in rc.EDGES])]);e=e[(e>=lo)&(e<=hi)]
    e=e[np.r_[True,np.diff(e)>1e-11]]
    v=np.r_[np.concatenate([np.linspace(l,r,int(np.ceil((r-l)/a.step))+1)[:-1] for l,r in zip(e[:-1],e[1:])]),hi]
    A,r,Av,p,K=g.profile(v);u=f(v).T;N=len(v);nbase=-np.sqrt(1-p*p)/r
    Q=a.angular//4;H=Q*a.substeps;dq=(np.pi/2)/H;t=np.arange(2*H+1)*dq/2
    n=r*nbase*np.exp(np.cos(t[:,None]*g.k)@u[1:j+1]+u[:1]);m=r*(np.sin(t[:,None]*g.k)@u[j+1:])
    def integrate(c,save):
        rn=(n*np.exp(c))[:,:,None];rm=m[:,:,None];rr=r[:,None];pp=p[:,None]
        y=np.zeros((N,4,3));y[:,1:]=np.eye(3);out=[y.copy()] if save else []
        def rhs(y,i):
            X,B,T,F=y.transpose(1,0,2);l=rn[i];h=rm[i]
            return np.stack((rr*T,pp*T+h*F,-pp*B+l*F,-h*B-l*T),axis=1)
        for i in range(H):
            p0=2*i;u1=rhs(y,p0);u2=rhs(y+dq/2*u1,p0+1);u3=rhs(y+dq/2*u2,p0+1);u4=rhs(y+dq*u3,p0+2)
            y+=dq/6*(u1+2*u2+2*u3+u4)
            if save and (i+1)%a.substeps==0:out.append(y.copy())
        return np.stack(out,axis=1) if save else y[:,2,1]
    c=np.zeros(N);hh=1e-6
    for i in range(3):
        c0=integrate(c,False);slope=(integrate(c+hh,False)-c0)/hh;c-=c0/slope
        if np.max(abs(c0))<5e-13:break
    all0=integrate(c,True);X,B,T,F=all0.transpose(2,0,1,3)
    ey=-T[:,0];ez=-T[:,-1].copy();ez-=np.sum(ez*ey,axis=1)[:,None]*ey;ez/=np.linalg.norm(ez,axis=1)[:,None];ex=np.cross(ey,ez)
    rot=np.stack((ex,ey,ez),axis=-1);X=X@rot;B=B@rot
    X[:,:,1]-=X[:,0:1,1];X[:,:,2]-=X[:,-1:,2];X[:,0,1]=X[:,-1,2]=0.
    # An axial translation on each circle is its last remaining mirror-preserving rigid freedom.
    dx=CubicSpline(v,X[:,:,0],axis=0)(v,1);dy=(-A[:,None]*B[:,:,0]-dx)
    dy=(dy[:,:-1]+dy[:,1:]).mean(1)/2
    X[:,:,0]+=cumulative_simpson(dy,x=v,initial=0.)[:,None]
    port=np.load(a.donor);idx=[np.argmin(abs(port['v']-w)) for w in (lo,hi)]
    q=np.linspace(0,np.pi/2,Q+1);old=np.stack([np.interp(q,port['q'],w[:,0]) for w in port['jets'][idx,0]])
    shift=(old-X[[0,-1],:,0]).mean();X[:,:,0]+=shift
    full=np.concatenate((X,X[:,-2:0:-1]*[1,1,-1],X[:,0:-1]*[1,-1,-1],X[:,-1:0:-1]*[1,-1,1]),axis=1)
    coeff=np.fft.rfft(full,axis=1)/a.angular
    sp=CubicSpline(v,coeff,axis=0);h=np.stack((coeff,sp(v,1),sp(v,2)),axis=1)
    out=dict(knots=v,jet_coefficients=h,initial_fourier=np.zeros_like(h[0,0]),target=g.target_key,clock_modes=0)
    np.savez_compressed(a.out,**out)
    print(json.dumps(dict(target=g.target_key,state=hashlib.sha256(a.out.read_bytes()).hexdigest(),path=str(a.out),radial=N,angular=a.angular,mean_correction=abs(c).max(),closing_dot=abs(all0[:,-1,2,1]).max(),shift=shift)),flush=True)
    for n0,o,w in ((175,.293,.31),(241,.411,.62)):audit(out,g,n0,o,w)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('fields',type=Path);p.add_argument('correction',type=Path);p.add_argument('donor',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--angular',type=int,default=256);p.add_argument('--step',type=float,default=.0006);p.add_argument('--substeps',type=int,default=8)
    solve(p.parse_args())
