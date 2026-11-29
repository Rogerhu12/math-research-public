"""R945 real strictly hyperbolic shoulders in Riemann variables and Cartesian pose.

A finite-volume approximation of the two diagonal Gauss-Codazzi equations
provides an actual bounded Cartesian displacement.  The atlas differentiates
the one resulting tensor spline.  Both the native and doubled grids report
their own numerical errors against the known material metric.
"""
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.spatial.transform import Rotation
import r945_signed_return_and_moving_island_geometry as geo

KAPPA=1/1.18
STRENGTH=.018


def coefficients(g,u):
    alpha=geo.radial_angle(u)
    rate=geo.radial_rate(u)
    H=1-KAPPA*g.rad(u)[0]
    Hp=-KAPPA*np.sin(alpha)
    Hpp=-KAPPA*np.cos(alpha)*rate
    ell=np.sqrt(Hpp/H)
    ep=ell*(-np.tan(alpha)*rate-Hp/H)/2.
    a0=KAPPA*np.cos(alpha)
    base=np.array([ell/a0,-ell/a0])
    return H,Hp,Hpp,ell,ep,base


def shape(c,R):
    H,Hp,Hpp,ell,ep,base=c
    a=2*ell/(R[0]-R[1])
    mixed=a*(R[0]+R[1])/2
    radial=(H*mixed*mixed-Hpp)/a
    return a,mixed,radial


def source(c,R):
    H,Hp,Hpp,ell,ep,base=c
    a,m,k=shape(c,R)
    return np.stack([(-2*Hp*m/H+sign*ep-r*Hp*k)/a
                     for sign,r in zip((1,-1),R)])


class Wave:
    """One signed original constant-curvature angular component, all real u."""
    def __init__(self,g,index,arm,n):
        left=geo.SCUT[index]+.00025
        right=geo.SCUT[index+1]-.00025
        x=np.linspace(left,right,max(30,n//2)+1)
        dx=x[1]-x[0]
        ua,ub=geo.U1+.002,geo.U2-.002
        count=max(32,int(np.ceil((ub-ua)/(.23*dx))))
        y=np.linspace(ua,ub,count+1)
        step=y[1]-y[0]
        cc=[coefficients(g,u) for u in y]
        mid=[coefficients(g,(a+b)/2) for a,b in zip(y[:-1],y[1:])]
        self.bounds=(left,right,ua,ub)
        self.strength=STRENGTH*g.tau
        self.max_cfl=0.;self.min_gap=1e20
        def boundary(z,u):
            z[0,0]=self.strength*max(0.,u-ua-.006)
            z[1,-1]=0.
            return z
        def rhs(z,c):
            R=z+c[-1][:,None]
            p=np.zeros_like(z)
            # R+ travels right and R- travels left, with reference subtracted.
            p[0,1:]=R[1,1:]*(z[0,1:]-z[0,:-1])/dx
            p[1,:-1]=R[0,:-1]*(z[1,1:]-z[1,:-1])/dx
            self.max_cfl=max(self.max_cfl,float(np.max(abs(R))*step/dx))
            self.min_gap=min(self.min_gap,float(np.min(R[0]-R[1])))
            return p+source(c,R)-source(c,c[-1][:,None])
        angle=np.array([geo.theta0(t,arm) for t in x])
        T=np.stack((np.cos(angle),0*angle,arm*np.sin(angle)),-1)
        J=np.stack((np.sin(angle),0*angle,-arm*np.cos(angle)),-1)
        alpha=geo.radial_angle(ua)
        E=np.zeros_like(T);E[:,1]=1.
        V=np.sin(alpha)*J+np.cos(alpha)*E
        N=np.cos(alpha)*J-np.sin(alpha)*E
        frames=np.stack((T,V,N),-1)
        baseframes=frames.copy()
        z=np.zeros((2,len(x)))
        X=np.zeros_like(T);X0=X.copy()
        values=[X-X0]
        self.end_amplitude=0.
        for h,(c,c1,cm) in enumerate(zip(cc,cc[1:],mid)):
            q=boundary(z+step*rhs(z,c),y[h+1])
            zn=boundary(.5*(z+q+step*rhs(q,c1)),y[h+1])
            R=cm[-1][:,None]+.5*(z+zn)
            _,m,k=shape(cm,R)
            _,bm,bk=shape(cm,np.broadcast_to(cm[-1][:,None],R.shape))
            def advance(G,Y,mix,curv):
                w=step*np.stack((curv,-mix,0*mix),-1)
                half=Rotation.from_rotvec(w/2).as_matrix()
                Y+=step*(G@half)[:,:,1]
                return G@half@half
            frames=advance(frames,X,m,k)
            baseframes=advance(baseframes,X0,bm,bk)
            values.append((X-X0).copy())
            z=zn
            self.end_amplitude=max(self.end_amplitude,float(np.max(abs(z))))
        values=np.stack(values,1)
        self.spline=[RectBivariateSpline(x,y,values[:,:,i],kx=3,ky=3,s=0)
                     for i in range(3)]
        self.ns,self.nu=len(x),len(y)
        self.peak=float(np.max(np.linalg.norm(values,axis=-1)))

    def derivatives(self,s,u,i):
        x=np.clip(s,self.bounds[0],self.bounds[1]).ravel()
        y=np.clip(u,self.bounds[2],self.bounds[3]).ravel()
        sh=np.shape(s)
        return [self.spline[i].ev(x,y,dx=k,dy=l).reshape(sh)
                for k,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
