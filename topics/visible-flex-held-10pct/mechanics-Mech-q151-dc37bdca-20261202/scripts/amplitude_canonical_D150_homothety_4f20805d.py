"""An explicit homothety of the qualified fixed material F5 coordinate space.

Coordinates have millimetre units and the displacement basis columns are kept
identical: X_D(s*x)=s*X_H(x). Natural geometry, constitutive data, controls and
registration are reconstructed at the target scale. No H150 equilibrium is
relabelled as a D150 equilibrium.
"""
from copy import copy
import json
from pathlib import Path

import numpy as np

import amplitude_canonical_F5_thickness_history_4f20805d as history
import amplitude_radial_finish_4f20805d as pieces
from free_shell_4f20805d import FreeShell
from q151_ritz import E, NU, forms

first, radial, full, canonical = history.first, history.radial, history.full, history.canonical
require, safe, sweeps, border = history.require, history.safe, history.sweeps, history.border


class HomotheticMaterialGrid(FreeShell):
    def sample(self, chart, q, u, side):
        original = self.homothety_source.sample(chart, q, u, side)
        view = copy(original)
        view.grid = copy(original.grid)
        view.grid.y0 = self.homothety_ratio * original.grid.y0
        # Every basis jet is unchanged by definition; x_D=s*x_H.
        view.basis = original.basis
        view.size = self.size
        return view

    def phase_seed(self, degree):
        return self.homothety_ratio * self.homothety_source.phase_seed(degree)

    def embed_old(self, x):
        require(hasattr(self, "parent") and x.shape == (self.parent.size,),
                "Different retained D150 dictionary")
        return np.r_[x, np.zeros(self.size-self.parent.size)]

    def reference_stiffness(self):
        require(self._reference is not None, "D150 source natural components were not installed")
        return self._reference

    def whitener(self, gauge=None):
        require(gauge is not None and self.whitening is not None,
                "D150 needs its qualified target natural reference")
        self.last_whitened_min = self.whitening_min
        return self.whitening


def scaled_geometry(original, ratio, h_mm):
    require(original.scale == 1. and original.size in (2985, 3009) and
            0 < ratio < 1 and h_mm > 0, "Different homothety source")
    shell = copy(original)
    shell.__class__ = HomotheticMaterialGrid
    shell.homothety_source, shell.homothety_ratio = original, ratio
    shell.__dict__.pop("whitener", None)  # Do not retain a method bound to H150.
    shell.scale, shell.h = float(ratio), float(h_mm)
    shell.grid = g = copy(original.grid)
    for name in ("y0", "yr", "samples"):
        setattr(g, name, ratio * getattr(original.grid, name))
    for name in ("spec", "k"):
        g.__dict__.pop(name, None)
    shell.basis = original.basis
    shell.s = ref = copy(original.s)
    ref.g, ref.basis, ref.yN = g, shell.basis, g.y0
    ref.a, ref.b, _, jac = forms(g.y0)
    inv = 1. / jac**2
    ref.detai, ref.ai = inv, (ref.a[2]*inv, -ref.a[1]*inv, ref.a[0]*inv)
    ref.weights = jac*g.w[:, None]*(2*np.pi/g.nt)
    shell.weights = ref.weights
    shell.area = float(ref.weights.sum())
    shell.Cm = ref.Cm = E*h_mm/(2*(1-NU**2))
    shell.Cb = ref.Cb = E*h_mm**3/(24*(1-NU**2))
    ref._last = shell._reference = None
    ref.xrest = np.zeros(shell.size+2)
    shell.whitening = None
    shell.centroid = ratio * original.centroid
    shell.centered = g.y0[0] - shell.centroid
    shell.enrichment_coeff = {k: ratio*np.asarray(v) for k, v in original.enrichment_coeff.items()}
    _, _, _, rev_jac = forms(g.yr)
    fresh_registration = rev_jac*g.w[:, None]*(2*np.pi/g.nt)
    fresh_registration /= fresh_registration.sum()
    registration_error = float(np.max(abs(fresh_registration-original.registration_weights)))
    require(registration_error <= 1.e-12, "Physical normalized registration weights changed under homothety")
    shell.registration_weights = original.registration_weights.copy()
    shell.registration_template = ratio * original.registration_template
    fresh_gauge = shell.pose_rows(shell.registration_weights, g.yr[0])
    expected_gauge = original.gauge.copy()
    expected_gauge[3:] *= ratio
    gauge_error = float(np.max(abs(fresh_gauge-expected_gauge)))
    require(gauge_error <= 1.e-9, "D150 rigid-body rows do not have their physical scale")
    shell.gauge = expected_gauge
    er = np.column_stack((np.cos(g.u), np.sin(g.u), np.zeros(g.nt)))
    rows, offsets = [], []
    for trig in (np.cos, np.sin):
        force = np.zeros_like(g.y0[0])
        force[shell.rings] = er*(2*trig(2*g.u)/(g.nt*len(shell.rings)))[:, None]
        rows.append(shell.position_adjoint(force))
        offsets.append(float(np.vdot(force, g.y0[0]).real))
    rows, offsets = np.asarray(rows), np.asarray(offsets)
    row_error = float(np.max(abs(rows-original.observables)))
    offset_error = float(np.max(abs(offsets-ratio*original.natural_observables)))
    require(row_error <= 1.e-9 and offset_error <= 1.e-9,
            "D150 physical material-amplitude controls do not scale")
    shell.observables = original.observables.copy()
    shell.natural_observables = ratio * original.natural_observables
    shell.natural_C = float(shell.natural_observables[0])
    if original.size == 3009:
        shell.parent, parent_record = scaled_geometry(original.parent, ratio, h_mm)
        shell.parent_indices = original.parent_indices.copy()
        shell.phase_marker_projection = ratio * original.phase_marker_projection
        shell.phase_transform = original.phase_transform / ratio
        shell.phase_inverse = ratio * original.phase_inverse
        shell.phase_old_projection = ratio * original.phase_old_projection
    else:
        parent_record = None
        # Sampling explicitly delegates to the qualified H150 geometry above.
        # Keep the original legacy object only as provenance, not as a D150 sampler.
        shell.__dict__.pop("parent", None)
    record = dict(size=shell.size, scale=ratio, h_mm=h_mm,
        natural_C_mm=shell.natural_C, original_C_mm=original.natural_C,
        registration_weight_error=registration_error, physical_gauge_row_error=gauge_error,
        physical_control_row_error=row_error, natural_control_offset_error_mm=offset_error,
        same_displacement_basis_by_construction=True,
        native_extra_sha256=[radial.digest(v) for v in shell.basis.extra],
        gauge_sha256=radial.digest(shell.gauge), observables_sha256=radial.digest(shell.observables),
        natural_jets_sha256=radial.digest(g.y0), parent=parent_record)
    return shell, record


