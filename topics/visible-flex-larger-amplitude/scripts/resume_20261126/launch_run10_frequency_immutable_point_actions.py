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
        "DRIVER_SHA = '1ea2b362cb714a37daa44d8eec9a67eba355b9cb555f07fb465c1cb056f794bb'\n",
        (21, 35),
        (38, 45),
        "    p.add_argument('--pending-parallel-envelope-source', action='append', default=[])\n",
        (45, 51),
        "    p.add_argument('--current-modes', type=int, default=320)\n",
        (51, 211),
        '    pending_sources={}\n',
        '    for value in a.pending_parallel_envelope_source:\n',
        "        parts=value.split('=')\n",
        '        if (len(parts)!=2 or parts[0] in pending_sources or len(parts[1])!=64\n',
        "                or any(c not in '0123456789abcdef' for c in parts[1])):\n",
        "            raise ValueError('Use one complete explicit driver digest per pending run')\n",
        '        pending_sources[parts[0]]=parts[1]\n',
        '    if set(pending_sources)!=set(a.pending_parallel_envelope_run):\n',
        "        raise ValueError('Every pending peer requires its exact run-to-source declaration')\n",
        '    if (a.material_envelope_binding is None or a.normal_stages!=32 or a.integration_order!=8\n',
        '            or a.current_modes!=320 or a.angles!=2048):\n',
        "        raise ValueError('M-only inclusion retains the complete actual target, all 32 stages, N2048 and eight radial Gauss nodes')\n",
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_run10_frequency_immutable_point_so3_qp.py'\n",
        (233, 270),
        (272, 292),
        "    record = dict(schema='public-actions-complete-run10-detached-closure-values-SO3-command-v1',\n",
        (293, 301),
        '        fixed_supported_unit_seed=True,reference_M=160,current_M=args.current_modes,\n',
        '        every_original_free_word_retained_with_correct_three_block_zero_inclusion=True,\n',
        '        original_reference_M160_chart_and_N2048_radial_observer_retained=True,\n',
        (309, 317),
        '        complete_same_chain_detached_closure_values_declared=True,\n',
        "        closure_value_source_sha256=records['closure_values']['sha256'],\n",
        '        all_original_stage_final_and_endpoint_closure_integrals_retained=True,\n',
        '        active_parameter_J_and_transpose_use_original_closure=True,\n',
        "        mutable_scalar_progress_path=str(args.outdir/'actual-normal-evaluation-progress.json'),\n",
        '        progress_observer_does_not_evaluate_scientific_values=True,\n',
        '        selected_local_J3_and_all_stage_equations_retained=True,\n',
        (318, 350),
    )).encode()
    assert len(src) == 22348
    assert hashlib.sha256(src).hexdigest() == '6894d7d1b057d13daa8d38d82522bfb8e36626b0372d64c067290fdbfdb3b326'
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
