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
        'DRIVER_SHA = "050a6067fbb2fb4d054a97bf73899cfe5d4629197e42c39f00846a1f6a63b268"\n',
        'REPORT_SCHEMA = "complete-fixed-fejer-stage-point-material-envelope-SO3-QP-v1"\n',
        (23, 25),
        'OPERATOR_SCHEMA = "complete-fixed-fejer-reference-centred-immutable-point-closure-values-analytic-frame-J3-normal-layer-v1"\n',
        'ROOT_SNAPSHOT_SCHEMA = "actual-fixed-fejer-immutable-point-current-point-snapshot-v1"\n',
        (27, 658),
        "            or value.get('schema') != 'fixed-fejer-supported-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'fixed-fejer-supported-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/fixed_fejer_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-fixed-fejer-supported-smooth-triangle-so3-meridian-with-core-lift-v1'\n",
        (695, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_stage_point_so3_qp.py'\n",
        (1119, 1261),
        "    return dict(schema='actual-fixed-fejer-stage-point-envelope-SO3-readout-v1',\n",
        (1262, 1274),
        (1278, 1398),
    )).encode()
    assert len(src) == 97975
    assert hashlib.sha256(src).hexdigest() == '42e198f8d886641048059c3cdd8110b8bc3d000cdf350da1de54ac4bb83014a0'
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
