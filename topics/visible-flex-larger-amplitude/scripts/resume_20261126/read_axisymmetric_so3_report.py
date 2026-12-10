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
        '"""Bind the actual complete independent axisymmetric-reference SO3 report.\n',
        (2, 7),
        (11, 15),
        (18, 23),
        "DRIVER_SHA = '606e00485be3625378916cfa66f6da1803b82005ba14959610bb1a4be7cfb1f9'\n",
        "REPORT_SCHEMA = 'complete-independent-axisymmetric-fixed-deep-so3-meridian-QP-v1'\n",
        (25, 26),
        (68, 91),
        (263, 276),
        "        domain=value.get('domain'))\n",
        (277, 369),
        (373, 378),
        (505, 507),
        "    driver = topic/'scripts/resume_20261126/fullclosed_axisymmetric_so3_qp.py'\n",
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
        "            or report.get('radial_Gram_uses_complete_hprime_Delta') is not True):\n",
        "        raise ValueError('Keep the one real scalar target and the actual corrected-field metric')\n",
        (606, 629),
        "    return dict(schema='actual-complete-independent-axisymmetric-SO3-scalar-readout-v1',\n",
        (638, 645),
        (673, 678),
        (685, 689),
        (692, 693),
        "        coordinate_norm=norm, working_evaluation=report['working_evaluation'],\n",
        "        actual_operator_counts=metadata.get('actual_counts'),\n",
        "        maximum_actual_inverse_chart_residual=metadata.get('maximum_actual_inverse_chart_residual'),\n",
        "        minimum_actual_inverse_root_rho=metadata.get('minimum_actual_inverse_root_rho'),\n",
        "        maximum_requested_reference_norm_deviation=metadata.get('maximum_requested_reference_norm_deviation'),\n",
        (706, 715),
        (720, 743),
    )).encode()
    assert len(src) == 16133
    assert hashlib.sha256(src).hexdigest() == '6d54cbba7ff998bc98b0f39c6a26ae33c16957fb0b9dc0fffced1037212455eb'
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
