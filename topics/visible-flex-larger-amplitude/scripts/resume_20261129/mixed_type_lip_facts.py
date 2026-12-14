"""Independent true-initial Cartesian lip rows and full-period background diagnostics."""
import numpy as np
import ruled_closed_lip_system as geometry
import mixed_type_lip_waypoints as control
import mixed_type_lip_transport as full
import positive_macro_lip_transport as charts
import positive_macro_lip_flow as flow
import positive_macro_lip_contacts as contacts
from fractions import Fraction as F

curvature, observed_shape, box, certificate, measure_sections = full.section_integrals(
    geometry, control, full, charts, flow, contacts, F)


def row_comparison(j, b):
    return geometry.shared_row_comparison(geometry, np, j, b)


def measure(world, phases, nx, nq):
    return measure_sections(world, phases, nx, nq, row_comparison)
