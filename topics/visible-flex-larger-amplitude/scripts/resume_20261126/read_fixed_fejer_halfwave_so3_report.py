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
        'DRIVER_SHA = "095bf318e9440358f2fef9a7b71c47eb65df546a3f113d76b2984637a10d80ec"\n',
        'REPORT_SCHEMA = "complete-fixed-fejer-paired-halfwave-material-envelope-SO3-QP-v1"\n',
        (23, 57),
        "        'METHOD_SOURCE_OVERRIDES','CLOSURE_VALUE_SOURCE_SHA256'}\n",
        (58, 1143),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_halfwave_so3_qp.py'\n",
        (1144, 1287),
        "    return dict(schema='actual-fixed-fejer-halfwave-observed-envelope-SO3-readout-v1',\n",
        (1288, 1423),
    )).encode()
    assert len(src) == 99816
    assert hashlib.sha256(src).hexdigest() == 'be9bb58fa612fc25ab01458a2d6e21e0fa10c7573dad37e65effb845c6e29e92'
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
