#!/usr/bin/env python3
"""Historical command tool. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone source
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('launch_frequency_refined_material_envelope_so3_actions.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Prepare the complete R715 centred R711 normal-plane SO3 QP.\n',
        (2, 3),
        'Pure argv preparation does not evaluate a field. All scientific execution\n',
        'remains public Actions. The exact reference source, original point, complete\n',
        'history and all numerical/geometry budgets stay explicitly bound.\n',
        (7, 20),
        "DRIVER_SHA = '1d1530c3a613d5b0721470139bce338ba950eaf561f51f921b562fb774cbedb2'\n",
        (21, 35),
        (38, 43),
        (45, 201),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_reference_centred_stage_cached_material_envelope_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 270),
        (272, 292),
        "    record = dict(schema='public-actions-complete-R711-stage-matrix-envelope-transfer-SO3-command-v1',\n",
        (293, 301),
        (308, 350),
    )).encode()
    assert len(src) == 19566
    assert hashlib.sha256(src).hexdigest() == '0625733b252205e20e98c53b372bfaf27fdae5cd421c6b38551a9d538d1025e5'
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
