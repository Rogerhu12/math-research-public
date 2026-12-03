"""Read a single registered C2 position from the negative shoulder and the analytic positive disk."""
from math import pi
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import roots_legendre

import r938_fit_the_full_torsion_and_register_a_single_closed_position_to_each_true_spindle_disk as polar

orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def register(wa,u):
    u=np.asarray(u)%(2*pi);quad=np.floor(u/(pi/2)).astype(int)
    target=np.where(quad%2,(quad+1)*pi/2-u,u-quad*pi/2)
    lo=np.zeros_like(u);hi=lo+pi/2
    f=target.copy()
    for _ in range(60):
        b=wa.quarter(f)[:,0];err=b-target
        act=abs(err)>2e-14
        if not act.any():break
        lo=np.where(act&(err<0),f,lo);hi=np.where(act&(err>0),f,hi)
        n=f-err/wa.radius(f)[0]
        f=np.where(act,np.where((lo<n)&(n<hi),n,(lo+hi)/2),f)
    theta=np.where(quad%2,(quad+1)*pi/2-f,quad*pi/2+f)
    err=np.max(abs(wa.evaluate(theta)[0]-u))
    if err>2e-12:raise ArithmeticError('Original waist label was not recovered')
    return theta


def modes(primary):
    cf=np.fft.rfft(primary,axis=-2,norm='forward')
    out=np.zeros_like(cf)
    out[...,1::2,0]=cf[...,1::2,0].real
    out[...,1::2,1]=1j*cf[...,1::2,1].imag
    out[...,::2,2]=cf[...,::2,2].real
    return out,cf


