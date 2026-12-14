"""Sample the exact spherical prelude with its parabolic cut and the general protected polar cylinder."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import Receiver,dot,norm,unit
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import global_axis

TARGET=12.157
RHO=.204
BASE=.796
BEND=.205

def original_points(s,v):
    return np.stack([np.cos(v)*np.cos(s),np.cos(v)*np.sin(s),np.sin(v)],axis=-1)


def parabolic_area(q,c):
    b=BASE
    val=1-2*q*c
    zm=np.sqrt(2*(b*b-q*q)/(val+np.sqrt(val**2+4*c*c*(b*b-q*q))))
    def density(t):
        sn=np.sin(t);cs=np.cos(t);z=zm*sn;zd=zm*cs
        x=q-c*z*z
        f=np.sqrt(val+c*c*(zm*zm+z*z))
        y=zm*cs*f
        yd=-zm*sn*f+zm*cs*c*c*z*zd/f
        W=np.hypot(1,2*c*z)
        speed=np.hypot(W*zd,yd)
        beta=np.arccos(-(q+c*z*z)/(b*W))
        sheet=4*zd/b*(np.pi-np.arctan(y/(-x)))
        wall=4*zd*y*(W-2*c*RHO/W**2)
        edge=4*RHO*speed*(beta+RHO*np.tan(beta/2)*(1/b-2*c*(zd/speed)**2/W))
        return sheet+wall+edge
    return 4*np.pi*(1-zm/b)+quad(density,0,np.pi/2,epsabs=5.e-13)[0]


class Initial:
    def __init__(self,resolution=1100):
        self.center=np.array([.60,0,0])
        phi=brentq(lambda p:BASE*(p+np.sin(p))+RHO*np.pi-1.70-1.114,1.735,1.80)
        self.q=BASE*np.cos(phi)
        self.c=brentq(lambda c:parabolic_area(self.q,c)-TARGET,1.075,1.095)
        psi=2*np.pi*np.arange(resolution)/resolution
        b=BASE;c=self.c;q=self.q
        k=c*b*b*np.sin(psi)**2
        root=2*(q-k)/(b+np.sqrt(b*b-4*k*(q-k)))
        angle=np.arccos(root)
        edge=b*np.stack([root,np.sin(angle)*np.cos(psi),np.sin(angle)*np.sin(psi)],axis=-1)
        sphere=edge/b
        face=unit(np.stack([-np.ones_like(psi),0*psi,-2*c*edge[:,2]],axis=-1))
        rad=np.linspace(0,1,max(90,resolution//8))[None,:,None]
        raw=rad*edge[:,None,:]
        raw[:,:,0]=q-c*raw[:,:,2]**2
        wall=unit(np.stack([-np.ones_like(raw[:,:,2]),0*raw[:,:,2],-2*c*raw[:,:,2]],axis=-1))
        arc=unit((1-rad)*sphere[:,None,:]+rad*face[:,None,:])
        X=np.concatenate([(raw+RHO*wall).reshape(-1,3),(edge[:,None,:]+RHO*arc).reshape(-1,3)])
        self.normals=np.concatenate([wall.reshape(-1,3),arc.reshape(-1,3)])
        self.p=X
        self.tree=cKDTree(unit(X-self.center))

    def axis(self,s,v):
        return unit(original_points(s,v)-self.center)

    def surface(self,axis):
        # The positive ray intersection with the full unit sphere is exact.
        ad=axis@self.center
        radius=-ad+np.sqrt(ad*ad+1-dot(self.center,self.center))
        Y=self.center+radius[:,None]*axis;N=Y.copy()
        use=BASE*Y[:,0]<self.q-self.c*(BASE*Y[:,2])**2
        if use.any():
            u=axis[use]
            ds,k=self.tree.query(u,k=12)
            weights=1/(ds**4+1.e-27);weights/=weights.sum(axis=1)[:,None]
            normals=self.normals[k]
            dist=np.sum(weights*dot(self.p[k]-self.center,normals)/dot(u[:,None,:],normals),axis=1)
            Y[use]=self.center+dist[:,None]*u
            N[use]=unit(np.sum(weights[:,:,None]*normals,axis=1))
        return Y,N


class Moving:
    def __init__(self,pose):
        sigma,area={2:(.9294921875,10.907027715495206),4:(.9091796875,10.942707356019177)}[pose]
        self.receiver=Receiver(1-.085*pose,sigma)
        self.center=np.zeros(3);self.O=np.array([0.,0.,self.receiver.ztip])
        self.e=np.array([np.sin(.19),0.,np.cos(.19)])
        self.d=self.receiver.d
        self.theta=np.arcsin(.410/(self.d+BEND))
        self.zbend=(self.d+BEND)*np.cos(self.theta)
        self.foot=self.d*np.sin(self.theta)
        elbow=2*np.pi*(BEND*.410*(np.pi/2-self.theta)-BEND**2*np.cos(self.theta))
        cap=2*np.pi*BEND**2;removed=2*np.pi*self.d**2*(1-np.cos(self.theta))
        self.length=(TARGET-area-(elbow+cap-removed))/(2*np.pi*BEND)
        if self.length<=0:raise ValueError('cylinder needed for the selected physical target')

    def axis(self,s,v):
        return global_axis(self.receiver,s,v)

    def surface(self,axis):
        X,N,_=self.receiver.surface(axis)
        y=X-self.O
        use=(y@self.e>=self.d*np.cos(self.theta)-1.e-11)&(np.abs(norm(y)-self.d)<2.e-7)
        if use.any():
            u=axis[use];left=norm(X[use]);right=left+self.length+3.
            for _ in range(43):
                t=(left+right)/2;z=t[:,None]*u-self.O
                h=z@self.e;rad=norm(z-h[:,None]*self.e)
                elbow=self.zbend-np.sqrt(np.maximum(0,BEND**2-(.410-rad)**2))
                cap=self.zbend+self.length+np.sqrt(np.maximum(0,BEND**2-rad**2))
                inside=(rad<=self.foot)&(h<=np.where(rad<=BEND,cap,elbow))
                left=np.where(inside,t,left);right=np.where(inside,right,t)
            t=(left+right)/2
            y=t[:,None]*u-self.O;h=y@self.e
            rh=y-h[:,None]*self.e;rad=norm(rh);er=unit(rh)
            elbow=(.410-rad)/BEND
            n1=elbow[:,None]*er+np.sqrt(np.maximum(0,1-elbow**2))[:,None]*self.e
            n2=er
            n3=unit(y-(self.zbend+self.length)*self.e)
            X[use]=self.O+y
            # Height selects the rim/cylinder/cap, including the limiting joins.
            N[use]=np.where((h<self.zbend)[:,None],n1,
                            np.where((h>self.zbend+self.length)[:,None],n3,n2))
        return X,N


def jet(obj,s,v):
    axis=obj.axis(s,v);X,N=obj.surface(axis)
    d=2.e-6;den=dot(axis,N)
    if np.min(den)<=0:raise ArithmeticError('nonpositive visibility')
    def deriv(up,um):
        z=(up-um)/(2*d)
        return norm(X-obj.center)[:,None]*(z-(dot(z,N)/den)[:,None]*axis)
    U=deriv(obj.axis(s+d,v),obj.axis(s-d,v))/np.cos(v)[:,None]
    V=deriv(obj.axis(s,v+d),obj.axis(s,v-d))
    return X,U,V,den
