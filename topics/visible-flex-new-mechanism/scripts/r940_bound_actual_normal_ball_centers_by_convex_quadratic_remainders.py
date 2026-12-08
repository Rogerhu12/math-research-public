"""Convex quadratic finite remainders for actual signed normal-ball centers.

This uses the actual complete displacement, not a nonlinear hard-parameter
JVP. The whole-ray assertion applies only to the affine spatial path.
"""
import numpy as np


def _box_ratio(numerator,denominator,lo=.02,hi=1e5):
    numerator=np.asarray(numerator,float);denominator=np.asarray(denominator,float)
    result=np.full(np.broadcast_shapes(numerator.shape,denominator.shape),lo,dtype=float)
    positive=denominator>0
    np.divide(numerator,denominator,out=result,where=positive)
    result[(~positive)&(numerator>0)]=hi
    return np.clip(result,lo,hi)


class FiniteBallCenterReserve:
    def __init__(self,focal,outward_sign=1.,gamma=2.,gamma_radius=2.):
        self.focal=focal;self.n=focal.n;self.r=focal.r
        self.c=1.-focal.a0
        self.sign=np.broadcast_to(np.asarray(outward_sign,float),(self.n,)).copy()
        if np.any(abs(self.sign)!=1.):
            raise ValueError("An actual oriented unit normal sign is required")
        self.normal=self.sign[:,None]*focal.normal
        self.base=np.stack((focal.F[:,0]-self.r[:,None]*self.normal,
                            focal.F[:,0]+self.r[:,None]*self.normal),axis=1)
        self.set_majorizers(gamma,gamma_radius)

    def set_majorizers(self,gamma,gamma_radius):
        self.gamma=np.broadcast_to(np.asarray(gamma,float),(self.n,)).copy()
        self.gamma_radius=np.broadcast_to(np.asarray(gamma_radius,float),(self.n,)).copy()
        if np.any(self.gamma<=0) or np.any(self.gamma_radius<=0):
            raise ValueError("Strictly positive center-remainder weights are required")
        c=self.c;r=self.r
        self.wa=r*self.gamma/(2*c)
        self.wb=r/(2*c*self.gamma)+r/(2*c*c)+1/(2*c*self.gamma_radius)
        self.wr=self.gamma_radius/(2*c)

    def linear_fields(self,delta_F,delta_radius):
        fields=self.focal.linear_fields(delta_F,delta_radius)
        A,b,dr=fields["A"],fields["b"],fields["dr"]
        dn=-self.sign[:,None]*np.einsum("ni,nic->nc",b,self.focal.T)
        offset=self.r[:,None]*dn+dr[:,None]*self.normal
        world=np.asarray(delta_F,float)[:,0]
        linear=np.stack((world-offset,world+offset),axis=1)
        coordinates=np.concatenate((np.sqrt(self.wa)[:,None]*A.reshape(self.n,4),
            np.sqrt(self.wb)[:,None]*b,
            (np.sqrt(self.wr)*dr)[:,None]),axis=1)
        return dict(A=A,b=b,dr=dr,normal_linear_increment=dn,
            center_linear_increment=linear,convex_quadratic_coordinates=coordinates)

    def choose_majorizers_from_direction(self,delta_F,delta_radius):
        fields=self.linear_fields(delta_F,delta_radius)
        a=np.linalg.norm(fields["A"].reshape(self.n,4),axis=1)
        b=np.linalg.norm(fields["b"],axis=1);h=abs(fields["dr"])
        old=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
        old_g=self.gamma.copy();old_nu=self.gamma_radius.copy()
        self.set_majorizers(_box_ratio(b,a),_box_ratio(b,h))
        new=np.sum(self.linear_fields(delta_F,delta_radius)["convex_quadratic_coordinates"]**2,axis=1)
        # Preserve the old pair if the mathematically nonincreasing operation
        # rounds upward at a station; this does not change a physical gate.
        keep=new>old
        if np.any(keep):
            gamma=self.gamma.copy();nu=self.gamma_radius.copy()
            gamma[keep]=old_g[keep];nu[keep]=old_nu[keep]
            self.set_majorizers(gamma,nu)
            new=np.sum(self.linear_fields(delta_F,delta_radius)["convex_quadratic_coordinates"]**2,axis=1)
        if np.any(new>old+32*np.finfo(float).eps*np.maximum(1.,old)):
            raise ArithmeticError("The direction-specific ball-center reserve increased")
        return dict(gamma_range=[float(self.gamma.min()),float(self.gamma.max())],
            gamma_radius_range=[float(self.gamma_radius.min()),float(self.gamma_radius.max())],
            maximum_old_quadratic_reserve=float(old.max()),
            maximum_new_quadratic_reserve=float(new.max()),
            maximum_same_direction_reserve_increase=float(np.max(new-old)),
            finite_same_ray_only=True)

    def actual_step_report(self,delta_F,delta_radius):
        fields=self.linear_fields(delta_F,delta_radius)
        candidate=self.focal.F+np.asarray(delta_F,float)
        normal=np.cross(candidate[:,1],candidate[:,2])
        area=np.linalg.norm(normal,axis=1)
        if np.any(area<=0):
            raise ArithmeticError("The actual normal-ball candidate lost differential rank")
        normal=self.sign[:,None]*normal/area[:,None]
        radius=self.r+fields["dr"]
        actual=np.stack((candidate[:,0]-radius[:,None]*normal,
                         candidate[:,0]+radius[:,None]*normal),axis=1)
        linear=self.base+fields["center_linear_increment"]
        eta=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
        errors=np.linalg.norm(actual-linear,axis=2)
        a=np.linalg.norm(fields["A"].reshape(self.n,4),axis=1)
        valid=(a<=self.focal.a0)&(radius>0)&(radius<=self.focal.rmax)
        scalar_exact=(self.r*np.linalg.norm(normal-self.normal-fields["normal_linear_increment"],axis=1)
            +abs(fields["dr"])*np.linalg.norm(normal-self.normal,axis=1))
        return dict(stations=self.n,maximum_actual_center_remainder=float(errors.max()),
            maximum_proved_quadratic_center_reserve=float(eta.max()),
            minimum_quadratic_minus_actual_center_remainder=float(np.min((eta[:,None]-errors)[valid],initial=np.inf)),
            minimum_quadratic_minus_exact_normal_bound=float(np.min((eta-scalar_exact)[valid],initial=np.inf)),
            trust_or_radius_failures=int(np.sum(~valid)),
            independent_actual_cross_product_normals_used=True,
            whole_surface_reach_or_common_metric_claimed=False)

    def inside_diameter_score(self,delta_F,delta_radius,diameter,delta_diameter,origin=None):
        fields=self.linear_fields(delta_F,delta_radius)
        eta=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
        center=self.base[:,0]+fields["center_linear_increment"][:,0]
        if origin is not None:center=center-np.asarray(origin,float)
        score=2*(np.linalg.norm(center,axis=1)+eta+self.r+fields["dr"])-(diameter+delta_diameter)
        return score

