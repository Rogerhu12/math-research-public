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
        'DRIVER_SHA = "8dc9d876f28ef78cc5c80279136af6f1391d3591598cdfecbcecc91aa3582a6d"\n',
        'REPORT_SCHEMA = "complete-fixed-fejer-stage-point-observed-material-envelope-SO3-QP-v1"\n',
        (23, 25),
        'OPERATOR_SCHEMA = "complete-fixed-fejer-reference-centred-immutable-point-closure-values-analytic-frame-J3-normal-layer-v1"\n',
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
        (801, 1018),
        (1019, 1106),
        "    for role,function in (('analytic_J3_binding','read_actual'),('root_packets','validate_entry_report')):\n",
        (1108, 1118),
        (1123, 1143),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_stage_point_observed_so3_qp.py'\n",
        (1144, 1164),
        (1165, 1287),
        "    return dict(schema='actual-fixed-fejer-stage-point-observed-envelope-SO3-readout-v1',\n",
        (1288, 1299),
        (1300, 1308),
        (1309, 1423),
    )).encode()
    assert len(src) == 98763
    assert hashlib.sha256(src).hexdigest() == 'c9ce27c75ab2b384642d3ccbf83f323bf018a63bfbd31a3364fd3c5e3707653f'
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
