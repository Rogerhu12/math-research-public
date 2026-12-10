#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_so3_cached_current_pcg_soc_report_v2.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Bind the complete actual-parent SO3 interior-restoration report.\n',
        (5, 6),
        'Only stdlib JSON/source/byte attribution is performed. No F/J or scientific\n',
        'arrays are recomputed. Common-slack values and real nonlinear violations\n',
        'remain separate. An incomplete or failed actual budget is never promoted\n',
        'to a complete direction, a feasible field, or fixed-g refinement success.\n',
        (9, 19),
        '\n',
        "DRIVER_SHA = '0f542de9ab1f91f5ca27a0efe315b0ee96beddd3e3972ba12fbc5140221623a6'\n",
        "REPORT_SCHEMA = 'complete-actual-fixed-deep-parent-closed-so3-interior-restore-QP-v1'\n",
        (30, 54),
        'def statistic(value, fixed_profile):\n',
        (55, 57),
        "    if value.get('fixed_scalar_metric_identity_sha256') != fixed_profile:\n",
        (58, 79),
        (82, 101),
        'def direction(value, fixed_profile, restoration_interior_margin):\n',
        (600, 604),
        (605, 606),
        "            or rows['original_prefix_rows']+rows['appended_amplitude_rows'] != rows['selected_rows']\n",
        "            or len(rows['rows']) != rows['selected_rows']):\n",
        "        raise ValueError('A full selected geometry/amplitude prefix was dropped or miscounted')\n",
        "    if phase == 'restoration':\n",
        (626, 627),
        "        if (quadratic.get('all_original_rows_retained') is not True\n",
        (634, 641),
        "            raise ValueError('Do not drop any typed row or interpret slack as physical feasibility')\n",
        (646, 649),
        (652, 654),
        (655, 662),
        "        amplitude_rows=rows['appended_amplitude_rows'], total_rows=rows['selected_rows'],\n",
        "        row_cache_bytes=rows['row_cache_bytes'],\n",
        (665, 666),
        (669, 673),
        "        starting_statistics=statistic(value['starting_statistics'], fixed_profile),\n",
        "        starting_geometry=geometric(value['starting_geometry']),\n",
        "        accepted_statistics=statistic(value.get('accepted_statistics'), fixed_profile),\n",
        "        accepted_geometry=geometric(value.get('accepted_geometry')),\n",
        (676, 679),
        '        common_slack_is_true_feasibility=False,\n',
        (680, 682),
        "        trial_count=len(value['trials']))\n",
        (695, 697),
        '    trials = []\n',
        (698, 699),
        "        if trial.get('statistics') is not None:\n",
        "            statistic(trial['statistics'], fixed_profile)\n",
        "        if trial.get('accepted') and trial.get('full_true_geometry_read') is not True:\n",
        "            raise ValueError('No numerical trial may be accepted without its complete true-field geometry')\n",
        "        if phase == 'metric' and trial.get('accepted') and (\n",
        "                trial.get('actual_Phi_descent') is not True\n",
        "                or not geometric(trial.get('full_geometry'))['true_finite_geometry_feasible']):\n",
        "            raise ValueError('A metric direction must have actual same-objective descent and true geometry')\n",
        "        if phase == 'restoration' and trial.get('accepted') and not (\n",
        "                isinstance(trial.get('actual_positive_physical_g'), (int, float))\n",
        "                and trial['actual_positive_physical_g'] < value['old_actual_maximum_positive_physical_g']):\n",
        "            raise ValueError('A restored trial needs real physical violation decrease, independently of tau')\n",
        "        trials.append(dict(index=trial['index'], alpha=trial['alpha'], accepted=trial['accepted'],\n",
        "            actual_Phi_descent=trial.get('actual_Phi_descent'),\n",
        "            actual_positive_physical_g=trial.get('actual_positive_physical_g'),\n",
        "            full_true_geometry_read=trial.get('full_true_geometry_read'),\n",
        "            true_finite_geometry_feasible=trial.get('physically_feasible'),\n",
        "            actual_seconds=trial.get('actual_seconds'), actual_read_error=trial.get('actual_read_error')))\n",
        "    result['trials'] = trials\n",
        (863, 866),
        'def read_report(repo, report_path, *, verify_final_bundle=False):\n',
        (937, 938),
        "    driver = topic/'scripts/resume_20261126/fullclosed_so3_actual_profile_interior_restore_qp.py'\n",
        (947, 988),
        "    metrics = [direction(value, fixed_profile, margin) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value, fixed_profile, margin) for value in report.get('restoration_directions', [])]\n",
        (1009, 1021),
        (1022, 1023),
        "    return dict(schema='actual-complete-actual-fixed-parent-interior-restore-SO3-scalar-readout-v1',\n",
        (1033, 1049),
        (1055, 1057),
        '        restoration_interior_margin=margin,\n',
        (1060, 1086),
        (1087, 1088),
        '    result = read_report(a.repo, a.report, verify_final_bundle=a.verify_final_bundle)\n',
        (1090, 1099),
    )).encode()
    assert len(src) == 17301
    assert hashlib.sha256(src).hexdigest() == '1e2071b2b0dfa4d25f73678450321f67fd47257d045a09179afae32fb3bfc362'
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
