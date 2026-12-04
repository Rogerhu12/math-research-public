"""Replay the eleven old-label polar q-q errors against the actual 0.005 mm registration."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from q151_geometry import INNER, RADIUS, Q151Geometry, _flat_marker


REGISTRATION = '401294e6b1348bacf64cb5e961c5198a408824e3275125ef3403c1b177a1abd8'
GEOMETRY = '56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d'
PROBES = 'e2c4e15dd5093b2dc05ba639b81f02ab76ba9d91ff2cd06e9a7c07ebd6a00999'


def marker_replay(scale, radius, center, degrees):
    # The production fixed_polar_markers probe in single_F5_material_direction.
    q = np.r_[.31*radius, .73*radius, center + radius*np.array([-.84, -.42, 0., .37, .77])]
    offsets = np.array([-.16, -.095, -.041, 0., .053, .109, .167])
    u = np.unique(np.mod(np.arange(4)[:, None]*np.pi/2 + offsets, 2*np.pi))
    n = 256
    nodes = np.arange(n)*2*np.pi/n
    frequency = np.fft.fftfreq(n, 1/n)
    maximum = np.zeros(len(degrees))
    for side in (1, -1):
        marked = _flat_marker(q, u, side)[3]
        samples = _flat_marker(q, nodes, side)[3]
        spectrum = np.fft.fft(samples, axis=1)/n
        for j, degree in enumerate(degrees):
            shift = np.exp(1j*frequency[:, None]*(u-np.deg2rad(degree)))
            inherited = (spectrum @ shift).real
            maximum[j] = max(maximum[j], scale*np.max(abs(inherited-marked)))
    return maximum


def physical_bounds(scale, radius, center, h):
    # f(t) = t^p (1-t²)^4 with 2.2 <= p <= 2.8. On its unit disk,
    # |f'| and |f'/t| <= max(p)+8, |f''| <= p(p-1)+16p+56.
    prefactor = 2.**-17
    p = 2.8
    true_slope = prefactor*radius*(p+8)
    true_hessian = prefactor*(p*(p-1)+16*p+56)/scale
    # In the local orthonormal polar frame, each interpolation evaluation
    # has operator norm at most sqrt(N) from uniform samples in max norm.
    # It applies to both slope components and each Cartesian Hessian component.
    interpolation = np.sqrt(256)
    old_slope = np.sqrt(2)*interpolation*true_slope
    old_curvature = 2*interpolation*true_hessian
    difference_curvature = old_curvature+true_hessian
    projected_area = 2*np.pi*(scale*(center+radius))**2
    area = projected_area*np.sqrt(1+true_slope**2)
    membrane = .5*(old_slope**2+true_slope**2)
    face = membrane + h/2*difference_curvature
    E, nu = 1300., .38
    # A 2D symmetric tensor with operator norm k has invariant at most
    # 2(1+nu) k². The reference metric on the planar marked graph is >= I.
    membrane_J = area*E*h/(2*(1-nu**2))*2*(1+nu)*membrane**2/1000
    bending_J = area*E*h**3/(24*(1-nu**2))*2*(1+nu)*difference_curvature**2/1000
    return dict(physical_support_area_both_caps_mm2=area,
                curvature_difference_per_mm=difference_curvature,
                unit_label_mid_abs_strain=membrane, unit_label_surface_abs_strain=face,
                unit_label_membrane_J=membrane_J, unit_label_bending_J=bending_J)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--registration', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    a = parser.parse_args()
    source = Path(__file__).resolve().parent
    for file, expected in ((source/'q151_geometry.py', GEOMETRY),
                           (source/'single_F5_material_direction_4f20805d.py', PROBES),
                           (a.registration, REGISTRATION)):
        if hashlib.sha256(file.read_bytes()).hexdigest() != expected:
            raise ValueError('Different registration or material definition: ' + str(file))
    signed = json.loads(a.registration.read_bytes())
    geom = Q151Geometry.from_cache(a.cache)
    scale = 150/geom.height
    old = np.array(signed['old_seed_labels'])
    if not np.array_equal(old, np.arange(15, 180, 15)):
        raise ValueError('Different old material labels')
    official = np.asarray(signed['independent_true_35_reconstruction_by_jet'])[old//5-1, 3]
    radius, center = INNER/16, INNER/3
    actual = marker_replay(scale, radius, center, old)
    difference = float(max(abs(official-actual)))
    if difference >= 1e-12:
        raise ValueError('The original polar marker does not reproduce the measured mismatch')
    first_q = {str(order):RADIUS/(2*panels)*(1 + np.polynomial.legendre.leggauss(order)[0][0])
               for order, panels in ((3, 16), (5, 32))}
    result = dict(registration_sha256=REGISTRATION, geometry_sha256=GEOMETRY,
                  original_probe_source_sha256=PROBES, h_mm=.005, original_angular_carrier=256,
                  source='47311366441/1/fold-a90-h005-K65-M9-plus-24-measured-material-directions-actual-two-roots',
                  jet='second meridional derivative on the independent fixed-polar-marker probe',
                  material_scale_mm=scale, marker_support_outer_q=center+radius, first_source_cap_q=first_q,
                  measured_qq=official.tolist(), marker_only_qq=actual.tolist(), label_degrees=old.tolist(),
                  largest_replay_difference=difference,
                  native_old_qq_max=float(np.max(np.asarray(signed['old_native_true_seed_11_reconstruction_by_jet'])[:, 3])),
                  new_24_independent_max=float(np.max(np.asarray(signed['independent_true_35_reconstruction_by_jet'])
                                               [np.arange(1, 36)%3!=0])),
                  all_35_geometry_gate=signed['all_35_pass_on_native_and_independent_samples'],
                  bounds=physical_bounds(scale, radius, center, .005),
                  scope='The bounds apply to the inherited polar marking of one unit prescribed phase on its planar cap. The energy of either evolving combined-coefficient shell field is a separate observable.')
    a.out.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
