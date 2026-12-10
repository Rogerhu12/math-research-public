#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_zero_gamma_kkt_height_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Bind the actual complete independent implicit-zero-closure SO3 report.\n',
        (2, 11),
        '\n',
        'V2 reads the exact short endpoint snapshots emitted by the bound 9649 driver.\n',
        'Those snapshots do not contain continuation policy, counts or last summary;\n',
        'this reader does not invent these keys or copy values from another point.\n',
        'The separate complete latest_operator_metadata retains all three original\n',
        'continuation source/policy guards and actual fields. Scientific sources and\n',
        'all report/model/target/source guards remain unchanged.\n',
        (11, 15),
        (16, 23),
        "DRIVER_SHA = '9649ed99b614c468258646145948d7c06feb356c72806c73727728ea498ed88e'\n",
        "REPORT_SCHEMA = 'complete-independent-fixed-deep-frozen-Q-endpoint-continuation-SO3-QP-v1'\n",
        (25, 26),
        (68, 92),
        '    """Read only the actual diagnostic record, never construct an implicit root."""\n',
        (93, 95),
        (100, 102),
        "                'complete_continuous_root_branch_certified',\n",
        "                'endpoint_root_error_enclosed'):\n",
        '        if value.get(key) is not False:\n',
        "            raise ValueError('The bound numerical root record cannot certify '+key)\n",
        "    names = ('current_full_point_sha256', 'endpoint_root_policy',\n",
        "        'current_cached_angle_roots', 'current_all_grid_angle_roots_available',\n",
        "        'current_maximum_endpoint_residual', 'current_maximum_endpoint_correction_norm',\n",
        "        'current_minimum_endpoint_sample_singular_value',\n",
        "        'current_maximum_first_angular_root_residual',\n",
        "        'current_maximum_second_angular_root_residual',\n",
        "        'endpoint_counts', 'last_root_failure')\n",
        '    result = {key: value[key] for key in names}\n',
        '    result.update(numerical_Newton_iterations_differentiated=False,\n',
        '        complete_uniform_IFT_conditions_verified=False,\n',
        '        complete_continuous_root_branch_certified=False,\n',
        '        endpoint_root_error_enclosed=False,\n',
        '        all_grid_roots_available_is_a_numerical_cache_statement_only=True)\n',
        (113, 115),
        (173, 193),
        "            or value.get('final_implicit_J_uses_original_endpoint_equation') is not True\n",
        (194, 214),
        (222, 224),
        "        'all_attempted_fields_maximum_successful_correction_norm',\n",
        "        'all_attempted_fields_minimum_sample_endpoint_singular_value',\n",
        (228, 236),
        (241, 378),
        (505, 507),
        "    driver = topic/'scripts/resume_20261126/fullclosed_zero_moment_continuation_so3_qp.py'\n",
        (508, 556),
        "    binder_path = topic/'scripts/resume_20261126/frozen_zero_moment_input.py'\n",
        "    if sha(binder_path) != roles['frozen_moment_input']:\n",
        "        raise ValueError('The whole pure fixed input binder changed')\n",
        "    spec = importlib.util.spec_from_file_location('_pure_actual_fixed_moment_input',binder_path)\n",
        '    binder = importlib.util.module_from_spec(spec)\n',
        '    sys.modules[spec.name] = binder\n',
        '    spec.loader.exec_module(binder)\n',
        "    frozen_input = report['frozen_moment_Q_input']\n",
        '    moment_identity = binder.bind_to_base(frozen_input, base_model=base_model,\n',
        "        initial_reference_bundle_sha256=report['bundle_sha256'],\n",
        '        fixed_scalar_metric_identity_sha256=profile,\n',
        "        bubble_nodes=model['exact_relative_bubble_nodes'])\n",
        "    if (model.get('schema') != 'complete-direct-R690-frozen-Q-residual-continuation-zero-endpoint-layer-v1'\n",
        (558, 565),
        "            or model.get('original_implicit_root_algorithm_source_sha256') != roles['moment_original_endpoint']):\n",
        (566, 567),
        (569, 574),
        "            or float(working['endpoint_root_policy']['branch_radius']).hex() != model['root_branch_radius_hex']\n",
        (578, 586),
        "            or report.get('endpoint_continuation_final_equation_is_original_C') is not True):\n",
        (587, 588),
        (601, 637),
        "    return dict(schema='actual-complete-frozen-Q-endpoint-continuation-SO3-scalar-readout-v2',\n",
        (638, 648),
        (664, 743),
    )).encode()
    assert len(src) == 31936
    assert hashlib.sha256(src).hexdigest() == '75f4e9abd41972add063d3881cb4140aa6e259f09c2f9832c58c69be3c856e00'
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
