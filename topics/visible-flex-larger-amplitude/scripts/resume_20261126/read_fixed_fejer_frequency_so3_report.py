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
        "DRIVER_SHA = 'fff956cc086c8f69c7de87c2d9117792b6b1d5e1de853e59a992fb67e04b4e51'\n",
        "REPORT_SCHEMA = 'complete-fixed-fejer-frequency-refined-immutable-point-SO3-QP-v1'\n",
        (23, 25),
        'OPERATOR_SCHEMA = "complete-fixed-fejer-frequency-refined-immutable-point-normal-layer-v1"\n',
        'ROOT_SNAPSHOT_SCHEMA = "actual-fixed-fejer-frequency-refined-current-point-snapshot-v1"\n',
        (27, 658),
        "            or value.get('schema') != 'fixed-fejer-frequency-refined-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'fixed-fejer-frequency-refined-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/fixed_fejer_frequency_literal_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-fixed-fejer-frequency-refined-frozen-reference-so3-meridian-v1'\n",
        (695, 722),
        "                    'all_original_outer_free_variables_retained_and_new_modes_added',\n",
        "                    'frozen_reference_layout_unchanged','current_norm_layout_changed')),\n",
        (723, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_frequency_so3_qp.py'\n",
        (1119, 1261),
        "    return dict(schema='actual-fixed-fejer-frequency-refined-immutable-point-SO3-readout-v1',\n",
        (1262, 1274),
        (1278, 1291),
        "        frequency_refinement=report['frequency_refinement'],\n",
        "        frequency_refinement_binding=extra['analytic_J3_binding']['frequency_refinement'],\n",
        "        reference_M=report['reference_M'],current_M=report['current_M'],\n",
        "        frequency_layout_identity_sha256=report['frequency_layout_identity_sha256'],\n",
        (1291, 1398),
    )).encode()
    assert len(src) == 98354
    assert hashlib.sha256(src).hexdigest() == 'b79c352d11b41de5384016f103c07db7abc2a41bf438ef92fe20b8a9b43e75bb'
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
