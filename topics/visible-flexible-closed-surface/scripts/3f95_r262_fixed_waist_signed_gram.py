"""Signed full Gram comparison with the complete frozen R453 metric."""
import argparse
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

spec = spec_from_file_location('two_archive_gram', Path(__file__).with_name('3f95_r262_fixed_waist_gram.py'))
T = module_from_spec(spec)
spec.loader.exec_module(T)
G = T.G
I = G.I
rat = G.rat


def shifted(component, shape, shifts):
    return G.shift(I(np.broadcast_to(component.l, shape), np.broadcast_to(component.h, shape)), shifts)


def eigen_upper(a, b, c):
    gap = ((a-c).square()+4*b.square()).sqrt()
    largest = (a+c+gap)/2
    norm = ((a+c).square().sqrt()+gap)/2
    return largest.h, norm.h


def cubic_angular_upper(coeff, largest, norm, degree, count, second_factor):
    """Enclose the signed largest eigenvalue between equiangular observations."""
    remainder = Fraction(9, 384) * (2 * Fraction(355, 113) * degree / count)**4
    differences = []
    for entry in coeff:
        previous = I(np.roll(entry.l, 1, axis=2), np.roll(entry.h, 1, axis=2))
        following = I(np.roll(entry.l, -1, axis=2), np.roll(entry.h, -1, axis=2))
        differences.append(previous - 2*entry + following)
    negative_curvature, curvature_norm = eigen_upper(*[-x for x in differences])
    node_norm = I(np.max(norm, axis=2))
    second_norm = node_norm / rat(second_factor)
    whole_norm = second_norm
    if remainder < 1:
        cubic_norm = (node_norm + I(np.max(curvature_norm, axis=2))/8) / rat(1-remainder)
        whole_norm = I(np.minimum(second_norm.h, cubic_norm.h))
    # The two second-difference weights in the four-point interpolant
    # are nonpositive and their absolute sum is t(1-t)/2 <= 1/8.
    pair_peak = np.maximum(largest, np.roll(largest, -1, axis=2))
    pair_bend = np.maximum(0., np.maximum(negative_curvature,
                                          np.roll(negative_curvature, -1, axis=2)))
    cell = (I(pair_peak) + I(pair_bend)/8).h
    return (I(np.max(cell, axis=2)) + rat(remainder)*whole_norm).h


