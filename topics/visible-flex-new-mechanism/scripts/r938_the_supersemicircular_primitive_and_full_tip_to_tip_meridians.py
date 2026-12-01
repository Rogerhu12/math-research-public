"""The previous initial Cartesian primitive, a wider terminal turn and complete meridian rows."""
import numpy as np
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,W,R,SCALE,START,BREAKS,IS,S,theta,velocity,rule,constant,compose,prod,radial,position)
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import (
    free_columns,axial_displacement,changed_width,finite_base)
from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import (
    columns,full_partition,exponential,square)
from r938_true_spatial_directions_on_the_complete_rounded_strip import smooth

TURN=.215
ANGLE=9*np.pi/8
RAMP=.008
EDGE=(TURN*ANGLE+RAMP)/2
CUTS=np.unique(np.r_[BREAKS,-EDGE,-EDGE+RAMP,EDGE-RAMP,EDGE])

def total_angle(x,t):
    mix=S(t)
    a=(x+EDGE)/RAMP;b=(x-EDGE+RAMP)/RAMP
    theta1=np.where(x<=-EDGE,0.,np.where(x>=EDGE,ANGLE,RAMP*(IS(a)-IS(b))/TURN))
    def ds(v):
        v=np.clip(v,0.,1.)
        return 30*v*v*(1-v)**2
    new=(theta1,(S(a)-S(b))/TURN,(ds(a)-ds(b))/(RAMP*TURN))
    return tuple((1-mix)*START*z+mix*y for z,y in zip(theta(x),new))

def curved_base(material,t,reference):
    if t==0.:return reference
    u,y,h=np.moveaxis(material,-1,0);x=u[:,0]
    maximum=(1-S(t))*START*np.pi+S(t)*ANGLE
    P,dp,_=velocity(float(maximum/np.pi))
    a,k,kp=total_angle(x,t)
    tangent=P(a/maximum);derivative=dp(a/maximum)*k/maximum
    nodes,weights=rule();center=(np.minimum(x,-L/2)+L/2).astype(complex)
    for lo,hi in zip(CUTS[:-1],CUTS[1:]):
        width=np.clip(x-lo,0.,hi-lo);ids=np.flatnonzero(width>0.)
        if len(ids):
            xx=lo+width[ids,None]*(nodes+1.)/2
            center[ids]+=width[ids]*(P(total_angle(xx,t)[0]/maximum)@weights)/2.
    center+=np.maximum(x-L/2,0.)*P(1.)
    phase=compose(u,a,k,kp)
    e=np.exp(-1j*a);N=1j*compose(phase,e,-1j*e,-e)
    z=compose(u,center,tangent,derivative)+prod(h,N)
    return np.stack((z.real,y,z.imag),axis=-1)

def broad(material):
    u,y,h=np.moveaxis(material,-1,0);out=[]
    for c in (-.35,-.20,0.,.20,.35):
        z=(u-constant(c))/.155
        v=exponential(-square(z))
        for p in (v,prod(v,z),prod(v,y/.125),prod(v,h/.105),prod(v,square(z)),prod(v,prod(y/.125,h/.105))):
            out.append(p)
    return np.stack(out,axis=2)

def basis(material):
    old=columns(material)
    return np.concatenate((old,full_partition(material)-old,free_columns(material),broad(material)),axis=2)

class Meridians:
    def __init__(self,independent):
        phi=np.arange(8)*np.pi/4+(np.pi/16 if independent else 0.)
        self.angles=phi
        nodes,w=np.polynomial.legendre.leggauss(7 if independent else 4)
        pans=14 if independent else 12
        x=np.concatenate([(j+(nodes+1.)/2)*np.pi/pans for j in range(pans)])
        self.w=np.tile(w*np.pi/(2*pans),pans)
        b,p=np.meshgrid(x,phi)
        b=b.ravel();p=p.ravel()
        raw=np.zeros((3,len(b),6))
        for j,(v,d) in enumerate(((np.cos(b),-np.sin(b)),(np.sin(b)*np.cos(p),np.cos(b)*np.cos(p)),
                                    (np.sin(b)*np.sin(p),np.cos(b)*np.sin(p)))):
            raw[j,:,0]=SCALE[j]*v;raw[j,:,1]=SCALE[j]*d;raw[j,:,3]=-SCALE[j]*v
        self.M=radial(raw)
        self.f=position(self.M,START)
        self.ax=axial_displacement(self.M);self.lat=changed_width(self.M)
        self.B=basis(self.M)[:,1,:]
        self.blocks={}
    def read(self,t,q):
        if t not in self.blocks:
            base=finite_base(self.f,self.ax,self.lat,t)
            demo=curved_base(self.M,t,self.f)
            self.blocks[t]=(base[:,1],np.column_stack((self.B,(demo-base)[:,1,:])))
        v,B=self.blocks[t]
        U=v+B@q;n=np.linalg.norm(U,axis=1)
        if np.any(n<=1.e-14):raise ArithmeticError('singular curve tangent at meridian quadrature')
        count=len(self.angles);ss=n.reshape(count,-1)
        length=ss@self.w;unit=(U/n[:,None]).reshape(count,-1,3)
        J=np.einsum('v,pvj,pvd->pjd',self.w,B.reshape(count,len(self.w),-1),unit,optimize=True)
        return length,J
