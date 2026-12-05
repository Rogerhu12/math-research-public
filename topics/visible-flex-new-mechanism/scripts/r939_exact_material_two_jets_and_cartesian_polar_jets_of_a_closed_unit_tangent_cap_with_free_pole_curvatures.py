"""Exact closed unit-tangent cap jets; no PDE or isometry claim.
The polar r,u chart is singular at r=0. Use cartesian_pole_jet there.
"""
import numpy as np

def six_material_jets(a_jets,angle_jets,height_jets,u):
    a,ar,arr=map(np.asarray,a_jets)
    alpha,alphar,alpharr=map(np.asarray,angle_jets)
    height,hr,hrr=map(np.asarray,height_jets)
    a,ar,arr,alpha,alphar,alpharr,height,hr,hrr,u=np.broadcast_arrays(
        a,ar,arr,alpha,alphar,alpharr,height,hr,hrr,np.asarray(u))
    cosine=np.cos(alpha);sine=np.sin(alpha)
    b=(1+cosine)/2;br=-sine*alphar/2
    brr=-(cosine*alphar**2+sine*alpharr)/2
    d=(1-cosine)/10;dr=sine*alphar/10
    drr=(cosine*alphar**2+sine*alpharr)/10
    h1=a*b;h1r=ar*b+a*br;h1rr=arr*b+2*ar*br+a*brr
    h5=a*d;h5r=ar*d+a*dr;h5rr=arr*d+2*ar*dr+a*drr
    z=a*sine/2;zr=(ar*sine+a*cosine*alphar)/2
    zrr=(arr*sine+2*ar*cosine*alphar+a*cosine*alpharr-a*sine*alphar**2)/2
    e1=np.exp(1j*u);e5=np.exp(5j*u);c2=np.cos(2*u);s2=np.sin(2*u)
    horizontal=(h1*e1+h5*e5,h1r*e1+h5r*e5,
        1j*h1*e1+5j*h5*e5,h1rr*e1+h5rr*e5,
        1j*h1r*e1+5j*h5r*e5,-h1*e1-25*h5*e5)
    vertical=(height+z*c2,hr+zr*c2,-2*z*s2,hrr+zrr*c2,-2*zr*s2,-4*z*c2)
    return np.stack([np.stack((h.real,h.imag,v),axis=-1) for h,v in zip(horizontal,vertical)])

def cartesian_pole_jet(height,mean_curvature,anisotropy):
    """X,X_x,X_y,X_xx,X_xy,X_yy; principal signs use normal +z."""
    m=float(mean_curvature);k=float(anisotropy)
    return np.array([[0.,0.,float(height)],[1.,0.,0.],[0.,1.,0.],
        [0.,0.,m+k],[0.,0.,0.],[0.,0.,m-k]])
