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
        (0, 3),
        'This reader imports only stdlib-level mesh/input modules and the original\n',
        'source-bound pure report reader. It never constructs q, calls F/J/root,\n',
        'resolves a chart, creates a mesh, or recomputes a numerical criterion.\n',
        (8, 19),
        'SCHEMA = "actual-fixed-fejer-complete-same-field-closed-phase-mesh-refinement-v1"\n',
        'MAIN_NAME = "fixed_fejer_complete_same_field_phase_meshes.py"\n',
        'MAIN_SHA = "2acc9b4ee82623603d05f6a0951f01a0a3f92a4a640ca69b9f75814a45e5ab2d"\n',
        (22, 157),
        '    if len(source_pins)!=117:\n',
        '        raise ValueError("Keep all 110 scientific roles and seven mesh/input/evidence source roles")\n',
        (159, 371),
    )).encode()
    assert len(src) == 22120
    assert hashlib.sha256(src).hexdigest() == 'fde5c17f6b0a65f99d05f3ec0973571121899ce8844e93228cc68118975cb9b2'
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
