"""Two independent material differentials on a soft cap inside the attained hard-waist hull."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial.transform import Rotation, Slerp

from r940_move_the_entire_fifth_cap_along_shared_material_height_bands_using_its_actual_initial_mirror_chords import compose,multiply


def switch(j):
    t=np.clip(j[:,0],0.,1.)
    return compose(j,t**3*(10.-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t))


def coordinates(first,azimuth,rho,height):
    e=np.array([np.cos(azimuth),np.sin(azimuth),0.])
    ep=np.array([-e[1],e[0],0.])
    transverse=first@ep
    side=-multiply(transverse,transverse)/(.55*rho*rho);side[:,0]+=.81/.55
    vertical=first[:,:,2].copy()
    high=vertical.copy();high[:,0]-=height+.002;high/=2*height
    whole=switch(high);weight=multiply(switch(side),whole)
    # Vertical motion uses each point's own true mirror chord over the entire cap.
    # Only its second, horizontal coordinate needs the protected waist section.
    return multiply(whole,vertical),-multiply(weight,first@e),e,ep


NODES,WEIGHTS=leggauss(16)
NODES=(NODES+1.)/2
WEIGHTS=WEIGHTS/2


def profile(value,scale,budget,order,sign):
    x=value/scale
    return value+sign*budget*value*x**order/(order+1),1.+sign*budget*x**order,sign*budget*order*x**(order-1)/scale


def raw_fields(coords,rho,height,rotation,frequency,scale=2.065):
    s,h,e,ep=coords
    x=s[:,0]/scale
    if max(np.max(abs(x)),np.max(abs(h[:,0]/scale)))>1+1e-10:
        raise ArithmeticError('strip exceeds the true initial diameter cap')
    # Keep all primitive integrals coherent with their literal first and second spatial jets.
    f1,f2=frequency
    phase=f1*x+f2*x*x;dphase=(f1+2*f2*x)/scale
    v=x[:,None]*NODES
    unit=np.exp(1j*phase);sample=np.exp(1j*(f1*v+f2*v*v))
    z=np.empty((len(s),6,3,3))
    for k,(sv,sh) in enumerate(((-1.,1.),(0.,-1.),(1.,1.))):
        order=k+1
        _,A,Ap=profile(s[:,0],scale,height/(3*scale),order,sv)
        B,Bp,Bpp=profile(h[:,0],scale,rho/(3*scale),order,sh)
        weights=1+sv*(height/(3*scale))*v**order
        primitive=s[:,0]*((sample*weights)@WEIGHTS)
        # The analytic zero-frequency primitive fixes the exact initial world.
        if f1==0. and f2==0.:primitive=profile(s[:,0],scale,height/(3*scale),order,sv)[0].astype(complex)
        one=compose(s,primitive,A*unit,(Ap+1j*A*dphase)*unit)
        two=compose(h,B,Bp,Bpp)
        frame=-one.real[:,:,None]*np.array([0.,0.,1.])+one.imag[:,:,None]*ep+two[:,:,None]*e
        z[:,:,:,k]=frame@rotation.T
    return z


class PhysicalStrip:
    def __init__(self,world,grid,times,hot,azimuth,rho,height):
        self.azimuth=azimuth;self.rho=rho;self.height=height;self.times=np.asarray(times)
        q=grid(14,31,.514,hot);first=world(0.,q);coords=coordinates(first,azimuth,rho,height)
        g0=first[:,1:3]@first[:,1:3].swapaxes(1,2)
        W=np.linalg.inv(np.linalg.cholesky(g0));f0=W@first[:,1:3]
        rotations=[np.zeros(3)]
        for axis in (coords[2],coords[3],np.array([0.,0.,1.])):
            rotations.extend(angle*axis for angle in (-1.65,-.66,.66,1.65))
        rotations=np.asarray(rotations)
        frequencies=np.array([[0.,0.],[-4.,0.],[4.,0.],[0.,-5.],[0.,5.],[-4.,4.],[4.,-4.]])
        feature=np.array([np.r_[r,k] for r in rotations for k in frequencies])
        # A single common rotation and a single bending angle apply to every spatial point at a knot.
        f,g=feature[:,:3],feature[:,3:]
        base=raw_fields(coords,rho,height,np.eye(3),[0.,0.])[:,1:3].mean(axis=-1)
        old=W@base
        fields=[]
        for rot,fr in zip(f,g):
            X=raw_fields(coords,rho,height,Rotation.from_rotvec(rot).as_matrix(),fr)
            fields.append(W@X[:,1:3].mean(axis=-1))
        cost=np.zeros((len(times),len(feature)))
        for i,t in enumerate(times):
            T=W@world(t,q)[:,1:3];raw=T@T.swapaxes(1,2)-np.eye(2)
            for k,J in enumerate(fields):
                A=T@J.swapaxes(1,2)-f0@old.swapaxes(1,2)
                ev=np.max(np.abs(np.linalg.eigvalsh(raw+.035*(A+A.swapaxes(1,2)))),axis=1)
                top=min(18,len(ev))
                cost[i,k]=np.max(ev)+.12*np.partition(ev,-top)[-top:].mean()
        separation=np.linalg.norm(f[:,None,:]-f[None,:,:],axis=2)**2+.055*np.linalg.norm(g[:,None,:]-g[None,:,:],axis=2)**2
        coeff=.018*max(1e-7,np.ptp(cost,axis=1).max());prev=np.full(len(feature),np.inf);prev[0]=0.;parents=[]
        for i in range(1,len(times)):
            obj=prev[:,None]+coeff*separation;idx=np.argmin(obj,axis=0)
            parents.append(idx);prev=cost[i]+obj[idx,np.arange(len(feature))]
        route=np.zeros(len(times),int);route[-1]=np.argmin(prev)
        for i in range(len(times)-1,0,-1):route[i-1]=parents[i-1][route[i]]
        self.knots=feature[route];self.slerp=Slerp(times,Rotation.from_rotvec(self.knots[:,:3]))

    def reference(self,z):
        return self.field(z,0.)

    def field(self,z,t):
        coords=coordinates(z,self.azimuth,self.rho,self.height)
        fr=np.array([np.interp(t,self.times,v) for v in self.knots[:,3:].T])
        return raw_fields(coords,self.rho,self.height,self.slerp(float(t)).as_matrix(),fr)