def accepted_H_units(a, docs, temporary):
    """Reassemble the accepted arrays and verify their complete hashes; no integration."""
    record = docs["canonical_natural_components.json"]
    spec = record["identity"]["origin"]["metric"]
    producer = spec["producer"]
    _, manifest = history.manifest_for(a, producer)
    path, _ = history.manifest_for(a, producer)
    require(radial.sha(path) == spec["manifest_sha256"], "Changed original unit-matrix receipt")
    prefix = "reference_matrices/"+spec["identity"]+"/"
    names = [n for n in manifest["outputs"] if n.startswith(prefix)]
    names += list(spec["document_sha256"])
    root, proof = first.pilot.previous.spectrum.fetch_members(
        a, producer, sorted(set(names)), temporary)
    require(proof["receipt_sha256"] == spec["manifest_sha256"] and
            all(proof["members"][n] == v for n, v in spec["document_sha256"].items()),
            "Changed original unit natural components")
    packed = sweeps.take_metric(root, spec["identity"], 2985)
    require(packed is not None, "Incomplete original unit-matrix shards")
    matrices, audit = packed
    cm, cb = matrices["membrane"], matrices["bending"]
    require([radial.digest(cm), radial.digest(cb)] == record["identity"]["natural_components_sha256"],
            "Different original complete unit matrices")
    archive_path = a.out / safe(record["border_archive"])
    require(radial.sha(archive_path) == record["border_archive_sha256"],
            "Changed accepted canonical natural border")
    cursor = json.loads((archive_path.parent/"cursor.json").read_bytes())
    require(cursor["complete"] and cursor["blocks"] == record["source_blocks"] == 328 and
            cursor["contract"] == record["contract"] and
            cursor["sha256"] == record["border_archive_sha256"],
            "The current canonical border is incomplete")
    with np.load(archive_path, allow_pickle=False) as data:
        require(set(data.files) == {"m_left","b_left","m_right","b_right","m_bulk_action","b_bulk_action"},
                "Different canonical natural arrays")
        require(all(radial.digest(data[k]) == cursor["payload_sha256"][k] for k in data.files),
                "Changed natural component payload")
        full_cm, _ = border.component_matrix(cm, data["m_left"], data["m_right"], 2970)
        full_cb, _ = border.component_matrix(cb, data["b_left"], data["b_right"], 2970)
    require([radial.digest(full_cm), radial.digest(full_cb)] == record["component_sha256"],
            "Reassembled complete canonical unit tensors changed")
    return full_cm, full_cb


