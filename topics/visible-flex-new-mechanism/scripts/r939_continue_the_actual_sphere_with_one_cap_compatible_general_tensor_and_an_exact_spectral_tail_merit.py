"""Continue a retained physical world with one cap-compatible tensor and a spectral tail merit."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_descend_the_complete_spherical_tensor_with_two_true_adjoints_and_dense_cartesian_bending_cuts as previous
import r939_freeze_one_original_material_tensor_and_one_reference_chart_compatible_with_both_exact_caps as fixed

adj = previous.adj


class Continuation(previous.Experiment):
    def __init__(self, cfg, out):
        super().__init__(cfg, out)
        if not self.saved_current_fields:
            raise ValueError("This continuation requires the paid selected full-world fields")
        self.reference = fixed.FixedCompatibleReference(self)
        self.spectral_temperature = None

    def point(self, I, coordinates, B):
        G, dG = self.reference.target(coordinates[:, 0], coordinates[:, 1])
        return adj.general_tensor_terms(
            I, coordinates, B, G, dG,
            spectral_temperature=self.spectral_temperature,
            exponent_shift=self.cfg["exponent_shift"])

    def save_summary(self):
        super().save_summary()
        file = self.out / "summary.json"
        data = json.loads(file.read_text())
        data.update(
            common_reference_kind="frozen original-material tensor and one fixed reference chart",
            original_scalar_is_archived_but_not_used_as_the_current_target=True,
            same_zero_post_chart_constants_at_every_time=True,
            selected_prior_world=self.cfg.get("selected_input_run"),
            selected_prior_field_pattern=self.cfg.get("selected_field_pattern"),
            current_target_definition="fixed_hard_cap_compatible_reference.npz")
        if hasattr(self, "reference"):
            data["fixed_reference"] = self.reference.save_manifest()
        file.write_text(json.dumps(previous.plain(data), indent=2, allow_nan=False) + "\n")

    def run(self):
        checks = self.reference.check_gradient()
        previous.emit("COMPATIBLE_REFERENCE_DIFFERENCES", checks)
        self.spectral_temperature = self.reference.seed_and_choose_temperature()
        previous.emit("COMPATIBLE_REFERENCE_INITIAL", self.reference.save_manifest())
        self.save_summary()
        super().run()
        state_file = self.out / "final_cartesian_world_and_two_global_charts.npz"
        data = np.load(state_file)
        selected = {key: data[key].copy() for key in data.files if key != "common_scalar"}
        selected.update(
            archived_unused_scalar=self.R.data["scalar"],
            reference_kind="frozen_original_material_general_tensor",
            reference_file="fixed_hard_cap_compatible_reference.npz",
            fixed_spectral_temperature=self.spectral_temperature,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        np.savez_compressed(state_file, **selected)
        self.save_summary()


if __name__ == "__main__":
    Continuation(json.load(open(sys.argv[1])), Path(sys.argv[2])).run()
