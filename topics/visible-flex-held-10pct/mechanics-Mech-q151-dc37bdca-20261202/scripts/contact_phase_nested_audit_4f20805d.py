"""Compare q151 F5 and F2.5 material phase representations. No equilibrium solve."""
import argparse
import gc
import hashlib
import json
import os
from pathlib import Path
import sys

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
            'BLIS_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'

import numpy as np
import scipy
from scipy.linalg import qr


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def verified(folder, expected):
    values = {key: sha(folder / key) for key in expected}
    if values != expected:
        raise ValueError(f'Unexpected source or input identity in {folder}: {values}')
    return values


def save(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.writing')
    temporary.write_text(json.dumps(doc, indent=2, allow_nan=False) + '\n')
    temporary.replace(path)


def phase_field(shell, degrees):
    shape, _ = shell.grid.phase(np.deg2rad(degrees))
    return shape - shell.grid.y0


def compressed_rows(shell, raw, orders):
    """Stream weighted QR by jet and Cartesian component, without a normal equation."""
    basis = shell.basis
    nold = shell.size
    nm, nk, nc = basis.shape
    weight = np.sqrt(shell.weights / shell.area).ravel()
    factors = []
    for jet, (q_order, u_order) in enumerate(orders):
        separated = np.einsum('rmk,um->rumk', basis.B[q_order], basis.H[u_order])
        separated = separated.reshape(len(weight), nm * nk)
        for xyz in range(nc):
            cols = np.zeros((len(weight), nold + len(raw)))
            cols[:, xyz:basis.size:nc] = separated
            for j, field in enumerate(basis.extra, basis.size):
                cols[:, j] = field[jet, :, :, xyz].ravel()
            for j, field in enumerate(raw, nold):
                cols[:, j] = field[jet, :, :, xyz].ravel()
            cols *= weight[:, None]
            factors.append(np.linalg.qr(cols, mode='r'))
    # Each component retains its own R. This permits reporting component
    # residuals in mm per original q/u derivative, not just a combined norm.
    return factors


def residual_order(factor, nold, nmids):
    previous = factor[:, :nold]
    left, singular, _ = np.linalg.svd(previous, full_matrices=False)
    threshold = np.finfo(float).eps * max(previous.shape) * singular[0]
    rank = int(np.count_nonzero(singular > threshold))
    residual = factor[:, nold:nold + nmids].copy()
    residual -= left[:, :rank] @ (left[:, :rank].T @ residual)
    _, upper, pivots = qr(residual, pivoting=True, mode='economic')
    return rank, [int(x) for x in pivots], np.abs(np.diag(upper))


def chart_probes(shell, L, R, config):
    result = []
    u = np.array(config['probe_u_rad'])
    for side in (-1, 1):
        for chart, extent in (('shoulder', L), ('cap', R)):
            q = extent * np.array(config['probe_q_fractions'])
            sample = shell.sample(chart, q, u, side)
            result.append((chart, q, u, side, sample))
    return result


def relative(left, right):
    return float(np.linalg.norm(left - right) / max(np.linalg.norm(left), 1.e-30))


def check_old_and_source(shell, old, probes, originals, geometry):
    """Audit every old normalized extra, old harmonic columns and exact retained phases."""
    worst_old = 0.
    worst_harmonic = 0.
    worst_source = 0.
    worst_phase = None
    per_phase = {str(a): 0. for a in shell.angles}
    for (chart, q, u, side, sample), old_sample in zip(probes, originals):
        for left, right in zip(old_sample.basis.extra, sample.basis.extra[:old]):
            worst_old = max(worst_old, relative(left, right))
        for key in ('B', 'H'):
            for left, right in zip(getattr(old_sample.basis, key), getattr(sample.basis, key)):
                worst_harmonic = max(worst_harmonic, relative(left, right))
        for angle in shell.angles:
            expected = (np.asarray(geometry.jets(chart, q, u, alpha=np.deg2rad(angle), side=side))
                        * shell.scale * 150 / geometry.height - sample.grid.y0)
            actual = sample.basis.apply(shell.enrichment_seed(f'phase_{angle:g}'))
            error = relative(expected, actual)
            per_phase[str(angle)] = max(per_phase[str(angle)], error)
            if error > worst_source:
                worst_source, worst_phase = error, float(angle)
    return dict(old_extra_offgrid_max_relative=worst_old,
                old_harmonic_factor_offgrid_max_relative=worst_harmonic,
                exact_source_phase_displacement_max_relative=worst_source,
                worst_source_phase_deg=worst_phase, source_phase_relative_by_angle=per_phase)


def append_midpoint(shell, raw, angle):
    """Append after every old mode. Only representation APIs are used on this object."""
    weights = shell.weights / shell.area

    def inner(a, b):
        return float(np.einsum('jquc,jquc,qu->', a, b, weights, optimize=False))

    v = raw.copy()
    original_norm = np.sqrt(inner(v, v))
    coefficients = np.zeros(len(shell.basis.extra))
    for _ in range(2):
        for j, old in enumerate(shell.basis.extra):
            alpha = inner(old, v)
            coefficients[j] += alpha
            v -= alpha * old
    norm = np.sqrt(inner(v, v))
    if norm <= 1.e-11 * max(1., original_norm):
        return False
    label = f'phase_{angle:g}'
    shell.basis.extra.append(v / norm)
    shell.enrichment.append(label)
    shell.enrichment_coeff[label] = np.r_[coefficients, norm]
    shell.angles = tuple(sorted((*shell.angles, angle)))
    shell.size = shell.basis.size + len(shell.basis.extra)
    return True


def reconstruction(factors, compact, nold, all_angles, retained):
    selected = list(range(nold)) + [nold + j for j in retained]
    target = compact[:, nold:]
    fit = np.linalg.lstsq(compact[:, selected], target, rcond=None)[0]
    by_component = [r[:, selected] @ fit - r[:, nold:] for r in factors]
    absolute = np.array([np.linalg.norm(x, axis=0) for x in by_component])
    per_jet = np.sqrt(np.sum(absolute.reshape(6, 3, -1)**2, axis=1))
    norm = np.linalg.norm(target, axis=0)
    relative_error = np.linalg.norm(absolute, axis=0) / np.maximum(norm, 1.e-30)
    return {str(a): dict(relative_sixjet=float(relative_error[i]),
                         weighted_vector_rms_per_jet=per_jet[:, i].tolist())
            for i, a in enumerate(all_angles)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--nr', type=int, default=8)
    parser.add_argument('--nt', type=int, default=64)
    parser.add_argument('--model-dir', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--parameters', type=Path,
                        default=Path(__file__).resolve().parents[1] /
                        'parameters/contact_phase_halfstep_plan_4f20805d.json')
    parser.add_argument('--expect-code-sha256', required=True)
    parser.add_argument('--expect-parameter-sha256', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    measured_code, measured_params = sha(__file__), sha(args.parameters)
    if (measured_code, measured_params) != (args.expect_code_sha256, args.expect_parameter_sha256):
        raise ValueError('Driver or parameter digest mismatch')
    plan = json.loads(args.parameters.read_text())
    if (args.nr, args.nt) != tuple(plan['common_grid']):
        raise ValueError('Run both phase spaces on the signed common grid')
    root = args.model_dir.resolve()
    sources = verified(root, plan['script_sha256'])
    upstream = verified(root.parents[1] / 'scripts', plan['upstream_geometry_imports_sha256'])
    fields = verified(args.cache, plan['input_sha256'])
    sys.path.insert(0, str(root))
    from free_shell_4f20805d import FreeShell
    from phase_enrichment_4f20805d import phase_angles, sampler_audit
    from q151_geometry import Q151Geometry
    from q151_ritz import L, R, ORD
    geometry = Q151Geometry.from_cache(args.cache)
    # A producer Grid loads a compressed file by nr/nt only. Rebuild a distinct
    # private cache for this process from the verified inputs, avoiding stale data.
    import tempfile
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='phase-representation-', dir=args.grid_dir) as temporary:
        def build(angles):
            return FreeShell(args.cache, args.nr, args.nt, plan['K'], plan['M'],
                             plan['h_mm'], angles=angles, grid_dir=temporary)

        old_angles = phase_angles(5.)
        all_angles = phase_angles(2.5)
        mids = [a for a in all_angles if a not in old_angles]
        held = plan['heldout_angles_deg']
        shell = build(old_angles)
        original_size = shell.size
        original_extra = len(shell.enrichment)
        originals = [p[-1] for p in chart_probes(shell, L, R, plan)]
        old_audit = sampler_audit(shell, require=False)
        doc = dict(schema='q151-contact-nested-phase-representation-v2',
                   numerical_solve=False, stage='original_and_conventional_full',
                   code_sha256=measured_code, parameter_sha256=measured_params,
                   script_sha256=sources, upstream_geometry_imports_sha256=upstream,
                   input_sha256=fields, grid=[args.nr, args.nt], h_mm=plan['h_mm'],
                   K=plan['K'], M=plan['M'], numpy=np.__version__, scipy=scipy.__version__,
                   old_angles_deg=old_angles, midpoint_angles_deg=mids,
                   heldout_angles_deg=held, old_ncoeff=original_size, old_sampler=old_audit)
        old_probes = chart_probes(shell, L, R, plan)
        doc['old_direct_source'] = check_old_and_source(shell, original_extra, old_probes, originals, geometry)
        del old_probes
        standard = build(all_angles)
        doc['standard_sorted_full_ncoeff'] = standard.size
        doc['standard_sorted_full_sampler'] = sampler_audit(standard, require=False)
        del standard
        gc.collect()
        save(args.out, doc)
        raw = [phase_field(shell, a) for a in mids + held]
        factors = compressed_rows(shell, raw, ORD)
        compact = np.linalg.qr(np.vstack(factors), mode='r')
        rank, pivots, strength = residual_order(compact, original_size, len(mids))
        doc.update(stage='testing_nested_subspaces', old_weighted_rank=rank,
                   pivot_midpoint_degrees=[mids[i] for i in pivots],
                   residual_pivot_sixjet_rms=strength.tolist(), candidates=[])
        save(args.out, doc)
        gate = float(plan['relative_tolerance'])
        old_native = tuple(shell.basis.extra)
        old_labels = tuple(shell.enrichment)
        baseline = max(np.linalg.norm(compact[:, original_size + i]) for i in range(len(mids)))
        visited = {}
        for cut in plan['residual_cutoffs_relative_to_max_raw_midpoint']:
            count = len(mids) if cut == 0 else int(np.count_nonzero(strength > cut * baseline))
            if count in visited:
                doc['candidates'][visited[count]]['equivalent_cutoffs'].append(cut)
                continue
            # Restore exact old arrays rather than regenerating or refitting them.
            shell.basis.extra = list(old_native)
            shell.enrichment = list(old_labels)
            shell.angles = tuple(old_angles)
            shell.size = original_size
            used = [j for j in pivots[:count] if append_midpoint(shell, raw[j], mids[j])]
            samples = chart_probes(shell, L, R, plan)
            chart = check_old_and_source(shell, original_extra, samples, originals, geometry)
            audit = sampler_audit(shell, require=False)
            native_match = all(a is b for a, b in zip(old_native, shell.basis.extra[:original_extra]))
            rms = reconstruction(factors, compact, original_size, mids + held, used)
            new_full = len(used) == len(mids)
            acceptable = bool(used and native_match and old_audit['passed'] and audit['passed']
                              and max(chart['old_extra_offgrid_max_relative'],
                                      chart['old_harmonic_factor_offgrid_max_relative'],
                                      chart['exact_source_phase_displacement_max_relative']) < gate)
            # Residual of each omitted/heldout physical snapshot is an additional
            # approximation diagnostic. A well-resolved proper subspace does not
            # demonstrate that a discarded normalized variation is physically inert.
            record = dict(equivalent_cutoffs=[cut], admitted_count=len(used),
                          retained_midpoints_deg=[mids[j] for j in used],
                          discarded_midpoints_deg=[a for i, a in enumerate(mids) if i not in used],
                          omitted_by_native_independence_test=[mids[j] for j in pivots[:count] if j not in used],
                          full_2p5=new_full, old_native_exact=native_match,
                          sampler=audit, offgrid=chart, raw_snapshot_residuals=rms,
                          representation_gate_passed=acceptable)
            visited[count] = len(doc['candidates'])
            doc['candidates'].append(record)
            save(args.out, doc)
        doc['stage'] = 'completed'
        doc['any_admissible_richer_representation'] = any(x['representation_gate_passed'] for x in doc['candidates'])
        doc['full_2p5_representation_gate_passed'] = any(x['full_2p5'] and x['representation_gate_passed'] for x in doc['candidates'])
        doc['physical_convergence_demonstrated'] = False
        save(args.out, doc)


if __name__ == '__main__':
    main()
