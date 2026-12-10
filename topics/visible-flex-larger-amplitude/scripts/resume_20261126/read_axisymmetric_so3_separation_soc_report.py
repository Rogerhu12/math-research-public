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
        '"""Bind the actual complete SO3 prior-separation and all-rows SOC report.\n',
        (5, 6),
        'Only stdlib JSON/source/byte attribution is performed. No F/J or scientific\n',
        'arrays are recomputed. Common-slack values and real nonlinear violations\n',
        'remain separate. An incomplete or failed actual budget is never promoted\n',
        'to a complete direction, a feasible field, or fixed-g refinement success.\n',
        (9, 19),
        '\n',
        "DRIVER_SHA = '359ffc94df1b33485c2cda4de0f5662ef7bc802c588f583a023fcd5723a7872d'\n",
        "HELPER_SHA = '02875e4a150644f8addb6073b346e2de3b0f3cf50498e9cf6efe8fe0333d7c97'\n",
        "DERIVER_SHA = 'fea20e0b00fc55bc00d450947154a3f17de5a9ee4a71b0ea4b0aec7082ba1aa4'\n",
        "REPORT_SCHEMA = 'complete-independent-axisymmetric-fixed-deep-so3-prior-separation-and-SOC-v1'\n",
        (30, 174),
        "        unperformed_or_missing_checks_json=json.dumps(missing, separators=(',', ':')))\n",
        (178, 193),
        'def direction(value, profile, *, model, norm_identity, variables, soc_policy):\n',
        (600, 635),
        "                or quadratic['original_rows'] != rows['selected_rows']):\n",
        (641, 680),
        (682, 692),
        (694, 816),
        (818, 866),
        'def read_report(repo, report_path, *, verify_final_bundle=False):\n',
        (937, 938),
        "    driver = topic/'scripts/resume_20261126/fullclosed_axisymmetric_so3_separation_soc.py'\n",
        "    deriver_path = topic/'scripts/resume_20261126/derive_axisymmetric_so3_soc.py'\n",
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
        (989, 990),
        "    if (soc_policy.get('whole_current_QP_prefix_preserved_through_every_correction') is not True\n",
        "            or soc_policy.get('same_parent_same_ray_anchor_every_round') is not True\n",
        "            or soc_policy.get('no_prior_physical_covectors_or_values_inherited') is not True\n",
        "            or soc_policy.get('true_same_Phi_domain_and_full_geometry_required') is not True):\n",
        "        raise ValueError('The complete source report must retain all stated same-parent correction responsibilities')\n",
        (1004, 1006),
        '        soc_policy=soc_policy)\n',
        "    metrics = [direction(value,profile,**arguments) for value in report.get('metric_directions', [])]\n",
        "    restoration = [direction(value,profile,**arguments) for value in report.get('restoration_directions', [])]\n",
        (1009, 1021),
        (1022, 1023),
        "    return dict(schema='actual-complete-independent-axisymmetric-SO3-separation-SOC-scalar-readout-v1',\n",
        (1024, 1025),
        (1032, 1038),
        "        initial_reference_bundle_sha256=report['bundle_sha256'],\n",
        (1039, 1040),
        '        fixed_scalar_metric_identity_sha256=profile,\n',
        "        independent_reference_binding=report['independent_reference_binding'],\n",
        (1042, 1054),
        (1055, 1057),
        (1061, 1064),
        "        maximum_requested_reference_norm_deviation=metadata.get('maximum_requested_reference_norm_deviation'),\n",
        (1065, 1086),
        (1087, 1088),
        '    result = read_report(a.repo, a.report, verify_final_bundle=a.verify_final_bundle)\n',
        (1090, 1099),
    )).encode()
    assert len(src) == 37181
    assert hashlib.sha256(src).hexdigest() == 'f68618ed67a41d882b4f5eaefc28fa5c50bb77bf016f49fe4d6814304d0f9850'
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
