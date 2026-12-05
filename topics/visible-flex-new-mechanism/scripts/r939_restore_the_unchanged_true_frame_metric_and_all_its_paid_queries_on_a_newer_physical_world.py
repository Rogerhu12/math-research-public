"""Restore one already fixed true-frame metric and every exact-query cache.

The newer physical midpoint is not substituted for the saved reference.
There is no new reference PDE, metric fit or repeated derivative test.
"""
from collections import OrderedDict
import hashlib
import json
import shutil
from pathlib import Path

import numpy as np

import r939_freeze_the_actual_induced_tensor_and_the_already_solved_chart_of_one_saved_physical_frame as original


class RetainedTrueFrameReference(original.TrueFrameReference):
    def __init__(self,experiment):
        self.E,self.R = experiment,experiment.R
        folder = Path(experiment.cfg["retained_true_reference_directory"])
        file = folder/"fixed_true_frame_reference.npz"
        raw = file.read_bytes()
        self.old_manifest = json.loads((folder/"fixed_true_frame_reference_manifest.json").read_text())
        self.definition_sha256 = hashlib.sha256(raw).hexdigest()
        if self.definition_sha256 != self.old_manifest["definition_sha256"]:
            raise ArithmeticError("The fixed true-frame definition changed")
        with np.load(file) as z:
            data = {k:z[k].copy() for k in z.files}
        for key,current in (("original_shape",self.R.data["shape"]),
                            ("original_reference",self.R.data["reference"]),
                            ("source_points",experiment.source_points),
                            ("physical_basis",np.asarray(experiment.cfg["physical_basis"]))):
            if not np.array_equal(data[key],current):
                raise ArithmeticError("The reference source definition changed: "+key)
        self.coeff = data["anchor_physical_coefficients"]
        self.anchor_index = int(data["anchor_time_index"])
        self.anchor_time = float(data["anchor_time"])
        if self.anchor_time != float(experiment.times[self.anchor_index]):
            raise ArithmeticError("The retained reference time changed")
        if int(data["reference_angular_nodes"]) != experiment.cfg["reference_angular_nodes"]:
            raise ArithmeticError("The physical reference evaluator changed")
        self.times = np.asarray([self.anchor_time])
        self.chart = original.green.Chart(self.R.reg,data["reference_chart"])
        self.chart.constant = data["reference_shift"].copy()
        self.reference_residual = float(np.linalg.norm(
            data["reference_matrix"]@self.chart.coeff-data["reference_rhs"]))
        self.certificate = self.old_manifest["saved_anchor_chart_certificate"]
        if not self.certificate["regular_everywhere"]:
            raise ArithmeticError("The fixed anchor chart has no global certificate")
        self.cache = OrderedDict()
        self.queries = self.cache_hits = self.retained_query_hits = 0
        self.maximum_inverse_error = self.old_manifest["maximum_target_inverse_error"]
        self.gradient_checks = self.old_manifest["independent_reference_gradient_checks"]
        self.baseline_maximum_error = self.old_manifest["initial_sampled_metric_error"]
        self.temperature = 0.
        shutil.copy2(file,experiment.out/file.name)
        retained = experiment.out/"retained_true_frame_queries"
        retained.mkdir(exist_ok=True)
        self.query_files = {}
        self.retained_files = []
        for query in sorted(folder.rglob("true-frame-reference-query-*.npz")):
            with np.load(query) as z:
                digest = str(z["reference_definition_sha256"])
                if digest != self.definition_sha256:
                    raise ArithmeticError("A cached query belongs to another fixed metric")
                coordinates = z["coordinates"]
                key = hashlib.sha256(coordinates.tobytes()).hexdigest()
                if key != str(z["query_sha256"]):
                    raise ArithmeticError("A retained target query changed")
            if key in self.query_files:
                continue
            target = retained/("true-frame-reference-query-"+key+".npz")
            shutil.copy2(query,target)
            self.query_files[key] = target
            self.retained_files.append(dict(name=target.name,bytes=target.stat().st_size,
                sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
        self.save_manifest()

    def target(self,U,angle):
        U,angle = np.broadcast_arrays(U,angle)
        shape = U.shape
        pos = np.stack([U.ravel(),angle.ravel()],axis=-1)
        key = hashlib.sha256(pos.tobytes()).hexdigest()
        if key not in self.cache and key in self.query_files:
            with np.load(self.query_files[key]) as z:
                if not np.array_equal(z["coordinates"],pos):
                    raise ArithmeticError("A hash-matched query has different coordinates")
                self.cache[key] = z["tensor"].copy(),z["gradient"].copy()
            self.retained_query_hits += 1
        result = super().target(U,angle)
        while len(self.cache)>int(self.E.cfg["reference_cache_size"]):
            self.cache.popitem(last=False)
        return result

    def save_manifest(self):
        record = super().save_manifest()
        record.update(
            anchor_parent_run=self.old_manifest["anchor_parent_run"],
            anchor_field_pattern=self.old_manifest["anchor_field_pattern"],
            new_reference_two_rhs_forward_solves=0,
            restored_from_physical_world_run=self.E.cfg["selected_input_run"],
            current_midpoint_was_not_substituted_for_the_reference=True,
            retained_query_files=self.retained_files,
            retained_query_hits=self.retained_query_hits,
            original_reference_checks_restored_without_repetition=True)
        (self.E.out/"fixed_true_frame_reference_manifest.json").write_text(
            json.dumps(record,indent=2)+"\n")
        return record
