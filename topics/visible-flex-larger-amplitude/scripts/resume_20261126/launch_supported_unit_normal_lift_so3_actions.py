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
        '"""Prepare the complete fixed-supported-unit-reference normal-plane SO3 QP.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual independent reference and all supplied history are bound by the driver.\n',
        (7, 20),
        "DRIVER_SHA = 'e482428ee68aefa23da5b3b5c0a6b3363f047b0457f67a9193044ef151caec35'\n",
        (21, 35),
        (38, 41),
        (48, 88),
        "    p.add_argument('--seed-profile-epsilon', default='1/10')\n",
        (89, 118),
        "    p.add_argument('--moment-input-binding', choices=('supported-unit-reference',), default='supported-unit-reference')\n",
        (119, 123),
        "        raise ValueError('The supported-unit representation adopts the complete published parameter file through its new twelve-key binder')\n",
        (124, 125),
        "        raise ValueError('A prior 7f or different-reference field cannot be relabelled as this frozen supported-unit seed; use the original full initial point or an actual same-source restart')\n",
        '    boundary, epsilon = Fraction(a.seed_boundary_total_length), Fraction(a.seed_profile_epsilon)\n',
        (127, 128),
        '            or str(epsilon) != a.seed_profile_epsilon\n',
        '            or not 0 < boundary < Fraction(7,8) or not 0 < epsilon < Fraction(1,8)\n',
        (130, 135),
        "    if a.moment_input_binding == 'supported-unit-reference' and a.moment_trace_report is not None:\n",
        (136, 188),
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_supported_unit_normal_lift_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 269),
        '        args.scalar_input, *args.manifest]\n',
        (276, 292),
        "    record = dict(schema='public-actions-complete-supported-unit-normal-plane-SO3-command-v1',\n",
        (293, 301),
        (308, 312),
        '        exact_profile_epsilon=args.seed_profile_epsilon,\n',
        (313, 316),
        (320, 322),
        '        unit_T_is_exact_final_Fs=True, numerical_unit_and_integral_errors_certified=False,\n',
        (327, 350),
    )).encode()
    assert len(src) == 17149
    assert hashlib.sha256(src).hexdigest() == 'fa468e7bbe58daa8aba0b6403b81468c7e8ed399028c19b1a2c71d47be87919b'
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
