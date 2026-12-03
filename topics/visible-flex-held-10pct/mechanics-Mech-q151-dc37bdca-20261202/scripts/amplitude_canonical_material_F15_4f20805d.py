"""Exact material-phase carriers at the existing F15 labels and in the original bulk coordinates."""
from copy import copy
from pathlib import Path

import numpy as np

from amplitude_local_meridian_basis_4f20805d import LocalShell, require
from amplitude_radial_equilibrium_4f20805d import digest, sha
from q151_geometry import INNER, Q151Geometry
from q151_ritz import L, R
from single_F5_material_direction_4f20805d import probe_sets


ANGLES = tuple(float(a) for a in range(15, 180, 15))
LABELS = tuple([f'rigid_rotation_{i}' for i in range(3)] +
               ['revolution_minus_natural'] + [f'phase_{a:g}' for a in ANGLES])
SAMPLER_GATE = 1e-7


def material(shell, chart, q, u, side, degree=0., reference='q151', markers=True):
    geom = shell._geom
    value = geom.jets(chart, q, u, alpha=np.deg2rad(degree), side=side,
                      reference=reference, markers=markers)
    return np.asarray(value) * (shell.scale * 150. / geom.height)


def columns(shell, chart, q, u, side, natural, revolution=None):
    """Replay the original triangular coefficients against the fixed-marker material fields."""
    result = []
    for i, label in enumerate(LABELS):
        if i < 3:
            axis = np.eye(3)[i]
            raw = np.cross(axis, natural)
            raw[0] = np.cross(axis, natural[0] - shell.centroid)
        elif i == 3:
            if revolution is None:
                revolution = material(shell, chart, q, u, side, reference='revolution')
            raw = np.asarray(revolution, dtype=np.longdouble) - natural
        else:
            phase = material(shell, chart, q, u, side, ANGLES[i-4], markers=True)
            raw = np.asarray(phase, dtype=np.longdouble) - natural
        work = np.asarray(raw, dtype=np.longdouble)
        c = shell.enrichment_coeff[label]
        for k, previous in enumerate(result):
            work -= np.multiply(previous, c[k], dtype=np.longdouble)
        col = np.asarray(work / np.longdouble(c[-1]), dtype=float)
        require(np.isfinite(col).all(), 'Nonfinite canonical carrier ' + label)
        result.append(col)
    return result


class CanonicalF15Shell(LocalShell):
    def sample(self, chart, q, u, side):
        old = self.legacy_parent.sample(chart, q, u, side)
        view = copy(old)
        view.basis = copy(old.basis)
        view.basis.extra = columns(self, chart, q, u, side, old.grid.y0)
        view.size = self.size
        return view

    def reference_stiffness(self):
        require(self._reference is not None,
                'A separately evaluated canonical natural tensor is required for this coefficient system')
        return self._reference


def build(old, block_rows=16):
    """Keep all bulk columns. Return a distinct, initially unqualified F15 model of the same dimension."""
    require(isinstance(block_rows, int) and block_rows > 0 and
            tuple(old.enrichment) == LABELS and tuple(old.angles) == ANGLES and
            old.size == old.basis.size + len(LABELS) and len(old.basis.extra) == len(LABELS),
            'Requires the original three rotations, revolution and eleven F15 carriers in production order')
    for i, k in enumerate(LABELS):
        c = np.asarray(old.enrichment_coeff[k])
        require(c.shape == (i+1,) and np.isfinite(c).all() and c[-1] > 0,
                'Wrong original transformation for ' + k)
    shell = copy(old)
    shell.__class__ = CanonicalF15Shell
    shell.legacy_parent = old
    for name in ('parent', 'parent_indices', 'coarse_sample_cache', 'local_reference_audit'):
        shell.__dict__.pop(name, None)
    if shell._geom is None:
        shell._geom = Q151Geometry.from_cache(shell._source)
    shell.basis = copy(old.basis)
    shell.enrichment_coeff = {k: np.array(old.enrichment_coeff[k], copy=True) for k in LABELS}
    g = old.grid
    shell.basis.extra = [np.empty_like(g.y0) for _ in LABELS]
    count = np.zeros(len(g.q), dtype=int)
    for side in (1, -1):
        for chart in ('shoulder', 'cap'):
            ids = np.flatnonzero((g.side == side) & ((g.dq < 0) == (chart == 'shoulder')))
            for start in range(0, len(ids), block_rows):
                j = ids[start:start+block_rows]
                measured = columns(shell, chart, g.q[j], g.u, side, g.y0[:, j], g.yr[:, j])
                for out, v in zip(shell.basis.extra, measured):
                    out[:, j] = v
                count[j] += 1
    require(np.all(count == 1), 'Missing or repeated native latitude')
    shell.s = copy(old.s)
    shell.s.basis = shell.basis
    shell.s.xrest = np.zeros(shell.s.size)
    shell.s._last = shell._reference = None
    shell.gauge = shell.pose_rows(shell.registration_weights, g.yr[0])
    u = g.u
    er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
    rows = []
    for trig in (np.cos, np.sin):
        f = np.zeros_like(g.y0[0])
        f[shell.rings] = er * (2*trig(2*u)/(len(u)*len(shell.rings)))[:, None]
        rows.append(shell.position_adjoint(f))
    shell.observables = np.asarray(rows)
    require(np.array_equal(shell.gauge[:, :old.basis.size], old.gauge[:, :old.basis.size]) and
            np.array_equal(shell.observables[:, :old.basis.size], old.observables[:, :old.basis.size]),
            'Physical bulk control rows changed when replacing only F15 carriers')
    return shell


