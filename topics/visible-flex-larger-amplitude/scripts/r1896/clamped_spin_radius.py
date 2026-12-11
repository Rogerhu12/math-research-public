"""Clamp both actual material two-jets and steer each developed spherical meridian with independent spin and radius."""
import json
from pathlib import Path

import jax
import jax.numpy as j
import numpy as np
from scipy.linalg import solve

import mobile_rim_shoulders as old
import spherical_cartan_shoulder as sph


def length(x):
    return j.sqrt(j.sum(x*x, axis=-1) + 1e-30)


def dot(x, y):
    return j.sum(x*y, axis=-1)


def frame(jets):
    X, U, _, XX = (jets[:,i] for i in range(4))
    radius = length(X)
    n = X/radius[...,None]
    tangent = U-dot(U,n)[...,None]*n
    beta = length(tangent)
    e1 = tangent/beta[...,None]
    e2 = j.cross(n,e1)
    return j.stack((e1,e2,n),axis=-1), dot(XX,e2)/beta, dot(U,U), 2*dot(U,XX)


def log_rotation(A):
    v = .5*j.stack((A[...,2,1]-A[...,1,2],A[...,0,2]-A[...,2,0],
                    A[...,1,0]-A[...,0,1]),axis=-1)
    sn = length(v)
    cs = j.clip(.5*(j.trace(A,axis1=-2,axis2=-1)-1),-1.,1.)
    return (j.arctan2(sn,cs)/sn)[...,None]*v,cs


def time_values(t):
    return np.stack((4*t*(1-t),4*t*(1-t)*(2*t-1),
                     t/.022*np.exp(1-t/.022)*(1-t),
                     (1-t)/.022*np.exp(1-(1-t)/.022)*t),axis=-1)