class AngleRead:
    def __init__(self,wa,u,n):
        self.u=np.asarray(u);self.theta=register(wa,self.u)
        self.r,self.rt=wa.radius(self.theta);k=np.arange(n//2+1)
        weight=np.full(len(k),2.);weight[[0,-1]]=1.
        self.E=weight*np.exp(1j*np.outer(self.theta,k));self.k=k

    def all(self,cf):
        k=self.k;E=self.E
        y=(E@cf).real
        yt=((E*(1j*k))@cf).real
        ytt=((E*(-k*k))@cf).real
        r=self.r[:,None];rt=self.rt[:,None]
        return np.stack((y,yt/r,ytt/r**2-rt*yt/r**3),axis=-3)


def mask(t,a,b):
    z=np.clip((t-a)/(b-a),0,1)
    return np.stack((1-z**3*(10+z*(-15+6*z)), -30*z*z*(1-z)**2/(b-a),
                     -60*z*(1-z)*(1-2*z)/(b-a)**2))


def product(w,f):
    X,T,U,A,M,C=f
    a,b,c,d,e,g=w[...,None]
    return np.stack((a*X,a*T+b*X,a*U+c*X,a*A+2*b*T+d*X,
                     a*M+b*U+c*T+e*X,a*C+2*c*U+g*X))


def projected_station(wa,clock,s,angle,cf,origin):
    A=angle.all(cf);u=angle.u
    vals=np.stack([A[i,j] for i,j in orders])
    if s>=.005:return vals
    # Restore the analytic waist and its exact positively wide rotating disk in one position.
    # At s=0 the prescribed T and nN already have the exact constant and zero Fourier data.
    theta=angle.theta;n=np.stack((np.cos(theta),np.sin(theta),0*u),axis=-1)
    t=np.stack((-np.sin(theta),np.cos(theta),0*u),axis=-1)
    _,X0=wa.evaluate(theta)
    exact=np.stack((X0,wa.R*t,-wa.R*n/angle.r[:,None]))
    delta=exact-angle.all(origin[0])
    wr=mask(np.array(s),0.,.005)
    vals+=np.stack([wr[i]*delta[j] for i,j in orders])
    center=np.where(u<pi,pi/2,3*pi/2);distance=u-center
    ww=mask(abs(distance),.788,.799)
    ww[1]*=np.sign(distance)
    w=mask(np.array(s),.002,.004)
    both=np.stack([w[i]*ww[j] for i,j in orders])
    p,v,pp,_=clock.data(s);rho=wa.rhostar;angle_c=center+distance/rho
    er=np.stack((np.cos(angle_c),np.sin(angle_c),0*u),axis=-1)
    et=np.stack((-np.sin(angle_c),np.cos(angle_c),0*u),axis=-1)
    center_y=wa.R*(wa.B-rho)*np.where(u<pi,1.,-1.)
    h,wg=roots_legendre(18)
    z=s/2*np.dot(wg,np.sqrt(1-(rho*((s*(h+1)/2)/wa.R)**3/16)**2))
    zp=np.sqrt(1-(rho*v)**2);ez=np.array([0.,0.,1.])
    xc=rho*p*er+z*ez;xc[:,1]+=center_y
    circle=np.stack((xc,rho*v*er+zp*ez,p*et,
                    rho*pp*er-(rho*rho*v*pp/zp)*ez,v*et,-p*er/rho))
    return vals+product(both,circle-vals)


def inside_shoulder(wa,clock,angle,s,knots,coeffs):
    """First interpolate the uncorrected three radial traces, then impose the analytic waist and hard disk."""
    j=int(np.clip(np.searchsorted(knots,s,side='right')-1,0,len(knots)-2))
    length=knots[j+1]-knots[j];x=(s-knots[j])/length
    vals=[]
    for i in range(3):
        raw=np.zeros_like(coeffs[j][0])
        for side,cf in (('left',coeffs[j]),('right',coeffs[j+1])):
            for r in range(3):
                raw+=polar.hermite_weight(x,side,r,i,length,1.)*cf[r]
        vals.append(raw)
    return projected_station(wa,clock,s,angle,np.array(vals),coeffs[0])


class CompleteTrial:
    def __init__(self,wa,clock,cf,cap,H,L):
        self.wa,self.clock,self.cf,self.cap,self.H,self.L=wa,clock,cf,cap,H,L
        self.n=2*(cf.shape[-2]-1)

    def boundary(self,u):
        left=AngleRead(self.wa,u,self.n).all(self.cf)
        right=polar.rim_angular(self.cap,u)
        right[0,0,:,2]+=self.H
        return left,right

    def bridge(self,x,u):
        left,right=self.boundary(u);result=[]
        for i,j in orders:
            val=np.zeros((len(x),len(u),3))
            for lab,endpoint in (('left',left),('right',right)):
                for r in range(3):
                    val+=polar.hermite_weight(x,lab,r,i,self.L,1.)[:,None,None]*endpoint[r,j]
            result.append(val)
        return np.stack(result)


def measures(W,radius,p=None):
    X,T,U,A,M,C=W;cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
    if np.any(area<1e-12):
        return dict(regular=False,area_min=float(area.min()))
    N=cross/area[...,None]
    D=np.stack((T,U),axis=-2);I=D@D.swapaxes(-1,-2);II=np.zeros_like(I)
    for i,j,part in ((0,0,A),(0,1,M),(1,1,C)):
        II[...,i,j]=II[...,j,i]=np.sum(part*N,axis=-1)
    L=np.linalg.cholesky(I);inv=np.linalg.inv(L)
    k=np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))
    dot=np.sum(N[...,:2]*X[...,:2],axis=-1);n2=np.sum(N[...,:2]**2,axis=-1)
    art=dict(regular=True,area_min=float(area.min()),curvature_peak=float(abs(k).max()),
             centered_radius_max=float(np.linalg.norm(X,axis=-1).max()),
             min_horizontal_support_margin=float((dot-radius*n2).min()))
    if p is not None:
        div=np.array([np.ones_like(p),1/p]).T
        g=I*div[:,None,:,None]*div[:,None,None,:]
        art['gram_peak']=float(np.max(abs(np.linalg.eigvalsh(g)-1)))
    return art
