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
        "DRIVER_SHA = '9649ed99b614c468258646145948d7c06feb356c72806c73727728ea498ed88e'\n",
        (21, 35),
        (38, 41),
        (48, 87),
        (96, 104),
        "    p.add_argument('--endpoint-root-branch-radius', type=float, default=.5)\n",
        "    p.add_argument('--endpoint-continuation-initial-step', type=float, default=.25)\n",
        "    p.add_argument('--endpoint-continuation-minimum-step', type=float, default=1./65536)\n",
        "    p.add_argument('--endpoint-continuation-growth', type=float, default=1.5)\n",
        "    p.add_argument('--endpoint-continuation-shrink', type=float, default=.5)\n",
        "    p.add_argument('--endpoint-continuation-stage-attempts', type=int, default=64)\n",
        "    p.add_argument('--endpoint-continuation-predictor', type=int, choices=(0,1), default=1)\n",
        (109, 118),
        (119, 122),
        (137, 160),
        '    if (a.endpoint_root_iterations < 1 or a.endpoint_root_backtracks < 1\n',
        (166, 168),
        '                a.endpoint_root_tolerance, a.endpoint_root_branch_radius))):\n',
        (169, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_zero_moment_continuation_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 292),
        "    record = dict(schema='public-actions-complete-frozen-Q-endpoint-continuation-SO3-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 328),
        (336, 350),
    )).encode()
    assert len(src) == 13641
    assert hashlib.sha256(src).hexdigest() == 'e57eb3d7f85a0abb44fb75ea56e918a9cd254025a718936bc163b82131f774d9'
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
