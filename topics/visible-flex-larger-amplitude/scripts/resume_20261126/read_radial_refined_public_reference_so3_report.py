#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_run09_public_reference_analytic_frame_so3_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 20),
        "DRIVER_SHA = '1709eb319dcecfc1310c9c763cfb812aad56599736965b39de3790dec719aa0f'\n",
        "REPORT_SCHEMA = 'complete-public09-J1845-analytic-frame-material-envelope-SO3-QP-v1'\n",
        (22, 24),
        "OPERATOR_SCHEMA = 'complete-radial-refined-public-reference-analytic-frame-normal-plane-SO3-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-radial-refined-public-reference-analytic-frame-snapshot-v1'\n",
        (26, 656),
        "            or value.get('schema') != 'radial-refined-supported-smooth-triangle-reference-literal-zero-endpoint-Q-input-v1'\n",
        (657, 658),
        "                != 'radial-refined-supported-smooth-triangle-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (659, 665),
        "    path = topic/'scripts/resume_20261126/radial_refined_public_reference_literal_zero_moment_input.py'\n",
        (666, 692),
        "    if (base.get('schema') != 'complete-R711-radial-bisection-frozen-reference-so3-meridian-with-core-lift-v1'\n",
        (693, 720),
        "                    'all_original_outer_free_variables_retained_and_new_radial_jets_added',\n",
        "                    'frozen_reference_radial_mesh_unchanged','current_norm_layout_changed',\n",
        "                    'reference_seed_and_material_chart_unchanged')),\n",
        (721, 971),
        "        common_parent_functional=value['common_parent_functional'],\n",
        (971, 1116),
        "    driver = topic/'scripts/resume_20261126/fullclosed_radial_refined_public_reference_so3_qp.py'\n",
        (1117, 1259),
        "    return dict(schema='actual-public09-J1845-analytic-frame-packet-envelope-SO3-readout-v1',\n",
        (1260, 1270),
        "        radial_refinement=extra['analytic_J3_binding']['radial_refinement'],\n",
        (1270, 1386),
    )).encode()
    assert len(src) == 97634
    assert hashlib.sha256(src).hexdigest() == 'c344478b6dbb0df0dfa80e924b6ef6a739d79460ab3094a16f23b8b33bdb2695'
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
