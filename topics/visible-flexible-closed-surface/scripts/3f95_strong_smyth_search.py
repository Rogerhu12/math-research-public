"""Whole-XYZ sampled early R350/Smyth bridge search, with one fixed target ladder."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace

for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[var] = "1"

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor,cho_solve
from numpy.polynomial import Chebyshev,Polynomial

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("smyth",ROOT/"3f95_strong_smyth_donor.py")
donor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(donor)
L = donor.LENGTH
ORDER = 200
SEAM = .0001


def radial(t,spans,d):
    """Chebyshev envelope leaves both full two-jets fixed."""
    t = np.asarray(t)
    v = 2*t-1
    envelope = Polynomial([0,0,0,64,-192,192,-64])
    bank = [Chebyshev.basis(j) for j in range(spans-1)]
    return np.stack([sum(math.comb(d,k)*envelope.deriv(d-k)(t)*2**k*p.deriv(k)(v)
                         for k in range(d+1)) for p in bank],axis=1)


def model(b,ends,t,u,bands,m):
    return b.Field(ends,np.asarray(t),np.asarray(u),bands+1,m,L,order=ORDER,operator=False)


def newer(old,bands,m):
    x = np.zeros((bands,3*m+2))
    a = old.shape
    x[:a[0],:a[1]] = old
    return x


def guide(b,ends,bands=7,modes=7):
    t=(np.arange(95)+.5)/95
    u=(np.arange(227)+.5)*np.pi/(3*227)
    model0 = model(b,ends,t,u,bands,modes)
    Q = [model0.base[d,0].reshape(len(t),len(u),3) for d in range(3)]
    M = [q.mean(axis=1) for q in Q]
    r,rv,zv = M[0][:,0],M[1][:,0],M[1][:,2]
    E = rv*rv+zv*zv
    speed=np.sqrt(E)
    ct,st=rv/speed,zv/speed
    B,Vs,As=[radial(t,bands+1,d)/L**d for d in range(3)]
    x=np.zeros((bands,3*modes+2))
    for m in range(1,modes+1):
        k=3*m
        cos,sin=np.cos(k*u),np.sin(k*u)
        modes0=[2*np.mean(q*np.stack((cos,sin,cos),axis=1)[None,:,:],axis=1) for q in Q]
        a,bb,c=modes0[0].T; av,bv,cv=modes0[1].T
        y=np.stack((2*(rv*av+zv*cv)/E,(r*bv-(k*a+bb)*rv-k*c*zv)/(r*speed),2*(a+k*bb)/r),axis=1)
        J=np.zeros((len(t),3,bands,3));K=np.zeros((len(t),2,bands,3))
        J[:,0,:,0]=2*Vs*(rv/E)[:,None];J[:,0,:,2]=2*Vs*(zv/E)[:,None]
        J[:,1,:,0]=-k*B*(ct/r)[:,None]
        J[:,1,:,1]=Vs/speed[:,None]-B*(ct/r)[:,None]
        J[:,1,:,2]=-k*B*(st/r)[:,None]
        J[:,2,:,0]=2*B/r[:,None];J[:,2,:,1]=2*k*B/r[:,None]
        K[:,0,:,0]=-As*(st/E)[:,None];K[:,0,:,2]=As*(ct/E)[:,None]
        K[:,1,:,0]=-(k*k+1)*B*(st/r**2)[:,None];K[:,1,:,2]=k*k*B*(ct/r**2)[:,None]
        A=J.reshape(-1,3*bands);T=K.reshape(-1,3*bands)
        w0=np.broadcast_to([1.,2.,1.],y.shape)
        w=w0.copy()
        for _ in range(3):
            H=A.T@(w.ravel()[:,None]*A)+.018**2*(T.T@T)
            sc=1/np.sqrt(np.maximum(np.diag(H),1e-15))
            H*=sc[:,None]*sc[None,:]
            step=sc*np.linalg.solve(H+1e-7*np.eye(len(sc)),-sc*(A.T@(w*y).ravel()))
            err=np.abs(A@step+y.ravel())
            w=w0*(1+9*(err.reshape(y.shape)/max(err.max(),1e-14))**2)
        x[:,3*m-1:3*m+2]=step.reshape(bands,3)
    return x


class Target:
    def __init__(self,ends,physical,folder,b,x):
        self.ends=ends
        self.physical=physical
        self.t=np.linspace(0,1,513)
        u=(np.arange(257)+.5)*np.pi/(3*257)
        vals=[]
        for ts in np.array_split(self.t,16):
            z=model(b,ends,ts,u,len(x),(x.shape[1]-2)//3)
            e,_,g=z.metric(x.ravel())
            vals.extend(np.stack([q.reshape(z.shape).mean(axis=1) for q in (e,g)],axis=1))
        interpol=CubicSpline(self.t,np.array(vals),axis=0)
        self.pva=np.stack([interpol(self.t,nu=j) for j in range(3)],axis=1)
        path=folder/"smyth-target.npz"
        np.savez(path,t=self.t,pva=self.pva,design=physical.bytes_sha(x),length=L,
                 inlet=ends.state_sha,outlet=ends.port_sha,eta=donor.ETA,xi=donor.XI,
                 cut=donor.CUT,R=donor.RADIUS,h=donor.POLE)
        self.sha=physical.digest(path)
        if np.min(self.evaluate(np.linspace(0,1,8193)))<=.04:raise ArithmeticError("Degenerate target")

    def evaluate(self,t):
        t=np.array(t)
        j=np.clip(np.searchsorted(self.t,t,side="right")-1,0,len(self.t)-2)
        h=self.t[j+1]-self.t[j]
        z=(t-self.t[j])/h
        q=np.stack([1-10*z**3+15*z**4-6*z**5,z-6*z**3+8*z**4-3*z**5,
                    .5*z**2-1.5*z**3+1.5*z**4-.5*z**5,10*z**3-15*z**4+6*z**5,
                    -4*z**3+7*z**4-3*z**5,.5*z**3-z**4+.5*z**5],axis=1)
        v=np.einsum("ir,irc,ir->ic",q,np.concatenate((self.pva[j],self.pva[j+1]),axis=1),
                    h[:,None]**np.array([0,1,2,0,1,2]))
        smooth=lambda z:np.clip(z,0,1)**3*(10+np.clip(z,0,1)*(-15+6*np.clip(z,0,1)))
        left=1-smooth((3*t/SEAM-1)/2)
        right=1-smooth((3*(1-t)/SEAM-1)/2)
        v*=(1-left-right)[:,None]
        if np.any(left):
            f=self.physical.warp(donor.Y+L*t[left>0])[0]
            v[left>0]+=left[left>0,None]*np.stack((np.ones_like(f),f*f),axis=1)
        if np.any(right):
            f=self.ends.donor.orbit(L*(1-t[right>0]))
            v[right>0]+=right[right>0,None]*np.stack((np.ones_like(f),f*f),axis=1)
        return v


def geometry(z,x,g):
    obs=z.jets(x.ravel(),[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
    P,V,U,A,B,D=[v.reshape(*z.shape,3) for v in obs]
    dot=lambda a,b: np.sum(a*b,axis=-1)
    E,F,G=dot(V,V),dot(V,U),dot(U,U)
    target=np.stack([E.mean(axis=1),G.mean(axis=1)],axis=1) if g is None else g.evaluate(z.t)
    e0,g0=target[:,0,None],target[:,1,None]
    e,f,gg=E/e0-1,F/np.sqrt(e0*g0),G/g0-1
    peak=abs(e+gg)/2+np.hypot((e-gg)/2,f)
    N=np.cross(V,U)
    area=np.linalg.norm(N,axis=2)
    N/=area[:,:,None]
    e2=np.sqrt(E);g2=np.sqrt(G-F*F/E)
    ll,mm,nn=dot(A,N),dot(B,N),dot(D,N)
    aa=ll/E
    bb=(mm-F*ll/E)/(e2*g2)
    dd=(nn-2*F*mm/E+(F/E)**2*ll)/g2**2
    ang=.5*np.arctan2(2*bb,aa-dd)
    which=(aa+dd)<0
    ang+=which*np.pi/2
    q=np.sin(ang)/g2
    p=np.cos(ang)/e2-F*q/E
    acc=p[:,:,None]**2*A+2*(p*q)[:,:,None]*B+q[:,:,None]**2*D
    curv=dot(acc,N)
    W=P.copy()
    w=np.maximum(np.abs(P[:,:,2])-.78,0.)
    W[:,:,2]=np.sign(P[:,:,2])*np.where(w<.02,w*w/.04,w-.01)
    peakidx=np.unravel_index(peak.argmax(),z.shape)
    row=dict(gram=float(peak.max()),rms=float(np.sqrt(np.mean(peak**2))),
             maxK=float(np.max(abs(curv))),minW=float(np.min(-dot(W,N))),
             maxNorm=float(np.max(np.linalg.norm(P,axis=2))),maxMixed=float(np.max(
                 np.hypot(np.linalg.norm(P[:,:,:2],axis=2)+2.197,P[:,:,2]+.233))),
             minArea=float(area.min()),worst=[float(z.t[peakidx[0]]),float(z.u[peakidx[1]])])
    return SimpleNamespace(**locals())


def admissible(row):
    return (row["minW"]>.14 and row["maxK"]<8.80 and row["minArea"]>.14
            and row["maxNorm"]<1.873 and row["maxMixed"]<3.754)


def operator(z,i,j,key,direction):
    rad,angular=z.factors[key]
    a=np.einsum("hc,hck->hk",direction,angular[j])
    return (rad[i,:,None]*a[:,None,:]).reshape(len(i),-1)


def metric_rows(z,v,i):
    j=np.arange(z.shape[1])
    ii=np.full(len(j),i)
    V,U=v.V[i],v.U[i]
    e=2*operator(z,ii,j,(1,0),V)/v.e0[i]
    f=(operator(z,ii,j,(1,0),U)+operator(z,ii,j,(0,1),V))/np.sqrt(v.e0[i]*v.g0[i])
    gg=2*operator(z,ii,j,(0,1),U)/v.g0[i]
    if v.g is None:
        a,b=e.mean(axis=0),gg.mean(axis=0)
        e-=(1+v.e[i,:,None])*a
        gg-=(1+v.gg[i,:,None])*b
        f-=.5*v.f[i,:,None]*(a+b)
    return e,f,gg


def shape_rows(z,v,i,j):
    N=v.N[i,j];p,q=v.p[i,j,None],v.q[i,j,None]
    V,U=v.V[i,j],v.U[i,j]
    acc=v.acc[i,j];curv=v.curv[i,j,None]
    tangent=(acc-N*curv)/v.area[i,j,None]
    speed=p*V+q*U
    out=operator(z,i,j,(1,0),np.cross(U,tangent)-2*curv*p*speed)
    out+=operator(z,i,j,(0,1),np.cross(tangent,V)-2*curv*q*speed)
    for key,w in [((2,0),p*p),((1,1),2*p*q),((0,2),q*q)]:
        out+=operator(z,i,j,key,N*w)
    return np.sign(curv)*out


def systems(z,v,peak,with_normal=True):
    n=z.nn
    H=np.zeros((n,n));b=np.zeros(n)
    worst=[];values=[]
    for i in range(z.shape[0]):
        rows=metric_rows(z,v,i)
        wt=1+8*(v.peak[i]/peak)**4
        if with_normal:
            for rr,err,w in zip(rows,(v.e[i],v.f[i],v.gg[i]),(1,2,1)):
                H+=rr.T@((w*wt)[:,None]*rr)
                b+=rr.T@(w*wt*err)
        keep=v.peak[i]>.73*peak
        if np.any(keep):
            rad=np.maximum(np.hypot((v.e[i]-v.gg[i])/2,v.f[i]),1e-16)
            sign=np.where(v.e[i]+v.gg[i]<0,-1.,1.)
            mix=(v.e[i]-v.gg[i])/(4*rad)
            h=((sign/2+mix)[:,None]*rows[0]+(v.f[i]/rad)[:,None]*rows[1]
               +(sign/2-mix)[:,None]*rows[2])
            worst.append(h[keep]);values.append(v.peak[i,keep])
    ix,ju=np.nonzero(abs(v.curv)>7.95)
    sj=shape_rows(z,v,ix,ju) if len(ix) else np.empty((0,n))
    ca=abs(v.curv[ix,ju])
    kreg=.014
    if with_normal:
        H+=kreg*kreg*(sj.T@sj)
        b+=kreg*kreg*(sj.T@np.maximum(0,ca-7.95))
    mixed=(np.vstack(worst),np.concatenate(values)) if worst else (np.empty((0,n)),np.empty(0))
    return H,b,mixed,(sj,ca)


def step(z,check,x,g,count):
    data=geometry(z,x,g);v=geometry(check,x,g)
    hist=[]
    for _ in range(count):
        peak=max(data.row["gram"],v.row["gram"])
        H,b,(aa,bb),(cs,cc)=systems(z,data,peak)
        _,_,(vv,ww),(ds,dd)=systems(check,v,peak,with_normal=False)
        scale=1/np.sqrt(np.maximum(np.diag(H),1e-12))
        mat=H*scale[:,None]*scale[None,:]+2e-5*np.eye(len(b))
        factor=cho_factor(mat)
        aa,bb=np.concatenate((aa,vv)),np.r_[bb,ww]
        top=np.argsort(-bb)[:500]
        aa,bb=aa[top],bb[top]
        cs=np.concatenate((cs,ds));cc=np.r_[cc,dd]
        if len(cc):
            top=np.argsort(-cc)[:110];w=.016
            aa=np.vstack((aa,w*cs[top]));bb=np.r_[bb,peak+w*(cc[top]-8.60)]
        cov=cho_solve(factor,(aa*scale).T).T*scale
        bound=np.sum(aa[0]*cov[0])
        steps=[-scale*cho_solve(factor,scale*b)]
        # Frank-Wolfe dual of the regularized worst linearized eigenvalue.
        for mag in (1,.25,3,.08):
            mu=mag*peak/max(bound,1e-16)
            g0=aa[0].copy();c0=cov[0].copy();loss=bb[0]
            for k in range(350):
                pred=bb-mu*(aa@c0);j=int(pred.argmax())
                gap=pred[j]-loss+mu*(g0@c0)
                if gap<peak*1e-7:break
                dv=aa[j]-g0;dw=cov[j]-c0
                a=np.clip(gap/max(1e-24,mu*(dv@dw)),0,1)
                g0+=a*dv;c0+=a*dw;loss+=a*(bb[j]-loss)
            steps.append(-mu*c0)
        best=None
        for no,d in enumerate(steps):
            for w in (1.,.5,.25,.125,.05):
                trial=x+w*d.reshape(x.shape)
                n=geometry(z,trial,g);s=geometry(check,trial,g)
                q=max(n.row["gram"],s.row["gram"])
                if (q<peak*.999999 and admissible(n.row) and admissible(s.row) and
                        (best is None or best[0]>q)):
                    best=(q,trial,n,s,no,w)
            if best and best[0]<.95*peak:break
        if best is None:break
        q,x,data,v,no,w=best
        hist.append((q,max(data.row["maxK"],v.row["maxK"]),no,w))
    return x,hist


def run(folder,reuse=False,new_candidate=False):
    folder.mkdir(parents=True,exist_ok=True)
    print(json.dumps(donor.whole_disk_bounds()),flush=True)
    b,ends,physical=donor.fields(folder,reuse,new_candidate=new_candidate)
    b.radial=radial
    print(json.dumps(dict(stage="literal-input",quartic=ends.source_pair[0],coast=ends.source_pair[1],
                          identityMode="current-candidate" if new_candidate else "historical-R350",
                          cut=donor.CUT,cutStateSHA=ends.state_sha,donorSHA=ends.port_sha,
                          numericRimCheck=ends.donor.meanHeight)),flush=True)
    x=guide(b,ends)
    target=None;records=[]
    for stage,n,m,count in [("design",7,7,26),("design",9,9,32),("design",11,10,36),
                            ("design",13,12,38),("fixed",13,12,22),("fixed",15,14,27),
                            ("fixed",17,16,32)]:
        if stage=="fixed" and target is None:
            target=Target(ends,physical,folder,b,x)
            print(json.dumps(dict(stage="frozen",target=target.sha)),flush=True)
        x=newer(x,n,m)
        trainT=np.unique(np.r_[0.,1.,.095,(np.arange(4*n+8)+.49)/(4*n+8)])
        trainU=(np.arange(5*m+13)+.50)*np.pi/(3*(5*m+13))
        obsT=np.unique(np.r_[0.,1.,.095,SEAM,1-SEAM,(np.arange(5*n+9)+.317)/(5*n+9)])
        obsU=np.r_[0.,(np.arange(6*m+14)+.221)*np.pi/(3*(6*m+14)),np.pi/3]
        train=model(b,ends,trainT,trainU,n,m);check=model(b,ends,obsT,obsU,n,m)
        before=geometry(check,x,target).row
        x,hist=step(train,check,x,target,count)
        after=geometry(check,x,target).row
        fn=folder/("smyth-"+stage+"-"+str(n)+".npz")
        np.savez(fn,x=x,bands=n,modes=m,metric=target.sha if target else "design",
                 cutStateSHA=ends.state_sha,outletSHA=ends.port_sha)
        row=dict(stage=stage,bands=n,modes=m,state=physical.digest(fn),before=before,after=after,
                 accepted=hist,target=target.sha if target else None)
        records.append((fn,row))
        print(json.dumps(row),flush=True)
    u=np.unique(np.r_[np.arange(7)*np.pi/3,(np.arange(211)+.271)*2*np.pi/211,
                      (np.arange(137)+.317)*np.pi/(3*137)])
    t=np.unique(np.r_[np.linspace(0,1,161),(np.arange(197)+.241)/197,.095,
                      SEAM/3,SEAM,1-SEAM,1-SEAM/3])
    for path,row in records:
        with np.load(path) as z:
            if row["stage"]=="fixed" and str(z["metric"])!=target.sha:
                raise ValueError("Fixed scalar target changed")
            x=z["x"].copy()
        common=[]
        for ts in np.array_split(t,15):
            z=model(b,ends,ts,u,len(x),(x.shape[1]-2)//3)
            common.append(geometry(z,x,target).row)
        result={key:func(v[key] for v in common) for key,func in
                [("gram",max),("maxK",max),("minW",min),("minArea",min),("maxNorm",max),("maxMixed",max)]}
        print(json.dumps(dict(stage="shared-numerical-observer",design=row["stage"]=="design",
                              state=row["state"],target=target.sha,radial=len(t),angles=len(u),**result)),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("work",type=Path)
    parser.add_argument("--reuse",action="store_true",help="Require the two existing literal R350 spectra")
    parser.add_argument("--new-physical-input",action="store_true")
    args=parser.parse_args()
    run(args.work,args.reuse,args.new_physical_input)