class SignedGram(G.Gram):
    def batch(self, j, intervals):
        midpoints = [((a+b)/2, (a+b)/2) for a,b in intervals]
        center, e_center, g_center = self.intervals(j, midpoints, False)
        ref_center = self.initial_residual
        derivative, e, g = self.intervals(j, intervals, True)
        ref_derivative = self.initial_residual
        halfwidth = G.S.rows([rat((b-a)/2) for a,b in intervals])
        dx = I(-halfwidth.h, halfwidth.h)
        width = len(intervals)
        shape = (width, self.n)
        units = (e, (e*g).sqrt(), g)
        reference = [a+dx*b for a,b in zip(ref_center, ref_derivative)]
        eta = I(np.max(G.spec(*[a/u for a,u in zip(reference, units)]).h,axis=1))/rat(self.norm)
        rank, top = I(1)-eta, I(1)+eta
        if np.any(rank.l<=0):
            raise ArithmeticError('insufficient radial resolution for the frozen metric')
        reference_centers = [shifted(v, shape, self.shifts) for v in ref_center]
        reference_derivatives = [shifted(v, shape, self.shifts) for v in ref_derivative]
        eps = rat(self.threshold)
        peak = np.full(width, -np.inf)
        for sign in (-1, 1):
            nodes = [((sign*a-eps*b)+dx*(sign*v-eps*w))/u for a,b,v,w,u in
                     zip(center, reference_centers, derivative, reference_derivatives, units)]
            local = np.full(width, -np.inf)
            for weights in self.rows:
                coeff = [G.weigh([p[z:z+self.nt] for z in range(2*self.half_order)],weights)
                         for p in nodes]
                largest, norm = eigen_upper(*coeff)
                # For fixed radius, phase interval and Bernstein coefficient,
                # the signed matrix is an angular trigonometric polynomial.
                # Norm first bounds the second derivative of every Rayleigh quotient.
                norm_grid = I(np.max(norm, axis=2))
                maximum = I(np.max(largest,axis=2)) + rat((1-self.norm)/self.norm)*norm_grid
                bound = maximum.h
                if getattr(self, 'angular_fourth', False):
                    fourth = cubic_angular_upper(coeff, largest, norm, self.order, self.n, self.norm)
                    bound = np.minimum(bound, fourth)
                local = np.maximum(local,np.max(bound,axis=0))
            weight = abs(Fraction(sign)+self.threshold)
            remainder = eta*rat(weight*(self.time_remainder+2*self.endpoint_error)*Fraction(4,5))
            peak = np.maximum(peak,(I(local)+remainder).h)
        signed_upper = I(peak)
        if j in (6,7):
            mark = rat(Fraction(696,10**6))
            dz = rat(Fraction(33,32000000)*Fraction(15,8)/Fraction(68,10000))
            delta = I(self.disk_delta_grid)/rat(self.norm)
            initial = I(self.disk_reference_grid)/rat(self.norm)
            strain_pad = 2*mark*(delta+initial)+2*(delta+mark)*dz+dz.square()
            metric_pad = 2*mark*(1+initial)+mark.square()
            signed_upper = signed_upper+strain_pad+eps*metric_pad
            low = rank.sqrt()-mark
            if np.any(low.l<=0):
                raise ArithmeticError('insufficient marked metric rank')
            rank, top = low.square(), (top.sqrt()+mark).square()
        excess = signed_upper-eps
        # B is bounded above by g*/rank and below by g*/top.
        positive = (eps+excess/rank).h
        negative = (eps+excess/top).h
        upper = np.where(excess.h>=0,positive,negative)
        lower = Fraction(0)
        if j not in (6,7):
            sl = slice(self.half_order-1,self.half_order+self.nt)
            endpoint = G.M.raylow(center[0][sl]/e_center,
                                  center[1][sl]/(e_center*g_center).sqrt(),
                                  center[2][sl]/g_center)
            lower = max(Fraction(0),Fraction(float(endpoint))-3*self.endpoint_error)
            lower /= Fraction(float(np.max(top.h)))
        point = float(np.nextafter(float(lower), -np.inf)) if lower else 0.
        return upper, point


def proof(args):
    native, values, ids = T.E.load(args.factory,args.exterior,args.reference,args.discovery,args.fixed)
    if ids['fixed_metric'] != args.expected_metric:
        raise ValueError('unexpected frozen metric')
    field = T.C.control_digest(values)
    definition = dict(native_physical=ids['native_physical'],corotation_rate=1,
                      canonical_basis=ids['basis'],shape=list(values.shape),exact_controls=field)
    physical = sha256(json.dumps(definition,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    model = SimpleNamespace(controls=values,rate=1.,space=native.space)
    obj = SignedGram(args.exterior,args.arc,model,args.angles,args.nt,reference_controls=native.controls)
    obj.self_rank = True
    obj.threshold = Fraction(args.goal)
    obj.angular_fourth = getattr(args, 'angular_fourth', False)
    if not 0 < obj.threshold < 1:
        raise ValueError('positive relative error threshold below one required')
    with np.load(args.fixed,allow_pickle=False) as z:
        position = T.TwoArchivePosition(native,z['c'].copy(),physical)
    point = G.direct_check(obj,position)
    print(json.dumps(dict(stage='verified-separate-position-evaluation',physical=physical,**point),
                     allow_nan=False),flush=True)
    identities = dict(field=field,archive=ids['fixed_archive'],physical=physical,
                      fixed_metric=ids['fixed_metric'],original_inputs=ids,
                      signed_fixed_metric_comparison=True,signed_threshold=str(obj.threshold),
                      angular_fourth=obj.angular_fourth,
                      signed_source=G.D.rank.file_sha(__file__))
    return G.cover(obj,args.rad,args.levels,args.goal,identities)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for k in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--expected-metric',required=True)
    for k,v in [('rad',256),('angles',576),('nt',48),('arc',16000),('levels',5)]:
        p.add_argument('--'+k,type=int,default=v)
    p.add_argument('--goal',required=True)
    p.add_argument('--angular-fourth', action='store_true')
    print(json.dumps(proof(p.parse_args()),allow_nan=False),flush=True)
