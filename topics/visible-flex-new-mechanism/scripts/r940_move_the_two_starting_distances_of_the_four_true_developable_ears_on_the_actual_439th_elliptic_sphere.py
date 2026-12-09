"""Move the starting distances of two pairs of disjoint cylindrical ears on one material disk."""
import numpy as np

from r940_release_the_entire_flat_component_height_and_its_cylindrical_bending_angles_on_the_actual_405th_sphere import PolarMotion, ear_increment, take
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J, pack


def threshold_derivative(q, cut, coeff):
    """Ordinary two-jet derivative at a fixed material point away from the starting line."""
    signed = np.sign(q.v)
    active = np.abs(q.v) > cut
    s = np.maximum(np.abs(q.v) - cut, 0.0)
    angle = s*s*(coeff[0]+coeff[1]*s/.16)
    rate = s*(2*coeff[0]+3*coeff[1]*s/.16)
    second = (2*coeff[0]+6*coeff[1]*s/.16)*active
    sine, cosine = np.sin(angle), np.cos(angle)
    horizontal = q.lift(signed*(1-cosine), sine*rate,
                        signed*(cosine*rate**2+sine*second))
    vertical = q.lift(-sine, -signed*cosine*rate,
                      sine*rate**2-cosine*second)
    return horizontal, vertical


class SlidingEarMotion(PolarMotion):
    def __init__(self, s, u, k, p, old, length, cfg, previous_pose):
        super().__init__(s,u,k,p,old,length,cfg)
        self.base = self.base + previous_pose[1:5]
        self.radius = .30 + .05*length

    def cut_values(self, coeff):
        if coeff[5] == 0:
            return np.full(2,self.cut*(1+coeff[6]))
        angle = np.pi/4+coeff[5]
        radius = self.radius*(1+coeff[6])
        return radius*np.array([np.cos(angle),np.sin(angle)])

    def away_from_seams(self, indices, coeff, gap=3e-5):
        safe = np.ones(len(indices),dtype=bool)
        _,dest,src = np.intersect1d(indices,self.active,assume_unique=True,return_indices=True)
        cuts = self.cut_values(coeff)
        safe[dest] = (np.abs(np.abs(self.x.v[src])-cuts[0])>gap)&(np.abs(np.abs(self.z.v[src])-cuts[1])>gap)
        return safe

    def eval(self, coeff, indices=None, derivative=None):
        requested = np.arange(self.size) if indices is None else indices
        result = np.zeros((len(requested),6,3))
        _,dest,src = np.intersect1d(requested,self.active,assume_unique=True,return_indices=True)
        cuts = self.cut_values(coeff)
        if cuts.min() <= .30 or coeff[6] < -1e-15:
            raise ValueError('the open planar seat and exact ear separation must be retained')
        if derivative == 5:
            dcut = np.array([-cuts[1],cuts[0]])
        elif derivative == 6:
            dcut = cuts/(1+coeff[6])
        zero_coeff = np.zeros(2)
        for start in range(0,len(src),4096):
            use = src[start:start+4096]
            mask = take(self.mask,use)
            zero = J(np.zeros(len(use)))
            dy = J(np.full(len(use),coeff[0] if derivative is None else float(derivative == 0)))
            horizontal = [zero,zero]
            for axis,q0 in enumerate((self.x,self.z)):
                offset = 1+2*axis
                q = take(q0,use)
                old = self.base[2*axis:2*axis+2]
                new = old+coeff[offset:offset+2]
                if derivative is None:
                    dx,dh = ear_increment(q,cuts[axis],zero_coeff,new)
                    oldx,oldh = ear_increment(q,self.cut,zero_coeff,old)
                    dx,dh = dx-oldx,dh-oldh
                elif derivative in (offset,offset+1):
                    dx,dh = ear_increment(q,cuts[axis],zero_coeff,new,derivative-offset)
                elif derivative in (5,6):
                    dx,dh = threshold_derivative(q,cuts[axis],new)
                    dx,dh = dx*float(dcut[axis]),dh*float(dcut[axis])
                else:
                    continue
                horizontal[axis] = dx
                dy = dy+dh
            result[dest[start:start+4096]] = pack([mask*horizontal[0],mask*dy,mask*horizontal[1]])
        return result


def restore_last_world(result, state, k, p, old, length, cfg):
    from r940_change_the_whole_soft_annulus_and_its_complete_triangular_registration_after_rechecking_all_focal_feet import meridian_fields
    from r940_restore_the_soft_exterior_of_the_whole_enlarged_euclidean_polar_component_and_reduce_its_frozen_tensor import field_columns, delta_field
    from r940_reduce_the_complete_fixed_metric_by_certified_triangular_shears_outside_its_actual_full_flat_component import shear
    c,w,s,u,y,flat = result
    cols = meridian_fields(s,u,y,length)+field_columns(s,u,y,.95*length,state['centers'])
    if len(cols) != len(state['world']):
        raise ArithmeticError('world 439 needs the same physical supports as its true parent')
    w = w + delta_field(w.shape,cols,state['world'])
    w += PolarMotion(s,u,k,p,old,length,cfg).eval(state['polar_pose'])
    for layer in state['layers']:
        c = shear(c,state['knots'],layer)
    return c,w,s,u,y,flat
