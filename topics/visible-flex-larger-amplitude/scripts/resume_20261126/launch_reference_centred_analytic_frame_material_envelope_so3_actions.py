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
        "DRIVER_SHA = '55af1d0feadeec46aab81ce72c027fdc25a60bf17fa92a5ee1d02aa358821a06'\n",
        (21, 35),
        (38, 45),
        "    p.add_argument('--pending-parallel-envelope-source', action='append', default=[])\n",
        (45, 211),
        '    pending_sources={}\n',
        '    for value in a.pending_parallel_envelope_source:\n',
        "        parts=value.split('=')\n",
        '        if (len(parts)!=2 or parts[0] in pending_sources or len(parts[1])!=64\n',
        "                or any(c not in '0123456789abcdef' for c in parts[1])):\n",
        "            raise ValueError('Use one complete explicit driver digest per pending run')\n",
        '        pending_sources[parts[0]]=parts[1]\n',
        '    if set(pending_sources)!=set(a.pending_parallel_envelope_run):\n',
        "        raise ValueError('Every pending peer requires its exact run-to-source declaration')\n",
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_reference_centred_analytic_frame_material_envelope_so3_qp.py'\n",
        (233, 270),
        (272, 292),
        "    record = dict(schema='public-actions-complete-R711-stage-matrix-envelope-transfer-SO3-command-v1',\n",
        (293, 301),
        (308, 317),
        '        selected_local_J3_and_all_stage_equations_retained=True,\n',
        (318, 350),
    )).encode()
    assert len(src) == 21369
    assert hashlib.sha256(src).hexdigest() == 'f429905e37a4dcb41a1cb6a70afb6d55c41ae9553b39ffe4fdfc3c8f753926cb'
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
