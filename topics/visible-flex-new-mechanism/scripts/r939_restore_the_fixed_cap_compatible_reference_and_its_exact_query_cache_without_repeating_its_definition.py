"""Restore one fixed general tensor and its paid exact-query fields, without refitting it."""
from collections import OrderedDict
import hashlib
import json
from pathlib import Path
import shutil

import numpy as np

import r939_freeze_one_original_material_tensor_and_one_reference_chart_compatible_with_both_exact_caps as original

green = original.green


class RetainedReference(original.FixedCompatibleReference):
    def __init__(self, experiment):
        self.E, self.R = experiment, experiment.R
        self.directory = Path(experiment.cfg["retained_reference_directory"])
        source = self.directory / "fixed_hard_cap_compatible_reference.npz"
        with np.load(source) as saved:
            data = {key: saved[key].copy() for key in saved.files}
        self.old_manifest = json.loads((self.directory / "fixed_reference_manifest.json").read_text())
        for key, now in (("original_shape", self.R.data["shape"]),
                         ("original_reference", self.R.data["reference"]),
                         ("physical_basis", experiment.cfg["physical_basis"]),
                         ("times", experiment.times)):
            if not np.array_equal(data[key], now):
                raise ArithmeticError("The retained reference definition changed: " + key)
        if not np.array_equal(data["source_points"], experiment.source_points):
            raise ArithmeticError("The retained reference quadrature changed")
        self.coeff = data["anchor_physical_coefficients"]
        self.times = data["times"]
        self.power = float(data["reference_power"])
        if not bool(data["normalize"]):
            raise ArithmeticError("The retained normalized mean was not normalized")
        self.chart = green.Chart(self.R.reg, data["reference_chart"])
        self.chart.constant = data["reference_shift"].copy()
        self.reference_residual = float(np.linalg.norm(
            data["reference_matrix"] @ data["reference_chart"] - data["reference_rhs"]))
        self.certificate = self.old_manifest["reference_chart_certificate"]
        if not self.certificate["regular_everywhere"] or self.reference_residual > 1e-10:
            raise ArithmeticError("The retained reference equation or global map failed")
        self.gradient_checks = self.old_manifest["independent_reference_gradient_checks"]
        self.baseline_maximum_error = self.old_manifest["initial_sampled_metric_error"]
        self.temperature = self.old_manifest["fixed_spectral_temperature"]
        self.cache, self.disk = OrderedDict(), {}
        self.queries = 0
        self.cache_hits = 0
        self.restored_query_hits = 0
        self.maximum_inverse_error = self.old_manifest["maximum_target_inverse_error"]
        self.restored_files = []
        retained_dir = experiment.out / "retained_reference_queries"
        retained_dir.mkdir(exist_ok=True)
        for file in sorted(self.directory.rglob("frozen-reference-query-*.npz")):
            with np.load(file) as old:
                key = str(old["query_sha256"])
            self.disk[key] = file
            shutil.copy2(file, retained_dir / ("frozen-reference-query-" + key + ".npz"))
        if not self.disk:
            raise ArithmeticError("The paid fixed-reference queries were not restored")
        shutil.copy2(source, experiment.out / source.name)
        shutil.copy2(self.directory / "fixed_reference_manifest.json",
                     experiment.out / "source_fixed_reference_manifest.json")
        self.save_manifest()

    def save_manifest(self):
        rec = dict(self.old_manifest)
        rec.update(
            same_reference_restored_without_refitting=True,
            original_anchor_worlds=47484578519,
            original_reference_definition_from_run=47486947049,
            new_reference_two_rhs_forward_solves=0,
            reference_equation_residual=self.reference_residual,
            new_target_evaluations=self.queries,
            in_memory_exact_query_cache_hits=self.cache_hits,
            restored_exact_query_hits=self.restored_query_hits,
            available_restored_query_fields=len(self.disk),
            maximum_target_inverse_error=self.maximum_inverse_error,
            fixed_spectral_temperature=self.temperature,
            restored_query_files=self.restored_files)
        (self.E.out / "fixed_reference_manifest.json").write_text(json.dumps(rec, indent=2) + "\n")
        return rec

    def target(self, U, angle):
        U, angle = np.broadcast_arrays(U, angle)
        shape = U.shape
        pos = np.stack([U.ravel(), angle.ravel()], axis=-1)
        key = hashlib.sha256(pos.tobytes()).hexdigest()
        if key in self.cache:
            self.cache_hits += 1
            G, dG = self.cache.pop(key)
            self.cache[key] = (G, dG)
            return G.reshape(shape + (2, 2)), dG.reshape(shape + (2, 2, 2))
        if key in self.disk:
            file = self.disk[key]
            with np.load(file) as old:
                if not np.array_equal(old["coordinates"], pos):
                    raise ArithmeticError("A retained exact-query hash has different coordinates")
                G, dG = old["tensor"].copy(), old["gradient"].copy()
                self.maximum_inverse_error = max(self.maximum_inverse_error, float(old["inverse_error"]))
            self.restored_query_hits += 1
            self.restored_files.append(dict(name=file.name, query_sha256=key))
            self.cache[key] = (G, dG)
            while len(self.cache) > int(self.E.cfg["reference_cache_size"]):
                self.cache.popitem(last=False)
            self.save_manifest()
            return G.reshape(shape + (2, 2)), dG.reshape(shape + (2, 2, 2))
        return super().target(U, angle)
