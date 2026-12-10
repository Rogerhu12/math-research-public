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
        (0, 15),
        (16, 21),
        "DRIVER_SHA = '92233b4ffb0aaff1644e0c4bc9e7357a8eae37bd68e6d02ef0c6e0dcfbb31b81'\n",
        "REPORT_SCHEMA = 'complete-R711-reference-centred-fixed-normal-plane-SO3-QP-v1'\n",
        (23, 25),
        "OPERATOR_SCHEMA = 'complete-R711-reference-centred-SO3-fixed-normal-plane-six-control-layer-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-reference-centred-normal-current-point-snapshot-v1'\n",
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
        " 'complete_second_angular_implicit_dimension',\n",
        " 'current_reference_calibration')\n",
        (28, 51),
        (426, 658),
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
        (880, 940),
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
        "    driver = topic/'scripts/resume_20261126/fullclosed_reference_centred_smooth_triangle_normal_lift_so3_qp.py'\n",
        (1119, 1133),
        (1140, 1179),
        "    if (model.get('schema') != 'complete-R711-reference-centred-SO3-fixed-normal-plane-six-control-layer-v1'\n",
        (1180, 1238),
        "    metrics = [direction(value,profile) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value,profile) for value in report.get('restoration_directions', [])]\n",
        "    final_geometry = geometric(report.get('final_geometry'))\n",
        (1241, 1253),
        '    endpoint = endpoint_metadata(metadata, model, roles, working, supported)\n',
        (1254, 1261),
        "    return dict(schema='actual-complete-R711-reference-centred-normal-plane-SO3-scalar-readout-v1',\n",
        (1262, 1269),
        '        reference_centering=centered_binding,\n',
        (1295, 1339),
        "        initial_geometry=geometric(report.get('initial_geometry')), final_geometry=final_geometry,\n",
        (1340, 1398),
    )).encode()
    assert len(src) == 67732
    assert hashlib.sha256(src).hexdigest() == '7fc213c108245cb2c555d573a52961fd07f1b941d85411e8e6e8d8c22f20a5bb'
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
