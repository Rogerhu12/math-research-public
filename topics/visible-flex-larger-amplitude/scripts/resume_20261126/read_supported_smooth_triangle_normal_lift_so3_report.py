#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_fixed_fejer_angular_refined_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Bind the complete supported-smooth-triangle-reference common-normal-plane SO3 report.\n',
        (2, 3),
        'Only stdlib JSON/source/byte attribution is performed. No F/J or scientific\n',
        'arrays are recomputed. Common-slack values and real nonlinear violations\n',
        'remain separate. An incomplete or failed actual budget is never promoted\n',
        'to a complete direction, a feasible field, or fixed-g refinement success.\n',
        'The exact-definition radial identity is distinct from ordinary numerical\n',
        'Gram, endpoint-root and quadrature errors. Current-field root records and\n',
        'all-attempted-field counters retain their separate actual scopes. This\n',
        'reader neither solves a root nor verifies a continuous implicit branch.\n',
        (8, 15),
        (16, 21),
        "DRIVER_SHA = 'fd95d91abe9525cbfa34d55bd576be7dfba1fe25fcafb73bdaaea40e003ad65f'\n",
        "REPORT_SCHEMA = 'complete-supported-smooth-triangle-reference-fixed-normal-plane-SO3-QP-v1'\n",
        (23, 25),
        "OPERATOR_SCHEMA = 'complete-supported-smooth-triangle-reference-SO3-fixed-normal-plane-six-control-zero-layer-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-fixed-normal-plane-current-point-snapshot-v1'\n",
        "ROOT_SNAPSHOT_KEYS = ('current_full_point_sha256',\n",
        " 'endpoint_root_policy',\n",
        " 'normal_stage_count',\n",
        " 'exact_normal_step_nodes',\n",
        " 'actual_normal_step_carriers_binary64_hex',\n",
        " 'common_partition_for_all_angles_and_free_points',\n",
        " 'per_angle_adaptive_normal_partition',\n",
        " 'current_cached_angle_roots',\n",
        " 'current_all_grid_angle_roots_available',\n",
        " 'current_all_grid_second_angular_jets_available',\n",
        " 'current_maximum_endpoint_residual',\n",
        " 'current_maximum_dimensionless_control_norm',\n",
        " 'current_maximum_physical_z_norm',\n",
        " 'current_maximum_gamma_axis_norm',\n",
        " 'current_maximum_first_angular_endpoint_residual',\n",
        " 'current_maximum_second_angular_endpoint_residual',\n",
        " 'endpoint_counts',\n",
        " 'actual_normal_counts',\n",
        " 'last_root_failure',\n",
        " 'normal_lift_last_summary',\n",
        " 'numerical_Newton_iterations_differentiated',\n",
        " 'complete_uniform_IFT_conditions_verified',\n",
        " 'complete_continuous_root_branch_certified',\n",
        " 'endpoint_root_error_enclosed',\n",
        " 'stationary_KKT_selection_used',\n",
        " 'continuous_horizontal_ODE_solution_claimed',\n",
        " 'final_implicit_J_uses_all_normal_stage_equations',\n",
        " 'previous_normal_frame_full_parameter_chain_retained',\n",
        " 'original_zero_control_target_full_parameter_chain_retained',\n",
        " 'implicit_control_dimension',\n",
        " 'normal_increment_dimension',\n",
        " 'implicit_dimension_per_stage',\n",
        " 'complete_first_angular_implicit_dimension',\n",
        " 'complete_second_angular_implicit_dimension')\n",
        (28, 49),
        (565, 617),
        (618, 623),
        '        first_and_second_angular_endpoint_residuals_are_physical_length_units=True)\n',
        (626, 641),
        (643, 658),
        "            or value.get('schema') != 'supported-smooth-triangle-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'supported-smooth-triangle-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/supported_smooth_triangle_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-supported-smooth-triangle-reference-so3-meridian-with-core-lift-v1'\n",
        "            or seed.get('schema') != 'complete-supported-smooth-triangle-meridian-seed-reference-v1'\n",
        (696, 879),
        'def endpoint_metadata(value, model, source_by_role, working_evaluation, supported):\n',
        (880, 932),
        (933, 939),
        '        fixed_supported_unit_seed=seed_actual,\n',
        (941, 982),
        'def geometric(value):\n',
        (983, 986),
        (991, 1012),
        (1013, 1016),
        'def direction(value, profile):\n',
        (1017, 1021),
        (1022, 1023),
        "            or rows['original_prefix_rows']+rows['appended_amplitude_rows'] != rows['selected_rows']\n",
        (1027, 1046),
        (1047, 1048),
        "        amplitude_rows=rows['appended_amplitude_rows'], total_rows=rows['selected_rows'],\n",
        (1052, 1059),
        "        starting_geometry=geometric(value['starting_geometry']),\n",
        (1060, 1061),
        "        accepted_geometry=geometric(value.get('accepted_geometry')),\n",
        (1062, 1075),
        "                or not geometric(trial.get('full_geometry'))['true_finite_geometry_feasible']):\n",
        (1076, 1088),
        "            full_geometry=geometric(trial.get('full_geometry')),\n",
        (1089, 1095),
        (1116, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_supported_smooth_triangle_normal_lift_so3_qp.py'\n",
        (1119, 1133),
        (1140, 1163),
        "            or model.get('radial_Gram_error_identically_zero') is not True\n",
        (1165, 1170),
        "            or report.get('radial_metric_error_identically_zero') is not True\n",
        "            or report.get('radial_Gram_uses_complete_hprime_Delta') is not False\n",
        (1173, 1175),
        "        raise ValueError('Keep the exact zero-closure definition, same fixed target, and complete numerical Gram')\n",
        (1177, 1179),
        "    if (model.get('schema') != 'complete-supported-smooth-triangle-reference-SO3-fixed-normal-plane-six-control-zero-layer-v1'\n",
        (1180, 1222),
        "    if report.get('final_original_physical_closure_is_separately_checked') is not True:\n",
        "        raise ValueError('A normalized plane residual cannot replace the final original physical closure tolerance')\n",
        (1224, 1238),
        "    metrics = [direction(value,profile) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value,profile) for value in report.get('restoration_directions', [])]\n",
        "    final_geometry = geometric(report.get('final_geometry'))\n",
        (1241, 1253),
        '    endpoint = endpoint_metadata(metadata, model, roles, working, supported)\n',
        (1254, 1261),
        "    return dict(schema='actual-complete-supported-smooth-triangle-fixed-normal-plane-SO3-scalar-readout-v1',\n",
        (1262, 1269),
        (1296, 1339),
        "        initial_geometry=geometric(report.get('initial_geometry')), final_geometry=final_geometry,\n",
        (1340, 1356),
        '        radial_Gram_uses_complete_hprime_Delta=False,\n',
        (1360, 1398),
    )).encode()
    assert len(src) == 56712
    assert hashlib.sha256(src).hexdigest() == '3914004ac39b838c33411bd11660bb8fbec1372630c3569f3ea4ad5ae16c0f97'
    if __name__ == '__main__' and sys.argv[1:2] == ['--restore-standalone']:
        if len(sys.argv) != 3:
            raise SystemExit('Supply one output directory')
        root = pathlib.Path(sys.argv[2])
        root.mkdir(parents=True,exist_ok=True)
        with (root / here.name).open('xb') as f:
            f.write(src)
        return
    # Keep the original self-read available also after import.
    hold = tempfile.TemporaryDirectory(prefix='standalone-reader-')
    fpath = pathlib.Path(hold.name) / here.name
    fpath.write_bytes(src)
    globals()['_reader_workspace'] = hold
    globals()['__file__'] = str(fpath)
    exec(compile(src,str(fpath),'exec'),globals())
_materialize_report_reader()
