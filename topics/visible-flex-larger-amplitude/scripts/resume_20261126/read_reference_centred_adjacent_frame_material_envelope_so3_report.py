#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_reference_centred_independent_chart_material_envelope_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 20),
        "DRIVER_SHA = '91c86a4fed296cda92a9ac522dace21fb7e0ab603c288226b5cc8e7c3b8f44b6'\n",
        "REPORT_SCHEMA = 'complete-R711-reference-centred-adjacent-frame-material-envelope-fixed-normal-plane-SO3-QP-v1'\n",
        (22, 1127),
        (1162, 1164),
        "    driver = topic/'scripts/resume_20261126/fullclosed_reference_centred_adjacent_frame_material_envelope_so3_qp.py'\n",
        (1165, 1184),
        (1185, 1306),
        "    return dict(schema='actual-complete-R711-reference-centred-adjacent-frame-material-envelope-normal-plane-SO3-scalar-readout-v1',\n",
        (1307, 1321),
        (1322, 1430),
    )).encode()
    assert len(src) == 95630
    assert hashlib.sha256(src).hexdigest() == 'c0cc0011498154a171e401d9874d34f060242180d341d6d2ea2b85eb963455dd'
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
