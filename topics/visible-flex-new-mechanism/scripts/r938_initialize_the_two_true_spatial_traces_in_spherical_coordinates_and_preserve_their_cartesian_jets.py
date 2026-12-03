"""Cartesian and spherical-coordinate trial maps with exactly the same two prescribed spatial jets."""
import math
import numpy as np
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as geom

def mul(A,B):
    out=np.zeros_like(A,dtype=np.result_type(A,B))
    for i,j in np.ndindex(3,3):
        for k in range(i+1):
            for h in range(j+1):
                out[i,j]+=A[k,h]*B[i-k,j-h]
    return out


def analytic(A,kind):
    """Rectangular Taylor coefficients through radial and angular order two, including their mixed terms."""
    z=A[0,0];delta=A.copy();delta[0,0]=0
    power=np.zeros_like(A);power[0,0]=1
    out=np.zeros_like(A,dtype=complex)
    for j in range(5):
        if kind=='log':b=np.log(z) if not j else ((-1)**(j-1)/j)/z**j
        else:b=np.exp(z)/math.factorial(j)
        out+=power*b
        power=mul(power,delta)
    return out


def spherical(A,u):
    fac=np.array([1,1,2]);den=fac[:,None,None]*fac[None,:,None]
    x,y,z=(A[...,k]/den for k in range(3))
    lh=analytic(x+1j*y,'log')
    hr=analytic(lh.real,'exp').real
    polar=analytic(hr+1j*z,'log')
    alpha=lh.imag.copy();alpha[0,0]=np.angle((x[0,0]+1j*y[0,0])*np.exp(-1j*u));alpha[0,1]-=1
    if np.max(abs(alpha[0,0]))>=np.pi-.01:raise ArithmeticError('Azimuth lift crosses the chosen branch')
    return np.stack((polar.real*den,polar.imag*den,alpha*den),axis=-1)


def interpolate(x,left,right,L):
    """Straight coordinate interpolation plus compact, disjoint end corrections to first and second jets."""
    out=np.zeros((3,3,len(x),left.shape[2],3))
    slope=(right[0]-left[0])/L
    for j in range(3):
        out[0,j]=(1-x[:,None,None])*left[0,j]+x[:,None,None]*right[0,j]
        out[1,j]=slope[j]
        for side,end in (('left',left),('right',right)):
            for i in range(3):
                for k,w,source in ((1,.42,end[1,j]-slope[j]),(2,.19,end[2,j])):
                    h=geom.polar.hermite_weight(x,side,k,i,L,w)
                    out[i,j]+=h[:,None,None]*source
    return out


def spherical_seed(x,u,L,left,right):
    q=interpolate(x,spherical(left,u),spherical(right,u),L)
    fac=np.array([1,1,2]);den=fac[:,None,None,None]*fac[None,:,None,None]
    logR,beta,az=(q[...,k]/den for k in range(3))
    az[0,0]+=u;az[0,1]+=1
    a=analytic(logR+1j*beta,'exp')
    world=mul(a.real,analytic(1j*az,'exp'))
    return np.stack([den[i,j]*np.stack((world[i,j].real,world[i,j].imag,a[i,j].imag),axis=-1)
                     for i,j in geom.orders])


class Donor:
    def __init__(self,wa,cf,cap,H,L):
        self.wa,self.cf,self.cap,self.H,self.L=wa,cf,cap,H,L
        self.n=2*(cf.shape[-2]-1)

    def traces(self,u):
        reader=geom.AngleRead(self.wa,u,self.n)
        left=reader.all(self.cf);right=geom.polar.rim_angular(self.cap,u)
        right[0,0,:,2]+=self.H
        return reader,left,right

    def read(self,x,u,kind):
        ar,left,right=self.traces(u);L=self.L
        if kind=='spherical':
            W=spherical_seed(x,u,L,left,right)
        else:
            W=[]
            for i,j in geom.orders:
                out=np.zeros((len(x),len(u),3))
                for side,data in (('left',left),('right',right)):
                    for k in range(3):
                        out+=geom.polar.hermite_weight(x,side,k,i,L,1.)[:,None,None]*data[k,j]
                W.append(out)
            W=np.stack(W)
            if kind=='localized':
                # Shorten the radial support only of successively higher angular modes of the left acceleration.
                for lo,hi,w in ((8,32,.48),(32,128,.19),(128,self.n//2+1,.065)):
                    sub=np.zeros_like(self.cf[2]);sub[lo:hi]=self.cf[2,lo:hi];part=ar.all(sub)
                    for a,(i,j) in enumerate(geom.orders):
                        h=geom.polar.hermite_weight(x,'left',2,i,L,w)-geom.polar.hermite_weight(x,'left',2,i,L,1.)
                        W[a]+=h[:,None,None]*part[j]
            elif kind!='original':raise ValueError(kind)
        Z=np.zeros_like(W)
        for k,(i,j) in enumerate(geom.orders):
            if j==0:Z[k,...,2]=geom.polar.hermite_weight(x,'right',0,i,L,1.)[:,None]
        for side,Y in ((0,left),(-1,right)):
            if np.max(abs(W[:,side]-np.stack([Y[i,j] for i,j in geom.orders])))>5.e-8:
                raise ArithmeticError('The new donor lost one of its two full registered endpoint jets')
        return W,Z
