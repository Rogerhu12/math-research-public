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
        '"""Bind and summarize the actual complete fixed-deep SO3 report.\n',
        (2, 7),
        (11, 15),
        (18, 23),
        "DRIVER_SHA = '9cf5c8259426cc6130651d60728e96a9c26820baaa10e5c23f22440c5a0a7b4b'\n",
        "REPORT_SCHEMA = 'complete-fixed-deep-closed-so3-meridian-QP-v1'\n",
        "PROFILE_SHA = '383168fbd269d52a16586fca626632c28243bf230df62a5882e7ed2048625d7d'\n",
        (25, 26),
        (68, 91),
        'def statistic(value):\n',
        (93, 95),
        "    if value.get('fixed_scalar_metric_identity_sha256') != PROFILE_SHA:\n",
        (267, 276),
        "        domain=value.get('domain'))\n",
        (277, 307),
        'def direction(value):\n',
        (308, 341),
        "        starting_statistics=statistic(value['starting_statistics']),\n",
        (342, 343),
        "        accepted_statistics=statistic(value.get('accepted_statistics')),\n",
        (344, 369),
        (373, 378),
        (505, 507),
        "    driver = topic/'scripts/resume_20261126/fullclosed_so3_meridian_qp.py'\n",
        (508, 518),
        (522, 523),
        "            or model['frozen_parent_bundle_sha256'] != report['bundle_sha256']\n",
        "            or fixed['identity_sha256'] != PROFILE_SHA\n",
        "            or canonical(fixed['exact_profile_definition']) != PROFILE_SHA\n",
        (539, 540),
        (541, 543),
        "            or model['fixed_scalar_metric_identity_sha256'] != PROFILE_SHA\n",
        "            or report.get('radial_metric_error_identically_zero') is not False\n",
        "            or report.get('radial_Gram_uses_complete_hprime_Delta') is not True):\n",
        "        raise ValueError('Keep the one real scalar target and the actual corrected-field metric')\n",
        (606, 609),
        "    initial, final = statistic(report.get('initial')), statistic(report.get('final_statistics'))\n",
        (610, 614),
        "    metrics = [direction(value) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value) for value in report.get('restoration_directions', [])]\n",
        (616, 629),
        "    return dict(schema='actual-complete-fixed-deep-SO3-scalar-readout-v1',\n",
        (638, 643),
        "        original_parent_bundle_sha256=report['bundle_sha256'],\n",
        (644, 645),
        '        fixed_scalar_metric_identity_sha256=PROFILE_SHA,\n',
        "        original_parent_source_binding=report['frozen_parent_binding'],\n",
        (675, 678),
        (685, 689),
        (692, 693),
        "        coordinate_norm=norm, working_evaluation=report['working_evaluation'],\n",
        "        actual_operator_counts=metadata.get('actual_counts'),\n",
        "        maximum_actual_inverse_chart_residual=metadata.get('maximum_actual_inverse_chart_residual'),\n",
        "        minimum_actual_inverse_root_rho=metadata.get('minimum_actual_inverse_root_rho'),\n",
        "        maximum_requested_parent_norm_deviation=metadata.get('maximum_requested_parent_norm_deviation'),\n",
        (706, 715),
        (720, 743),
    )).encode()
    assert len(src) == 15401
    assert hashlib.sha256(src).hexdigest() == '32bdbb6e60f60ed169bfccae64bd90d20dc17cd9ee3f38fd03a62e1c907a6361'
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
