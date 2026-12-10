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
        "DRIVER_SHA = '2693abdb070cb62584abb3ffceeb525854c62d47379c9349d9047a0a365fe4e5'\n",
        "REPORT_SCHEMA = 'complete-run10-J1845-detached-closure-values-material-envelope-SO3-QP-v1'\n",
        (23, 25),
        "OPERATOR_SCHEMA = 'complete-run10-radial-refined-detached-closure-values-analytic-frame-normal-layer-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-run10-radial-refined-closure-values-normal-snapshot-v1'\n",
        (27, 658),
        "            or value.get('schema') != 'radial-refined-supported-smooth-triangle-reference-literal-zero-endpoint-Q-input-v1'\n",
        (659, 660),
        "                != 'radial-refined-supported-smooth-triangle-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (661, 667),
        "    path = topic/'scripts/resume_20261126/radial_refined_public_reference_literal_zero_moment_input.py'\n",
        (668, 694),
        "    if (base.get('schema') != 'complete-R711-radial-bisection-frozen-reference-so3-meridian-with-core-lift-v1'\n",
        "            or seed.get('schema') != 'complete-supported-smooth-triangle-meridian-seed-reference-v1'\n",
        (696, 722),
        "                    'all_original_outer_free_variables_retained_and_new_radial_jets_added',\n",
        "                    'frozen_reference_radial_mesh_unchanged','current_norm_layout_changed',\n",
        "                    'reference_seed_and_material_chart_unchanged')),\n",
        (723, 973),
        "        common_parent_functional=value['common_parent_functional'],\n",
        (973, 1118),
        "    driver = topic/'scripts/resume_20261126/fullclosed_run10_radial_refined_so3_qp.py'\n",
        (1119, 1261),
        "    return dict(schema='actual-run10-J1845-closure-values-packet-envelope-SO3-readout-v1',\n",
        (1262, 1272),
        (1273, 1274),
        "        radial_refinement=extra['analytic_J3_binding']['radial_refinement'],\n",
        (1278, 1285),
        "        actual_public_reference_input_binding=independent_target['actual_returned_public_input_binding'],\n",
        (1290, 1398),
    )).encode()
    assert len(src) == 97943
    assert hashlib.sha256(src).hexdigest() == '64e92ed8b48f753e9988221c2c1f91513ed2e468e6fff3ce9cc83096c4bad8e4'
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
