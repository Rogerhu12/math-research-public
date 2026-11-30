"""One supported planar section, its actual positive Fourier clock and the two implicit material derivatives."""
from functools import lru_cache
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,compose,prod
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import smooth_jet
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import layout,S
from r938_one_weakly_bent_reference_and_its_polynomial_planar_velocity_fields import (
    template,clock_jet,angle_polynomial,WEAK,LEFT,RIGHT)
from r938_arclength_on_nested_turning_curves_and_the_complete_cartesian_second_jet import (
    shifted_argument,moments,coefficients,partials)
PI=np.pi
SAMPLES=1024
DEGREE=160

def sinjet(x):return compose(x,np.sin(x[:,0]),np.cos(x[:,0]),-np.sin(x[:,0]))
def cosjet(x):return compose(x,np.cos(x[:,0]),-np.sin(x[:,0]),-np.cos(x[:,0]))
def powerjet(x,k):
    a=x[:,0]
    return compose(x,a**k,k*a**(k-1),k*(k-1)*a**(k-2))

def beta_jet(U,H):
    clock=angle_polynomial();u=U[:,0];s=np.clip(u,LEFT,RIGHT)
    inside=(u>LEFT)&(u<RIGHT)
    d=compose(U,PI*clock(s,1)*inside,PI*clock(s,2)*inside,PI*clock(s,3)*inside)
    return constant(np.ones(len(U)))+WEAK*prod(H,d)

def jets_for_angles(R,H,p):
    cs=cosjet(p);sn=sinjet(p);U=prod(R,cs);beta=beta_jet(U,H)
    raw=cs+1j*prod(beta,sn)
    norm=powerjet(prod(raw.real,raw.real)+prod(raw.imag,raw.imag),.5)
    n=prod(raw,powerjet(norm,-1))
    return U,sn,cs,beta,n,prod(R,norm)

@lru_cache(maxsize=420)
def radial_data(s):
    # Use p=0 for the genuine common meridian data, including its two radial derivatives.
    F=template(np.array([s,0.,0.]),np.array([0.,0.,0.]))[0]
    R=F[:,0].copy();H=F[:,2].copy();H[0]+=1.
    R[[2,4,5]]=0.;H[[2,4,5]]=0.
    p=constant(2*PI*np.arange(SAMPLES)/SAMPLES)
    rr=np.broadcast_to(R,(SAMPLES,6));hh=np.broadcast_to(H,(SAMPLES,6))
    speed=jets_for_angles(rr,hh,p)[-1]
    # This is the Fejer mean of the discrete measure with positive speed weights.
    # In real arithmetic its values are bounded between the nodal extrema.
    fft=(np.fft.rfft(speed,axis=0)/SAMPLES).real[:DEGREE+1]
    k=np.arange(1,DEGREE+1)
    fft[1:]*=(2*(1.-k/(DEGREE+1)))[:,None]
    return R,H,fft

def integral(p,coeff):
    # Integrate the finite Fourier primitive itself, including its radial variations.
    k=np.arange(1,len(coeff));angle=p[:,0,None]*k
    si=np.sin(angle);co=np.cos(angle)
    def one(col):
        c=coeff[1:,col];v=coeff[0,col]*p[:,0]+si@(c/k)
        return v,coeff[0,col]+co@c,si@(-k*c)
    value,dp,dpp=one(0);ds,dsp,_=one(1);dss=one(3)[0]
    I=compose(p,value,dp,dpp)
    I[:,1]+=ds;I[:,3]+=dss+2*dsp*p[:,1];I[:,4]+=dsp*p[:,2]
    return I

def support_data(R,H,p):
    U,sn,cs,beta,n,speed=jets_for_angles(R,H,p)
    n2=prod(n,n);n4=prod(n2,n2)
    f=(21*n2.real-n4.real)/20
    fp=(-42*n2.imag+4*n4.imag)/20
    J=-63*n2.imag/40+3*n4.imag/16
    q=(-63*n2.real+15*n4.real)/20
    return U,sn,n,speed,prod(n,f+1j*fp),J,q

