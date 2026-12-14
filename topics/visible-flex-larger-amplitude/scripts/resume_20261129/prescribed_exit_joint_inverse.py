"""Train all original residuals using the R922 physical position on every tile."""
import numpy as np
import prescribed_exit_material_torus as field
import continuous_dwell_rotating_inverse as original
from continuous_dwell_lip_system import control,stencil
rotation=original.rotation


class Problem(original.Problem):
    def __init__(self, world, sp):
        return original.shared_problem_init(control, field, original, stencil, self, world, sp)