class Clamp:
    def __init__(self, intervals, nq, time, frozen, passes=2):
        self.passes = passes
        self.h = sph.L/intervals
        previous = old.Model(intervals,nq,time,frozen['mother'],9,3)
        previous.put_seed(frozen['fixedSeed'])
        c0 = j.asarray(frozen['controls'])
        f,*_ = previous.build(c0)
        self.ns = intervals
        self.time = time
        self.q = old.linspaceq(nq)
        self.x = previous.xx
        self.B = j.asarray(sph.space(self.x,6))
        self.T = j.asarray(time_values(time))
        self.ang = j.asarray(np.cos(self.q[:,None]*np.arange(6)))
        self.turn = j.asarray(np.column_stack((np.ones(nq),
                          np.sin(self.q[:,None]*np.arange(1,7)),np.cos(self.q[:,None]*np.arange(1,4)))))
        self.shapes = [(4,6,self.ang.shape[1]),(4,6,self.turn.shape[1])]
        self.nr = int(np.prod(self.shapes[0]))
        self.size = self.nr+int(np.prod(self.shapes[1]))
        self.left,self.w0,E0,Ex0 = frame(f.w)
        self.right,self.w1,E1,Ex1 = frame(f.cap)
        self.ws,self.cap = f.w,f.cap
        self.baseref=f.refs
        self.herm=f.herm
        self.JB = j.asarray(sph.space(self.x,8))
        self.half=j.asarray(self.h*np.r_[.5,np.ones(intervals-1),.5])

        # Compute the previous physical radius and its genuine x jets. The
        # prior spherical connection is used only as a fixed starting spin.
        idx=j.array([0,1,3])
        caprad=sph.norms(j.moveaxis(f.cap,1,0),j)
        dif=j.concatenate((f.waist_rad[idx]-f.rad[idx,:,0],caprad[idx]-f.rad[idx,:,-1]),axis=0)
        lift=j.einsum('dxb,btq->dtxq',f.herm,dif)
        C=j.einsum('ti,ijk->tjk',f.T,c0[:f.nfield].reshape(f.shape))
        ma=j.einsum('dxj,tjk->dtxk',f.sx,C)
        vals=j.einsum('dtxk,qk->dtxq',ma,f.sq[0])
        y,rx,rq,xx=f.rad
        y=y+lift[0]+vals[0];rx=rx+lift[1]+vals[1];xx=xx+lift[2]+vals[2]
        rq=rq+sph.qq(lift[0],2)+j.einsum('txk,qk->txq',ma[0],f.sq[1])
        E,F,G,D,gx,gq=f.g
        pv=(E*rq-F*rx)/D
        gap=1-((G*rx-F*rq)*rx/D+pv*rq)
        ap=E-rx**2
        sig=j.sign(dot(f.w[:,2], self.left[...,1]))
        if float(j.min(gap))<=0 or float(j.min(ap))<=0:
            raise ValueError(('previous geometry at new nodes',float(j.min(gap)),float(j.min(ap))))
        priorw=(gq+pv*(ap/y-(xx-gx*rx-gq*rq))/gap)*sig[:,None]*j.sqrt(D*gap)/ap

        # At each actual material rim match both squared speed and its x
        # derivative. This makes the resulting spatial second jet compatible
        # with the explicit finite cap even when its metric has a small error.
        U=f.refs[0,1];XX=f.refs[0,3];Ex=2*dot(U,XX)
        zero=j.zeros_like(E0)
        ds=j.stack((E0-E[0],Ex0-Ex[0],zero,E1-E[-1],Ex1-Ex[-1],zero))
        self.E=E+j.einsum('xb,btq->txq',f.herm[0],ds)
        self.Ex=Ex+j.einsum('xb,btq->txq',f.herm[1],ds)
        self.base=j.stack((y,rx,xx))
        dw=j.stack((self.w0-priorw[:,0],zero,zero,self.w1-priorw[:,-1],zero,zero))
        self.basew=priorw+j.einsum('xb,btq->txq',f.herm[0],dw)
        z=np.linspace(0.,1.,intervals+1)
        p=np.clip((z-.25)/.5,0.,1.)
        self.chi=j.asarray(10*p**3-15*p**4+6*p**5)
        self.chix=j.asarray(30*p*p*(1-p)**2/(.5*sph.L))
        self.chixx=j.asarray(60*p*(1-p)*(1-2*p)/(.5*sph.L)**2)
        ref=self.state(j.zeros(self.size))
        self.g0=ref[0][0]
        self.original=ref[2]
        if not np.isfinite(np.asarray(self.g0)).all() or float(j.min(self.g0[...,0]*self.g0[...,2]-self.g0[...,1]**2))<=0:
            raise ValueError('actual closed initial reference is singular')

    def development(self,rr,w):
        y,rx,xx=rr
        fraction=1-rx**2/self.E
        beta=j.sqrt(self.E*j.maximum(.002,fraction))
        A=beta/j.maximum(y,.1)
        v=j.stack((j.zeros_like(A),A,w),axis=-1)
        a=.25+np.sqrt(3)/6;b=.25-np.sqrt(3)/6
        v1=v[:,1::3];v2=v[:,2::3]
        Q=sph.ex(self.h*(a*v1+b*v2))@sph.ex(self.h*(b*v1+a*v2))
        def step(R,Q):
            U=R@Q
            return U,U
        _,frames=jax.lax.scan(step,self.left,j.moveaxis(Q,1,0))
        R=j.concatenate((self.left[:,None],j.moveaxis(frames,0,1)),axis=1)
        m,cs=log_rotation(self.right@j.swapaxes(R[:,-1],-1,-2))
        return R,m,cs,A,beta,fraction

    def state(self,c):
        tr=j.einsum('ti,ijk->tjk',self.T,c[:self.nr].reshape(self.shapes[0]))
        tw=j.einsum('ti,ijk->tjk',self.T,c[self.nr:].reshape(self.shapes[1]))
        rr=self.base+j.einsum('dxi,tik,qk->dtxq',self.B,tr,self.ang)
        w=self.basew+j.einsum('xi,tik,qk->txq',self.B[0],tw,self.turn)
        checks=[]
        eigmin=1.
        for step in range(self.passes):
            R,m,cs,A,beta,fraction=self.development(rr,w)
            n=R[...,2];b=R[...,1];y,rx,_=rr;ii=slice(None,None,3)
            k0= -beta[:,ii]/y[:,ii]**2
            k1= -rx[:,ii]/(y[:,ii]*beta[:,ii])
            Jr=(j.einsum('txqc,txq,x,xi->tqci',b,k0,self.half,self.JB[0,ii])+
                j.einsum('txqc,txq,x,xi->tqci',b,k1,self.half,self.JB[1,ii]))
            Jw=j.einsum('txqc,x,xi->tqci',n,self.half,self.JB[0,ii])
            J=j.concatenate((Jr,Jw),axis=-1)
            gram=J@j.swapaxes(J,-1,-2)
            lam=3e-6*(1+j.trace(gram,axis1=-2,axis2=-1))
            sol=j.linalg.solve(gram+lam[...,None,None]*j.eye(3),m[...,None])[...,0]
            dc=j.einsum('tqci,tqc->tqi',J,sol)
            k=Jr.shape[-1]
            dr=j.einsum('dxi,tqi->dtxq',self.JB,dc[...,:k])
            dw=j.einsum('xi,tqi->txq',self.JB[0],dc[...,k:])
            room=j.maximum(.003*j.sqrt(self.E),j.sqrt(self.E)-abs(rx))
            rel=j.maximum(j.max(abs(dr[0])/j.maximum(y,.1),axis=1),j.max(abs(dr[1])/room,axis=1))
            gain=1/j.sqrt(1+(rel/.70)**2)
            rr=rr+dr*gain[None,:,None,:];w=w+dw*gain[:,None,:]
            eigmin=j.min(j.linalg.det(gram)/j.maximum(1.e-20,j.trace(gram,axis1=-2,axis2=-1)**2))
            checks.append(j.max(length(m)))
        R,m,cs,A,beta,fraction=self.development(rr,w)
        ii=slice(None,None,3)
        y,rx,xx=rr[:,:,ii]
        A=A[:,ii];beta=beta[:,ii];E=self.E[:,ii];Ex=self.Ex[:,ii]
        w=w[:,ii]
        M=sph.ex(self.chi[None,:,None,None]*m[:,None]);R=M@R
        n=R[...,2];b=R[...,1];e=R[...,0]
        X=y[...,None]*n;U0=rx[...,None]*n+beta[...,None]*e
        warp=j.cross(m[:,None],X)
        U=U0+self.chix[None,:,None,None]*warp
        bx=(Ex/2-rx*xx)/beta
        XX=(xx-beta*A)[...,None]*n+(rx*A+bx)[...,None]*e+(beta*w)[...,None]*b
        XX=XX+2*self.chix[None,:,None,None]*j.cross(m[:,None],U0)+self.chixx[None,:,None,None]*warp+self.chix[None,:,None,None]**2*j.cross(m[:,None],warp)
        V=sph.qq(X,2);XQ=sph.qq(U,2);QQ=sph.qq(V,2)
        E1=dot(U,U);F1=dot(U,V);G1=dot(V,V)
        g=j.stack((E1,F1,G1),axis=-1)
        N=j.cross(V,U);area=length(N);N=N/area[...,None]
        h=dot(N,XX);d=dot(N,XQ);k=dot(N,QQ);det=area**2
        H=(G1*h-2*F1*d+E1*k)/(2*det);K=(h*k-d*d)/det
        curv=abs(H)+j.sqrt(j.maximum(1.e-18,H*H-K))
        shape=j.stack((j.min(y),j.min(fraction),j.min(cs),j.max(length(m)),j.min(area),
                       j.max(curv),j.min(dot(X,N)),eigmin,j.max(length(X))))
        ends=j.stack([j.max(length(W[:,s]-tar[:,idx])) for W,idx in ((X,0),(U,1),(V,2),(XX,3),(XQ,4),(QQ,5))
                         for s,tar in ((0,self.ws),(-1,self.cap))])
        return g,shape,ends,j.stack(checks+[j.max(length(m))]),curv,m

    def rows(self,c):
        g,st,ends,sh,C,m=self.state(c)
        e,f,G=j.moveaxis(self.g0,-1,0)
        den=j.stack((e,j.sqrt(e*G),G),axis=-1)
        return (g-self.g0)/den,st,ends,sh,C,m

    def res(self,c):
        g,_,_,_,C,m=self.rows(c)
        # All three rows are measured on the one physical closed film.
        return j.concatenate((g.ravel(),(.16*np.sqrt(self.ns)*m).ravel(),(.010*j.maximum(0.,C-3.014)).ravel()))

    def audit(self,c):
        g,st,e,sh,C,m=self.rows(c)
        return j.max(abs(g),axis=(1,2)),j.max(C,axis=(1,2)),st,e,sh


