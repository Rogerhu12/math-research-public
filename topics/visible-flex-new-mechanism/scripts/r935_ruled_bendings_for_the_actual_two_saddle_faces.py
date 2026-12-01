"""Two finite ruled isometries of the unobstructed saddle faces, joined by one actual spatial field."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import Jet,jet,sn,cs,s5,sext,length
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import vec_jets
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import KAPPA


def atan(x):
    d=1+x.v*x.v
    return x.chain(np.arctan(x.v),1/d,-2*x.v/(d*d))


def rotated_frame(x,b):
    # u(0)=e_y, u_s(0)=e_z, u(0) cross u_s(0)=e_x.
    k=b/KAPPA;L=np.hypot(1.,k);h=atan(KAPPA*x)*L
    c,s=cs(h),sn(h);one=1-c
    base=atan(KAPPA*x)
    # These are u-u0 and n-e_x. The zero bend is an exact algebraic zero in the finite primitive.
    tangent=(one*(k/(L*L)),c-cs(base)+one*(k*k/(L*L)),s*(1/L)-sn(base))
    normal=(-one*(k*k/(L*L)),one*(k/(L*L)),-s*(k/L))
    return tangent,normal


def strip(x,y,b,rule,swap):
    if swap:x,y=y,x
    tx,_=rotated_frame(x,b);r=length(1+(KAPPA*x)*(KAPPA*x))
    pos=[x,y,KAPPA*x*y]
    for t,w in zip(*rule):
        _,n=rotated_frame(t*x,b)
        for j in range(3):pos[j]=pos[j]+w*x*n[j]
    out=[v+y*r*d for v,d in zip(pos,tx)]
    return (out[1],out[0],out[2]) if swap else tuple(out)


def seed(pre,u,t,params,rule):
    bp,bm,axis,phase=params
    x,y,z=vec_jets(pre)
    s=s5(Jet(u-2.,u=1.))
    upper=strip(x,y,t*t*bp,rule,False)
    lower=strip(x,y,t*t*bm,rule,bool(axis))
    v=[(1-s)*a+s*b for a,b in zip(upper,lower)]
    th=(t*np.pi*phase/2)*(1-2*s)
    c,sn0=cs(th),sn(th)
    X=sext((c*v[0]-sn0*v[1],sn0*v[0]+c*v[1],v[2]+z))
    # A noncongruence signal for the initial exact-isometric-face roll is recorded separately.
    # This stretch vanishes at both endpoint times, and its small interior strain is measured.
    X[:,:,0]*=1+2.**-20*t*(1-t)
    return X
