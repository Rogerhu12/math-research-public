"""Slice rotations and real translation/first-harmonic columns on the original helical metric."""
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    R,L,N0,S,smooth,constant,compose,prod,theta,rotation_components)
from r938_all_cartesian_controls_and_the_helical_axial_shear import spatial_columns as old_columns
from r938_two_whole_unit_sphere_rotations_and_their_real_closed_polynomial_primitive import (
    radial_modes,prepared as old_packet,apply as old_apply)

NEW_LINEAR=18
def spatial_columns(material,ids):
    old,bound=old_columns(material,ids)
    modes=radial_modes(material)
    y=material[:,:,1]/R;h=material[:,:,2]/R
    columns=[v for k in range(6) for v in (modes[:,:,k],prod(modes[:,:,k],y),prod(modes[:,:,k],h))]
    return np.concatenate((old,np.stack(columns,axis=2)),axis=2),bound+3.

def jetbilinear(A,B,fn):
    # Inputs use axis one for the true six Cartesian jets. Trailing axes broadcast.
    a,b=A[:,0],B[:,0]
    out=[fn(a,b)]
    out.extend(fn(A[:,i],b)+fn(a,B[:,i]) for i in (1,2))
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out.append(fn(A[:,k],b)+fn(a,B[:,k])+fn(A[:,i],B[:,j])+fn(A[:,j],B[:,i]))
    return np.stack(out,axis=1)

def spin(T,V,co,si):
    tail=(1,)*(V.ndim-3)
    axis=T.reshape(T.shape[:2]+tail+(3,))
    first=jetbilinear(axis,V,np.cross)
    second=jetbilinear(axis,first,np.cross)
    def scale(s,x):return jetbilinear(s.reshape(s.shape+tail+(1,)),x,np.multiply)
    return V+scale(si,first)+scale(constant(np.ones(len(co)))-co,second)

def prepared(material,t,seed,phases):
    ids,old=old_packet(material,t,seed,phases)
    u,y,h=np.moveaxis(material[ids],-1,0)
    alpha=compose(u,*theta(u[:,0]));n=N0*(1-S(t))
    m=np.hypot(n,1.);axis=np.array([n,1.,0.])/m
    T,E,N=[rotation_components(j,axis,m*alpha) for j in (0,1,2)]
    k,wind=seed
    phi=(N0-n)*(k*alpha+np.pi*(2*wind/N0-k)*smooth((u+constant(L/2))/L))
    v=np.exp(1j*phi[:,0]);v=prod(y+1j*h,compose(phi,v,1j*v,-v))
    circle=np.stack([prod(v.real,E[:,:,j])+prod(v.imag,N[:,:,j]) for j in range(3)],axis=2)
    return ids,old,T,circle

def apply(modes,data,angles,want_derivative=False):
    ids,old,T,circle=data
    vals=np.asarray(angles);angle=modes[ids]@vals[12:]
    c=np.cos(angle[:,0]);s=np.sin(angle[:,0])
    co=compose(angle,c,-s,-c);si=compose(angle,s,c,-s)
    _,change=old_apply(modes,(ids,old),vals[:12])
    V=spin(T,circle+change,co,si)
    if not want_derivative:return ids,V-circle
    first=old_apply(modes,(ids,old),vals[:12],True)[ids]
    D=np.zeros((len(modes),6,18,3))
    D[ids,:,:12]=spin(T,first,co,si)
    phase_derivative=jetbilinear(T,V,np.cross)
    D[ids,:,12:]=jetbilinear(modes[ids,:,:,None],phase_derivative[:,:,None,:],np.multiply)
    return D
