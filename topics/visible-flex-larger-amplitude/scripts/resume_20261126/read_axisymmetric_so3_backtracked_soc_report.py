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
        '"""Bind the actual complete direct SO3 backtracked-anchor and all-row SOC report.\n',
        (5, 6),
        'Only stdlib JSON/source/byte attribution is performed. No F/J or scientific\n',
        'arrays are recomputed. Common-slack values and real nonlinear violations\n',
        'remain separate. An incomplete or failed actual budget is never promoted\n',
        'to a complete direction, a feasible field, or fixed-g refinement success.\n',
        (9, 19),
        '\n',
        "DRIVER_SHA = '450a4341ba425544ccb641094e242bb332563835c567af4062a62e278a6647a6'\n",
        "HELPER_SHA = '02875e4a150644f8addb6073b346e2de3b0f3cf50498e9cf6efe8fe0333d7c97'\n",
        "DERIVER_SHA = '72079e54639a6fd38f64eb42065eb461f326756a05b497fc29b14ba84bf23e5a'\n",
        "REPORT_SCHEMA = 'complete-independent-axisymmetric-fixed-deep-so3-backtracked-separation-SOC-v1'\n",
        (30, 343),
        'def direction(value, profile, *, model, norm_identity, variables, soc_policy):\n',
        (600, 635),
        "                or quadratic['original_rows'] != rows['selected_rows']):\n",
        (641, 680),
        (682, 692),
        (694, 866),
        'def read_report(repo, report_path, *, verify_final_bundle=False):\n',
        (937, 938),
        "    driver = topic/'scripts/resume_20261126/fullclosed_axisymmetric_so3_backtracked_soc.py'\n",
        "    deriver_path = topic/'scripts/resume_20261126/derive_axisymmetric_so3_backtracked_soc.py'\n",
        (940, 941),
        "        raise ValueError('Bind the complete pure full-body source deriver')\n",
        "    spec = importlib.util.spec_from_file_location('_actual_SO3_complete_source_deriver', deriver_path)\n",
        (943, 955),
        (962, 964),
        "    reference = model['complete_axisymmetric_reference_model']\n",
        "    profile = reference['fixed_scalar_metric_identity_sha256']\n",
        (964, 965),
        "            or model['initial_reference_bundle_sha256'] != report['bundle_sha256']\n",
        "            or canonical(reference) != model['initial_reference_model_identity_sha256']\n",
        "            or canonical(reference['fixed_scalar_profile_definition']) != profile\n",
        "            or fixed['exact_profile_definition'] != reference['fixed_scalar_profile_definition']\n",
        "            or report['independent_reference_binding']['reference_model_identity_sha256'] != canonical(reference)\n",
        "            or report['independent_reference_binding']['fixed_scalar_metric_identity_sha256'] != profile\n",
        "            or reference['source_sha256'] != report['source_sha256_by_role']['reference']\n",
        "            or fixed['identity_sha256'] != profile\n",
        "            or canonical(fixed['exact_profile_definition']) != profile\n",
        (968, 971),
        "            or model['fixed_scalar_metric_identity_sha256'] != profile\n",
        (972, 978),
        "    initial, final = statistic(report.get('initial'),profile), statistic(report.get('final_statistics'),profile)\n",
        (979, 983),
        (989, 1006),
        '        soc_policy=soc_policy)\n',
        "    metrics = [direction(value,profile,**arguments) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value,profile,**arguments) for value in report.get('restoration_directions', [])]\n",
        (1009, 1021),
        (1022, 1023),
        "    return dict(schema='actual-complete-independent-axisymmetric-SO3-backtracked-SOC-scalar-readout-v1',\n",
        (1024, 1025),
        (1032, 1038),
        "        initial_reference_bundle_sha256=report['bundle_sha256'],\n",
        (1039, 1040),
        '        fixed_scalar_metric_identity_sha256=profile,\n',
        "        independent_reference_binding=report['independent_reference_binding'],\n",
        (1042, 1057),
        (1061, 1064),
        "        maximum_requested_reference_norm_deviation=metadata.get('maximum_requested_reference_norm_deviation'),\n",
        (1065, 1086),
        (1087, 1088),
        '    result = read_report(a.repo, a.report, verify_final_bundle=a.verify_final_bundle)\n',
        (1090, 1099),
    )).encode()
    assert len(src) == 49044
    assert hashlib.sha256(src).hexdigest() == 'b706d6193f95b61b6282a57719401e379545649656fbe6ddf9560c938a4edf31'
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
