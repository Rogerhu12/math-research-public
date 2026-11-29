"""R932 nonplanar arc. Its true material arclength and height are polynomial primitives."""
import numpy as np
from continuous_dwell_material_jets import Jet, sqrt, tanh, add, scale
from continuous_dwell_arc_primitives import Polynomial, integral, multiply

RADIUS = .17


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def even_order(count):
    return 2*max(1,(count-1).bit_length())


def upper_control_norm(values):
    """Bernstein value or derivative sup bound, uniformly stable under elevation."""
    r=even_order(len(values)+1)
    ref=np.maximum.reduce([np.full_like(values[0].v.real,1.e-15),
                           *[np.abs(x.v.real) for x in values]])
    total=(1.e-15/ref)**r+sum((x/ref)**r for x in values)
    return (total**(1/r))*ref


def lower_positive_control(values):
    r=even_order(len(values))
    ref=np.minimum.reduce([x.v.real for x in values])
    if np.any(ref<=0):
        raise ArithmeticError("nonpositive old free-density Bernstein coefficient")
    normalized=sum((ref/x)**r for x in values)
    return (normalized**(-1/r))*ref


class LiftedArc:
    def __init__(self, base, free_scale, endpoint_mass, length, controls, phase):
        self.base = base
        self.normal = cross(base.A, base.E)
        self.span, self.displacement = base.full(free_scale)
        degree = 10
        if not 1<=len(controls)<=degree-4:
            raise ValueError("normal shape count exceeds fixed nested Bernstein basis")
        coefficients = [0*self.span for _ in range(degree+1)]
        for j, raw in enumerate(controls, 2):
            weight = phase*tanh(raw)
            coefficients[j] += weight
            coefficients[j+1] -= weight
        positive = [Jet(v, d, dd) for v,d,dd in zip(*base.P.cf)]
        p_lower = lower_positive_control(positive)
        extra = free_scale*p_lower/(3*base.k)
        curvature_room = sqrt(extra*(2*RADIUS+extra))/(RADIUS*(RADIUS+extra))
        coefficient_norm_sq = upper_control_norm(coefficients)**2
        derivative_norm_sq = upper_control_norm([degree*(b-a) for a,b in zip(coefficients,coefficients[1:])])**2
        self.beta = 1/sqrt(1+16*coefficient_norm_sq+
                           coefficient_norm_sq*(3*length+endpoint_mass)/endpoint_mass+
                           16*derivative_norm_sq/(self.span*curvature_room)**2)
        coefficients = [self.beta*x for x in coefficients]
        self.P = Polynomial(coefficients)
        self.Pv = Polynomial([degree*(b-a) for a,b in zip(coefficients,coefficients[1:])])
        i_coeff = integral(multiply(coefficients,coefficients))
        j_coeff = integral(coefficients)
        self.I = Polynomial(i_coeff)
        self.J = Polynomial(j_coeff)
        self.integral_square = i_coeff[-1]
        self.c = self.span/(1-self.integral_square)
        self.half_cost = self.c*self.integral_square
        self.new_length = self.span+2*self.half_cost
        self.curvature_bound = sqrt(1/(RADIUS+extra)**2+
                                   4*derivative_norm_sq*self.beta**2/self.span**2)

    def full(self, free_scale):
        return self.new_length,self.displacement

    def inverse_lift_clock(self, material, ix):
        c = self.c.v[ix]
        target = material.v
        lo = np.zeros(target.shape)
        hi = np.ones(target.shape)
        z = np.clip(target.real/self.new_length.v[ix].real,0.,1.)
        solved = np.zeros(z.shape, dtype=bool)
        for _ in range(58):
            p = self.P.value(z,ix)
            value = (c*(z+self.I.value(z,ix))).real-target.real
            speed = (c*(1+p*p)).real
            if np.any(speed<=0):
                raise ArithmeticError("nonpositive lifted arclength derivative")
            step = value/speed
            solved |= (abs(step)<=3*np.finfo(float).eps)|(hi-lo<=3*np.finfo(float).eps)
            if np.all(solved):
                break
            lo = np.where((value<0)&~solved,z,lo)
            hi = np.where((value>=0)&~solved,z,hi)
            nxt = z-step
            z = np.where(solved,z,np.where((nxt>lo)&(nxt<hi),nxt,(hi+lo)/2))
        if not np.all(solved):
            for _ in range(53):
                mid = (hi+lo)/2
                go_right = (c*(mid+self.I.value(mid,ix))).real<target.real
                lo = np.where(go_right,mid,lo)
                hi = np.where(go_right,hi,mid)
            z = np.where(solved,z,(hi+lo)/2)
        if np.iscomplexobj(c) or np.iscomplexobj(target) or np.iscomplexobj(self.P.cf[0]):
            z = z.astype(complex)
            for _ in range(2):
                z += (target-c*(z+self.I.value(z,ix)))/(c*(1+self.P.value(z,ix)**2))
        fixed = Jet(z)
        value = self.c.at(ix)*(fixed+self.I(fixed,ix))
        p = self.P(fixed,ix)
        speed = self.c.at(ix)*(1+p*p)
        vq = (material.d-value.d)/speed.v
        second = 2*c*p.v*self.Pv.value(z,ix)
        vqq = (material.dd-value.dd-2*speed.d*vq-second*vq*vq)/speed.v
        return Jet(z,vq,vqq),float(np.max(abs(value.v-target),initial=0.))

    def physical(self, v, ix, free_scale):
        c = self.c.at(ix)
        s = c*(v-self.I(v,ix))
        dis, old_tangent, old_curvature, error = self.base.inverted(s,ix,free_scale)
        p = self.P(v,ix)
        den = 1+p*p
        planar = (1-p*p)/den
        lift = 2*p/den
        normal = [x.at(ix) for x in self.normal]
        pos = add(dis,scale(2*c*self.J(v,ix),normal))
        tangent = add(scale(planar,old_tangent),scale(lift,normal))
        rate = 2*self.Pv.value(v.v,ix)/(c.v*den.v**2)
        acceleration = [planar.v**2*a+rate*(-lift.v*t.v+planar.v*n.v)
                        for a,t,n in zip(old_curvature,old_tangent,normal)]
        return pos,tangent,acceleration,error,c.v*den.v

    def inverted(self, material, ix, free_scale):
        v,error = self.inverse_lift_clock(material,ix)
        pos,tangent,acc,old_error,_ = self.physical(v,ix,free_scale)
        return pos,tangent,acc,max(error,old_error)
