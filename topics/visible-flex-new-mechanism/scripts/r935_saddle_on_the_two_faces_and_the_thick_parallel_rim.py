"""The whole stadium with an exterior saddle, its thickened rim, and true opposite material rotations."""
import numpy as np
from fractions import Fraction
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    DELTA,HALF,RIM,MINOR,Jet,jet,s5,sn,cs,inverse,length,sext,face,marks)
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import vec_jets,height_profile
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import CENTERS
from r935_conjugate_two_opposite_face_spins_through_the_true_stadium_side import (
    R0,RB,chart,inverse_chart,flat_speed)

EXACT={'parallel_radius':'4/5','core_half_height':'1/500','face_height':'401/500','shear':'1/25',
       'broad_curvature':'1','inherited_broad_curvature':'5/3','material_circle':'13/10','diameter_upper':'23/4'}
RHO=float(Fraction(EXACT['parallel_radius']))
HEIGHT=RHO+HALF
KAPPA=float(Fraction(EXACT['shear']))
HILL_SCALE=float(Fraction(EXACT['broad_curvature'])/Fraction(EXACT['inherited_broad_curvature']))
if Fraction(EXACT['face_height'])!=Fraction(EXACT['parallel_radius'])+Fraction(EXACT['core_half_height']):
    raise ValueError('the face and parallel-core heights disagree')
TOTAL=2*(RB-R0)+DELTA+RHO*np.pi


def core(v):
    a=DELTA*(v-2*v*v*v+v*v*v*v)
    dx=DELTA*(1-6*v*v+4*v*v*v)
    dz=280*HALF*v*v*v*(1-v)*(1-v)*(1-v)
    iz=inverse(length(dx*dx+dz*dz))
    z=HALF*(1-2*v*v*v*v*(35+v*(-84+v*(70-20*v))))
    return RIM+a+RHO*dz*iz,z+RHO*dx*iz,dx,dz


def before_shear(u,p):
    X=np.zeros((len(u),6,3))
    for sign,ii in ((1,np.flatnonzero(u<=2)),(-1,np.flatnonzero(u>=3))):
        if not len(ii):continue
        v=Jet(u[ii] if sign==1 else 5-u[ii],u=float(sign))
        bare=face(v,Jet(p[ii],p=1.),sign);x,y,_=vec_jets(bare)
        hs=sum((HILL_SCALE*height_profile(x,y,c) for c in CENTERS),jet(np.zeros(len(ii))))
        if sign==-1:hs=hs+HILL_SCALE*height_profile(x,y,(-.84,0.),radius=.18)
        X[ii]=sext((x,y,sign*(HEIGHT+hs)))
    inside=np.flatnonzero((u>2)&(u<3))
    if len(inside):
        v=Jet(u[inside]-2,u=1.);angle=Jet(p[inside],p=1.);r,z,_,_=core(v)
        c,s=cs(angle),sn(angle);den=inverse(length(c*c+MINOR**2*s*s))
        X[inside]=sext((c*(den+r),s*(MINOR**2*den+r),z))
    return marks(X,u)


def shear(X):
    x,y,z=vec_jets(X);return sext((x,y,z+KAPPA*x*y))


def spin(pre,u,t,edge,rate):
    out=pre.copy()
    rad=np.linalg.norm(pre[:,0,:2],axis=1);inner=rad<=R0-1e-8
    for side,sign in ((u<=2.,1.),(u>=3.,-1.)):
        ids=np.flatnonzero(side&inner)
        if len(ids):
            c,s=(0.,sign) if t==1. else (np.cos(t*np.pi/2),sign*np.sin(t*np.pi/2))
            out[ids,:,0]=c*pre[ids,:,0]-s*pre[ids,:,1]
            out[ids,:,1]=s*pre[ids,:,0]+c*pre[ids,:,1]
    ids=np.flatnonzero(~inner);error=0.
    if len(ids):
        R,P,error=inverse_chart(pre[ids]);sig=np.array((R-R0).six())
        lo=u[ids]>=3.;sig[:,lo]=np.array((TOTAL-(R-R0)).six())[:,lo]
        sd=(u[ids]>2.)&(u[ids]<3.)
        if np.any(sd):
            v=Jet(u[ids][sd]-2.,u=1.);_,_,a,b=core(v)
            den=a.v*a.v+b.v*b.v;d=(a.v*b.u-b.v*a.u)/den
            dd=(a.v*b.uu-b.v*a.uu-2*(a.v*a.u+b.v*b.u)*d)/den
            clock=RB-R0+DELTA*v+RHO*Jet(np.arctan2(b.v,a.v),u=d,uu=dd)
            sig[:,sd]=np.array(clock.six())
        S=Jet(*sig);phi=1-2*(flat_speed(S,edge)-flat_speed(S-(TOTAL-edge),edge))*(1./(TOTAL-edge))
        theta=(t*np.pi/2)*(phi-(rate/np.pi)*sn(np.pi*phi))
        x,y=chart(R,P+theta);out[ids,:,0]=np.stack(x.six(),axis=1);out[ids,:,1]=np.stack(y.six(),axis=1)
    return shear(out),error
