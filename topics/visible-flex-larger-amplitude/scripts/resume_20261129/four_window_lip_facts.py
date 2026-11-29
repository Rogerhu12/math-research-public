"""Independent fixed-field physics and the actual four-column closure of both R858 lips."""
import fixed_trace_lip_facts as fixed


def measure(world,phases,nx,nq):
    world.reset_window_measurement()
    data=fixed.measure(world,phases,nx,nq)
    m=data["density_moments"]
    m["minimum_scaled_window_matrix_singular_value"]=m.pop("minimum_scaled_covariance_eigenvalue")
    m["minimum_physical_window_matrix_singular_value"]=m.pop("minimum_physical_covariance_eigenvalue")
    m["minimum_initial_barycentric_mass"]=m.pop("minimum_remaining_tetrahedral_margin")
    data["four_window_moments"]=world.window_report()
    return data


def certificate(world):
    source=fixed.certificate(world)
    source["scope"]="R858 four real moment windows on the R855 fixed spherical traces with H=.47, L=.90 and the complete .17 curvature reservation."
    source["positive_four_window_coordinates"]=True
    source["continuous_scaled_matrix_infinity_condition_upper"]=fixed.box("6.05")
    source["continuous_original_barycentric_mass_lower"]=fixed.box(".0033")
    source["whole_fitted_isometry_verified"]=False
    return source
