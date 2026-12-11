"""Fit the local signed Gauss defect and the developed physical endpoint simultaneously on the mixed shoulder."""
import os,json
from pathlib import Path
import numpy as np
from scipy.linalg import solve
import jax
import jax.numpy as j
import spherical_cartan_shoulder as sph
import compensated_meridian as mother
import broad_physical_potential as bp
import mobile_rim_shoulders as mob

def true_second(pp):
    X,U,V,XX,XQ,QQ=pp;r=sph.norm(X)
    rx=sph.dot(X,U)/r;rq=sph.dot(X,V)/r
    return np.stack(((sph.dot(U,V)+sph.dot(X,XQ)-rx*rq)/r,(sph.dot(V,V)+sph.dot(X,QQ)-rq*rq)/r))

class Mixed(mob.Model):
    def __init__(self,ns,nq,t,base):
        super().__init__(ns,nq,t,base,9,3)
        self.core=self.nvar
        self.ix=sph.space(self.xx,5).shape[-1];self.freq=np.array([5,7,8,10,12,16])
        self.extra=(3,self.ix,len(self.freq));self.nvar+=int(np.prod(self.extra))
        T=np.stack((t/.021*np.exp(1-t/.021)*(1-t),(1-t)/.021*np.exp(1-(1-t)/.021)*t,4*t*(1-t)),axis=1)
        self.localT=j.asarray(T);self.localX=j.asarray(sph.space(self.xx,5))
        q=mob.linspaceq(nq);ang=q[:,None]*self.freq
        self.localQ=j.asarray(np.stack((np.cos(ang),-self.freq*np.sin(ang))))
        P,M=mother.physical(bp.Direct(base,True),self.xx,q);X,U,V,XX,XQ,QQ=P
        E,f,G,D,gx,gq=self.strongBase[0];N=sph.unit(np.cross(U,V));dot=sph.dot
        K=(dot(N,XX)*dot(N,QQ)-dot(N,XQ)**2)/D
        def gamma(J):
            a=dot(J,U);b=dot(J,V)
            return (G*a-f*b)/D,(E*b-f*a)/D
        self.Gamma=j.asarray(np.stack((*gamma(XQ),*gamma(QQ),K)))
        secP=true_second(P);secM=true_second(M)
        self.base2=j.asarray((1-t[None,:,None,None])*secP[:,None]+t[None,:,None,None]*secM[:,None])
        self.baset=j.asarray(self.strongBase[1])
        out=[]
        for ff,ss in ((P,secP),(M,secM)):
            y,rx,rq,xx=sph.norms(ff);xq,qq=ss;mx,mq,nx,nqv,K=np.asarray(self.Gamma)
            dd=1-(G*rx**2-2*f*rx*rq+E*rq**2)/D
            A=E-rx**2-y*(xx-gx*rx-gq*rq)
            B=f-rx*rq-y*(xq-mx*rx-mq*rq)
            C=G-rq**2-y*(qq-nx*rx-nqv*rq)
            out.append(float(np.max(np.abs((A*C-B*B)/D-y*y*K*dd)/(1+np.abs(y*y*K*dd)))))
        self.rawEnds=out
        if not np.isfinite(out).all() or max(out)>1.e-7:raise ValueError(('true analytic endpoint identity',out))
        self.wloc=1.
    def build(self,c):
        ff,*out=super().build(c[:self.core])
        C=j.einsum('ti,ijk->tjk',self.localT,c[self.core:].reshape(self.extra))
        a=j.einsum('dxj,tjk->dtxk',self.localX,C)
        vv=j.einsum('dtxk,qk->dtxq',a,self.localQ[0])
        vq=j.einsum('txk,qk->txq',a[0],self.localQ[1])
        ff.rad=ff.rad+j.stack((vv[0],vv[1],vq,vv[2]))
        return ff,*out
    def scalar(self,c):
        f,*_=self.build(c);caprad=sph.norms(j.moveaxis(f.cap,1,0),j);idx=j.array([0,1,3])
        dif=j.concatenate((f.waist_rad[idx]-f.rad[idx,:,0],caprad[idx]-f.rad[idx,:,-1]),axis=0)
        lift=j.einsum('dxb,btq->dtxq',f.herm,dif)
        C=j.einsum('ti,ijk->tjk',f.T,c[:f.nfield].reshape(f.shape))
        ma=j.einsum('dpj,tjk->dtpk',f.sx,C)
        vals=j.einsum('dtpk,qk->dtpq',ma,f.sq[0])
        y,rx,rq,xx=f.rad
        y=y+lift[0]+vals[0];rx=rx+lift[1]+vals[1];xx=xx+lift[2]+vals[2]
        rq=rq+sph.qq(lift[0],2)+j.einsum('tpk,qk->tpq',ma[0],f.sq[1])
        xq=sph.qq(rx-self.baset[1],2)+self.base2[0]
        qq=sph.qq(rq-self.baset[2],2)+self.base2[1]
        E,F,G,D,gx,gq=f.g;mx,mq,nx,nq,K=self.Gamma
        d=1-(G*rx*rx-2*F*rx*rq+E*rq*rq)/D
        A=E-rx*rx-y*(xx-gx*rx-gq*rq)
        B=F-rx*rq-y*(xq-mx*rx-mq*rq)
        C=G-rq*rq-y*(qq-nx*rx-nq*rq)
        ell=(A*C-B*B)/D-y*y*K*d
        # The actual unsoftened curvature-density is checked on the independent
        # positive grid. Its softened version is used only in the optimization.
        flat=ell*j.sqrt(D)/(j.maximum(1e-13,y)**2*j.maximum(1e-13,d)**1.5)
        soft=ell*j.sqrt(D)/(j.maximum(.10,y)**2*(.10+j.maximum(.001,d))**1.5)
        return ell,flat,soft,d
    def res(self,c):
        core=super().res(c);loc=self.scalar(c)[2]
        return j.concatenate((core,self.wloc*loc[:,::3].ravel()))
    def summary(self,c):
        ell,flat,soft,d=self.scalar(c);return j.stack((j.max(abs(ell)),j.max(abs(flat)),j.sqrt(j.mean(soft*soft)),j.min(d),
                              j.max(abs(ell[0])),j.max(abs(ell[-1]))))
