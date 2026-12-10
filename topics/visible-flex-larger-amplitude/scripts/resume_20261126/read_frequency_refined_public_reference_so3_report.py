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
        "DRIVER_SHA = '0dc3bbb46df6168f3f3130bb9009ee4cd94845f455926ba036ba987a79c8cc41'\n",
        "REPORT_SCHEMA = 'complete-public09-M320-analytic-frame-material-envelope-SO3-QP-v1'\n",
        (22, 24),
        "OPERATOR_SCHEMA = 'complete-frequency-refined-public-reference-analytic-frame-normal-plane-SO3-v1'\n",
        "ROOT_SNAPSHOT_SCHEMA = 'actual-frequency-refined-public-reference-analytic-frame-snapshot-v1'\n",
        (26, 656),
        "            or value.get('schema') != 'frequency-refined-supported-smooth-triangle-reference-literal-zero-endpoint-Q-input-v1'\n",
        (657, 658),
        "                != 'frequency-refined-supported-smooth-triangle-reference-literal-two-bubble-endpoint-Q-v1'\n",
        (659, 665),
        "    path = topic/'scripts/resume_20261126/frequency_refined_smooth_triangle_literal_zero_moment_input.py'\n",
        (666, 692),
        "    if (base.get('schema') != 'complete-R711-frequency-refined-frozen-reference-so3-meridian-with-core-lift-v1'\n",
        (693, 720),
        "                    'all_original_outer_free_variables_retained_and_new_modes_added',\n",
        "                    'frozen_reference_layout_unchanged','current_norm_layout_changed')),\n",
        (721, 1116),
        "    driver = topic/'scripts/resume_20261126/fullclosed_frequency_refined_public_reference_so3_qp.py'\n",
        (1117, 1386),
    )).encode()
    assert len(src) == 97436
    assert hashlib.sha256(src).hexdigest() == 'f56c4f81037fa9d54edcdc566552c8eefb79cb372920419ed7e81fcf1b5aaf2e'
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
