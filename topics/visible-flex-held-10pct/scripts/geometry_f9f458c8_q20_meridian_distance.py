#!/usr/bin/env python3
"""Read the authenticated q20 cut and bound the complete meridian under the stated full-tail premises."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


TENSOR = 'e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315'
TRACE = 'ea0b6c1f98184b6f3d6b24bc0471b3fa92e7ff356659fc37e01347888d8f05fc'
PORT = 'fd2bdd92b8e76ef9746c60a9d2d66213ae796bb29fc96e1c111bac4ccbbb84c9'
RAW = '8281b52b7fb6e6ee690a71421c0da92e4a575ffec6d5c96e0131bee32eac5252'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def exact(x):
    return Q.from_float(float(x))


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def record(x):
    return {'exact': str(x), 'display': float(x)}


def collar_heights(knots, jets, iz):
    """Exact Bernstein ordinates in physical s, retaining every signed even cosine."""
    sknots = list(map(exact, knots))
    widths = [Q(n,1000) for n in (70,80,90,100,110,120,130,150)]
    starts = {w:max(i for i,x in enumerate(sknots) if x<=sknots[-1]-w) for w in widths}
    ends = {}
    lo = hi = None
    for i in range(len(sknots)-2, min(starts.values())-1, -1):
        h = sknots[i+1]-sknots[i]
        cols = []
        for j in range(iz, jets.shape[1]):
            v,d,q = map(exact, jets[:,j,i])
            vv,dd,qq = map(exact, jets[:,j,i+1])
            cols.append((v,v+h*d/5,v+2*h*d/5+h*h*q/20,
                         vv-2*h*dd/5+h*h*qq/20,vv-h*dd/5,vv))
        for b in zip(*cols):
            gap = sum(map(abs,b[1:]))
            low, high = b[0]-gap,b[0]+gap
            lo = low if lo is None else min(lo,low)
            hi = high if hi is None else max(hi,high)
        ends[i] = (lo,hi)
    return [dict(guaranteed_width=str(w),first_original_span=starts[w],
                 exact_s_width=str(sknots[-1]-sknots[starts[w]]),
                 original_spans=len(sknots)-1-starts[w],
                 old_collar_z_min=record(ends[starts[w]][0]),old_collar_z_max=record(ends[starts[w]][1]))
            for w in widths]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('data', 'identity', 'trace', 'port', 'r58-reference', 'out'):
        p.add_argument('--' + name, type=Path, required=True)
    p.add_argument('--constants', type=Path)
    p.add_argument('--integrals', type=Path)
    a = p.parse_args()
    assert bool(a.constants) == bool(a.integrals)
    assert digest(a.data) == TENSOR and digest(a.trace) == TRACE and digest(a.port) == PORT
    ident, trace, port = map(read, (a.identity, a.trace, a.port))
    assert ident['complete_geometry'] and ident['complete_npz_identical_to_R11']
    assert ident['reconstructed_data_sha256'] == ident['interval']['data_sha256'] == TENSOR
    assert trace['checkpoint_sha256'] == RAW and trace['sigma'] == -1
    assert all(trace['cut'][k] == value for k, value in port['cut'].items())
    phi = port['parameters']
    old = read(a.r58_reference)['physical_tail_parameters']
    differing = sorted(k for k in set(phi) | set(old) if old.get(k) != phi.get(k))
    assert differing == ['spacing', 'valleyControls'] and phi['spacing'] == 2
    assert phi['valleyControls'][:7] == [4.25, 3.9375, 4.9375, 4.9375, 8.6875, 7.5625, 6.6875]
    assert len(phi['valleyControls']) == 160 and not any(phi['valleyControls'][7:])
    with np.load(a.data, allow_pickle=False) as dat:
        odd, even, jets = (dat[name] for name in ('odd', 'even', 'jets'))
        assert np.array_equal(odd, np.arange(1, 64, 2))
        assert np.array_equal(even, trace['modes']) and np.array_equal(even, np.arange(2, 49, 2))
        assert jets.shape == (3, 89, len(dat['knots'])) and dat['knots'][-1] > dat['lift_width']
        u = jets[:, :, -1]
        n = len(odd)
        mean = list(map(exact, u[:, 2*n]))
        z, zs = u[0, 2*n+1:], u[1, 2*n+1:]
        # Preserve any independent endpoint evaluation rounding. No tolerance asserts seam identity.
        comparison = {}
        for key, val in [('H',z), ('Hs',zs)]:
            src = np.asarray(trace[key], dtype=np.float64)
            dx = [exact(v) - exact(x) for v, x in zip(val, src, strict=True)]
            comparison[key] = dict(all_bits_equal=val.tobytes()==src.tobytes(),
                                   absolute_l1_difference=record(sum(map(abs, dx))),
                                   differing_indices=[i for i, d in enumerate(dx) if d])
        projection = {}
        for m, xv, yv in zip(odd.tolist(), u[0,:n], u[0,n:2*n], strict=True):
            x, y = exact(xv), exact(yv)
            projection[m-1] = projection.get(m-1,Q(0)) + (x+y)/2
            projection[m+1] = projection.get(m+1,Q(0)) + (x-y)/2
        spread = sum(abs(v) for j,v in projection.items() if j)
        zspread = sum(map(abs, map(exact,z)))
        zlo, zhi = mean[0]-zspread, mean[0]+zspread
        plo, phi_cut = projection[0]-spread, projection[0]+spread
        collars = collar_heights(dat['knots'], jets, 2*n)
        cut = dict(global_material_meridian_endpoint=str(exact(dat['knots'][-1])),
                   shared_mean_z_s_ss=[record(x) for x in mean],
                   oscillatory_height_l1=record(zspread),
                   z_min=record(zlo), z_max=record(zhi), radial_projection_min=record(plo),
                   radial_projection_max=record(phi_cut), signed_trace_comparison=comparison)
    report = dict(scope='Exact binary shared-jet endpoint for the certified finite prefix, regardless of full DN.',
                  tensor_sha256=TENSOR, trace_sha256=TRACE, port_sha256=PORT,
                  r58_physical_parameter_differences=differing, cut=cut, upper_prefix_collars=collars)
    save(a.out, report)
    print(json.dumps(report), flush=True)
    if not a.integrals:
        return
    constants, integrals = read(a.constants), read(a.integrals)
    assert constants['checkpoint_sha256'] == PORT
    assert all(constants['parameters'][key] == val for key,val in phi.items())
    assert integrals['input_sha256'] == digest(a.constants) and integrals['cells'] == 16
    norm = Q(integrals['positive_exact_normalization']['lower_exact'])
    assert norm > 0
    b = ident['interval']['bounds']
    e, eta, slope, marker = Q('0.0025'), Q('0.000001'), Q('0.41'), Q('0.012')
    rc = exact(phi['rCut'])
    assert Q('0.04') < rc - exact(phi['width']) and rc <= Q('0.3')
    L2 = rc**2*(1+slope*slope)*(1+eta)*(1+marker*marker)
    L, dz = Q('0.325'), Q('0.134')
    radial = max(plo, exact(b['planar_radial_projection_lower']))-e
    assert L2<L**2 and 0<radial<L and L2-radial**2<dz**2
    lower, upper = zlo-e-dz, zhi+e+dz
    rprefix = exact(b['radius_upper'])+e
    witness = exact(b['witness_lower'])-2*e
    assert lower>Q('1.1') and upper>0 and L**2+upper**2<rprefix**2
    D = Q('3.023')
    reach = 3*D/100
    assert 2*rprefix<D and witness>D/10 and lower>witness
    assert 2*lower>D/5
    report['exact_positive_background_normalization']=integrals['positive_exact_normalization']
    report['exact_background_height']=integrals['exact_background_height']
    report['complete_integrals']=integrals['complete_integrals']
    report['conditional'] = dict(
        premises='For every time: actual prefix C0 at most .0025 to R11 in the common frame, complete equivariant C2 disk to axial pole, actual unmarked metric <=1e-6 relative to the q20 true radial g, R7 mark on a flat material cap. Other global gates remain.',
        radial_endpoint_lower=record(radial), marked_meridian_length_squared_upper=record(L2),
        tail_z_excursion_squared_upper=record(L2-radial**2), marked_tail_abs_z_lower=record(lower),
        marked_tail_abs_z_upper=record(upper), marked_tail_radius_squared_upper=record(L**2+upper**2),
        complete_radius_upper=record(rprefix), D_upper=record(D), held_distance_lower=record(witness),
        held_to_D_lower=record(witness/D), fixed_pole_pair_distance_lower=record(2*lower),
        sufficient_reach=record(reach), sufficient_curvature_upper=record(1/reach))
    report['full_nonlinear_tail_returned_or_certified_by_this_calculation'] = False
    save(a.out, report)
    print(json.dumps(report['conditional']), flush=True)


if __name__ == '__main__':
    main()