def main():
    prior=np.load('positive-first/mobile-physical-rims.npz');base=prior['mother'];fixed=prior['fixedSeed'];cc=prior['controls']
    t=np.sort(np.r_[(1-np.cos(np.pi*np.arange(13)/12))/2,.0043,.012,.026,.974,.988,.9957])
    a=Mixed(38,91,t,base);b=Mixed(63,127,np.sort(np.r_[np.linspace(0.,1.,17),.005,.014,.032,.172,.482,.688,.968,.986,.995]),base)
    for f in (a,b):f.put_seed(fixed)
    c=np.zeros(a.nvar);c[:a.core]=cc
    g=np.asarray(a.parts(c)[0][...,1:]);ell=np.asarray(a.scalar(c)[2])
    weight=float(np.clip(.8*np.sqrt(np.mean(g*g))/max(1e-8,np.sqrt(np.mean(ell*ell))),.006,.60))
    a.wloc=weight;b.wloc=weight
    init=np.asarray(jax.jit(a.summary)(c));print('MIXED_GAUSS_CALIBRATION',weight,init.tolist(),flush=True)
    if not np.isfinite(init).all():raise ValueError(('baseline scalar interpolation',init))
    res=jax.jit(a.res);stat=jax.jit(b.stat);summary=jax.jit(b.summary)
    jac=jax.jit(jax.vmap(lambda e,z:jax.jvp(a.res,(z,),(e,))[1],in_axes=(0,None)))
    n=len(c);vec=np.cos(np.arange(n)*.172+.4);vec/=np.linalg.norm(vec)
    fd=(np.asarray(res(c+1e-6*vec))-np.asarray(res(c-1e-6*vec)))/2e-6
    jv=np.asarray(jac(np.repeat(vec[None],3,axis=0),c))[0]
    test=float(np.linalg.norm(fd-jv)/max(1e-9,np.linalg.norm(fd)))
    if not np.isfinite(test) or test>.004:raise ValueError(('Darboux and development differential',test))
    a0=np.asarray(stat(c));bound=.35*a0[3:5]
    if not np.isfinite(a0).all() or min(a0[:5])<=0:raise ValueError(('finite baseline',a0))
    eye=np.eye(n);damp=.001;hist=[];steps=28
    for it in range(steps):
        rr=np.asarray(res(c));w=np.sqrt(1+np.minimum(4.,abs(rr)/max(.001,float(np.quantile(abs(rr),.89))))**2)
        M=np.empty((len(rr),n))
        for k in range(0,n,3):
            ee=eye[k:k+3]
            if len(ee)<3:ee=np.vstack((ee,np.zeros((3-len(ee),n))))
            v=jac(ee,c);M[:,k:k+3]=np.asarray(v)[:min(n-k,3)].T*w[:,None]
        d=np.sum(M*M,axis=0);d=np.maximum(d,max(d)*1e-10+1e-13);y=w*rr
        step=solve(M.T@M+damp*np.diag(d),-M.T@y,assume_a='pos')
        step*=min(1.,.17/max(1e-8,np.quantile(abs(M@step/w),.998)))
        obj=float(np.mean(y*y));alpha=0.;last=None
        for v in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=c+v*step;tst=np.asarray(res(trial));value=float(np.mean((w*tst)**2))
            if not np.isfinite(value) or not value<obj*(1-1e-10):continue
            a1=np.asarray(stat(trial));last=a1.tolist()
            if not np.isfinite(a1).all() or min(a1[:3])<=.006 or np.min(a1[3:5]-bound)<=0:continue
            alpha=v;c=trial;a0=a1;obj=value;break
        damp=max(1.5e-5,damp*.75) if alpha else min(1.,damp*3)
        p=np.asarray(summary(c)).tolist();hist.append(dict(step=it,alpha=alpha,obj=obj,shape=a0.tolist(),last=last,gauss=p))
        print('MIXED_GAUSS_STEP',it,alpha,a0.tolist(),p,flush=True)
    ts=np.sort(np.r_[np.linspace(0.,1.,25),.0017,.0049,.0111,.0173,.0273,.0921,.3413,.7137,.9743,.9861,.9951,.9987])
    f=Mixed(113,193,ts,base);f.put_seed(fixed);f.wloc=weight
    st=np.asarray(jax.jit(f.stat)(c));sh=np.asarray(jax.jit(f.summary)(c));full=f.calib(c)
    cq=np.asarray(jax.jit(f.scalar)(c)[1]);h=f.field.h
    total=h*.5*np.sum(abs(cq[:,1::3])+abs(cq[:,2::3]),axis=1)
    full['absoluteCurvatureIntegralByTime']=np.max(total,axis=1).tolist()
    FF,*_=f.build(c);X,U,V=[np.asarray(z) for z in jax.jit(FF.run)(c[:FF.nfield])[-4:-1]]
    XX=np.gradient(U,f.field.h,axis=1,edge_order=2)
    XX[:,2:-2]=(U[:,:-4]-8*U[:,1:-3]+8*U[:,3:-1]-U[:,4:])/(12*f.field.h)
    QQ=sph.dq(V,2);XQ=sph.dq(U,2);N=sph.unit(np.cross(V,U));dot=sph.dot
    E=dot(U,U);b=dot(U,V);G=dot(V,V);D=E*G-b*b
    h=dot(N,XX);m=dot(N,XQ);k=dot(N,QQ);H=(G*h-2*b*m+E*k)/(2*D);K=(h*k-m*m)/D
    C=abs(H)+np.sqrt(np.maximum(H*H-K,0));full['sampledCurvatureByTime']=C.max(axis=(1,2)).tolist()
    if not np.isfinite(st).all() or not np.isfinite(sh).all() or not np.isfinite(C).all():raise ValueError('nonfinite whole shoulder')
    out=dict(steps=steps,weight=weight,check=test,analyticEnds=f.rawEnds,initial=init.tolist(),time=ts.tolist(),validation=full,stats=st.tolist(),gauss=sh.tolist(),history=hist)
    Path('mixed-spherical-shoulder.json').write_text(json.dumps(out,allow_nan=False))
    np.savez_compressed('mixed-spherical-shoulder.npz',controls=c,fixedSeed=fixed,fixedOrders=np.array([6,4,2]),mother=base,priorCore=a.core,extra=a.extra)
    print('INDEPENDENT_MIXED_GAUSS',st.tolist(),sh.tolist(),flush=True)
if __name__=='__main__':main()
