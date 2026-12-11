"""Closed staggered saddle spheres, with all fit corrections ambient diffeomorphisms."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64', True)
import jax.numpy as j

R=.60
DELTA=.035
TAU=.174
AX=j.array([1.,1.,2.7])


def derivatives(n,order,periodic=False,width=7):
    h=2*np.pi/n if periodic else 1/(n-1)
    mat=np.zeros((n,n))
    for i in range(n):
        start=i-width//2 if periodic else max(0,min(n-width,i-width//2))
        ii=start+np.arange(width)
        offset=ii-i
        V=np.array([offset**d for d in range(width)],dtype=float)
        rhs=np.zeros(width)
        rhs[order]=1 if order==1 else 2
        mat[i,ii%n]=np.linalg.solve(V,rhs)/h**order
    return j.array(mat)


def meridian(H,J,ns):
    s=np.linspace(0,1,ns)
    nodes,weights=np.polynomial.legendre.leggauss(64)
    def data(y):
        t=np.pi*(y-(y**(J+1)+1-(1-y)**(J+1))/(J+1))/(1-2/(J+1))
        return np.cos(t),np.sin(t)
    def quad(y):
        u=y[:,None]*(nodes[None]+1)/2
        c,z=data(u)
        return y*(c@weights)/2,y*(z@weights)/2
    C,Z=quad(s)
    length=2*H/Z[-1]
    rho=R+length*C
    w=H-length*Z
    rho[[0,-1]]=R
    w[[0,-1]]=[H,-H]
    return rho,w,length


def hard_axis(x,a,ell):
    # Both outer integrals have the same value, slope and second derivative
    # as the analytical hard coordinate at |x|=R. Their horizontal slope
    # is strictly positive beyond the join.
    b=1+a*a
    ax=j.abs(x)
    h=j.minimum(ax,R)
    m=j.sqrt(1-b*h*h)
    A0=.5*(h*m+j.arcsin(j.sqrt(b)*h)/j.sqrt(b))
    V0=.5*h*h
    t=j.maximum(0.,ax-R)
    sr=j.sqrt(1-b*R*R)
    der=b*R/sr
    # A' = sr - der*t*exp(-t/ell)
    #      + (1-sr)*(1-(1+t/ell)*exp(-t/ell)).
    ex=j.exp(-t/ell)
    I0=ell*(1-ex)
    I1=ell*ell*(1-(1+t/ell)*ex)
    Ae=sr*t-der*I1+(1-sr)*(t-I0-I1/ell)
    # V' = (R+(1+R/ell)*t)*exp(-t/ell).
    Ve=R*I0+(1+R/ell)*I1
    return j.sign(x)*(A0+Ae),V0+Ve


def features(x,nf):
    z=j.tanh(x)
    allf=[j.ones_like(x),z,2*z*z-1,4*z**3-3*z,8*z**4-8*z*z+1]
    return j.stack(allf[:nf],axis=-1)


class Model:
    def __init__(self,H,J,width,ell,layers,nj,nf,nt,ns,nq,fine=False):
        self.H,self.width,self.ell=H,width,ell
        self.layers,self.nj,self.nf=layers,nj,nf
        self.ns,self.nq=ns,nq
        self.ne=1 if nt==1 else 3
        self.angles=np.linspace(0,np.pi/2,nt)
        lam=np.sin(2*self.angles)**2 if fine else np.linspace(0,1,nt)
        self.lam=j.array(lam)
        self.clock=j.stack([j.ones(nt),self.lam,self.lam*(1-self.lam)],axis=-1)[:,:self.ne]
        self.amp=j.exp(DELTA*self.lam)[:,None,None]
        rho,z,self.length=meridian(H,J,ns)
        q=2*np.pi*np.arange(nq)/nq
        self.q=j.broadcast_to(j.array(q)[None,None,:],(nt,ns,nq))
        self.r=j.broadcast_to(j.array(rho)[None,:,None],self.q.shape)
        self.w=j.broadcast_to(j.array(z)[None,:,None],self.q.shape)
        self.js=j.arange(nj+1)
        self.ds=derivatives(ns,1)
        self.dss=derivatives(ns,2)
        self.dq=derivatives(nq,1,True)
        self.dqq=derivatives(nq,2,True)
        self.shape=(self.ne,layers,4,nf,nj+1)

    def geom(self,flat):
        c=j.reshape(flat,self.shape)
        co=j.einsum('te,elcfj->tlcfj',self.clock,c)
        q,r,w=self.q,self.r,self.w
        for il in range(self.layers):
            def signals(channel,z):
                return j.einsum('tsqf,tfj->tsqj',features(z,self.nf),co[:,il,channel])
            def scalar(channel,z):
                return j.sum(signals(channel,z)*j.cos(2*q[:,:,:,None]*self.js),axis=-1)
            d=j.maximum(0.,r-R)
            ps=d*d/(self.width**2+d*d)
            r=r+d*j.expm1(1.10*ps*j.tanh(scalar(0,w/self.H)))
            d=j.maximum(0.,r-R)
            mask=d**3/(self.width**3+d**3)
            angular=signals(1,.65*w/self.H+.8*d/self.width)[:,:,:,1:]
            angular=.82*angular/(1+j.sum(j.sqrt(angular*angular+1e-12),axis=-1,keepdims=True))
            q=q+mask*j.sum(angular*j.sin(2*q[:,:,:,None]*self.js[1:])/(2*self.js[1:]),axis=-1)
            arg=d/self.width-1
            scale=.75*j.tanh(scalar(2,arg))
            shift=.35*j.tanh(scalar(3,arg))
            w=j.exp(mask*scale)*w+mask*shift
        x,u=hard_axis(r*j.cos(q),self.amp,self.ell)
        y,v=hard_axis(r*j.sin(q),1/self.amp,self.ell)
        return j.stack([x,y,w+self.amp*u-v/self.amp],axis=-1)

    def evaluate(self,flat,guard,reg,report=False):
        X=self.geom(flat)
        S=j.einsum('ij,tjqc->tiqc',self.ds,X)
        T=j.einsum('ij,tsjc->tsic',self.dq,X)
        SS=j.einsum('ij,tjqc->tiqc',self.dss,X)
        ST=j.einsum('ij,tjqc->tiqc',self.ds,T)
        TT=j.einsum('ij,tsjc->tsic',self.dqq,X)
        dot=lambda a,b:j.sum(a*b,axis=-1)
        EE,FF,GG=dot(S,S),dot(S,T),dot(T,T)
        mean=lambda z:j.mean(z,axis=(0,2),keepdims=True)
        e=(EE-mean(EE))/self.length**2
        f=FF/(self.length*R)
        g=(GG-mean(GG))/R**2
        cr=j.cross(S,T)
        ar=j.sqrt(j.maximum(dot(cr,cr),1e-20))
        N=cr/ar[:,:,:,None]
        b11,b12,b22=dot(N,SS),dot(N,ST),dot(N,TT)
        rr=dot(X,X)
        roll=dot(X,N*AX)-TAU*dot(N,N*AX)
        # The two fixed caps have an exact common metric. On this whole
        # shoulder the initial radial target is eliminated across all poses.
        loss=j.mean(e*e+2*f*f+g*g)+.06*j.mean(e**4+g**4+2*f**4)
        relu=lambda z:j.maximum(0.,z)
        loss+=guard*(12*j.mean(relu(-roll)**2)+12*j.mean(relu(rr-.884**2)**2)
                   +j.mean(relu(.38-ar/(self.length*R))**2))
        for d in range(8):
            u=np.cos(np.pi*d/8)/self.length
            v=np.sin(np.pi*d/8)/R
            M=EE*u*u+2*FF*u*v+GG*v*v
            B=b11*u*u+2*b12*u*v+b22*v*v
            loss+=guard*.045*j.mean(relu(j.abs(B)/j.maximum(M,.03)-5.65)**2)/8
        loss+=reg*j.sum(flat*flat)
        if not report:return loss
        H=(b11*GG-2*b12*FF+b22*EE)/(2*ar*ar)
        K=(b11*b22-b12*b12)/(ar*ar)
        cv=j.abs(H)+j.sqrt(j.maximum(0.,H*H-K))
        peak=0.
        if len(self.angles)>1:
            for i,t in enumerate(self.angles):
                step=round(t*self.nq/(2*np.pi))
                if abs(step-t*self.nq/(2*np.pi))>1e-8:
                    raise ValueError('phase grid must be exact')
                peak=j.maximum(peak,j.max(j.abs(j.roll(EE[i],-step,axis=1)-EE[0])/EE[0]))
                peak=j.maximum(peak,j.max(j.abs(j.roll(GG[i],-step,axis=1)-GG[0])/GG[0]))
                peak=j.maximum(peak,j.max(j.abs(j.roll(FF[i],-step,axis=1)-FF[0])/j.sqrt(EE[0]*GG[0])))
        return j.array([loss,peak,j.max(j.abs(EE/mean(EE)-1)),j.max(j.abs(f)),
                        j.max(j.abs(GG/mean(GG)-1)),j.max(cv),j.min(roll),j.min(ar/(self.length*R)),
                        2*j.sqrt(j.max(rr[0])),2*j.sqrt(j.max(rr))])


def main():
    name=os.environ['STAGGERED_SADDLE']
    args={'round':(.292,30,.13,.083),'short':(.28,52,.11,.075),
          'deep':(.31,24,.15,.086)}[name]
    old=None
    records=[]
    data={}
    for i,(layers,nj,nf,nt,ns,nq,guard,reg,budget) in enumerate((
         (1,3,3,1,19,48,.04,1e-5,130),
         (2,4,4,3,25,64,.13,5e-6,220),
         (2,6,5,5,35,96,.23,2e-6,270))):
        model=Model(*args,layers,nj,nf,nt,ns,nq)
        c=np.zeros(model.shape)
        if old is not None:
            c[tuple(slice(0,v) for v in old.shape)]=old
        fun=jax.jit(jax.value_and_grad(lambda cc:model.evaluate(cc,guard,reg)))
        def obj(cc):
            v,d=fun(j.array(cc))
            return float(v),np.asarray(d,dtype=float)
        fit=minimize(obj,c.ravel(),jac=True,method='L-BFGS-B',
                     options={'maxiter':budget,'maxls':28,'maxcor':24,'ftol':1e-14,'gtol':1e-8})
        old=fit.x.reshape(model.shape)
        check=Model(*args,layers,nj,nf,1 if nt==1 else 17,2*ns-1,192,True)
        values=np.asarray(jax.jit(lambda cc:check.evaluate(cc,guard,reg,True))(j.array(fit.x)))
        keys=('loss','actual_initial_gram','radial_ss','radial_sq','radial_qq','principal','support',
              'min_scaled_area','initial_enclosing_diameter','all_enclosing_diameter')
        row=dict(zip(keys,map(float,values)))
        row.update(stage=i,it=int(fit.nit),nfev=int(fit.nfev),termination=str(fit.message),
                   fine=[1 if nt==1 else 17,2*ns-1,192])
        print('STAGGERED_SHELL',json.dumps(row,allow_nan=False),flush=True)
        records.append(row)
        data['stage'+str(i)]=old
        np.savez('staggered_shell.npz',**data,inputs=args,radius=R,delta=DELTA)
        jax.clear_caches()
    Path('staggered_shell.json').write_text(json.dumps(dict(name=name,params=args,stages=records),allow_nan=False)+'\n')


if __name__=='__main__':
    main()
