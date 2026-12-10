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
        "DRIVER_SHA = '97ae6ab8a2a19a07b134efc611b442d9e9113ca0b68c0cd322a45ec175d0f8fd'\n",
        (21, 35),
        (38, 45),
        "    p.add_argument('--pending-parallel-envelope-source', action='append', default=[])\n",
        (45, 51),
        "    p.add_argument('--current-radial-factor', type=int, default=2)\n",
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
        '            or a.current_radial_factor!=2 or a.angles!=2048):\n',
        "        raise ValueError('Radial-only inclusion retains the full actual target, M160/N2048, all 32 stages and eight radial Gauss nodes')\n",
        (211, 212),
        (226, 232),
        "    driver = source/'fullclosed_fixed_fejer_radial_so3_qp.py'\n",
        (233, 270),
        (272, 292),
        "    record = dict(schema='public-actions-complete-fixed-fejer-J1845-immutable-point-SO3-command-v1',\n",
        (293, 301),
        '        fixed_supported_unit_seed=True,M=160,full_N=2048,reference_J=923,current_J=1845,\n',
        '        current_radial_factor=args.current_radial_factor,\n',
        '        all_original_radial_node_words_and_all_old_free_jet_words_retained=True,\n',
        '        every_new_shared_radial_midpoint_jet_initialized_from_complete_original_quintic=True,\n',
        '        frozen_original_reference_M160_chart_N2048_and_J923_retained=True,\n',
        '        current_radial_observer_and_norm_explicitly_refined=True,\n',
        '        full_common_parent_functional_reread_on_current_field=True,\n',
        '        new_midpoint_coefficient_rounding_errors_enclosed=False,\n',
        '        exact_field_inclusion_requires_compatible_selected_normal_branch=True,\n',
        (309, 317),
        '        selected_local_J3_and_all_stage_equations_retained=True,\n',
        (318, 320),
        "        detached_closure_value_source_sha256=records['closure_values']['sha256'],\n",
        '        all_stage_and_chain_final_equations_reread_by_original_formula=True,\n',
        '        active_J_and_transpose_bypass_closure_value_cache=True,\n',
        '        mutable_progress_file_is_not_immutable_root_evidence=True,\n',
        (320, 350),
    )).encode()
    assert len(src) == 22619
    assert hashlib.sha256(src).hexdigest() == '3671487ca17832be479ddfd83777d84f37dc33f29334cd645ea6282aaa5297da'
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
