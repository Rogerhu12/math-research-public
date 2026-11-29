"""A single smooth R881 angular-velocity word at actual offset world points."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander
import positive_macro_lip_flow as original

dot=original.dot


def word_shape(sp):
    return (5,1+2*sp["flow_longitude_modes"],1+sp["flow_phase_modes"])


def lift(coeff,sp):
    result=np.zeros(word_shape(sp))
    if coeff is not None:
        for j in range(min(coeff.shape[1],result.shape[1])):
            nt=min(coeff.shape[2],result.shape[2])
            result[:,j,:nt]=coeff[:,j,:nt]
    return result


def azimuth(tau,n):
    k=np.arange(1,n+1)
    phase=tau[...,None]*k
    c,s=np.cos(phase),np.sin(phase)
    out=np.empty(tau.shape+(1+2*n,))
    deriv=np.zeros_like(out);out[...,0]=1.
    out[...,1::2]=c;out[...,2::2]=s
    deriv[...,1::2]=-s*k;deriv[...,2::2]=c*k
    return out,deriv


def spatial(x,y):
    u,v=np.tanh(x/.50),np.tanh(y/.32)
    a=(1-u*u)/.50;b=(1-v*v)/.32
    one=np.ones_like(u);zero=0*u
    return (np.stack((one,u,v,u*u-v*v,2*u*v),axis=-1),
            np.stack((zero,a,zero,2*u*a,2*v*a),axis=-1),
            np.stack((zero,zero,b,-2*v*b,2*u*b),axis=-1))


class Word:
    def __init__(self,coeff,alpha,cap):
        self.coeff=coeff;self.cap=cap
        self.time=chebvander(np.asarray([2*alpha-1]),coeff.shape[2]-1)[0]
        self.active=coeff@self.time

    def basis(self,x,y,tau):
        shape,sx,sy=spatial(x,y)
        ang,at=azimuth(tau,(self.coeff.shape[1]-1)//2)
        modes=ang@self.active.T
        arg=dot(shape,modes)/self.cap
        add=np.tanh(arg);slope=1-add*add
        denom=x*x+16*y*y
        if np.any(denom<=1.e-18):
            raise ArithmeticError("a measured offset approaches the flow center")
        turn=15*x*y/denom
        dx=(15*y-2*x*turn)/denom
        dy=(15*x-32*y*turn)/denom
        return (turn+self.cap*add,dx+slope*dot(sx,modes),dy+slope*dot(sy,modes),
                slope*dot(shape,at@self.active.T),shape,ang,slope)


def packet(F,n,delta,alpha,height,word,derivatives=False):
    expanded=np.asarray(delta)[...,None]
    er,et,b,bp,h,hp,x,y,R,A,B=original.sector(F,n,expanded,alpha,height)
    tau=np.arctan2(er[...,1],er[...,0])
    omega,ox,oy,ot,shape,angles,limiter=word.basis(x,y,tau)
    p=x-omega*y;q=y+omega*x
    V=p[...,None]*er
    V[...,2]+=h*p+q
    magnitude=np.linalg.norm(V,axis=-1)
    if np.any(magnitude<=1.e-13):
        raise ArithmeticError("rotating physical field has zero measured speed")
    unit=V/magnitude[...,None]
    value=dot(n,unit);raw=dot(n,V)
    nominal=(A+16*B)
    if not derivatives:
        return value,raw,omega,np.hypot(x,y),R,nominal
    cot=(n-value[...,None]*unit)/magnitude[...,None]
    gp=dot(cot,er)+h*cot[...,2];gq=cot[...,2]
    gow=x*gq-y*gp
    gx=gp+omega*gq+gow*ox
    gy=gq-omega*gp+gow*oy
    gt=p*(dot(cot,et)+hp*gq)+gow*ot+gx*1.5*np.sin(b)*bp-R*hp*gy
    gyworld=(gx-gy*h)[...,None]*er+(gt/R)[...,None]*et
    gyworld[...,2]+=gy
    return value,gyworld,unit+expanded*gyworld,shape,angles,gow*limiter


class Residual:
    """All nine actual offsets choose the worst normalized sign at each material site."""
    def __init__(self,j,orientation,alpha,height,coeff,sp,scale):
        n,area=original.direction(j,orientation)
        word=Word(coeff,alpha,sp["flow_word_cap"])
        where=np.zeros_like(area);best=np.full_like(area,np.inf)
        self.count=0
        for d in original.OFFSETS:
            value=packet(j[...,0,:],n,d,alpha,height,word)[0]
            where=np.where(value<best,d,where);best=np.minimum(best,value);self.count+=value.size
        value,gpos,gdir,self.shape,self.angles,coeff_factor=packet(j[...,0,:],n,where,alpha,height,word,True)
        normal=orientation*(gdir-dot(gdir,n)[...,None]*n)/area[...,None]
        self.grads=np.stack((gpos,np.cross(j[...,2,:],normal),np.cross(normal,j[...,1,:])),axis=-2)
        factor=-scale*(value<sp["flow_training_margin"])
        self.grads*=factor[...,None,None]
        self.factor=coeff_factor*factor
        self.time=word.time
        self.r=scale*np.maximum(sp["flow_training_margin"]-value,0.)
        self.least=float(value.min())
        self.negative=int(np.count_nonzero(value<=0))

    def forward(self,j,coef):
        z=(self.angles@(coef@self.time).T)*self.shape
        result=self.factor*np.sum(z,axis=-1)
        if j is not None:
            result+=np.sum(self.grads*j[...,:3,:],axis=(-2,-1))
        return result.ravel()

    def pull(self,y,move):
        a=y.reshape(self.r.shape)
        d=self.shape.shape[-1];m=self.angles.shape[-1]
        b=(self.shape*(a*self.factor)[...,None]).reshape(-1,d).T@self.angles.reshape(-1,m)
        gradient=b[...,None]*self.time
        if not move:return None,gradient
        j=np.zeros(a.shape+(6,3));j[...,:3,:]=self.grads*a[...,None,None]
        return j,gradient
