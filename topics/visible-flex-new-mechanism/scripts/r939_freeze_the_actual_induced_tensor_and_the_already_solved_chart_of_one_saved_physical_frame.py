"""Freeze the actual induced tensor of one saved physical frame.

The physical coefficients and its already paid material chart are fixed.
The target uses the same underlying physical definition at new queries,
rather than fitting nodal metric coefficients or averaging other frames.
"""
from collections import OrderedDict
import hashlib
import json

import numpy as np

import r939_freeze_one_original_material_tensor_and_one_reference_chart_compatible_with_both_exact_caps as old

green, b = old.green, old.b


class TrueFrameReference(old.FixedCompatibleReference):
    def __init__(self, experiment):
        self.E, self.R = experiment, experiment.R
        self.coeff = experiment.start_coeff.copy()
        self.anchor_index = int(experiment.cfg["true_reference_frame"])
        self.anchor_time = float(experiment.times[self.anchor_index])
        self.times = np.asarray([self.anchor_time])
        self.cache = OrderedDict()
        self.queries = self.cache_hits = 0
        self.maximum_inverse_error = 0.
        self.gradient_checks = []
        self.baseline_maximum_error = None
        self.temperature = 0.
        self.chart = green.Chart(self.R.reg, self.R.data["chart"][self.anchor_index].copy())
        self.chart.constant = self.R.data["shift"][self.anchor_index].copy()
        field = experiment.saved_current_fields[self.anchor_index]
        self.reference_residual = float(np.linalg.norm(
            field["source_matrix"] @ self.chart.coeff - field["source_rhs"]))
        self.certificate = dict(experiment.old_summary["final_chart_certificate"],
            used_only_as_the_existing_certificate_for_this_static_anchor=True)
        if not self.certificate["regular_everywhere"]:
            raise ArithmeticError("The selected anchor has no saved global chart proof")
        g, dg = self.tensor_from_jets(field["world_six_jets"])
        file = experiment.out / "fixed_true_frame_reference.npz"
        np.savez_compressed(file,
            anchor_physical_coefficients=self.coeff,
            anchor_time=self.anchor_time, anchor_time_index=self.anchor_index,
            original_shape=self.R.data["shape"], original_reference=self.R.data["reference"],
            reference_chart=self.chart.coeff, reference_shift=self.chart.constant,
            reference_core_tensor=g, reference_core_gradient=dg,
            reference_matrix=field["source_matrix"], reference_rhs=field["source_rhs"],
            source_points=experiment.source_points,
            physical_basis=experiment.cfg["physical_basis"],
            reference_kind="the actual tensor of one fixed physical frame",
            reference_angular_nodes=experiment.cfg["reference_angular_nodes"],
            physical_frame_ode_step=.018)
        self.definition_sha256 = hashlib.sha256(file.read_bytes()).hexdigest()
        self.save_manifest()

    @staticmethod
    def tensor_from_jets(W):
        P = np.moveaxis(W[1:3],0,-1)
        dP = np.stack([np.stack([W[3],W[4]],axis=-1),
                       np.stack([W[4],W[5]],axis=-1)],axis=-1)
        g = P.swapaxes(1,2) @ P
        dg = np.empty(g.shape+(2,))
        for a in range(2):
            product = P.swapaxes(1,2) @ dP[...,a]
            dg[...,a] = product+product.swapaxes(1,2)
        return g,dg

    def original_tensor(self, x, angle):
        x,angle = np.asarray(x),np.asarray(angle)
        n = len(x)
        g,dg = np.empty((n,2,2)),np.empty((n,2,2,2))
        core = abs(x) < self.R.cylinder.end
        if np.any(core):
            W = self.original_jets(self.anchor_time,x[core],angle[core])
            g[core],dg[core] = self.tensor_from_jets(W)
        if np.any(~core):
            s = self.R.cylinder.inverse(x[~core])
            _,r,_,dr,_,_ = b.shape(s)
            g[~core] = r[:,None,None]**2*np.eye(2)
            dg[~core] = 0.
            dg[~core,:,:,0] = (2*r*r*dr)[:,None,None]*np.eye(2)
        return g,dg

    def target(self, U, angle):
        U,angle = np.broadcast_arrays(U,angle)
        shape = U.shape
        pos = np.stack([U.ravel(),angle.ravel()],axis=-1)
        key = hashlib.sha256(pos.tobytes()).hexdigest()
        if key in self.cache:
            self.cache_hits += 1
            G,dG = self.cache.pop(key)
            self.cache[key] = G,dG
            return G.reshape(shape+(2,2)),dG.reshape(shape+(2,2,2))
        x,a,error = self.chart.inverse(pos[:,0],pos[:,1])
        self.maximum_inverse_error = max(self.maximum_inverse_error,error)
        g,dg = self.original_tensor(x,a)
        _,B,h = self.chart.get(x,a,2)
        C,C2 = green.inverse_jet(B,h)
        G = C.swapaxes(1,2) @ g @ C
        dG = np.einsum("nijk,nkc,nia,njb->nabc",dg,C,C,C,optimize=True)
        dG += np.einsum("nij,niac,njb->nabc",g,C2,C,optimize=True)
        dG += np.einsum("nij,nia,njbc->nabc",g,C,C2,optimize=True)
        if not np.isfinite(G).all() or not np.isfinite(dG).all():
            raise ArithmeticError("The actual-frame target has a nonfinite query")
        serial = self.queries
        self.queries += 1
        np.savez_compressed(self.E.out / ("true-frame-reference-query-%04d.npz"%serial),
            coordinates=pos,original_coordinates=np.stack([x,a],axis=-1),
            tensor=G,gradient=dG,inverse_error=error,query_sha256=key,
            reference_definition_sha256=self.definition_sha256)
        self.cache[key] = G,dG
        while len(self.cache)>int(self.E.cfg["reference_cache_size"]):
            self.cache.popitem(last=False)
        self.save_manifest()
        return G.reshape(shape+(2,2)),dG.reshape(shape+(2,2,2))

    def save_manifest(self):
        record = dict(
            reference_type="the actual induced tensor of one fixed saved physical frame",
            definition_file="fixed_true_frame_reference.npz",
            definition_sha256=self.definition_sha256,
            anchor_index=self.anchor_index,anchor_time=self.anchor_time,
            anchor_parent_run=self.E.cfg["selected_input_run"],
            anchor_field_pattern=self.E.cfg["selected_field_pattern"],
            physical_coefficients_frozen=True,reference_chart_frozen=True,
            no_metric_coefficient_fit=True,no_average_of_other_frames=True,
            new_reference_two_rhs_forward_solves=0,
            reference_equation_residual=self.reference_residual,
            saved_anchor_chart_certificate=self.certificate,
            exact_common_cap_metric_is_preserved=True,
            target_evaluations=self.queries,exact_query_cache_hits=self.cache_hits,
            maximum_target_inverse_error=self.maximum_inverse_error,
            independent_reference_gradient_checks=self.gradient_checks,
            initial_sampled_metric_error=self.baseline_maximum_error,
            fixed_spectral_temperature=self.temperature,
            former_reference_queries_are_not_loaded=True,
            current_physical_evaluation_is_not_a_continuous_position_error_bound=True)
        (self.E.out/"fixed_true_frame_reference_manifest.json").write_text(
            json.dumps(record,indent=2)+"\n")
        return record
