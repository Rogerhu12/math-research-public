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
        '"""Prepare or execute the complete independent axisymmetric-reference SO3 QP, with explicit CPU runtime.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 9),
        (10, 20),
        "DRIVER_SHA = '359ffc94df1b33485c2cda4de0f5662ef7bc802c588f583a023fcd5723a7872d'\n",
        (21, 35),
        (38, 41),
        (48, 67),
        "    p.add_argument('--soc-rounds', type=int, default=8)\n",
        "    p.add_argument('--soc-tau', type=float, default=0.)\n",
        "    p.add_argument('--soc-inward-fraction', type=float, default=.125)\n",
        "    p.add_argument('--soc-feasibility-tolerance', type=float, default=2.e-11)\n",
        (67, 87),
        (119, 122),
        '    if (not 1 <= a.soc_rounds <= 8 or any(not math.isfinite(v) or v < 0\n',
        '            for v in (a.soc_tau, a.soc_inward_fraction, a.soc_feasibility_tolerance))):\n',
        "        raise ValueError('Declare one-to-eight complete SOC rounds and finite nonnegative inward/readback parameters')\n",
        (146, 148),
        (170, 183),
        "                 'scalar_input', 'outdir', 'restart_checkpoint', 'restart_report'):\n",
        (186, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_axisymmetric_so3_separation_soc.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 278),
        (284, 292),
        "    record = dict(schema='public-actions-complete-independent-axisymmetric-SO3-separation-SOC-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_final_Fs_claimed=False,\n',
        (337, 350),
    )).encode()
    assert len(src) == 9996
    assert hashlib.sha256(src).hexdigest() == 'faf5f67000eb81a0bc6d26126641f10c606a879f935158222b1fce0f50525d02'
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
