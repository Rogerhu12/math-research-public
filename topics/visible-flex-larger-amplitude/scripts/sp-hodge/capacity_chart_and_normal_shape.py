"""Capacitary coordinates and normal deformation of the actual R1551 bodies.
All coordinates, including the harmonic starting charts, belong to each
individual complete shoulder. Runtime position and clock arrays go to Actions.
"""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from numpy.polynomial import Polynomial
from coaxial_real_shoulder import Actual, dot, jet, mul, cap, D, e
from closed_geometry import fixed_back, closed_diagnostic
from normal_speed_spatial_latitudes import geometry

OUT=Path("harmonic_native")
OUT.mkdir(exist_ok=True)
PI=np.pi
TAU=2*PI

def original(word,old,n,q):
    R,alloc,L=word
    a=Actual(R,alloc/10,L,n,q,6,4)
    return a.u,a.q,[v+v1@old for v,v1 in zip(a.base,a.B)]

def harmonic(X):
    n,Q,d=X.shape
    node=np.arange(n*Q).reshape(n,Q)
    a=node[:-1].ravel();b=node[1:].ravel()
    c=np.roll(node[:-1],-1,axis=1).ravel()
    d=np.roll(node[1:],-1,axis=1).ravel()
    idx=np.vstack([np.stack([a,b,c],1),np.stack([d,c,b],1)])
    pos=X.reshape(-1,3)[idx]
    v,w=pos[:,1]-pos[:,0],pos[:,2]-pos[:,0]
    A=dot(v,v);B=dot(v,w);G=dot(w,w)
    ar=np.maximum(np.linalg.norm(np.cross(v,w),axis=1),1e-13)
    dual=np.stack([G,-B,-B,A],1).reshape(-1,2,2)/(2*ar[:,None,None])
    E=np.array([[-1,1,0],[-1,0,1]])
    local=E.T@dual@E
    sz=n*Q
    K=coo_matrix((local.ravel(),(np.broadcast_to(idx[:,:,None],local.shape).ravel(),
                      np.broadcast_to(idx[:,None,:],local.shape).ravel())),shape=(sz,sz)).tocsr()
    free=np.arange(Q,sz-Q)
    U=np.zeros(sz);U[-Q:]=1;U[free]=spsolve(K[free][:,free],-(K@U)[free])
    step=TAU/Q
    shifted=np.zeros((len(idx),3));shifted[:len(a),2]=step;shifted[len(a):,2]=-step
    flux=np.einsum('tij,tj->ti',local,shifted)
    rhs=np.bincount(idx.ravel(),weights=-flux.ravel(),minlength=sz)
    eta=np.zeros(sz);eta[1:]=spsolve(K[1:,1:],rhs[1:])
    GU=U[idx]@E.T;Gt=(eta[idx]+shifted)@E.T
    gradU2=np.einsum('ti,tij,tj->t',GU,dual,GU)*2/ar
    gradT2=np.einsum('ti,tij,tj->t',Gt,dual,Gt)*2/ar
    mixed=np.einsum('ti,tij,tj->t',GU,dual,Gt)*2/ar
    capacity=float(U@(K@U));om=TAU/capacity
    angle=eta.reshape(n,Q)
    center=U[idx].mean(1)
    bins=np.minimum(39,np.maximum(0,(center*40).astype(int)))
    spreads=[float((gradU2[bins==i].max()-gradU2[bins==i].min())/
                   max(gradU2[bins==i].max()+gradU2[bins==i].min(),1e-13))
             for i in range(40) if np.any(bins==i)]
    det=GU[:,0]*Gt[:,1]-GU[:,1]*Gt[:,0]
    return U.reshape(n,Q),angle,dict(capacity=capacity,modulus=om,
        normalizedMixed=float(np.max(abs(mixed)/np.sqrt(np.maximum(gradT2*gradU2,1e-24)))),
        pairedDualMagnitudeMismatch=float(np.max(abs(gradT2/(om**2*np.maximum(gradU2,1e-18))-1))),
        minimumOrientedTriangleJacobian=float(det.min()),
        maxBinnedGradientSpread=float(max(spreads)),
        innerAngularMismatch=float(np.ptp(angle[0])),
        outerAngularMismatch=float(np.ptp(angle[-1])))

