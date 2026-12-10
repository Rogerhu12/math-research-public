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
        '"""Prepare the complete fixed-common-normal-plane six-control SO3 QP.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 20),
        "DRIVER_SHA = '68a6e483a4916d72411d08647622a1e539b26f9eca3c1449b4e7399bec17dd38'\n",
        (21, 35),
        (38, 41),
        (48, 87),
        (96, 118),
        "    p.add_argument('--moment-input-binding', choices=('same-reference', 'new-reference'), default='same-reference')\n",
        (119, 122),
        "    if a.moment_input_binding == 'new-reference' and a.moment_trace_report is not None:\n",
        (136, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_zero_normal_lift_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 292),
        "    record = dict(schema='public-actions-complete-fixed-normal-plane-SO3-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 350),
    )).encode()
    assert len(src) == 14803
    assert hashlib.sha256(src).hexdigest() == 'c5f139bac6ecb50aa4b31de0aa8f5da4f2feafc2b26bc821826fc31a0c6f5c46'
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