def by_jet(a):
    return np.max(np.abs(a), axis=(1, 2, 3))


def difference(a, b):
    err = by_jet(a-b)
    scale = np.maximum(1., by_jet(b))
    return err, err/scale


def physical_rows(shell, x, degree):
    offset, C = shell.projected_equator(np.deg2rad(degree))
    return dict(C_S_mm=(offset+C@x).tolist(), gauge_rows=(shell.gauge@x).tolist())


def audit(shell, x, degree):
    """Return geometry and the raw same-coordinate transfer. No equilibrium or basis equivalence is implied."""
    old = shell.legacy_parent
    x = np.asarray(x)
    require(x.shape == (shell.size,) and np.isfinite(x).all(), 'Wrong parent coefficient vector')
    g = shell.grid
    max_native = np.zeros((len(LABELS), 6))
    sample_parent = {}
    sample_exact = {}
    marker = {}
    labels = list(ANGLES) + [0., 180.]
    seeds = {a: shell.phase_seed(a) for a in labels}
    raw_error = np.zeros((len(labels), 6))
    per_angle = np.zeros_like(raw_error)
    pose = {str(int(a)): physical_rows(shell, v, a) for a, v in seeds.items()}
    def compare_raw(view, chart, q, u, side, group):
        all_jets = np.zeros(6)
        for j, a in enumerate(labels):
            actual = view.jets(seeds[a])
            desired = material(shell, chart, q, u, side, a)
            er, rel = difference(actual, desired)
            raw_error[j] = np.maximum(raw_error[j], er)
            per_angle[j] = np.maximum(per_angle[j], rel)
            all_jets = np.maximum(all_jets, rel)
        sample_exact[group] = np.maximum(sample_exact.get(group, np.zeros(6)), all_jets)
    for side in (1, -1):
        for chart in ('shoulder', 'cap'):
            ids = np.flatnonzero((g.side == side) & ((g.dq < 0) == (chart == 'shoulder')))
            for start in range(0, len(ids), 19):
                j = ids[start:start+19]
                view = shell.sample(chart, g.q[j], g.u, side)
                for k, (registered, actual) in enumerate(zip(shell.basis.extra, view.basis.extra)):
                    max_native[k] = np.maximum(max_native[k], difference(actual, registered[:, j])[1])
                compare_raw(view, chart, g.q[j], g.u, side, 'all_native_material_nodes')
    for chart, side, q, u, tag in probe_sets(old):
        group = f'{chart}/{side}/{tag}'
        view = shell.sample(chart, q, u, side)
        old_view = old.sample(chart, q, u, side)
        err, rel = difference(view.jets(x), old_view.jets(x))
        sample_parent[group] = dict(absolute=err.tolist(), relative=rel.tolist())
        compare_raw(view, chart, q, u, side, group)
        if tag == 'fixed_polar_markers':
            base_on = material(shell, chart, q, u, side)
            base_off = material(shell, chart, q, u, side, markers=False)
            discrepancy = np.zeros(6)
            for a in ANGLES:
                on = material(shell, chart, q, u, side, a)
                off = material(shell, chart, q, u, side, a, markers=False)
                discrepancy = np.maximum(discrepancy, by_jet((on-off)-(base_on-base_off)))
            height = shell._geom.marker_height(q, u, side) * (shell.scale*150/shell._geom.height)
            require(np.max(abs(height)) > 0 and np.max(q) < INNER,
                    'Polar probe missed the identified material marker')
            marker[str(side)] = dict(material_marker_max_height_mm=float(np.max(abs(height))),
                maximum_phase_minus_natural_marker_residual_by_jet=discrepancy.tolist())
    errs, rels = difference(shell.jets(x), old.jets(x))
    require(len(marker) == 2, 'Need both material polar markers')
    marker_gap = max(max(v['maximum_phase_minus_natural_marker_residual_by_jet']) for v in marker.values())
    structural = bool(np.max(max_native) <= SAMPLER_GATE and np.max(per_angle) <= SAMPLER_GATE
                      and marker_gap <= SAMPLER_GATE)
    return dict(sampler_gate=SAMPLER_GATE, material_geometry_identified=structural,
        source_code_sha256=sha(Path(__file__)), dimension=shell.size,
        bulk_shape=list(shell.basis.shape), coefficient_order=LABELS,
        triangular_rows_sha256=[digest(shell.enrichment_coeff[k]) for k in LABELS],
        native_canonical_extra_sha256=[digest(v) for v in shell.basis.extra],
        registered_native_vs_actual_sample_relative_by_column_and_jet=max_native.tolist(),
        material_degree_order=labels, exact_material_maximum_absolute_by_degree_jet=raw_error.tolist(),
        exact_material_maximum_relative_by_degree_jet=per_angle.tolist(),
        exact_material_relative_by_probe={k: v.tolist() for k, v in sample_exact.items()},
        measured_polar_markers=marker, exact_seed_physical_controls=pose,
        native_material_rings_q=g.q[shell.rings].tolist(), transferred_x_sha256=digest(x),
        legacy_controls=physical_rows(old, x, degree), canonical_controls=physical_rows(shell, x, degree),
        native_same_coordinate_field_change=dict(absolute=errs.tolist(), relative=rels.tolist()),
        source_same_coordinate_field_change=sample_parent, strict_super_space_of_legacy=False,
        reused_legacy_metric_as_physical_reference=False, equilibrium_assessed=False,
        note='Equal numerical coordinates are a transfer candidate. Both natural and deformed tangents refer to this material dictionary only when assembled or independently verified on it.')