def radial(s,j,deriv=False):
    # Polynomial cutoff is exactly zero on both hard open collars and C2.
    v=np.clip((s-.025)/.95,0,1)
    x=np.polynomial.Polynomial([0.,1.])
    f=(4*x*(1-x))**3*np.polynomial.Legendre.basis(j).convert(kind=Polynomial)(2*x-1)
    if deriv:
        return np.stack([f.deriv(k)(v)/.95**k for k in range(3)],axis=-1)
    return f(v)

def scalar_basis(s,q,nrad,k,include_mean):
    z=[[] for _ in range(6)]
    keys=[]
    for j in range(nrad):
        b=radial(s,j,True)
        for m in range(0 if include_mean else 1,k+1):
            for ph in range(1+(m>0)):
                u=m*q+ph*PI/2
                fs=(np.cos(u),-m*np.sin(u),-m*m*np.cos(u))
                for li,(ds,dq) in zip(z,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    li.append(b[:,ds,None]*fs[dq])
                keys.append((j,m,ph))
    return keys,[np.moveaxis(np.asarray(v),0,-1).copy() for v in z]

def rbase(t,R,L):
    a=np.clip((t-.23)/.52,0,1)
    w=a**3*(10+a*(-15+6*a))
    return (1-w)*D*np.sin(e+t*L/D)+w*(R+(t-1)*L)

def geometry_rows(X,reference_area,tau,fixed,normal_tree,train):
    _,U,V,S,M,T=X
    ar,N,C=geometry(X)
    # Spectral C includes every tangent direction on this raw sample.
    cur=np.log1p(np.maximum(C*tau-.97,0.))
    arloss=np.maximum(.57-ar/reference_area,0.)
    def rz(y):return np.stack([np.linalg.norm(y[...,:2],axis=-1),y[...,2]],axis=-1)
    points=X[0].reshape(-1,3);nn=N.reshape(-1,3)
    prox=[]
    z=rz(points)
    for sign in [-1,1]:
        center=rz(points+sign*tau*nn)
        near=fixed.query(center)[0]
        back=normal_tree[sign].query(z)[0]
        prox.extend([np.maximum(0.,1-near/tau),np.maximum(0.,1-back/tau)])
    reachprice=min([float(1-v.max())*tau for v in prox])
    # This is a discrete pair sample, minimized exactly in relative rotation.
    return cur,arloss,np.asarray(prox),dict(C=float(C.max()),
                minAreaRatio=float(np.min(ar/reference_area)),
                minDepthOfSampledAllPhaseOffsets=reachprice)

class Normal:
    def __init__(self,word,old):
        s,q,X=original(word,old,61,80)
        _,N,_=geometry(X)
        # Hermitian Fourier coefficients in actual periodic q, C2 cubic splines in s.
        self.coeff=CubicSpline(s,np.fft.rfft(N,axis=1)[:,:23]/len(q),axis=0)
    def evaluate(self,s,q):
        wave=np.exp(1j*np.arange(23)[:,None]*q[None,:])
        wave[1:]*=2
        return [np.einsum('smc,mq->sqc',self.coeff(s,ds),
                   wave*(1j*np.arange(23))[:,None]**dq).real
                for ds,dq in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

class Fit:
    def __init__(self,word,old,frame,n,Q,phys,J=3,K=4):
        self.R,alloc,self.L=word;self.tau=.1*alloc
        self.s,self.q,self.orig=original(word,old,n,Q)
        self.S=np.broadcast_to(self.s[:,None],(n,Q));self.phi=np.broadcast_to(self.q,self.S.shape)
        self.ref_area,N,C=geometry(self.orig)
        _,u,v,*_=self.orig
        E,F,G=dot(u,u),dot(u,v),dot(v,v)
        self.p=F/G;self.orth=E-F*F/G;self.g=G
        ff,fn=fixed_back(self.R)
        rz=lambda x:np.stack([np.linalg.norm(x[:,:2],axis=1),x[:,2]],axis=1)
        self.tree=cKDTree(rz(ff))
        self.ft={k:cKDTree(rz(ff+k*self.tau*fn)) for k in [-1,1]}
        self.ks,self.B=scalar_basis(self.s,self.q,J,K,False)
        self.kt,self.Q=scalar_basis(self.s,self.q,J,K,True)
        self.ku,self.Z=scalar_basis(self.s,self.q,3,4,True)
        z=self.Z;nrm=frame.evaluate(self.s,self.q)
        def two(j,l):return z[j][:,:,None,:]*nrm[l][...,None]
        self.Zn=[two(0,0),two(1,0)+two(0,1),two(2,0)+two(0,2),
                 two(3,0)+2*two(1,1)+two(0,3),
                 two(4,0)+two(1,2)+two(2,1)+two(0,4),
                 two(5,0)+2*two(2,2)+two(0,5)]
        self.phys=phys
        self.dim=[len(self.ks),len(self.kt),1,4,4,len(self.ku) if phys else 0]
        self.cut=np.cumsum(self.dim)[:-1]
        a=np.clip((self.s-.05)/.9,0.,1.)
        self.tw=a**3*(10+a*(-15+6*a))
        self.twp=(30*a**2*(1-a)**2)/.9
        self.lastC=None

    def evaluate(self,c,audit=False):
        cs,cq,tw,ae,be,cp=np.split(c,self.cut)
        if self.lastC is None or not np.array_equal(cp,self.lastC):
            X=[base+D@cp for base,D in zip(self.orig,self.Zn)] if self.phys else self.orig
            ar,N,C=geometry(X)
            self.X=X
            _,U,V,*_=X
            self.E,self.F,self.G=dot(U,U),dot(U,V),dot(V,V)
            self.cur,self.area,self.prox,self.geom=geometry_rows(
                X,self.ref_area,self.tau,self.tree,self.ft,True)
            self.lastC=cp.copy()
        t=self.S+self.B[0]@cs
        ts=1+self.B[1]@cs;tq=self.B[2]@cs
        ang=self.phi+self.Q[0]@cq+tw[0]*self.tw[:,None]
        ps=self.Q[1]@cq+tw[0]*self.twp[:,None];pq=1+self.Q[2]@cq
        cut=np.clip(t,0.,1.)
        radial_cols=np.stack([radial(cut,j) for j in range(4)],axis=-1)
        a=self.L*np.exp(radial_cols@ae)
        r=rbase(cut,self.R,self.L)*np.exp(radial_cols@be)
        jac=ts*pq-tq*ps
        eg=(a*ts)**2+(r*ps)**2;fg=a*a*ts*tq+r*r*ps*pq;gg=(a*tq)**2+(r*pq)**2
        dE=self.E-eg;dF=self.F-fg;dG=self.G-gg
        # Use the original nondegenerate, pointwise Gram to train both shape
        # and coordinates, with no changing or lagged normalizer.
        u=(dE-2*self.p*dF+self.p**2*dG)/self.orth
        f=(dF-self.p*dG)/np.sqrt(self.g*self.orth)
        g=dG/self.g
        if audit:
            # True operator error relative to the candidate's one target g.
            # Compute using a Cholesky basis for the target in the raw chart.
            a0=fg/gg;d0=eg-fg*fg/gg
            mindet=np.min(jac);dh=np.maximum(d0,1e-16)
            e1=(dE-2*a0*dF+a0*a0*dG)/dh
            f1=(dF-a0*dG)/np.sqrt(dh*gg);g1=dG/gg
            op=.5*(np.abs(e1+g1)+np.hypot(e1-g1,2*f1))
            z=dict(self.geom,op=float(op.max()),entry=float(max(abs(e1).max(),abs(f1).max(),abs(g1).max())),
                   rms=float(np.sqrt(np.mean(e1**2+2*f1**2+g1**2))),
                   minimumChartJacobian=float(mindet),minimumTargetRadius=float(r.min()),
                   minimumTargetSpeed=float(a.min()),maximumDeformedNormal=float(np.max(np.linalg.norm(self.X[0]-self.orig[0],axis=-1))),
                   poleAndCuffSixJet=max(float(abs(x[[0,-1]]-y[[0,-1]]).max()) for x,y in zip(self.X,self.orig)),
                   boundaryT=float(max(abs(t[0]).max(),abs(t[-1]-1).max())),
                   boundaryAngularOscillation=float(max(np.ptp(ang[0]-self.q),np.ptp(ang[-1]-self.q))))
            z.update(closed_diagnostic(self.R,SimpleNamespace(r=self.s,audit_cache_curv=z['C']),np.asarray(self.X)))
            return z
        residual=[u,np.sqrt(2)*f,g, .22*self.cur,.8*self.area,
                  1.2*self.prox,.9*np.maximum(.36-jac,0.),
                  np.minimum(t,0.),np.maximum(t-1.,0.),.018*c]
        return np.concatenate([z.ravel() for z in residual])

    def warm(self,harm,ang):
        # The inverse of the normalized radial conformal distance supplies
        # t for the reference profile. The fits enforce the true open collars.
        x=np.linspace(0,1,1001);v=self.L/rbase(x,self.R,self.L)
        u=np.r_[0,np.cumsum((v[:-1]+v[1:])*np.diff(x)*.5)]
        t=np.interp(harm,u/u[-1],x)
        B=self.B[0].reshape(-1,len(self.ks))
        Q=np.column_stack((self.Q[0].reshape(-1,len(self.kt)),
                           np.broadcast_to(self.tw[:,None],self.S.shape).ravel()))
        bs=np.linalg.lstsq(B,(t-self.S).ravel(),rcond=1e-8)[0]
        bq=np.linalg.lstsq(Q,(ang-ang[0].mean()).ravel(),rcond=1e-8)[0]
        init=np.r_[bs,bq,np.zeros(8+(len(self.ku) if self.phys else 0))]
        init=np.clip(init,-.44,.44)
        for f in (1.,.75,.5,.25,0.):
            v=self.evaluate(f*init,True)
            if v['minimumChartJacobian']>.4:
                return f*init
        raise ValueError('orientation of initial chart')

def main():
    oldrows=json.loads(next(Path('prior').rglob('full_coaxial_real_shoulders.json')).read_text())
    summaries=[]
    for word in [(1.35,4.02,1.78),(1.48,4.,1.95)]:
        original_word=next(v for v in oldrows if v['R']==word[0] and v['n']==38)
        old=np.array(original_word['controls']);frame=Normal(word,old)
        start=None
        for phys,budget in ((False,14),(True,26)):
            train=Fit(word,old,frame,28,42,phys)
            h,theta,diagnostic=harmonic(train.orig[0])
            if start is None:
                initial=train.warm(h,theta)
            else:
                initial=np.r_[start,np.zeros(len(train.ku))]
                # Nonmirror geometry is an admissible physical direction.
                initial[sum(train.dim[:-1])+train.ku.index((0,1,0))]=.003
            before=train.evaluate(initial,True)
            limits=np.r_[np.full(sum(train.dim[:-1]),.75),np.full(train.dim[-1],.25)]
            result=least_squares(train.evaluate,initial,bounds=(-limits,limits),jac='2-point',
                     max_nfev=budget,ftol=2e-9,xtol=2e-9,gtol=2e-9)
            start=result.x
            fine=Fit(word,old,frame,87,102,phys)
            metrics=fine.evaluate(result.x,True)
            uu,qq,dh=harmonic(fine.X[0])
            record=dict(R=word[0],Dstar=word[1],L=word[2],phys=phys,dim=train.dim,
                maxNfev=budget,nfev=result.nfev,status=result.status,
                trainHarmonic=diagnostic,initial=before,train=train.evaluate(result.x,True),
                fine=metrics,fineHarmonic=dh)
            summaries.append(record)
            np.savez_compressed(OUT/('field_%s_%s.npz'%(word[0],phys)),
                    controls=result.x,original=old,physicalKeys=np.asarray(train.ku),
                    harmonicU=uu,harmonicAngleShift=qq,materialRadial=fine.s,materialAngle=fine.q)
            (OUT/'records.json').write_text(json.dumps(summaries,indent=2))
            print('CAPACITARY_SURFACE '+json.dumps(record),flush=True)
            del train,fine
    print('ALL_CAPACITARY_SURFACES '+str(len(summaries)),flush=True)
if __name__=='__main__':
    main()
