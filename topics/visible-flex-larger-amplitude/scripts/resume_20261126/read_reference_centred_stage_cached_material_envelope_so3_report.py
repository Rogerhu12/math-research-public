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
        "DRIVER_SHA = '1d1530c3a613d5b0721470139bce338ba950eaf561f51f921b562fb774cbedb2'\n",
        "REPORT_SCHEMA = 'complete-R711-reference-centred-stage-matrix-reuse-material-envelope-fixed-normal-plane-SO3-QP-v1'\n",
        (22, 24),
        "OPERATOR_SCHEMA = 'complete-R711-reference-centred-C1-stage-matrix-reuse-SO3-fixed-normal-plane-six-control-layer-v1'\n",
        (25, 276),
        (324, 343),
        (350, 357),
        "    relative, expected_source = load_pins(driver)['envelope_memory']\n",
        (364, 365),
        "    if sha(path) != expected_source or roles.get('envelope_memory') != expected_source:\n",
        (366, 1127),
        (1162, 1164),
        "    driver = topic/'scripts/resume_20261126/fullclosed_reference_centred_stage_cached_material_envelope_so3_qp.py'\n",
        (1165, 1181),
        (1182, 1184),
        (1185, 1306),
        "    return dict(schema='actual-complete-R711-reference-centred-stage-matrix-reuse-material-envelope-normal-plane-SO3-scalar-readout-v1',\n",
        (1307, 1318),
        (1320, 1321),
        (1322, 1430),
    )).encode()
    assert len(src) == 91395
    assert hashlib.sha256(src).hexdigest() == '954721008b83c8550b4e0016cf0ec5351e46572dcccccca96f20b180f3cb5f0b'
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
