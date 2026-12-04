"""Preserve one spatial image while prescribing its two tangential endpoint accelerations."""
import numpy as np
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as C
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as J

def boundary_function(x,width):
    t=x*(1/width)
    # zeta(0)=zeta'(0)=0, zeta''(0)=1. At one, three derivatives vanish.
    z=C.select(t.val()<1,t,1.)
    return z*z*(1-z)**4*(width*width/2)

class SecondCoordinates:
    def __init__(self,registered,ends,L,n):
        self.rims=J.IDENT
        self.world=registered
        self.r=registered.r
        self.L=L
        self.radial=[]
        self.angular=[]
        self.width=[]
        u=S.tau*np.arange(n)/n
        poles=[]
        for side,co in enumerate(ends):
            old=[];target=[]
            for j in range(0,n,256):
                v=u[j:j+256]
                old.append(registered.geometry(np.full(len(v),side),v)[2])
                target.append(S.sample(co,v))
            X,T,U,A,M,D=np.concatenate(old,axis=1)
            diff=L**2*np.concatenate(target,axis=1)[3]-A
            jac=np.stack((T,U),axis=-1)
            radial,angular=np.einsum('nij,nj->ni',np.linalg.pinv(jac,rcond=1e-13),diff).T
            a=S.interp(u,radial);b=S.interp(u,angular)
            ma=float(np.max(abs(a.c)));mb=float(np.max(abs(b.derivative(1).c)))
            # |zeta'| <= 3 and zeta <= 1/2; collar supports are disjoint.
            width=min(.018,.16/(1+ma),np.sqrt(.6/(1+mb)))
            self.radial.append(a);self.angular.append(b);self.width.append(width)
            N=np.cross(U,T);N/=np.linalg.norm(N,axis=1)[:,None]
            poles.append(dict(tangential_coordinate_width=width,radial_acceleration_coefficient_max=ma,
                angular_acceleration_coefficient_max=float(max(abs(b.c))),angular_derivative_bound=mb,
                radial_derivative_lower=1-3*width*ma,angular_derivative_lower=1-.5*width**2*mb,
                remaining_normal_jet_error_at_control_angles=float(np.max(abs(np.sum(N*diff,axis=1))))))
        self.info=dict(collars=poles,first_registration=registered.info,derivatives='The two nested coordinate maps preserve the entire underlying image.')
    def geometry(self,s,u,c=None,full=True):
        a=S.Jet({(0,0):s,(1,0):np.ones_like(s)})
        b=S.Jet({(0,0):u,(0,1):np.ones_like(u)})
        v=a
        for side in (0,1):
            v=v+boundary_function(a if side==0 else 1-a,self.width[side])*J.germ(self.radial[side],u)
        w=b
        for side in (0,1):
            w=w+boundary_function(v if side==0 else 1-v,self.width[side])*J.germ(self.angular[side],u)
        Q,C0,old=self.world.geometry(v.val(),w.val())
        return Q,C0,J.arr(J.compose(J.vector_jet(old),v,w))
