"""Apply an entire projective transformation at each time and differentiate the true six jets."""
import numpy as np


def slab(z):
    # Let chi'=1 in the central slab and 0 outside its transition.
    # 1+chi-z chi' >= 1-.30-.35 globally, hence the radial map
    # x/(1+chi(c.x)) has a positive Jacobian and is proper.
    a=np.abs(z);t=np.clip((a-.25)/.10,0.,1.)
    rr=np.where(a<=.25,a,.25+.10*(t-2.5*t**4+3*t**5-t**6))
    first=np.where(a<=.25,1.,1-t**3*(10+t*(-15+6*t)))
    second=np.where((a>.25)&(a<.35),-300.*t*t*(1.-t)**2*np.sign(z),0.)
    return np.sign(z)*rr,first,second


class Denominator:
    def __init__(self,base,knots,ctrl,centers,basis):
        self.base=base;self.knots=np.asarray(knots);self.ctrl=np.asarray(ctrl)
        self.centers=np.asarray(centers);self.basis=basis

    def six(self,t,x):
        w=self.base.six(t,x)
        b=self.basis(self.knots,np.array([t]))[0]
        c=b@self.ctrl;o=b@self.centers
        z=w[:,0]-o
        raw=z@c
        ch,dch,ddch=slab(raw)
        den=1+ch
        inv=1/den[:,None]
        original=w[:,1:3]@c
        s=original*dch[:,None]
        q=(w[:,3:]@c)*dch[:,None]
        for k,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
            q[:,k]+=ddch*original[:,i]*original[:,j]
        out=np.empty_like(w)
        out[:,0]=o+z*inv
        out[:,1:3]=w[:,1:3]*inv[:,None]-z[:,None]*s[:,:,None]*inv[:,None]**2
        for k,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
            out[:,3+k]=w[:,3+k]*inv-(z*q[:,k,None]+w[:,1+i]*s[:,j,None]+w[:,1+j]*s[:,i,None])*inv**2+2*z*(s[:,i]*s[:,j])[:,None]*inv**3
        return out


def physical_work(T,Y,B,o):
    d=Y-o
    # Changing the origin o only adds an affine tangent variation when
    # differentiating a global projectivity. The principal angle is affine invariant.
    scalar=np.einsum('nid,nid->n',B,T)
    grad=-np.einsum('n,nd->d',scalar,d)-np.einsum('nid,nd,nij->j',B,d,T)
    affine_work=np.einsum('pia,pib->ab',T,B)
    return grad,affine_work


def proposals(E,Y,angle_time,times,knots,loads,basis):
    j=int(angle_time);d0,d1=loads
    means=np.array([np.mean(y,axis=0) for y in Y])
    center=np.array([means[np.argmin(abs(times-h))] for h in knots])
    g0,n0=physical_work(E[0],Y[0],d0,means[0])
    g1,n1=physical_work(E[j],Y[j],d1,means[j])
    clock=basis(knots,times)
    full=np.outer(clock[0],g0)+np.outer(clock[j],g1)
    out=[]
    # The phase smoothing spreads the extrema-driven direction across the
    # entire movie without changing time-parametrization or material labels.
    smooth=np.exp(-((knots[:,None]-knots[None,:])/(.15*knots[-1]))**2)
    for mode,g in [('two endpoints',full),('initial fixed',np.outer(clock[j],g1))]:
        coeff=-(smooth@g)
        if mode=='initial fixed':coeff*=np.sin(.5*np.pi*knots/knots[-1])[:,None]**2
        coeff/=(np.linalg.norm(coeff,axis=1).max()+1e-30)
        out.append((mode,coeff))
    return center,out,dict(first_gradient=g0.tolist(),second_gradient=g1.tolist(),
        affine_null_first=float(abs(n0).max()),affine_null_second=float(abs(n1).max()))
