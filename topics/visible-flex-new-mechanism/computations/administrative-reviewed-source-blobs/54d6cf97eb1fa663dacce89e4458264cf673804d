"""A circularly periodic ambient bend and sixty scalar material fields for a three-dimensional C trajectory."""
import numpy as np
from r940b_three_physical_fibre_translations_of_true_material_constellations import UnitSpeedBend
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod


class AxialBend(UnitSpeedBend):
    """Use the two measured material endpoints at time zero and at one chosen positive physical phase."""
    def __init__(self,x0,xt,phase,fraction,width,orientation,hand):
        self.x0=np.asarray(x0,float);self.x1=np.asarray(xt,float);self.phase=float(phase)
        self.width=float(width);self.rim=.016;self.hand=int(hand);self.original_orientation=float(orientation);self.slow_start=False
        d=self.x1[1]-self.x1[0];self.L=float(np.linalg.norm(d));old=float(np.linalg.norm(self.x0[1]-self.x0[0]))
        if min(self.L,old)<=0. or not (0.<self.phase<2*np.pi and .03<=width<.5-self.rim):
            raise ValueError('a distinct true chord, positive peak phase and nonempty shoulders are required')
        self.e=d/self.L;v=np.eye(3)[np.argmin(abs(self.e))];v-=self.e*(v@self.e);v/=np.linalg.norm(v)
        self.v=np.cos(orientation)*v+np.sin(orientation)*np.cross(self.e,v);self.w=np.cross(self.e,self.v)
        self.ratio=fraction*old/self.L;self.I1=float(self.primitive(1.,1));self.I2=float(self.primitive(1.,2))
        a=(1.-self.ratio)/((1.+self.ratio)*self.I2)
        if not (0.<a<1.):raise ValueError('the requested true chord length is outside this positive axial branch')
        self.limit=np.sqrt(a);mp=.5*(self.x1[0]+self.x1[1]);self.y1=mp+self.ratio*(self.x1-mp)
        self.fraction=fraction
    def periodic(self,beta):
        # A monotone quintic between the initial and returned positive phase and back.
        # Its first two time derivatives vanish on both sides of each join.
        a=float(beta%(2*np.pi));q=(a/self.phase if a<=self.phase else (2*np.pi-a)/(2*np.pi-self.phase))
        return q*q*q*(10.+q*(-15.+6.*q))
    def world(self,Y,beta):
        return self.apply(Y,self.periodic(beta))[0]


class MaterialXYZ:
    """Four material latitudinal polynomials, five azimuthal factors, three periodic clocks and physical XYZ."""
    def __init__(self,first,second,D,protect,initial_free):
        self.a=np.asarray(first,float);self.b=np.asarray(second,float);self.D=float(D)
        self.protect=bool(protect);self.initial_free=bool(initial_free)
        axis=self.b-self.a
        if np.linalg.norm(axis)<1.e-8:raise ValueError('distinct material anchor directions are required')
        self.e=axis/np.linalg.norm(axis)
        v=np.eye(3)[np.argmin(abs(self.e))];v-=self.e*(v@self.e);self.v=v/np.linalg.norm(v)
        self.w=np.cross(self.e,self.v)
    def spec(self):
        return dict(first=self.a,second=self.b,D=self.D,protect=self.protect,initial_free=self.initial_free)
    def fields(self,S):
        one=np.zeros(S.shape[:2]);one[:,0]=1.
        z=.5*(one+S@self.e);zz=one-z
        u=S@self.v;v=S@self.w
        az=(one,u,v,prod(u,u)-prod(v,v),2.*prod(u,v))
        rad=(prod(prod(zz,zz),zz),3.*prod(prod(zz,zz),z),3.*prod(zz,prod(z,z)),prod(prod(z,z),z))
        guard=prod(one-S@self.a,one-S@self.b) if self.protect else one
        return np.stack([prod(prod(guard,r),p) for r in rad for p in az],axis=2)
    def columns(self,field,beta):
        h=.5*(1.-np.cos(beta))
        t=np.array([1. if self.initial_free else h*h,h,np.sin(beta)])
        return (self.D*field[:,:,None,:]*t[None,None,:,None]).reshape(len(field),6,60)
    def apply(self,Y,field,beta,q):
        return Y+self.columns(field,beta)@q.reshape(60,3)


def exact_ambient_and_material(Y,S,beta,op,model,q):
    base=Y if op is None else op.world(Y,beta)
    return base if q is None or not np.any(q) else model.apply(base,model.fields(S),beta,q)
