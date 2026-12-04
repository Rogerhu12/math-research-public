"""A round south marking patch followed by an open plane and an explicit cylindrical bending."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot,mag

def scale(t,x):
    return t[...,None]*x

class Receiver:
    def __init__(self,cut,bend,pole,azimuth=0.,start=.4):
        self.cut,self.bend,self.pole,self.start=cut,bend,pole,start
        self.sphere=2.;self.inner=.12;self.flat=.36
        self.az=azimuth
        self.c=np.array([np.cos(azimuth),np.sin(azimuth),0.])
        self.e=np.array([-np.sin(azimuth),np.cos(azimuth),0.])
        self.z=np.array([0.,0.,1.])
        nodes,weights=leggauss(20);self.pts=(nodes+1)/2;self.ws=weights/2
        self.plate=self.pole+self.dome_height(np.array(self.flat))
    def slope(self,r):
        x=np.clip((r-self.inner)/(self.flat-self.inner),0,1)
        w,wp,_=quintic(x);q=np.minimum(r,self.flat);s=np.sqrt(self.sphere**2-q*q)
        return (q/s*(1-w),self.sphere**2/s**3*(1-w)-q/s*wp/(self.flat-self.inner))
    def dome_height(self,r):
        r=np.asarray(r)
        # On the true circular part use the stable exact spherical sagitta.
        q=np.minimum(r,self.inner);h=q*q/(self.sphere+np.sqrt(self.sphere**2-q*q))
        v=np.clip(r-self.inner,0,self.flat-self.inner)
        return h+v*np.sum(self.ws*self.slope(self.inner+v[...,None]*self.pts)[0],axis=-1)
    def rolled(self,x):
        # The sign change makes the new sag even and the horizontal development odd.
        ax=np.abs(x);v=np.clip(ax-self.start,0,self.cut-self.start)
        arg=v[...,None]*self.pts/(self.cut-self.start);ang=self.bend*quintic(arg)[0]
        more=np.maximum(ax-self.cut,0.)
        X=np.sign(x)*(np.minimum(ax,self.start)+v*np.sum(self.ws*np.cos(ang),axis=-1)+more*np.cos(self.bend))
        Z=v*np.sum(self.ws*np.sin(ang),axis=-1)+more*np.sin(self.bend)
        w,wp,_=quintic(np.clip((ax-self.start)/(self.cut-self.start),0,1))
        beta=np.sign(x)*self.bend*w
        dbeta=self.bend*wp/(self.cut-self.start)
        return X,Z,beta,dbeta
    def jet(self,r,u):
        r,u=np.broadcast_arrays(r,u);co=np.cos(u-self.az);si=np.sin(u-self.az)
        x=r*co;y=r*si;xx,z,b,k=self.rolled(x)
        w,wp=self.slope(r);height=self.dome_height(r)
        tangent=scale(np.cos(b),self.c)+scale(np.sin(b),self.z)
        acc=scale(-k*np.sin(b),self.c)+scale(k*np.cos(b),self.z)
        X=scale(xx,self.c)+scale(y,self.e)+scale(self.pole+height+z,self.z)
        R=scale(co,tangent)+scale(si,self.e)+scale(w,self.z)
        U=scale(-r*si,tangent)+scale(r*co,self.e)
        RR=scale(co*co,acc)+scale(wp,self.z)
        RU=scale(-r*si*co,acc)-scale(si,tangent)+scale(co,self.e)
        UU=scale((r*si)**2,acc)-scale(r*co,tangent)-scale(r*si,self.e)
        return X,-R,U,RR,-RU,UU
    def cloud(self,nr=32,nu=164):
        r=np.unique(np.r_[np.linspace(0,self.cut,nr+1),self.inner,self.flat,self.start])
        u=2*np.pi*np.arange(nu)/nu
        X,T,U,*_=self.jet(r[:,None],u[None,:]);N=np.cross(T,U)
        N[0]=np.array([0.,0.,-1.]);N/=mag(N)[...,None]
        return X.reshape(-1,3),N.reshape(-1,3)
    def bounds(self,r):
        angle=abs(self.bend);slope=np.sqrt(4-self.flat**2)
        m0=4/slope**3+1.875*self.flat/(slope*(self.flat-self.inner))
        m1=1.875*angle/((self.cut-self.start)*np.cos(angle)**3)
        hmax=self.pole+self.flat**2/(2*slope)+(self.cut-self.start)*max(np.sin(self.bend),0.)
        hmin=self.pole+(self.cut-self.start)*min(np.sin(self.bend),0.)
        nc=np.cos(max(angle,np.arctan(self.flat/slope)))
        nrad=np.sqrt(1-nc*nc)
        # The north pole is (0,0,1.06); its inward center at r has height 1.06-r.
        D=1+np.hypot(self.cut,max(abs(hmin-1.06),abs(hmax-1.06)))
        CD=1+np.hypot(self.cut+r*nrad,max(abs(hmin+r*nc-(1.06-r)),abs(hmax+r-(1.06-r))))+2*r
        return dict(global_graph_hessian=max(m0,m1),south_min_z=hmin,south_max_z=hmax,
                    pole_distance=1.06-self.pole,upper_lower_height_gap=.30393005-hmax,
                    pair_point_D_bound=max(D,2.,2*np.hypot(self.cut,(hmax-hmin)/2)),
                    pair_inward_D_bound=max(CD,2+2*r,2*(self.cut+r*nrad)+2*r+hmax-hmin+r*(1-nc)))
