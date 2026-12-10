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
        '"""Complete added-gamma nine-KKT QP from one explicit fresh H word.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 20),
        "DRIVER_SHA = '8f37529deaa8e07d4561e00371b39b82cb641a4e52e0790d41555b2ae9e320a9'\n",
        (21, 33),
        'def finite_initial_height(literal):\n',
        '    """One canonical finite binary64 word, used only as a fresh free-height seed."""\n',
        '    if not isinstance(literal, str):\n',
        "        raise ValueError('Declare the exact canonical initial-height hex word')\n",
        '    value = float.fromhex(literal)\n',
        '    if not math.isfinite(value) or value.hex() != literal:\n',
        "        raise ValueError('The initial height must be one canonical finite float.hex word')\n",
        '    return value\n',
        '\n',
        '\n',
        (33, 35),
        (38, 41),
        "    p.add_argument('--initial-height-hex', required=True)\n",
        (48, 87),
        (96, 104),
        "    p.add_argument('--endpoint-kkt-tolerance', type=float, default=2.e-12)\n",
        (104, 105),
        "    p.add_argument('--endpoint-multiplier-radius', type=float, default=64.)\n",
        (106, 109),
        "    p.add_argument('--endpoint-continuation-initial-step', type=float, default=.25)\n",
        "    p.add_argument('--endpoint-continuation-minimum-step', type=float, default=1./65536)\n",
        "    p.add_argument('--endpoint-continuation-growth', type=float, default=1.5)\n",
        "    p.add_argument('--endpoint-continuation-shrink', type=float, default=.5)\n",
        "    p.add_argument('--endpoint-continuation-stage-attempts', type=int, default=64)\n",
        "    p.add_argument('--endpoint-continuation-predictor', type=int, choices=(0,1), default=1)\n",
        (109, 118),
        "    p.add_argument('--moment-input-binding', choices=('same-reference', 'new-reference'), default='same-reference')\n",
        (119, 122),
        '    finite_initial_height(a.initial_height_hex)\n',
        "    if any(getattr(a, key) is not None for key in ('restart_checkpoint', 'restart_report',\n",
        "            'seed_so3_checkpoint', 'seed_so3_report')):\n",
        "        raise ValueError('This explicit-height source accepts only a fresh validated original reference initial point')\n",
        "    if a.moment_input_binding == 'new-reference' and a.moment_trace_report is not None:\n",
        (136, 165),
        '    if (a.endpoint_root_iterations < 1 or a.endpoint_root_backtracks < 1\n',
        (166, 168),
        '                a.endpoint_root_tolerance, a.endpoint_kkt_tolerance,\n',
        '                a.endpoint_control_radius, a.endpoint_multiplier_radius))):\n',
        (169, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_zero_gamma_kkt_height_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 292),
        "    record = dict(schema='public-actions-complete-added-gamma-nine-KKT-explicit-height-SO3-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 328),
        '        implicit_control_dimension=6, KKT_dimension=9, complete_second_angular_implicit_dimension=27,\n',
        '        explicit_initial_height_binary64_hex=args.initial_height_hex,\n',
        '        original_reference_and_Q_binding_precedes_height_change=True,\n',
        '        only_initial_H_changed=True, fresh_reference_seed_only=True,\n',
        '        full_multiplier_and_constraint_Hessian_chain_retained=True,\n',
        (336, 350),
    )).encode()
    assert len(src) == 15993
    assert hashlib.sha256(src).hexdigest() == 'da41136c61e333cf4835e7209565b5502deac8d2a6bcc91d6cc4a863c2228953'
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
