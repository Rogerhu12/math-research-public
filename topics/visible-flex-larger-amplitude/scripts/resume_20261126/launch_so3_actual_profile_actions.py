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
        '"""Prepare or execute the complete fixed-deep SO3 QP, with explicit CPU runtime.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual parent and all history are bound by the driver.\n',
        (7, 9),
        (10, 20),
        "DRIVER_SHA = '7e9095b3a765f064baae9a36e9593667d5c469686232b6095065e0c3cf22c55b'\n",
        (21, 35),
        "    for name in ('repo', 'parent-bundle', 'parent-report', 'carrier', 'node-report', 'scalar-input', 'outdir'):\n",
        (39, 41),
        (48, 50),
        "    p.add_argument('--eta-start-node', type=int, required=True)\n",
        (50, 86),
        "    p.add_argument('--scalar-admission-seconds', type=float, default=300.)\n",
        "    p.add_argument('--scalar-integral-tolerance', default='1e-18')\n",
        "    p.add_argument('--scalar-tail-cutoff', default='1/8')\n",
        (119, 122),
        (146, 148),
        (170, 173),
        '            or not 1 <= a.torch_threads <= 4 or a.angles%4 or a.angles < 2048\n',
        (174, 182),
        "    for name in ('repo', 'parent_bundle', 'parent_report', 'carrier', 'node_report',\n",
        "                 'scalar_input', 'outdir', 'restart_checkpoint', 'restart_report'):\n",
        (186, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_so3_actual_profile_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 268),
        '    inputs = [args.parent_bundle, args.parent_report, args.carrier, args.node_report,\n',
        '        args.scalar_input, *args.manifest]\n',
        (276, 278),
        (284, 292),
        "    record = dict(schema='public-actions-actual-fixed-parent-closed-SO3-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_final_Fs_claimed=False,\n',
        (337, 345),
        '    actual = subprocess.run(command, env=env, cwd=args.repo, check=False)\n',
        '    if actual.returncode:\n',
        '        raise SystemExit(actual.returncode)\n',
        (346, 350),
    )).encode()
    assert len(src) == 9640
    assert hashlib.sha256(src).hexdigest() == 'b5342ef4558d1e4da58618e308e5382eee50f9e4fab2a9dd95dc1acea8c8d826'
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
