"""Read Fourier displacement and angular-derivative consistency on the two original shell rules."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from q151_geometry import INNER, Q151Geometry
import phase_mesh
from amplitude_radial_equilibrium_4f20805d import RadialRule
from fold_K65_angular_saved_inputs_4f20805d import polynomial
from q151_ritz import components


BASE = Path(__file__).resolve().parents[1]
ANGLES = tuple(range(0, 180, 15))
JET_NAMES = ('X', 'Xq', 'Xu', 'Xqq', 'Xqu', 'Xuu')
DERIVATIVES = (2, 4, 5)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def spin(a):
    return np.stack((-a[..., 1], a[..., 0], np.zeros_like(a[..., 2])), axis=-1)


def transform(geometry, chart, q, u, side, scale, angle=0.):
    jets = np.asarray(geometry.jets(chart, q, u, alpha=angle, side=side)) * scale
    return components(jets, u)


def fft_samples(field, fraction):
    """The producing sampler uses a real part and the signed numpy Nyquist frequency."""
    n = field.shape[2]
    k = np.fft.fftfreq(n, 1 / n)
    spectrum = np.fft.fft(field, axis=2)
    phase = np.exp(-2j * np.pi * k * fraction / n)[None, None, :, None]
    shifted = spectrum * phase
    values = np.fft.ifft(shifted, axis=2).real
    # Cylindrical components of each source jet are rotated vectors, including Xu and Xuu.
    # The real Cartesian derivatives of R(u)*f therefore contain the two spin terms.
    w = 1j * k[None, None, :, None]
    d = np.fft.ifft(w * shifted[:2], axis=2).real
    dd = np.fft.ifft(w**2 * shifted[0:1], axis=2).real[0]
    du = d[0] + spin(values[0])
    dqu = d[1] + spin(values[1])
    duu = dd + 2 * spin(d[0]) + spin(spin(values[0]))
    return values, np.stack((du, dqu, duu))


def rms_add(stats, key, value, weight):
    length = np.linalg.norm(value, axis=-1)
    acc = stats.setdefault(key, [np.zeros(length.shape[0]), np.zeros(length.shape[0])])
    acc[0] += np.sum(weight[None] * length**2, axis=(1, 2))
    acc[1] = np.maximum(acc[1], np.max(length, axis=(1, 2)))


def describe(stats, area):
    return {key: dict(reference_area_RMS=np.sqrt(v[0] / area).tolist(), maximum=v[1].tolist())
            for key, v in stats.items()}


def analyze_geometry(geometry, rule, chord_norm, scale):
    original_nt = len(rule.u)
    u = rule.u
    sets = {}
    meta = {}
    for side in (1, -1):
        for chart in ('shoulder', 'cap'):
            tag = chart + ('_north' if side == 1 else '_south')
            qfull, wfull, _, wu = rule.integration(chart, side)
            if chart == 'cap' and np.min(qfull) <= INNER:
                raise ValueError('The registered cap quadrature includes an unexpected marker radius')
            observed = {256: {a: {} for a in ANGLES}, 512: {a: {} for a in (0, 60)}}
            area = 0.
            for beg in range(0, len(qfull), 12):
                q, wr = qfull[beg:beg+12], wfull[beg:beg+12]
                exact60 = transform(geometry, chart, q, u, side, scale, np.pi / 3)
                for n, angle_stats in observed.items():
                    delta = 2 * np.pi / n
                    phi = np.arange(n) * delta
                    base = transform(geometry, chart, q, phi, side, scale)
                    ix0 = np.arange(original_nt) * (n // original_nt)
                    if n == 256:
                        natural = base[:, :, ix0, :]
                        natural_normal = np.cross(natural[1], natural[2])
                        jac = np.linalg.norm(natural_normal, axis=-1)
                        unit_normal = natural_normal / jac[..., None]
                        q_length = np.linalg.norm(natural[1], axis=-1)
                        u_length = np.linalg.norm(natural[2], axis=-1)
                        weight = jac * wr[:, None] * wu[None, :]
                        area += float(np.sum(weight))
                    groups = {}
                    for angle, stats in angle_stats.items():
                        shift, rem = divmod(n * angle, 360)
                        # All eleven legacy labels use just three fractional phases on this FFT grid.
                        if rem not in groups:
                            fraction = rem / 360
                            analytic = (base if rem == 0 else
                                        transform(geometry, chart, q, phi - fraction * delta, side, scale))
                            groups[rem] = (*fft_samples(base, fraction), analytic)
                        old, derivatives, analytic = groups[rem]
                        ix = (ix0 - shift) % n
                        oy = old[:, :, ix, :]
                        consistent = derivatives[:, :, ix, :]
                        # On the positive-weight domain the fixed markers vanish. Rotating material
                        # and expressing in its receiving cylindrical basis is then the same shift.
                        exact = exact60 if angle == 60 else analytic[:, :, ix, :]
                        rms_add(stats, 'separately_interpolated_minus_exact_six_jets',
                                (oy - exact) / chord_norm, weight)
                        rms_add(stats, 'displacement_derivatives_minus_separately_interpolated',
                                (consistent - oy[list(DERIVATIVES)]) / chord_norm, weight)
                        rms_add(stats, 'displacement_derivatives_minus_exact',
                                (consistent - exact[list(DERIVATIVES)]) / chord_norm, weight)
                        if angle == 60:
                            rms_add(stats, 'analytic_rotation_identity_six_jet_error',
                                    (analytic[:, :, ix, :] - exact60) / chord_norm, weight)
                            diff = (consistent - oy[list(DERIVATIVES)]) / chord_norm
                            normal = np.sum(diff * unit_normal[None], axis=-1)
                            lengths = np.stack((u_length, q_length*u_length, u_length**2))
                            rms_add(stats, 'normal_components_per_reference_tangent_lengths',
                                    (normal / lengths)[..., None], weight)
            meta[tag] = dict(radial_nodes=len(qfull), minimum_q_model=float(qfull.min()),
                             maximum_q_model=float(qfull.max()), reference_area_mm2=area)
            sets[tag] = {str(n): {str(a): describe(stats, area) for a, stats in values.items()}
                         for n, values in observed.items()}
    return dict(q_and_reference_area=meta, metrics=sets)


def main(a):
    if sha(a.plan) != a.plan_sha:
        raise ValueError('Different Fourier diagnostic registration')
    p = json.loads(a.plan.read_bytes())
    if any(sha(BASE / n) != v for n, v in p['source_sha256'].items()):
        raise ValueError('Different source grid or geometry implementation')
    if sha(Path(phase_mesh.__file__)) != p['phase_mesh_sha256'] or INNER != 1.e-9:
        raise ValueError('Different original polar support')
    old = json.loads((BASE / p['original_source']).read_bytes())
    if (old['original_field'] != p['physical_x_sha256'] or old['direction']['chord_norm'] != p['chord_norm'] or
            old['physical_columns'] != 3745 or old['original_rank']['allowed_directions'] != 3736):
        raise ValueError('Different original 60-degree affine field or coordinate units')
    geo = Q151Geometry.from_cache(a.cache)
    scale = 150 / geo.height
    out = dict(original_source=p['original_source'], physical_x_sha256=old['original_field'],
               original_source_contracts={k: v['source']['contract_sha256'] for k,v in old['force_sources'].items()},
               raw_chord_norm=p['chord_norm'], native_angular_count=256, diagnostic_angular_count=512,
               physical_length_scale=scale, cap_domain_lower_radius_model=0., flat_marker_outer_chart_radius_model=INNER,
               excluded_north_marker_center_radii_model=[INNER/3]*3, excluded_marker_radius_model=INNER/16,
               six_jet_order=JET_NAMES, derivative_order=('Xu','Xqu','Xuu'),
               coordinate_units='Per unit raw chord coefficient. Angular coordinates are in radians.',
               scope='Finite Fourier position and derivative readback on original positive-weight nodes. '
                     'The 512 samples diagnose sensitivity to the Fourier representation on the same material rule. '
                     'This readback does not change the physical field, functional, control space, or stationary result.',
               new_equilibria=0, new_Hessians=0, continuum_independence_certified=False, rules={})
    a.out.mkdir(parents=True, exist_ok=True)
    rules_doc = json.loads((BASE / p['original_rules']).read_bytes())
    for order in (3, 5):
        expected = rules_doc['levels']['G'+str(order)]['source']['rule']
        raw = RadialRule(geo, order, 128, 16 if order == 3 else 32)
        actual, proof = polynomial(raw, geo, expected)
        if actual.meta != expected or not proof['original_nodes_and_weights']:
            raise ValueError('The actual 60-degree Gauss source differs')
        out['rules']['G'+str(order)] = analyze_geometry(geo, actual, p['chord_norm'], scale)
        out['rules']['G'+str(order)]['original_axes'] = expected
        out['rules']['G'+str(order)]['original_axes_replay'] = proof
        # Split full angular tables from the small, easily published physical-60 summary.
        record = out['rules']['G'+str(order)]
        tables = record.pop('metrics')
        name = 'G'+str(order)+'_geometry_by_chart_and_angle.json'
        angular_file = a.out / name
        angular_file.write_text(json.dumps(tables, separators=(',', ':'), allow_nan=False)+'\n')
        record['angular_table'] = dict(file=name, bytes=angular_file.stat().st_size, sha256=sha(angular_file))
        record['angle60_by_chart'] = {label: {n: data['60'] for n, data in val.items()} for label, val in tables.items()}
        target = a.out / 'phase_sampling_derivative.json'
        target.write_text(json.dumps(out, separators=(',', ':'), allow_nan=False)+'\n')


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cache',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    main(ap.parse_args())
