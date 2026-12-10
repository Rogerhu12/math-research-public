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
        '"""Prepare or execute the complete independent zero-closure SO3 QP, with explicit CPU runtime.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 20),
        "DRIVER_SHA = 'b4d71ade8082d99dfef6eefc0e26aed83eeda507aa2e9656864bf2c596977d4b'\n",
        (21, 35),
        (38, 41),
        (48, 87),
        (96, 104),
        "    p.add_argument('--endpoint-root-branch-radius', type=float, default=.5)\n",
        (109, 111),
        (119, 122),
        (146, 160),
        '    if (a.endpoint_root_iterations < 1 or a.endpoint_root_backtracks < 1\n',
        (166, 168),
        '                a.endpoint_root_tolerance, a.endpoint_root_branch_radius))):\n',
        (169, 184),
        "                 'seed_so3_checkpoint', 'seed_so3_report'):\n",
        (186, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_zero_closure_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 280),
        (284, 292),
        "    record = dict(schema='public-actions-complete-independent-zero-closure-SO3-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 328),
        (336, 350),
    )).encode()
    assert len(src) == 11595
    assert hashlib.sha256(src).hexdigest() == '27414140270a0fb1a9533a21a0bd28a46988c55aecd9952c38e7c05512b64166'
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
