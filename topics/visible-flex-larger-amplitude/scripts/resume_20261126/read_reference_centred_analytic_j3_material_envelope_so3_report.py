#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_reference_centred_independent_chart_material_envelope_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 20),
        "DRIVER_SHA = '0dfb96e53fa92e741e2d94819636486b45c49e341006370d1c6864ce70c36b51'\n",
        "REPORT_SCHEMA = 'complete-R711-reference-centred-analytic-J3-independent-chart-material-envelope-fixed-normal-plane-SO3-QP-v1'\n",
        (22, 24),
        "OPERATOR_SCHEMA = 'complete-R711-reference-centred-analytic-J3-adjacent-frame-SO3-fixed-normal-plane-six-control-layer-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-reference-centred-analytic-J3-normal-current-point-snapshot-v1'\n",
        (26, 60),
        " 'current_reference_calibration','analytic_stage_jacobian')\n",
        (61, 89),
        "    names = {'SCHEMA','ORIGINAL_CENTERED_SOURCE','METHOD_AST','ANALYTIC_STAGE_SOURCE_SHA256'}\n",
        (90, 230),
        "        'BASE_SOURCE_SHA256','PHASES','NORMAL_COUNTER_KEYS','ANALYTIC_STAGE_SOURCE_SHA256'}\n",
        (231, 263),
        '        selected_local_matrices_unchanged_by_cache=True,prior_uncached_run_required=False,\n',
        (264, 280),
        "        'PARENT_OPERATOR_SOURCE_SHA256','BASE_SOURCE_SHA256','COUNTER_KEYS','ANALYTIC_STAGE_SOURCE_SHA256'}\n",
        (281, 308),
        "        source_sha256=roles['adjacent_matrices'],selected_local_J3_and_original_root_active_chain_retained=True,\n",
        (309, 1162),
        'def extra_bindings(report,topic,driver):\n',
        '    answer={}\n',
        "    for role,function in (('analytic_J3_binding','read_actual'),('root_packets','validate_entry_report')):\n",
        '        relative,expected=load_pins(driver)[role];path=topic/relative\n',
        "        if sha(path)!=expected:raise ValueError('Changed complete entry helper: '+role)\n",
        "        spec=importlib.util.spec_from_file_location('_entry_pure_'+expected,path)\n",
        '        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)\n',
        '        fn=getattr(module,function)\n',
        "        if sha(fn.__code__.co_filename)!=expected:raise ValueError('Changed actual pure entry function')\n",
        "        answer[role]=(fn(report,roles=report['source_sha256_by_role'],source_directory=path.parent)\n",
        "            if role=='analytic_J3_binding' else fn(report,reread_packets=True,reread_arrays=True))\n",
        '    return answer\n',
        '\n',
        '\n',
        (1162, 1164),
        "    driver = topic/'scripts/resume_20261126/fullclosed_reference_centred_analytic_j3_material_envelope_so3_qp.py'\n",
        (1165, 1185),
        '    extra=extra_bindings(report,topic,driver)\n',
        (1185, 1306),
        "    return dict(schema='actual-complete-R711-reference-centred-analytic-J3-packet-envelope-SO3-scalar-readout-v1',\n",
        (1307, 1314),
        "        reference_centering=centered_binding,analytic_stage_jacobian=extra['analytic_J3_binding'],\n",
        "        normal_root_packets=extra['root_packets'],\n",
        (1315, 1430),
    )).encode()
    assert len(src) == 99527
    assert hashlib.sha256(src).hexdigest() == 'c2a6039633dbb397bdb6f56358153a362ed4e34c8e035a6a739eb23d5a1b785e'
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
