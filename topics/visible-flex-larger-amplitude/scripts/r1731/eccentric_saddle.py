"""Intrinsic harmonic coordinates on eccentric saddle shoulders (R1727 dependencies)."""
import json
import os
from pathlib import Path
from math import comb
import numpy as np
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as j
import static_saddle as base

base.R=.26
base.RC=.34
base.C=.29
base.WMIN=.018
base.WMAX=.73
R=base.R


def smoothstep(x):
    y=j.clip(x,0.,1.)
    return y**3*(10+y*(-15+6*y))


def same_material_diagnostic(s,v,r,z,xshift,U):
    # Resample actual contours of a seam-locked material coordinate. All three
    # Gram rows are then evaluated at the true arclength of each physical loop.
    from scipy.interpolate import PchipInterpolator
    from scipy.integrate import cumulative_trapezoid
    U0=np.mean(U,axis=1)
    edge=np.clip(np.minimum(s,1-s)/.10,0,1)
    edge=edge**3*(10-15*edge+6*edge**2)
    V=U0[:,None]+edge[:,None]*(U-U0[:,None])
    minslope=float(np.min(np.diff(V,axis=0)/np.diff(s)[:,None]))
    if minslope<=0:return dict(clock_slope=minslope,actual_gram=None)
    nq=len(v)
    ch=np.linspace(0,1,129)
    full=np.stack([r*np.cos(v)+xshift,r*np.sin(v),z],axis=-1)
    Y=np.empty((len(ch),nq,3))
    for k in range(nq):
        score=V[:,k].copy()
        score[[0,-1]]=[0.,1.]
        if not np.all(np.diff(score)>0):return dict(clock_slope=minslope,actual_gram=None)
        Y[:,k]=PchipInterpolator(score,full[:,k],axis=0)(ch)
    kl=np.fft.fftfreq(nq,1/nq)
    kl[nq//2]=0
    dY=np.fft.ifft(1j*kl[None,:,None]*np.fft.fft(Y,axis=1),axis=1).real
    speed=np.linalg.norm(dY,axis=-1)
    vper=np.r_[v,2*np.pi]
    arc=cumulative_trapezoid(np.c_[speed,speed[:,:1]],vper,axis=1,initial=0.)
    q=2*np.pi*arc/arc[:,-1:]
    world=np.empty_like(Y)
    for i in range(len(ch)):
        for k in range(3):
            world[i,:,k]=np.interp(v,q[i],np.r_[Y[i,:,k],Y[i,0,k]])
    S=np.gradient(world,ch,axis=0,edge_order=2)
    A=np.fft.ifft(1j*kl[None,:,None]*np.fft.fft(world,axis=1),axis=1).real
    E,F,G=np.sum(S*S,axis=-1),np.sum(S*A,axis=-1),np.sum(A*A,axis=-1)
    # A full half turn moves the eccentric pole. All shifts are exact grid nodes.
    peak=0.
    rows=np.zeros(3)
    for step in range(0,nq//2+1,nq//32):
        vals=np.array([np.max(np.abs(np.roll(E,-step,axis=1)/E-1)),
                       np.max(np.abs(np.roll(F,-step,axis=1)-F)/np.sqrt(E*G)),
                       np.max(np.abs(np.roll(G,-step,axis=1)/G-1))])
        rows=np.maximum(rows,vals)
    return dict(clock_slope=minslope,actual_gram=float(np.max(rows)),all_rows=rows.tolist())


class Solver:
    def __init__(self,word,ns,nq,k,nf,mh,nh):
        self.H,self.B,self.T,vin,vout=word
        self.input=word
        self.m=base.Shell((self.H,self.B,vin,vout),ns,nq,k,nf)
        self.ns,self.nq,self.k,self.nf=ns,nq,k,nf
        self.shape=(k+1,nf+1)
        s,v=np.asarray(self.m.s),np.asarray(self.m.v)
        self.s,self.v=s,v
        self.F=j.array(np.cos(np.arange(nf+1)[:,None]*v))
        self.t=self.m.t0+self.m.I@j.concatenate([self.m.fixed[:2],
             j.broadcast_to(self.m.bud[None,:]/(base.N-3),(base.N-3,nq)),
             self.m.fixed[2:]],axis=0)
        # Shape-independent canonical Galerkin variations with zero rim trace.
        # Chebyshev nodes get closed positive trapezoid weights in s.
        w=np.gradient(s)
        w[[0,-1]]/=2
        self.w=j.array(np.repeat(w/nq,nq))
        ar=np.arange(1,mh+1)
        az=np.arange(nh+1)
        S=np.sin(np.pi*s[:,None]*ar)
        Sd=np.pi*ar*np.cos(np.pi*s[:,None]*ar)
        C=np.cos(v[:,None]*az)
        Cd=-az*np.sin(v[:,None]*az)
        def tensor(A,B):
            return j.array(np.einsum('im,jn->ijmn',A,B).reshape(ns*nq,-1))
        self.V,self.Vs,self.Vv=tensor(S,C),tensor(Sd,C),tensor(S,Cd)
        self.vin=vin
        self.gram_target_dim=8

    def run(self,p,guard,ret=False):
        m=self.m
        cs=p.reshape(self.shape)
        P=m.P.at[3:-3].add(m.Px@cs@self.F)
        W=base.WMIN+(base.WMAX-base.WMIN)*jax.nn.sigmoid(m.W@P)
        r=base.RC+W*j.sin(self.t)
        z=-base.C+W*j.cos(self.t)
        cv=j.cos(m.v)[None,:]
        sv=j.sin(m.v)[None,:]
        # A height-dependent horizontal shear is a global diffeomorphism.
        # This translation is exactly T on the full saddle and zero near the rim.
        slide=self.T*smoothstep((z+self.H-.023)/(self.H-R**2/2-.051))
        X=j.stack([r*cv+slide,r*sv,z],axis=2)
        S=j.einsum('ab,bqc->aqc',m.D,X)
        qd=lambda X,n=1:j.stack([m.qdiff(X[:,:,i],n) for i in range(3)],axis=2)
        V=qd(X)
        SS=j.einsum('ab,bqc->aqc',m.D,S)
        SV=qd(S)
        VV=qd(X,2)
        dot=lambda a,b:j.sum(a*b,axis=2)
        E,F,G=dot(S,S),dot(S,V),dot(V,V)
        cr=j.cross(S,V)
        J=j.sqrt(dot(cr,cr)+1.e-24)
        N=cr/J[:,:,None]
        a,b,c=(G/J).ravel(),(-F/J).ravel(),(E/J).ravel()
        w=self.w
        A=self.Vs.T@((w*a)[:,None]*self.Vs+(w*b)[:,None]*self.Vv)
        A+=self.Vv.T@((w*b)[:,None]*self.Vs+(w*c)[:,None]*self.Vv)
        rhs=-self.Vs.T@(w*a)-self.Vv.T@(w*b)
        co=j.linalg.solve(A,rhs)
        U=j.array(self.s)[:,None]+(self.V@co).reshape(self.ns,self.nq)
        gu=1+self.Vs@co
        gv=self.Vv@co
        grad=(a*gu*gu+2*b*gu*gv+c*gv*gv)/J.ravel()
        log=j.log(j.maximum(grad,1.e-12))
        Z=j.cos(np.pi*U.ravel()[:,None]*j.arange(self.gram_target_dim))
        wz=(w*J.ravel())
        fit=j.linalg.solve(Z.T@(wz[:,None]*Z)+1.e-10*j.eye(self.gram_target_dim),Z.T@(wz*log))
        res=log-Z@fit
        # Uniform flux density at BOTH physical boundary circles is necessary.
        fv=(a*gu+b*gv).reshape(self.ns,self.nq)/j.sqrt(G)
        bc=fv[j.array([0,-1])]
        bd=bc/j.maximum(j.mean(bc,axis=1,keepdims=True),1.e-5)-1
        ss,sv,vv=dot(SS,N),dot(SV,N),dot(VV,N)
        mean=(ss*G+vv*E-2*sv*F)/(2*J*J)
        K=(ss*vv-sv*sv)/(J*J)
        curv=j.abs(mean)+j.sqrt(j.maximum(mean**2-K,1.e-12))
        Xc=X-j.array([.35*self.T,0.,-.29])[None,None,:]
        rad=j.sqrt(dot(Xc,Xc))
        mismatch=j.sum(wz*res*res)/j.sum(wz)
        pos=lambda x:j.maximum(x,0.)
        loss=mismatch+.025*j.mean(res**4)+.3*j.mean(bd**2)+.3*j.mean(pos(.15-gu)**2)
        loss+=guard*(.025*j.mean(pos(curv-5.12)**2)+4*j.mean(pos(rad-.93)**2))
        loss+=2.e-5*j.sum(p*p)
        if not ret:return loss
        return [loss,res,bd,curv,rad,U,r,z,slide,J,gu]

def main():
    name=os.environ['ECCENTRIC_SADDLE']
    data={'near':(.47,.55,.50,.50,.53),'middle':(.53,.59,.57,.53,.56),
          'far':(.58,.62,.59,.56,.59)}[name]
    H,B,T,_,_=data
    Ar=(R*np.sqrt(1-2*R*R)+np.arcsin(np.sqrt(2)*R)/np.sqrt(2))/2
    anchor=(np.hypot(T+B+Ar,H+R**2/2)-np.hypot(B+Ar-T,H+R**2/2))/2
    rows=[]
    stages={}
    old=None
    for i,(ns,nq,k,nf,m,n,guard,its) in enumerate(((31,48,4,3,5,4,.12,160),
              (43,64,7,5,7,6,.25,250),(57,96,9,7,9,8,.40,340))):
        model=Solver(data,ns,nq,k,nf,m,n)
        p=np.zeros(model.shape)
        if old is not None:p[:old.shape[0],:old.shape[1]]=old
        fg=jax.jit(jax.value_and_grad(lambda x:model.run(x,guard)))
        def obj(x):
            f,d=fg(j.array(x))
            return float(f),np.asarray(d)
        fit=minimize(obj,p.ravel(),jac=True,method='L-BFGS-B',
                     options={'maxiter':its,'maxls':25,'maxcor':18,'ftol':1.e-13,'gtol':2.e-8})
        old=fit.x.reshape(model.shape)
        fresh=Solver(data,2*ns-1,2*nq,k,nf,m+3,n+3)
        out=jax.jit(lambda p:fresh.run(p,guard,True))(j.array(fit.x))
        loss,res,bd,curv,rad,U,r,z,slide,J,gu=map(np.asarray,out)
        row=dict(stage=i,physical=name,data=list(data),two_label_E3=float(anchor),
              nfev=int(fit.nfev),iterations=int(fit.nit),termination=str(fit.message),loss=float(loss),
              harmonic_max=float(np.max(np.abs(res))),boundary_flux=float(np.max(np.abs(bd))),
              dense_principal=float(curv.max()),radius_diameter=float(2*rad.max()),
              normU_min=float(gu.min()),min_immersion=float(J.min()),verification=[fresh.ns,fresh.nq,m+3,n+3])
        row.update(same_material_diagnostic(fresh.s,fresh.v,r,z,slide,U))
        rows.append(row)
        print('ECCENTRIC_RETURN',json.dumps(row,allow_nan=False),flush=True)
        stages['stage'+str(i)]=old
        np.savez('eccentric_saddle.npz',inputs=data,**stages)
        Path('eccentric_saddle.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
        jax.clear_caches()

if __name__=='__main__':
    main()
