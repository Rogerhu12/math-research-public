"""Actual full-shell initial metric, contact, signed flow and central height residual on the R873 positive packet."""
import numpy as np
import density_lip_inverse as original
import periodic_tail_lip_inverse as inherited
import mixed_type_lip_waypoints as control
import reserved_polynomial_material_torus as field
import positive_macro_lip_contacts as near
import mixed_type_lip_transport as charts
import positive_macro_lip_flow as flow
import travelling_cell_static_system as stencil

PeakMetric = original.PeakMetric
LipEquations = original.mixed_equations(original, inherited, control, near, charts, flow, stencil)


class Problem(LipEquations):
    material = field
    report_four_corners = True
