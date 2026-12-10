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
        '"""Prepare or execute the complete R696 angular-unit QP with the pinned CPU runtime.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 9),
        (10, 20),
        "DRIVER_SHA = '7b7cc0c9b27a0339debab0319c6854323dfc6c21f3e92c64946cbffc70824c7d'\n",
        (21, 35),
        (38, 41),
        (48, 54),
        "    p.add_argument('--angular-cells', type=int, default=128)\n",
        "    p.add_argument('--angular-integration-order', type=int, default=8)\n",
        "    p.add_argument('--field-stage-block', type=int, default=16)\n",
        "    p.add_argument('--initial-height', type=float)\n",
        (54, 56),
        "    p.add_argument('--norm-kind', choices=('jet-sum',), default='jet-sum')\n",
        (57, 87),
        (119, 122),
        (146, 148),
        '    if a.restart_checkpoint is not None and a.initial_height is not None:\n',
        "        raise ValueError('An initial-height override defines a new seed, not a continuation checkpoint')\n",
        (170, 173),
        '            or a.angular_cells < 1 or a.angular_integration_order < 4\n',
        '            or a.field_stage_block < 1 or a.integration_order < 4\n',
        '            or (a.initial_height is not None and not math.isfinite(a.initial_height))\n',
        (173, 183),
        "                 'scalar_input', 'outdir', 'restart_checkpoint', 'restart_report'):\n",
        (186, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_angular_unit_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 278),
        (284, 292),
        "    record = dict(schema='public-actions-complete-R696-angular-unit-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        exact_V_is_Fphi_over_a_rho0=True,\n',
        '        working_angular_Gram_replaced_by_zero=False,\n',
        '        complete_center_and_height_derivatives=True,\n',
        (337, 350),
    )).encode()
    assert len(src) == 10138
    assert hashlib.sha256(src).hexdigest() == '365409de518385acbebfbc3cf1d6cacd14de178e37b683e364324393fdaa718d'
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