def main():
    frozen=np.load('positive-first/mobile-physical-rims.npz')
    time=np.sort(np.r_[(1-np.cos(np.pi*np.arange(11)/10))/2,.006,.014,.029,.971,.986,.994])
    a=Clamp(34,73,time,frozen);v=Clamp(53,103,np.sort(np.r_[np.linspace(0,1,13),.003,.010,.019,.039,.965,.979,.991]),frozen)
    c=np.zeros(a.size);res=jax.jit(a.res);audit=jax.jit(v.audit)
    def JVP(e,c):
        return jax.jvp(a.res,(c,),(e,))[1]
    jv=jax.jit(jax.vmap(JVP,in_axes=(0,None)))
    e=np.sin(.16*np.arange(a.size)+.72);e/=np.linalg.norm(e)
    fd=(np.asarray(res(c+2e-6*e))-np.asarray(res(c-2e-6*e)))/4e-6
    tangent=np.asarray(jv(np.repeat(e[None],2,axis=0),c))[0]
    check=float(np.linalg.norm(tangent-fd)/max(1e-12,np.linalg.norm(fd)))
    vals=[np.asarray(x) for x in audit(c)]
    print('CLAMPED_START',check,[x.tolist() for x in vals[2:]],vals[0].max(0).tolist(),flush=True)
    if not np.isfinite(check) or check>.0008:
        raise ValueError(('actual steering and correction differential',check))
    I=np.eye(a.size);hist=[];damp=.003
    for it in range(24):
        rr=np.asarray(res(c));absr=abs(rr);wt=np.sqrt(1+np.minimum(5.,absr/max(.001,np.quantile(absr,.90)))**2)
        J=np.empty((len(rr),a.size))
        for k in range(0,a.size,2):
            jj=np.asarray(jv(I[k:k+2],c))
            J[:,k:k+2]=jj.T*wt[:,None]
        ww=wt*rr;diag=np.sum(J*J,axis=0);diag=np.maximum(diag,diag.max()*1.e-9+1e-12)
        delta=solve(J.T@J+damp*np.diag(diag),-J.T@ww,assume_a='pos')
        pred=J@delta/wt;delta*=min(1.,.09/max(.001,np.quantile(abs(pred),.997)))
        oldcost=float(np.mean(ww**2));alpha=0.;cost=oldcost
        for step in (1,.5,.25,.125,.0625,.03125,.015625):
            trial=c+step*delta;objective=float(np.mean((wt*np.asarray(res(trial)))**2))
            if not np.isfinite(objective) or objective>=oldcost*(1-1.e-10):continue
            z=[np.asarray(x) for x in audit(trial)];s=z[2]
            if not np.isfinite(s).all() or s[0]<.12 or s[1]<.008 or s[2]<-.3 or s[4]<.004:continue
            c=trial;alpha=step;cost=objective;vals=z;break
        damp=max(2e-5,damp*.72) if alpha else min(1.,damp*3)
        hist.append(dict(step=it,alpha=alpha,cost=cost,shape=vals[2].tolist(),gram=vals[0].max(0).tolist()))
        print('CLAMPED_STEP',it,alpha,vals[0].max(0).tolist(),vals[2].tolist(),flush=True)
    tf=np.sort(np.r_[np.linspace(0,1,25),.0017,.0049,.0111,.0173,.0273,.0921,.3413,.7137,.9743,.9861,.9951,.9987])
    final=Clamp(109,191,tf,frozen)
    G,C,shape,ends,shoot=[np.asarray(x) for x in jax.jit(final.audit)(c)]
    if not all(np.isfinite(x).all() for x in (G,C,shape,ends,shoot)):raise ValueError('nonfinite final physical audit')
    report=dict(steps=24,differential=check,phases=tf.tolist(),gramByTime=G.tolist(),curvatureByTime=C.tolist(),
                shape=shape.tolist(),endJets=ends.tolist(),clamp=shoot.tolist(),hist=hist)
    Path('clamped-spin-and-radius.json').write_text(json.dumps(report,allow_nan=False))
    np.savez_compressed('clamped-spin-and-radius.npz',controls=c,prior=frozen['controls'],fixedSeed=frozen['fixedSeed'],mother=frozen['mother'])
    print('CLAMPED_INDEPENDENT',G.max(0).tolist(),shape.tolist(),ends.tolist(),shoot.tolist(),flush=True)
if __name__=='__main__':main()
