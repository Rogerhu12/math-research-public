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
        "DRIVER_SHA = '97ae6ab8a2a19a07b134efc611b442d9e9113ca0b68c0cd322a45ec175d0f8fd'\n",
        "REPORT_SCHEMA = 'complete-fixed-fejer-J1845-immutable-point-material-envelope-SO3-QP-v1'\n",
        (23, 25),
        "OPERATOR_SCHEMA = 'complete-fixed-fejer-radial-refined-immutable-point-normal-layer-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-fixed-fejer-radial-immutable-point-current-point-snapshot-v1'\n",
        (27, 658),
        "            or value.get('schema') != 'fixed-fejer-radial-refined-supported-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'fixed-fejer-radial-refined-supported-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/fixed_fejer_radial_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-fixed-fejer-radial-bisection-frozen-reference-so3-meridian-with-core-lift-v1'\n",
        (695, 722),
        "                    'all_original_outer_free_variables_retained_and_new_radial_jets_added',\n",
        "                    'frozen_reference_radial_mesh_unchanged','current_norm_layout_changed',\n",
        "                    'reference_seed_and_material_chart_unchanged')),\n",
        (723, 973),
        "        common_parent_functional=value['common_parent_functional'],\n",
        (973, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_radial_so3_qp.py'\n",
        (1119, 1261),
        "    return dict(schema='actual-fixed-fejer-J1845-immutable-point-envelope-SO3-readout-v1',\n",
        (1262, 1274),
        "        radial_refinement=extra['analytic_J3_binding']['radial_refinement'],\n",
        (1278, 1398),
    )).encode()
    assert len(src) == 98319
    assert hashlib.sha256(src).hexdigest() == '4ea3b45ecce7e02c7e911a3bfd6f33110b422173cc4a377ae63845398b6a80a5'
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
