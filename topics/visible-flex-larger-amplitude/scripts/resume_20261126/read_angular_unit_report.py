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
        '"""Bind the complete actual R696 angular-unit fixed-scalar report.\n',
        (2, 7),
        (11, 15),
        (18, 23),
        "DRIVER_SHA = '7b7cc0c9b27a0339debab0319c6854323dfc6c21f3e92c64946cbffc70824c7d'\n",
        "REPORT_SCHEMA = 'complete-R696-angular-unit-fixed-deep-QP-v1'\n",
        (25, 26),
        (68, 91),
        (263, 276),
        "        domain=value.get('domain'))\n",
        (277, 369),
        (373, 378),
        (505, 507),
        "    driver = topic/'scripts/resume_20261126/fullclosed_angular_unit_qp.py'\n",
        (508, 518),
        "    reference = model['complete_axisymmetric_reference_model']\n",
        (520, 521),
        (522, 523),
        "            or model['initial_reference_bundle_sha256'] != report['bundle_sha256']\n",
        "            or canonical(reference) != model['initial_reference_model_identity_sha256']\n",
        (530, 532),
        (534, 536),
        "            or reference['source_sha256'] != report['source_sha256_by_role']['reference']\n",
        (537, 540),
        (541, 544),
        "            or report.get('radial_metric_error_identically_zero') is not False\n",
        "            or report.get('angular_metric_error_identically_zero') is not True\n",
        "            or report.get('actual_all_three_working_Gram_entries_read') is not True\n",
        "            or report.get('centered_primitive_s_and_ss_derivatives_complete') is not True\n",
        "            or model.get('schema') != 'complete-R696-angular-unit-centered-field-v1'\n",
        "            or model.get('angular_Gram_error_identically_zero') is not True\n",
        "            or model.get('all_free_radial_profile_jets_retained') is not True\n",
        "            or model.get('closed_angular_sections_identically') is not True\n",
        "            or model.get('vertical_profile', {}).get('r_independent_of_angle') is not True):\n",
        "        raise ValueError('Keep the same fixed scalar and the full actual R696 angular field')\n",
        (606, 607),
        "    free = report['all_new_free_variables']\n",
        "    if (norm.get('schema') != 'complete-R696-positive-node-jet-H2-type-norm-v1'\n",
        "            or free['core']+free['rotation']+free['radial_profile']+free['height'] != free['total']\n",
        "            or free['radial_profile'] != 3*int(report['J'])-6\n",
        "            or free['total'] != report['original_variables']\n",
        "            or free['total'] != norm['free_variables']):\n",
        "        raise ValueError('The complete new radial-profile, core, rotation, and height norm must be retained')\n",
        (607, 629),
        "    return dict(schema='actual-complete-R696-angular-unit-scalar-readout-v1',\n",
        (638, 645),
        (673, 678),
        (685, 689),
        (692, 693),
        "        coordinate_norm=norm, working_evaluation=report['working_evaluation'],\n",
        "        actual_operator_counts=metadata.get('actual_counts'),\n",
        "        maximum_actual_inverse_chart_residual=metadata.get('maximum_actual_inverse_chart_residual'),\n",
        "        minimum_actual_inverse_root_rho=metadata.get('minimum_actual_inverse_root_rho'),\n",
        '        all_new_free_variables=free,\n',
        "        maximum_scalar_a_carrier_error_upper=metadata.get('scalar_a_carrier_error_upper'),\n",
        "        maximum_four_scalar_jet_error_carriers=metadata.get('maximum_four_scalar_jet_error_carriers'),\n",
        (706, 715),
        (720, 743),
    )).encode()
    assert len(src) == 17299
    assert hashlib.sha256(src).hexdigest() == '3d9c4d0e4723426e9403feb863987cd2917b6a10a57072d3711724f35bdd227b'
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