def physics_probe(source_H, target_D, rules):
    """Check the new scale against independent analytic fields and production variations.

    This checks the new homothety implementation on both material charts and
    hemispheres. It does not repeat the accepted full H150 geometry integration.
    """
    ratio = target_D.homothety_ratio
    h_equivalent = target_D.h/ratio
    source = copy(source_H)
    source.s = copy(source_H.s)
    source.h = h_equivalent
    source.Cm = source.s.Cm = E*h_equivalent/(2*(1-NU**2))
    source.Cb = source.s.Cb = E*h_equivalent**3/(24*(1-NU**2))
    x = .25*source_H.phase_seed(5.)
    y = ratio*x
    vectors = []
    for j in range(3):
        v = np.cos((np.arange(source.size)+1)*(j+1)*.37)
        vectors.append(v/np.linalg.norm(v))
    source_rule = rules[0]
    geometry, mechanics = [], []
    for side in (1, -1):
        for chart in ("shoulder", "cap"):
            q = source_rule.axes[chart][0]
            selected = q[np.unique([0, len(q)//2, len(q)-1])]
            for half in (False, True):
                u = source_rule.u + (np.pi/len(source_rule.u) if half else 0.)
                view = target_D.sample(chart, selected, u, side)
                measured = first.explicit_frame.compare_source_block(target_D, view)
                measured.update(side=side, chart=chart, half_angle_grid=half)
                geometry.append(measured)
            start = len(q)//2
            tile = pieces.ChartBlock(source_rule, chart, side, slice(start, min(start+2, len(q))))
            (bh, _, _), = radial.SplitQuadrature(source, tile, False).blocks()
            (bd, _, _), = radial.SplitQuadrature(target_D, tile, False).blocks()
            eh, gh = bh.energy_gradient(x)
            ed, gd = bd.energy_gradient(y)
            energy_abs = abs(ed-ratio**3*eh)
            force_abs = float(np.max(abs(gd-ratio**2*gh)))
            force_ref = float(np.max(abs(ratio**2*gh)))
            ah, ad = bh.hessian_action(x), bd.hessian_action(y)
            actions = []
            for v in vectors:
                expected, observed = ratio*ah(v), ad(v)
                absolute = float(np.max(abs(observed-expected)))
                denominator = float(np.max(abs(expected)))
                relative = absolute/max(denominator, 1.e-300)
                require(absolute <= 1.e-10 or relative <= 2.e-8,
                        "D150 physical tangent does not obey the homothety")
                actions.append(dict(absolute=absolute, relative=relative))
            require(energy_abs <= 1.e-10 or energy_abs/max(abs(ed),1.e-300) <= 2.e-8,
                    "D150 physical energy does not obey the homothety")
            require(force_abs <= 1.e-10 or force_abs/max(force_ref,1.e-300) <= 2.e-8,
                    "D150 physical gradient does not obey the homothety")
            mechanics.append(dict(chart=chart, side=side,
                H_equivalent_h_mm=h_equivalent, H_energy_Nmm=eh, D_energy_Nmm=ed,
                energy_scaling_absolute_Nmm=energy_abs, gradient_scaling_absolute_N=force_abs,
                gradient_scaling_relative=force_abs/max(force_ref,1.e-300), tangent_actions=actions))
    controls = []
    for degree in range(0, 181, 5):
        seed = target_D.phase_seed(float(degree))
        cs = target_D.projected_equator(np.deg2rad(degree))
        value = cs[0]+cs[1]@seed
        pose = target_D.gauge@seed
        require(abs(value[0]-target_D.natural_C) <= 1.e-8 and abs(value[1]) <= 1.e-8 and
                np.max(abs(pose)) <= 1.e-8, "D150 direct material phase seed left the physical section")
        controls.append(dict(degree=degree, C_S_mm=value.tolist(), gauge_inf=float(np.max(abs(pose)))))
    return dict(schema="q151-canonical-F5-D150-homothety-observations-v1",
        size="D150", h_mm=target_D.h, scale=ratio, equivalent_H150_h_mm=h_equivalent,
        displacement_coordinate_map="x_D=s*x_H; B_D=B_H",
        natural_component_map="Cm_D=Cm_H; Cb_D=Cb_H/s^2",
        energy_map="U_D(x_D,h_D)=s^3*U_H(x_D/s,h_D/s)",
        gradient_map="g_D=s^2*g_H", tangent_map="H_D=s*H_H",
        reference_geometry_checks=geometry, physical_block_checks=mechanics,
        direct_material_controls=controls, new_complete_natural_source_integrals=0,
        existing_H150_equilibrium_relabelled=False, deformed_stability_assessed=False)
