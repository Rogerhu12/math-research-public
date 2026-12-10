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
        "DRIVER_SHA = '75910e4b693c02979d1920ed0db43f78f9b7f106314263e6e1aef4ec9d217df6'\n",
        (21, 35),
        (38, 42),
        (47, 50),
        "    p.add_argument('--material-envelope-seed-report',type=Path)\n",
        "    p.add_argument('--material-envelope-seed-checkpoint',type=Path)\n",
        "    p.add_argument('--material-envelope-parent-report',type=Path,action='append',default=[])\n",
        "    p.add_argument('--independent-reference-start',action='store_true')\n",
        "    p.add_argument('--angles', type=int, default=4096)\n",
        (51, 173),
        '            or not 1 <= a.torch_threads <= 4 or a.angles != 4096 or a.panels < 1\n',
        (174, 192),
        '    if a.seed_so3_report is not None or a.seed_so3_checkpoint is not None:\n',
        "        raise ValueError('This N-only entry uses a complete cc0a parent, its own restart, or explicit reference start')\n",
        '    if bool(a.material_envelope_seed_report)!=bool(a.material_envelope_seed_checkpoint):\n',
        "        raise ValueError('A complete original parent needs both its report and all thirteen checkpoint members')\n",
        '    choices=int(a.restart_checkpoint is not None)+int(a.material_envelope_seed_report is not None)+int(a.independent_reference_start)\n',
        '    if choices!=1 or a.normal_stages!=32 or a.integration_order!=8:\n',
        "        raise ValueError('Choose one actual origin and retain the complete original 32 stages and eight radial Gauss nodes')\n",
        "    for name in ('material_envelope_seed_report','material_envelope_seed_checkpoint'):\n",
        '        if getattr(a,name) is not None:\n',
        '            setattr(a,name,getattr(a,name).resolve())\n',
        '    a.material_envelope_parent_report=[v.resolve() for v in a.material_envelope_parent_report]\n',
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_angular_refined_material_envelope_so3_qp.py'\n",
        (233, 238),
        '        if isinstance(value,bool):\n',
        '            if value:\n',
        '                command.append(flag)\n',
        (240, 269),
        '        args.scalar_input, *args.manifest]\n',
        '    if args.material_envelope_binding is not None:\n',
        '        inputs.append(args.material_envelope_binding)\n',
        '    inputs.extend(args.material_envelope_parent_report)\n',
        (272, 274),
        (276, 292),
        "    record = dict(schema='public-actions-complete-R711-reference-centred-normal-plane-SO3-command-v1',\n",
        (293, 301),
        (308, 316),
        (320, 350),
    )).encode()
    assert len(src) == 19638
    assert hashlib.sha256(src).hexdigest() == '6c2c10bad7020dd664b6bf872dfc9994ad0dae227fc191bdd75abdcabeaf969b'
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
