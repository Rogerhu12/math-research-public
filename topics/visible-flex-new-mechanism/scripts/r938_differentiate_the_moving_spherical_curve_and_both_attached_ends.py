"""Material-angle derivatives of the spherical length root, the finite clock, and the whole two-ended surface."""
import copy
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.spatial.transform import Rotation
from r938_full_closed_spherical_directrix_and_two_actual_wings import (
    Directrix,ConeGrid,SL,SR,RL,U,TWOPI,product,window)


def length(v):
    return np.sqrt(np.sum(v*v,axis=-1))


def clock(curve,A):
    _,v,a=curve.raw(curve.nodes,A)
    speed=length(v);slope=np.sum(v*a,axis=-1)/speed
    h=CubicHermiteSpline(curve.nodes,np.r_[speed[:-1],speed[0]],np.r_[slope[:-1],slope[0]])
    return h,h.antiderivative()


def poly(P,x,i,derivative=0):
    z=x-P.x[i];c=P.c[:,i];v=np.zeros_like(z,dtype=np.result_type(z,c))
    n=len(c)-1
    for k in range(len(c)-derivative):
        factor=1
        for j in range(derivative):factor*=n-k-j
        v=v*z+factor*c[k]
    return v


def curve_frame(curve,A,T,n,parity):
    x,v,_=curve.raw(np.array([0.]),A)
    t=v[0]/length(v[0]);x=x[0]
    V=np.sign(U)*np.cross(n,T)
    if parity not in (-1,1):raise ValueError('unknown spherical curvature branch')
    M=np.stack((x,t,np.cross(x,t))).T@np.stack((T,V,np.cross(T,V)))
    return M if parity==1 else M@(np.eye(3)-2*np.outer(n,n))


def signed_weights(rings,angle_count,left,right):
    middle=(SL+SR)/2;half=(SR-SL)/2
    a=window(rings-middle,half,half+left)
    b=window(rings-middle,half,half+right)
    z=np.zeros((len(rings),angle_count))
    w,ws,wss=(np.broadcast_to(np.where(rings<middle,x,y)[:,None],z.shape) for x,y in zip(a,b,strict=True))
    return w,ws,z,wss,z,z


def pose_from(parent,shape,T,n):
    source=np.array(parent['source']);rs=RL-(parent['s0']-SL)
    return {**parent,'shape':np.asarray(shape).tolist(),'T':T.tolist(),'source_normal':n.tolist(),
            'apex':(source+rs*T).tolist()}


def move(offer,shift):
    shift=np.asarray(shift);m=len(offer['shape'])
    if shift.shape!=(m+3,):raise ValueError('incorrect directrix increment')
    R=Rotation.from_rotvec(shift[m:]).as_matrix()
    return pose_from(offer,np.array(offer['shape'])+shift[:m],R@offer['T'],R@offer['source_normal'])


class VaryingCone(ConeGrid):
    def setup(self,c,panels):
        self.setcone(c,panels)
        self.w=signed_weights(self.s,self.na,c['left_width'],c['right_width'])
        self.rest=self.base-product(self.w,np.moveaxis(self.base,2,0))
        self.rs=(RL-(self.s-SL))[:,None,None]
    def combine(self,direction,apex):
        g,v,a=direction;rep=lambda x:np.broadcast_to(x,self.base.shape[:2]+(3,))
        six=tuple(map(rep,(apex-self.rs*g,g,-self.rs*v,0*g,v,-self.rs*a)))
        return product(self.w,six)
    def apply(self,offer,curve):
        T=np.asarray(offer['T']);n=np.asarray(offer['source_normal'])
        angles=self.phi-offer['p0'];M=curve_frame(curve,curve.alpha,T,n,offer.get('parity',1))
        self.anchor=self.active_start+int(np.argmin(abs(self.s-offer['s0'])))*self.na
        self.anchor_phi=int(np.argmin(abs(self.phi-offer['p0'])))
        if min(abs(self.s-offer['s0']))>1e-10 or min(abs(self.phi-offer['p0']))>1e-10:raise ValueError('missing real cone material anchor')
        self.cone=[y@M for y in curve.field(angles)]
        self.retain=self.rest+self.combine(self.cone,np.asarray(offer['apex']))
        self._added.cache_clear()
    def shape_jets(self,c,curve):
        # Each direction differentiates the same positive finite cubic clock as apply().
        # The selected real cell stays fixed. Either trace at a knot gives the same
        # position and first derivative. For a second jet at a moving knot use the
        # selected trace and remeasure the complete world after the proposed step.
        angles=np.mod(self.phi-c['p0'],TWOPI)
        cells=np.clip(np.searchsorted(curve.phi,angles,side='right')-1,0,len(curve.nodes)-2)
        lo=curve.nodes[cells].copy();hi=curve.nodes[cells+1].copy()
        for _ in range(48):
            mid=(lo+hi)/2;below=curve.H(mid)<angles*curve.mean
            lo=np.where(below,mid,lo);hi=np.where(below,hi,mid)
        x=(lo+hi)/2;x[angles==0.]=0.
        T=np.array(c['T']);n=np.array(c['source_normal']);m=len(c['shape']);h=1.e-20
        _,dH=clock(curve,curve.alpha+1j*h)
        Ader=dH(TWOPI).imag/h
        if not np.isfinite(Ader) or Ader<=1.e-7:raise ArithmeticError('ill-conditioned finite length multiplier')
        jets=[];ray=[];centers=[];rs=RL-(c['s0']-SL)
        for k in range(m):
            other=copy.copy(curve)
            z=np.array(c['shape'],dtype=complex);z[k]+=1j*h
            other.a,other.b=z.reshape(2,-1)
            _,dH=clock(other,curve.alpha)
            A=curve.alpha-1j*dH(TWOPI).imag/Ader
            v,H=clock(other,A);mean=H(TWOPI)/TWOPI
            dx=(angles*mean.imag-poly(H,x,cells).imag)/curve.h(x)
            xx=x+1j*dx
            t,dt,ddt=other.raw(xx,A);vt=poly(v,xx,cells);tp=mean/vt
            tpp=-poly(v,xx,cells,1)*tp*tp/vt
            M=curve_frame(other,A,T,n,c.get('parity',1))
            dirs=[np.imag(y@M)/h for y in (t,dt*tp[:,None],ddt*tp[:,None]**2+dt*tpp[:,None])]
            jets.append(self.combine(dirs,np.zeros(3)));ray.append(dirs[0]);centers.append(np.zeros(3))
        for axis in np.eye(3):
            dirs=[np.cross(axis,y) for y in self.cone]
            dc=rs*np.cross(axis,T)
            jets.append(self.combine(dirs,dc));ray.append(dirs[0]);centers.append(dc)
        out=np.stack(jets,axis=-2);rays=np.stack(ray,axis=1);cent=np.stack(centers)
        if not all(np.isfinite(v).all() for v in (out,rays,cent)):
            raise ArithmeticError('nonfinite actual cone or angular-clock differential')
        return out,rays,cent
