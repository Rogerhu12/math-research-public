"""Actual signed Gram, shape, normal chords and flow for the R858 positive four-window coordinates."""
import numpy as np
import fixed_trace_lip_shape as control
import fixed_trace_lip_inverse as fixed
import four_window_lip_world as field
import travelling_cell_static_system as stencil


class Problem(fixed.Problem):
    def __init__(self, world, sp):
        return control.shared_init(control, field, np, stencil, self, world, sp)

    def optimize(self,z):
        z,report=super().optimize(z)
        # The shared optimizer obtains these numbers through the original
        # pointwise density interface. Here the matrix and coefficients have
        # their actual four-window meanings instead of entropy dual meanings.
        for i,side in enumerate(report["lips"]):
            side["minimum_physical_window_matrix_singular_value"]=side.pop("minimum_physical_covariance_eigenvalue")
            side["minimum_initial_barycentric_mass"]=side.pop("minimum_remaining_tetrahedral_margin")
            side["maximum_four_window_mass_norm"]=side.pop("maximum_scaled_dual_norm")
            side.pop("finite_entropy_recovery_angles",None)
            beams=[row[i].b for row in self.tiles]
            side["minimum_corrected_window_mass"]=min(b.d.minimum_actual_mass for b in beams)
            side["minimum_background_scale"]=min(float(np.min(b.d.gamma)) for b in beams)
            side["minimum_density_above_full_reservation"]=min(b.d.minimum_density_excess for b in beams)
        report["four_window_moments"]=self.w.window_report()
        return z,report
