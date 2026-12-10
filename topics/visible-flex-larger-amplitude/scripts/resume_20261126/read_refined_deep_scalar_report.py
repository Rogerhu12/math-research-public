#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_refined_deep_scalar_report_soc_parent.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 10),
        (12, 17),
        "SCHEMA = 'complete-refined-fixed-deep-scalar-with-held-amplitude-budgets-v1'\n",
        "EXPECTED = {'driver': ('fullclosed_refined_deep_scalar_amplitude_qp.py', '1745cfae02b7ad0335577a340cfee52f179e1f27508c8d20ef1487abec00f154'), 'amplitude_rows': ('held_amplitude_inequalities_v2.py', 'd494f92a3d212c40c8b602588c8cfe74f01ff332f116992ffca6469b3978ad8e'), 'amplitude_screen': ('held_amplitude_screen_v2.py', 'e6be35e97702e4185f29fb8f9b7c326fd62083cb4027880956aacdf8b0ba296f'), 'scalar_coarse': ('deep_scalar_coarse_moments.py', 'dcfa30b688104b27efeddfbe6921af25ba33ba6202be43f815d5b8d8bfc69395'), 'exact_tail': ('deep_valley_reference_factory.py', '4ae012fbc0ccd58ae093069e0229ee8b72db9ef8d7d153565ef4507dc67db2d1'), 'deep_scalar': ('deep_valley_tail_input.py', 'e091f67566ef6a380758a3aac5d79d9b41e4bffcc9a9860e66eaaa9b314257c2'), 'qp': ('fullspace_feasible_active_pcg_v5.py', '76b27520a433d85a52c3037ed5d519860b1002b0fb137378c855dad2993855e8')}\n",
        (19, 111),
        "    summary = dict(schema='complete-refined-fixed-deep-scalar-amplitude-actual-summary-v1', reader_source_sha256=sha(__file__), report_sha256=sha(a.report), actual_solver_source_commit=r['source_commit'], actual_github_run_id=r.get('github_run_id'), reader_source_commit=subprocess.check_output(['git', '-C', str(a.repo), 'rev-parse', 'HEAD'], text=True).strip(), complete_source_binding=binding, actual_parent_bundle_sha256=r['bundle_sha256'], actual_final_bundle_sha256=r['final_bundle_sha256'], fixed_scalar_metric_identity_sha256=identity, fixed_scalar_target=r['fixed_scalar_metric'], actual_current_model_identity_sha256=r['exact_tail_context']['model_identity_sha256'], actual_M=r['M'], actual_N=r['N'], actual_J=r['J'], original_free_variables=r['original_variables'], all_full_rows=r['all_full_rows'], selected_scalar_objective_key=objective, initial_metric=initial, final_metric=final, actual_same_measure_Phi_change=final['phi'] - initial['phi'], actual_same_measure_centered_Phi_change=final['centered_phi'] - initial['centered_phi'] if final['centered_phi'] is not None and initial['centered_phi'] is not None else None, amplitude_budgets=r['amplitude_design_constraints']['budgets'], initial_amplitude=amplitude(r['initial_amplitude_filter']), final_amplitude=amplitude(r['final_amplitude_filter']), final_necessary_curvature_filter=r['final_curvature_filter'], directions=direction_records, actual_direction_count=r['actual_direction_count'], actual_accepted_direction_count=r['actual_accepted_direction_count'], actual_final_damping=r['final_damping'], final_permanent_counts=r['final_permanent_position_counts'], process_peak_rss_KiB=r['process_peak_rss_KiB'], actual_stop_before_linear=r.get('stopped_before_linear_iteration'), final_metric_frozen=True, moving_mean_projection=False, all_metric_mean_constraints_retained=True, explicit_fixed_target_stopping_threshold=r['explicit_fixed_target_stopping_threshold'], zero_direction_exit=len(r['directions'])==0, actual_maximum_gram_change=final['max_relative_gram']-initial['max_relative_gram'], stopping_threshold_is_not_README_original_solver_floor=True, fixed_g_refinement_convergence_claimed=False, continuous_amplitude_certified=False, reach_certified=False, topic_completion_claimed=False)\n",
        (112, 117),
        '    allowed_parents={\n',
        "        'complete-fixed-deep-scalar-with-held-amplitude-budgets-v1':\n",
        "            'd3c35492a9cef5b4b005829f0ce502d8a377195541b64893f4ab063f0676ba95',\n",
        "        SCHEMA:EXPECTED['driver'][1]}\n",
        (127, 128),
        "            or allowed_parents.get(parent.get('schema'))!=parent.get('source_sha256')\n",
        (128, 160),
        '    summary.update(actual_parent_comparison_report_sha256=sha(parent_path),\n',
        (161, 178),
    )).encode()
    assert len(src) == 15906
    assert hashlib.sha256(src).hexdigest() == 'c0e3f6569e8a26668ea10183e2b8cb6873210c732f2f57905bb13d05dbf2b583'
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
