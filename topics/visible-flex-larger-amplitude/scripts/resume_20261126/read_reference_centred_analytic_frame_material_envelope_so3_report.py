#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_run09_public_reference_analytic_frame_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 20),
        "DRIVER_SHA = '55af1d0feadeec46aab81ce72c027fdc25a60bf17fa92a5ee1d02aa358821a06'\n",
        "REPORT_SCHEMA = 'complete-R711-reference-centred-analytic-frame-independent-chart-material-envelope-fixed-normal-plane-SO3-QP-v1'\n",
        (22, 1116),
        "    driver = topic/'scripts/resume_20261126/fullclosed_reference_centred_analytic_frame_material_envelope_so3_qp.py'\n",
        (1117, 1259),
        "    return dict(schema='actual-complete-R711-reference-centred-analytic-frame-packet-envelope-SO3-scalar-readout-v1',\n",
        (1260, 1277),
        (1278, 1386),
    )).encode()
    assert len(src) == 97308
    assert hashlib.sha256(src).hexdigest() == 'a9f4f27c46c1f870c276c35613ad71a1e411ac6e2d95556415b5daee31cb6a76'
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
