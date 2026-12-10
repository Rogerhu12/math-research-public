#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_fixed_fejer_R723_compatible_same_field_phase_mesh_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Pure complete run10 same-field mesh provenance and raw-byte readout.\n',
        (2, 3),
        'This reader imports only stdlib-level mesh/input modules and the original\n',
        'source-bound pure report reader. It never constructs q, calls F/J/root,\n',
        'resolves a chart, creates a mesh, or recomputes a numerical criterion.\n',
        (8, 19),
        'SCHEMA = "actual-run10-complete-same-field-closed-phase-mesh-refinement-v1"\n',
        'MAIN_NAME = "run10_complete_same_field_phase_meshes.py"\n',
        'MAIN_SHA = "905ee29d2f15b1c2f9d861c37ee1b6e5ad13941f8ba38415492c34d0a9fa85c2"\n',
        (22, 157),
        '    if len(source_pins)!=80:\n',
        '        raise ValueError("Keep the complete 75 scientific roles and five actual mesh/original-entry roles")\n',
        (159, 167),
        '        if expected["sha256"]!=digest or report["source_records"][role]!=expected:\n',
        (171, 190),
        '        original_reader=load("_pure_original_run10_scientific_report",\n',
        '            topic/source_pins["original_run10_reader"][0],source_pins["original_run10_reader"][1])\n',
        (192, 207),
        '                or binding["actual_scientific_run_id"]!="45972294636"\n',
        (210, 213),
        (243, 258),
        (259, 269),
        (282, 293),
        '                or report.get("closed_isometry_accepted")is not False):\n',
        (295, 371),
    )).encode()
    assert len(src) == 18184
    assert hashlib.sha256(src).hexdigest() == '680600ddb54c2fd8dbe861de16ec46705ec04bec250293e44e5ecbe68223c5ac'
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
