#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_fixed_fejer_angular_refined_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 21),
        'DRIVER_SHA = "d1c99f555e480a0b37fcefee98e1261033bed0b4bb6a7f681f8da345e5ae46ab"\n',
        'REPORT_SCHEMA = "complete-fixed-fejer-halfwave-demanded-SO3-QP-v1"\n',
        (23, 25),
        'OPERATOR_SCHEMA = "complete-fixed-fejer-paired-halfwave-detached-meridian-normal-layer-v1"\n',
        'ROOT_SNAPSHOT_SCHEMA = "actual-fixed-fejer-immutable-point-current-point-snapshot-v1"\n',
        (27, 57),
        "        'METHOD_SOURCE_OVERRIDES','CLOSURE_VALUE_SOURCE_SHA256','ANALYTIC_FRAME_SOURCE_SHA256'}\n",
        (58, 658),
        "            or value.get('schema') != 'fixed-fejer-paired-halfwave-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'fixed-fejer-paired-halfwave-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/fixed_fejer_paired_halfwave_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-fixed-fejer-paired-halfwave-so3-meridian-with-core-lift-v1'\n",
        "            or seed.get('schema') != 'complete-fixed-fejer-paired-halfwave-meridian-seed-reference-v1'\n",
        (696, 794),
        "        if (plan.get('schema') != 'complete-paired-halfwave-seed-radial-plan-v1'\n",
        (795, 796),
        "                or plan.get('paired_halfwave_definition') != seed['paired_halfwave_definition']\n",
        "                or plan.get('every_physical_halfwave_breakpoint_in_complete_partition') is not True\n",
        "                or plan.get('complete_physical_pair_piece_count') != 12\n",
        "                or plan.get('auxiliary_mean_rule_piece_count') != 12\n",
        "                or plan.get('physical_sine_cancellation_scope') != 'both equal complete central intervals together'\n",
        (796, 1013),
        "    result['missing_angle_batches'] = envelope_check.full_geometry_check(value)\n",
        (1013, 1100),
        "    for role,function in (('analytic_J3_binding','read_actual'),('root_packets','validate_entry_report'),\n",
        "                          ('batched_geometry_binding','bind_report')):\n",
        (1101, 1111),
        "        if role=='batched_geometry_binding':\n",
        "            answer[role],answer['full_geometry_check']=fn(report,\n",
        "                source_by_role=report['source_sha256_by_role'],\n",
        "                geometry_source=topic/load_pins(driver)['geometry'][0])\n",
        '            continue\n',
        (1111, 1116),
        'def mathematical_progress_binding(report,topic,driver):\n',
        "    relative,expected=load_pins(driver)['scalar_progress']\n",
        '    path=topic/relative\n',
        "    if sha(path)!=expected or report.get('mathematical_progress_source',{}).get('sha256')!=expected:\n",
        "        raise ValueError('Keep the whole explicitly declared standard-library scalar observer')\n",
        "    name='_pure_fixed_fejer_mathematical_progress_'+expected[:16]\n",
        '    spec=importlib.util.spec_from_file_location(name,path)\n',
        '    module=importlib.util.module_from_spec(spec)\n',
        '    sys.modules[name]=module\n',
        '    spec.loader.exec_module(module)\n',
        '    return module.validate_report_progress(report,source_sha256=expected,driver_sha256=DRIVER_SHA)\n',
        '\n',
        '\n',
        (1116, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_halfwave_demanded_qp.py'\n",
        (1119, 1139),
        "    envelope_check.full_geometry_check=extra['full_geometry_check']\n",
        (1139, 1261),
        "    return dict(schema='actual-fixed-fejer-halfwave-demanded-SO3-readout-v1',\n",
        '        mathematical_observation=mathematical_progress_binding(report,topic,driver),\n',
        (1262, 1272),
        "        detached_meridian_value_reuse=extra['analytic_J3_binding']['detached_meridian_value_reuse'],\n",
        (1272, 1274),
        (1278, 1284),
        "        batched_geometry_binding=extra['batched_geometry_binding'],\n",
        (1284, 1398),
    )).encode()
    assert len(src) == 99827
    assert hashlib.sha256(src).hexdigest() == '8631ae6ba1b20480465b96d2c4b71c419253a736e24ecba9cae967d01cb955d2'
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