def finite_inverse(R,H,p,kappa,coeff):
    # Scalar inversion on an increasing 2pi lift with the same half-period increments.
    # A separate derivative with argument first derivative 1 gives the actual denominator.
    target=integral(p,coeff);freq=np.arange(1,len(coeff));P=angle_polynomial()
    r,h,k=R[:,0],H[:,0],kappa[:,0]
    def value(x):
        cs=np.cos(x);sn=np.sin(x);u=r*cs
        slope=1+PI*WEAK*h*P(np.clip(u,LEFT,RIGHT),1)*((u>LEFT)&(u<RIGHT))
        n=cs+1j*slope*sn;n/=np.abs(n);n2=n*n
        J=-63*n2.imag/40+3*(n2*n2).imag/16
        return coeff[0,0]*x+np.sin(x[:,None]*freq)@(coeff[1:,0]/freq)+k*J
    lo=np.zeros(len(p));hi=np.full(len(p),2*PI)
    for _ in range(52):
        mid=(lo+hi)/2;mask=value(mid)<target[:,0]
        lo=np.where(mask,mid,lo);hi=np.where(mask,hi,mid)
    actual=(lo+hi)/2
    for seam in (0.,PI,2*PI):actual=np.where(p[:,0]==seam,seam,actual)
    v=constant(actual);v[:,2]=1.
    def err(v):return integral(v,coeff)+prod(kappa,support_data(R,H,v)[5])-target
    # R,H,kappa are independent of p. Remove the target derivative before reading the denominator.
    den=err(v)[:,2]+target[:,2]
    if np.min(den)<=.53:raise ArithmeticError('nonpositive finite support-clock slope')
    v[:,2]=0.;res=err(v)
    v[:,1:3]-=res[:,1:3]/den[:,None];v[:,3:]-=err(v)[:,3:]/den[:,None]
    return v,float(np.max(np.abs(err(v))))

def oval_at_radius(s,angles,t):
    rad,height,coeff=radial_data(float(s));n=len(angles)
    R=np.broadcast_to(rad,(n,6));H=np.broadcast_to(height,(n,6))
    p=constant(np.asarray(angles));p[:,2]=1.
    a=WEAK+(1.-WEAK)*S(t);A=constant(np.full(n,a))
    k=(a-WEAK)*PI/2*prod(H,constant(np.ones(n))-smooth_jet((H-constant(.05))/.045))
    v,err=finite_inverse(R,H,p,k,coeff)
    U,sn,norm,speed,change,J,q=support_data(R,H,v)
    ell=U+PI*WEAK*prod(H,clock_jet(U)[0]-constant(.5))+prod(k,change.real)
    y=prod(R,sn)+prod(k,change.imag)
    loc,err2=shifted_argument(U,H,A,ell);X,dx=clock_jet(loc)
    I=moments(loc[:,0]);C=coefficients(A[:,0]);center=partials(loc,A,X,dx,I,C,LEFT-1j)
    angle=PI*prod(A,X);e=np.exp(-1j*angle[:,0]);T=compose(angle,e,-1j*e,-e)
    physical=center+1j*prod(H,T)
    actual=np.stack((physical.real,y,physical.imag),axis=-1)
    return actual,loc,1j*T,dict(arclength_inverse=err,bending_layer_inverse=err2)

def overview(s,p,t):
    k0,k1,k2,k3,end=layout();valid=(s>k2)&(s<k3)
    out=[];worst=np.zeros(2)
    for r in np.unique(s[valid]):
        if not 0<radial_data(float(r))[1][0]<.095:continue
        ids=np.flatnonzero(s==r)
        result,loc,normal,errs=oval_at_radius(r,p[ids],t)
        worst=np.maximum(worst,[errs['arclength_inverse'],errs['bending_layer_inverse']])
        out.append((ids,result,loc,normal))
    return out,worst.tolist()
