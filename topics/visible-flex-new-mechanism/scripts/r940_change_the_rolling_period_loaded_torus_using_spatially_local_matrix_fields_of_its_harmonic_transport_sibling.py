"""Use independent spatial matrix fields of a second rolling torus as true Cartesian loads."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
from scipy.optimize import linprog
import saved_intrinsic_pressure_candidates as anchor
import accepted_period_area_path as path
from exact_quintic_volume import PRIME, volume, verify_volume_rule

CHART_REPORT = 'true_auxiliary_flat_chart_and_independent_harmonic_transport_world_changes_of_the_anchored_torus.json'
CHART_PARAMETERS = 'new_closed_torus_from_a_certified_auxiliary_flat_chart_and_true_normal_density_displacement.npz'
OUT = 'local_world_matrix_transfer_from_the_harmonic_transport_surface_to_the_period_loaded_torus.json'
PAR = 'new_physical_controls_on_the_period_loaded_torus_with_its_exact_original_scale.npz'
law = anchor.law


def hash_net(net):
    return hashlib.sha256(np.ascontiguousarray(net).tobytes()).hexdigest()


def read_worlds(p):
    ca = json.loads((p / CHART_REPORT).read_text())
    cp = json.loads((p / path.OUT).read_text())
    if not (ca['finished'] and cp['finished'] and ca['selected'] == 2 and cp['selected'] == 1):
        raise ValueError('different physical donor choices')
    chart_row = ca['trials'][2]
    row = cp['trials'][1]
    for trial in [chart_row, row]:
        tube = trial['tube']
        if not trial['endpoint']['valid'] or set(tube['certified_slabs']) != set(range(435)) or tube['remaining_box_counts'] != [0, 0]:
            raise ValueError('missing a rolling interval on one of the two physical inputs')
    with np.load(p / CHART_PARAMETERS, allow_pickle=False) as a, np.load(p / path.PAR, allow_pickle=False) as b:
        for key in ['clock', 'reference_controls', 'initial_product', 'log_metric', 'spatial_denominator', 'log_metric_denominator', 'reference_spatial_denominator']:
            if not np.array_equal(a[key], b[key]):
                raise ValueError('the two material references or clocks differ')
        source = a['controls']
        base = b['controls_before_time_scale']
        if int(a['choice']) != 2 or int(b['choice']) != 1 or hash_net(source) != str(a['world_sha256'].item()) or hash_net(base) != str(b['unscaled_world_sha256'].item()):
            raise ValueError('different actual Cartesian arrays')
        if hash_net(base) != row['unscaled_world_sha256'] or tuple(int(b[k]) for k in ['initial_scale_units', 'scale_denominator', 'scale_ramp_end']) != (65376, 65536, 5):
            raise ValueError('different retained physical scale')
        meta = {k: b[k] for k in ['clock', 'reference_controls', 'initial_product', 'log_metric', 'spatial_denominator', 'log_metric_denominator', 'reference_spatial_denominator']}
    cap = Fraction(*row['endpoint']['D_rational'])
    raw_cap = Fraction(258575411, 100000000)
    if cap != raw_cap * Fraction(2043, 2048):
        raise ValueError('different endpoint diameter allowance')
    return base, source, meta, row['endpoint'], raw_cap


def spatial_fields(delta, centers):
    nx, ny, _ = delta.shape
    material = np.stack(np.meshgrid(np.arange(nx) / nx, np.arange(ny) / ny, indexing='ij'), axis=-1)
    delta = delta - delta.mean(axis=(0, 1))
    masks = [np.ones((nx, ny))]
    for center in centers:
        distance = (material - center + .5) % 1 - .5
        masks.append(np.exp(-np.sum(distance ** 2, axis=2) / (2 * .055 ** 2)))
    out = []
    for mask in masks:
        for j in range(3):
            component = mask * delta[:, :, j]
            amplitude = np.max(np.abs(component))
            if amplitude < 1.e-13:
                continue
            component /= amplitude
            for k in range(3):
                field = np.zeros_like(delta)
                field[:, :, k] = component
                out.append(field)
    return out


def node_step(k, base, source, den, q, basis, white):
    factor = float(Fraction(2043, 2048) + Fraction(min(k, 5), 2048))
    t = factor * (white @ basis.jets(base / den)[:, 1:3])
    ev, vec = np.linalg.eigh(t @ t.swapaxes(-1, -2))
    centers = [q[np.argmin(ev[:, 0])], q[np.argmax(ev[:, 1])]]
    old = max(float(1 - ev[:, 0].min()), float(ev[:, 1].max() - 1))
    if old < .295:
        return None
    fields = spatial_fields((source - base) / den, centers)
    if not fields:
        return None
    ders = np.array([factor * (white @ basis.jets(v)[:, 1:3]) for v in fields])
    A = []
    rhs = []
    for side, sig in [(0, -1), (1, 1)]:
        err = sig * (ev[:, side] - 1)
        active = np.argsort(-err)[:64]
        v = vec[active, :, side]
        u = np.einsum('bi,bij->bj', v, t[active])
        j = 2 * sig * np.einsum('bi,mbij,bj->bm', v, ders[:, active], u)
        A.append(np.c_[j, -np.ones(len(j))])
        rhs.extend(-err[active])
    A = np.vstack(A)
    cost = np.r_[np.zeros(len(fields)), 1.]
    options = []
    for bound in [.00025, .0009]:
        opt = linprog(cost, A_ub=A, b_ub=rhs, bounds=[(-bound, bound)] * len(fields) + [(0, 1)], method='highs')
        if opt.success:
            options.append((np.einsum('i,ijkl->jkl', opt.x[:-1], fields), float(opt.x[-1])))
    if len(options) != 2:
        return None
    return options, dict(k=k, peak=old, centers=[z.tolist() for z in centers], predicted=[v for _, v in options])


def time_envelope(net, den, basis, white):
    """Bernstein coefficient envelope on each complete time slab at the stated finite material sites."""
    low, high = np.inf, -np.inf
    left = white @ basis.jets(net[0] / den)[:, 1:3]
    def scale(t):
        return (2043 + min(5., t)) / 2048
    for k in range(435):
        right = white @ basis.jets(net[k + 1] / den)[:, 1:3]
        for a, b in [(0., .5), (.5, 1.)]:
            A = (1 - a) * left + a * right
            B = (1 - b) * left + b * right
            s, z = scale(k + a), scale(k + b)
            # Bezier coefficients of the degree-two physical tangent after applying the linear length law.
            v = [s * A, .5 * (z * A + s * B), z * B]
            weights = [1, 2, 1]
            for j, comb in enumerate([1, 4, 6, 4, 1]):
                H = sum(weights[i] * weights[j-i] * (v[i] @ v[j-i].swapaxes(-1, -2))
                        for i in range(max(0, j-2), min(2, j)+1)) / comb
                center = (H[:, 0, 0] + H[:, 1, 1]) * .5
                spread = np.hypot(.5 * (H[:, 0, 0] - H[:, 1, 1]), .5 * (H[:, 0, 1] + H[:, 1, 0]))
                low = min(low, float((center - spread).min()))
                high = max(high, float((center + spread).max()))
        left = right
    return dict(lower=low, upper=high, material_sites=len(white), peak=max(1-low, high-1))


def main():
    verify_volume_rule()
    ctx.prec = 196
    p = Path('previous')
    o = Path('world')
    o.mkdir(exist_ok=True)
    base, source, meta, endpoint, raw_cap = read_worlds(p)
    den = int(meta['spatial_denominator'])
    pr = meta['initial_product']
    def white(q):
        return anchor.anchor.previous.target(q, meta['reference_controls'], int(meta['reference_spatial_denominator']),
            pr[0] / 8, pr[1] / pr[2], meta['log_metric'], int(meta['log_metric_denominator']))
    q = np.unique(np.vstack([anchor.EARLY, law.grid((53, 59), .719), law.grid((43, 47), .433)]), axis=0)
    basis = law.Basis(q, *law.SH, 1)
    W = white(q)
    fine = np.unique(np.vstack([q, law.grid((71, 73), .219), law.grid((59, 61), .67), law.grid((47, 53), .393)]), axis=0)
    bf, wf = law.Basis(fine, *law.SH, 1), white(fine)
    alpha = 2043 / 2048
    parent = path.fine_price(base, alpha, 5, den, bf, wf)
    native = dict(source_runs=[49012534885, 49016412335], source_hashes=[hash_net(source), hash_net(base)],
        reference=parent, endpoint=endpoint, loads=[], trials=[], selected=None, finished=False)
    def save():
        (o / OUT).write_text(json.dumps(native))
    weights = {}
    for k in range(1, 420):
        if np.array_equal(base[k], source[k]):
            continue
        ans = node_step(k, base[k], source[k], den, q, basis, W)
        if ans is not None:
            options, rec = ans
            weights[k] = [z for z, _ in options]
            native['loads'].append(rec)
    save()
    # Compare exact unscaled volumes after the early scaling ramp, when both donors have unit scale.
    sites = [k for k in weights if k > 5]
    if not sites:
        raise ValueError('the two physical fields have no movable interior knot')
    site = max(sites, key=lambda k: np.max(abs(source[k]-base[k])))
    donors = [volume(z[site], den) for z in [base, source]]
    native['exact_donor_volume'] = [site, PRIME, *donors]
    save()
    print('geometric signed-volume residues on the two true rolling tori', site, PRIME, donors, flush=True)
    def make(which, gain, cutoff):
        Y = base.copy()
        for k, field in weights.items():
            if k <= cutoff:
                Y[k] += np.rint(den * gain * field[which]).astype(np.int64)
        return Y
    pending = []
    for which in [0, 1]:
        for gain in [.25, .5, 1.]:
            for cutoff in [290, 419]:
                Y = make(which, gain, cutoff)
                if np.array_equal(Y, base):
                    continue
                score = path.fine_price(Y, alpha, 5, den, bf, wf)
                j = len(native['trials'])
                native['trials'].append(dict(width=which, gain=gain, cutoff=cutoff, spectrum=score))
                if score['peak'] < parent['peak']:
                    pending.append((score['peak'], j))
    save()
    cert, cover = law.parent.certified, law.parent.cover
    law.DEN = den
    cert.DEN = den
    cover.DEN = den
    cert.prepare()
    stop = int(os.environ['BOUR_SCIENCE_START']) + 308 * 60
    for _, j in sorted(pending):
        tr = native['trials'][j]
        Y = make(tr['width'], tr['gain'], tr['cutoff'])
        if not (np.array_equal(Y[0], base[0]) and np.array_equal(Y[-1], base[-1])):
            raise ValueError('changed a protected endpoint')
        changed = {k for k in weights if not np.array_equal(Y[k], base[k])}
        inherited = {k: 0 for k in range(435) if k not in changed and k+1 not in changed}
        tube = dict(inherited=inherited)
        tr['tube'] = tube
        # Modified edges pay the larger pre-ramp radius; inherited edges retain their own true physical certificate.
        check = dict(endpoint, D_rational=[raw_cap.numerator, raw_cap.denominator])
        first = [min(434, int(v[0])) for v in tr['spectrum']['arg']]
        if not anchor.movie.geometry(cover, Y, check, inherited, first, stop, tube, save, 'matrix-transfer-'+str(j)):
            if time.time() > stop - 100:
                break
            continue
        proof = None
        for k in sorted(changed, key=lambda k: -np.max(abs(Y[k]-base[k]))):
            u = volume(base[k], den)
            v = volume(Y[k], den)
            if (u*u-v*v) % PRIME:
                proof = [k, PRIME, u, v]
                break
        tr['exact_volume_comparison_with_parent'] = proof
        tr['continuous_time_finite_material'] = time_envelope(Y, den, basis, W)
        native['selected'] = j
        sha = hash_net(Y)
        np.savez_compressed(o / PAR, controls_before_time_scale=Y, unscaled_world_sha256=sha, choice=j,
            initial_scale_units=65376, scale_denominator=65536, scale_ramp_end=5, **meta)
        print('new complete rolling matrix-transfer surface', j, tr['spectrum'], proof, flush=True)
        break
    native['finished'] = True
    save()

if __name__ == '__main__':
    main()
