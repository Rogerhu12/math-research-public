#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_fixed_fejer_halfwave_demanded_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 21),
        'DRIVER_SHA = "9db39cd1b4c2812f5fc1b8fc2619efc4cd30271ba6b43f06bfde65004f131699"\n',
        'REPORT_SCHEMA = "complete-fixed-fejer-restoration-continuation-observed-envelope-SO3-QP-v1"\n',
        (23, 25),
        'OPERATOR_SCHEMA = "complete-fixed-fejer-detached-meridian-values-normal-layer-v1"\n',
        (26, 57),
        "        'METHOD_SOURCE_OVERRIDES','CLOSURE_VALUE_SOURCE_SHA256'}\n",
        (58, 658),
        "            or value.get('schema') != 'fixed-fejer-supported-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'fixed-fejer-supported-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/fixed_fejer_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-fixed-fejer-supported-smooth-triangle-so3-meridian-with-core-lift-v1'\n",
        "            or seed.get('schema') != 'complete-fixed-fejer-supported-smooth-triangle-meridian-seed-reference-v1'\n",
        (696, 794),
        "        if (plan.get('schema') != 'complete-supported-smooth-triangle-seed-radial-plan-v1'\n",
        (795, 796),
        (801, 1045),
        "        restoration_damping_continuation=value.get('restoration_damping_continuation'),\n",
        (1045, 1107),
        "                          ('batched_geometry_binding','bind_report'),\n",
        "                          ('restoration_damping_policy','validate_report')):\n",
        (1108, 1118),
        "        if role=='restoration_damping_policy':\n",
        '            answer[role]=fn(report,source_sha256=expected)\n',
        '            continue\n',
        (1118, 1143),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_restoration_continuation_so3_qp.py'\n",
        (1144, 1287),
        "    return dict(schema='actual-fixed-fejer-restoration-continuation-envelope-SO3-readout-v1',\n",
        (1288, 1309),
        "        restoration_damping_continuation=extra['restoration_damping_policy'],\n",
        (1309, 1423),
    )).encode()
    assert len(src) == 99757
    assert hashlib.sha256(src).hexdigest() == '14c2dfac957632fc46e2e6ed06a9475bcac5a9dda59692941b4553ada8c322f8'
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
