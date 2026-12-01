"""Independent physical poses on both open flat caps, with common periodic interior Cartesian coordinates."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes,profiles
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH


def gate(S,sign,edge,width):
    """One on the full original flat cap and zero beyond a positive-width shoulder."""
    inner=np.cos(np.pi*edge/LENGTH);outer=np.cos(np.pi*(edge+width)/LENGTH)
    z=sign*S[:,:,2].copy();z[:,0]-=outer;z/=inner-outer
    def clip(x):return np.clip(x,0.,1.)
    def val(x):
        a=clip(x);return a**3*(10.+a*(-15.+6.*a))
    def prime(x):
        a=clip(x);return 30.*a*a*(1.-a)**2
    def second(x):
        a=clip(x);return 60.*a*(1.-a)*(1.-2.*a)
    return chain(z,val,prime,second)


def rotation_jacobian(w):
    """Left-trivialized differential of the exponential on SO(3)."""
    theta=np.linalg.norm(w)
    A=np.array([[0.,-w[2],w[1]],[w[2],0.,-w[0]],[-w[1],w[0],0.]])
    if theta<.005:
        q=theta**2;u=.5+q*(-1./24.+q*(1./720.-q/40320.))
        v=1./6.+q*(-1./120.+q*(1./5040.-q/362880.))
    else:
        u=2.*(np.sin(.5*theta)/theta)**2
        v=(theta-np.sin(theta))/theta**3
    return np.eye(3)+u*A+v*(A@A)


class PoseBasis:
    def __init__(self,centers,origins,D,degree=3,width=.27,shoulder=2.1,free_caps=False):
        self.centers=np.asarray(centers).reshape(-1,3);self.origins=np.asarray(origins).reshape(2,3)
        self.degree=int(degree);self.width=float(width);self.D=float(D);self.shoulder=float(shoulder)
        self.free_caps=bool(free_caps);self.k=(degree+1)**2-1+len(centers)
        self.count=24+6*self.k
    def fields(self,S):
        cap=np.stack((gate(S,1.,.32,self.shoulder),gate(S,-1.,1.16,self.shoulder)),axis=2)
        basis=SpatialModes(S,self.centers,self.width,self.degree).values
        if not self.free_caps:
            rest=-cap.sum(axis=2);rest[:,0]+=1.
            basis=prod(rest[:,:,None],basis)
        return cap,basis
    def apply(self,Y,F,t,co,derivative=False):
        if len(co)!=self.count:raise ValueError('incomplete cap pose or Cartesian coefficient block')
        cap,basis=F
        ts=profiles(t);pose=co[:24].reshape(2,2,6);interior=co[24:].reshape(2,self.k,3)
        y=Y.copy();part=np.tensordot(ts,pose,axes=1)
        if derivative:J=np.zeros((*Y.shape,len(co)))
        for j,(block,o) in enumerate(zip(part,self.origins,strict=True)):
            R=Rotation.from_rotvec(block[:3]).as_matrix()
            old=Y.copy();old[:,0]-=o
            r=old@R.T;delta=r-old;delta[:,0]+=self.D*block[3:]
            mask=cap[:,:,j,None];y+=prod(mask,delta)
            if derivative:
                A=rotation_jacobian(block[:3]);angular=np.stack([np.cross(A[:,i],r) for i in range(3)],axis=3)
                d=prod(mask[:,:,:,None],angular)
                for l,b in enumerate(ts):
                    off=12*l+6*j
                    J[:,:,:,off:off+3]=b*d
                    J[:,:,:,off+3:off+6]=b*self.D*mask[:,:,:,None]*np.eye(3)
        y+=basis@np.tensordot(ts,interior,axes=1)
        if not derivative:return y
        for l,b in enumerate(ts):
            off=24+l*3*self.k;size=3*self.k
            J[:,:,:,off:off+size]=(b*basis[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(Y),6,3,size)
        return y,J
    def spec(self):
        return dict(centers=self.centers,origins=self.origins,degree=self.degree,width=self.width,
                    shoulder=self.shoulder,free_open_caps=self.free_caps,translation_scale=self.D)
