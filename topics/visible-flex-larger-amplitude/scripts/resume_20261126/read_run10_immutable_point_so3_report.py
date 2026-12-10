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
        (0, 21),
        'DRIVER_SHA = "a7031dfa247dd98053692b356999104d3bebe7624c635e219a55ee8133ea8a65"\n',
        'REPORT_SCHEMA = "complete-run10-immutable-point-closure-value-material-envelope-SO3-QP-v1"\n',
        (23, 25),
        'OPERATOR_SCHEMA = "complete-R711-reference-centred-immutable-point-closure-values-analytic-frame-J3-normal-layer-v1"\n',
        'ROOT_SNAPSHOT_SCHEMA = "actual-reference-centred-immutable-point-closure-value-current-point-snapshot-v1"\n',
        (27, 658),
        "            or value.get('schema') != 'supported-smooth-triangle-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'supported-smooth-triangle-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/supported_smooth_triangle_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-supported-smooth-triangle-reference-so3-meridian-with-core-lift-v1'\n",
        "            or seed.get('schema') != 'complete-supported-smooth-triangle-meridian-seed-reference-v1'\n",
        (696, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_run10_immutable_point_so3_qp.py'\n",
        (1119, 1261),
        "    return dict(schema='actual-run10-detached-closure-value-packet-envelope-SO3-readout-v1',\n",
        (1262, 1274),
        (1278, 1285),
        "        actual_public_reference_input_binding=independent_target['actual_returned_public_input_binding'],\n",
        (1290, 1398),
    )).encode()
    assert len(src) == 97696
    assert hashlib.sha256(src).hexdigest() == '41a6e7c3149f493dcabea908574a8ca0ff031cf275e9aa471e4dcff7786c67f3'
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
