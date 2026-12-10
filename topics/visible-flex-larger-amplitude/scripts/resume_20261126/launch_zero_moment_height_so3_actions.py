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
        '"""Prepare or execute the complete optional-initial-height frozen moment-Q zero SO3 QP.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 20),
        "DRIVER_SHA = '34c9273aad6ccc3299c8b64ac250a37b3ae758eec34945ef00a4b14a3acaf1b3'\n",
        (21, 33),
        'def finite_initial_height(literal):\n',
        '    """Parse one explicit finite binary64 seed word; no feasibility is asserted."""\n',
        '    if not isinstance(literal, str) or not literal.strip():\n',
        "        raise ValueError('Declare a nonempty explicit initial-height literal')\n",
        '    stripped = literal.strip()\n',
        "    value = (float.fromhex(stripped) if stripped.lower().lstrip('+-').startswith('0x')\n",
        '             else float(stripped))\n',
        '    if not math.isfinite(value):\n',
        "        raise ValueError('The explicit initial height must be finite')\n",
        '    return value\n',
        '\n',
        '\n',
        (33, 35),
        (38, 41),
        (48, 87),
        (96, 104),
        "    p.add_argument('--endpoint-root-branch-radius', type=float, default=.5)\n",
        (109, 111),
        "    p.add_argument('--initial-height',\n",
        "        help='Explicit finite binary64 H for a NEW reference initial point; incompatible with restart and base seed')\n",
        (111, 118),
        (119, 122),
        (137, 153),
        '    if a.initial_height is not None:\n',
        '        finite_initial_height(a.initial_height)\n',
        '        if a.restart_checkpoint is not None or a.seed_so3_checkpoint is not None:\n',
        "            raise ValueError('An explicit initial height is only for a new reference seed, never a restart or direct-base checkpoint')\n",
        (153, 160),
        '    if (a.endpoint_root_iterations < 1 or a.endpoint_root_backtracks < 1\n',
        (166, 168),
        '                a.endpoint_root_tolerance, a.endpoint_root_branch_radius))):\n',
        (169, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_zero_moment_height_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 292),
        "    record = dict(schema='public-actions-complete-independent-frozen-moment-Q-zero-SO3-explicit-height-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 328),
        (336, 338),
        '        explicit_initial_height_literal=args.initial_height,\n',
        '        explicit_initial_height_binary64_hex=(None if args.initial_height is None\n',
        '            else finite_initial_height(args.initial_height).hex()),\n',
        '        initial_height_changes_reference_or_target=False,\n',
        '        no_initial_height_selected_by_launcher=True,\n',
        (338, 350),
    )).encode()
    assert len(src) == 14459
    assert hashlib.sha256(src).hexdigest() == 'c1d3e0e5da47d3edef42124a8020cba705e99ac4b522c758ee195e8d575a58bd'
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
