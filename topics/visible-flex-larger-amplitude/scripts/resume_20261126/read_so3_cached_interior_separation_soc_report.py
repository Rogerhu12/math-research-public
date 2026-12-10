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
        '"""Read complete normalized-parent cached, interior, post-backtracking all-row SOC results.\n',
        (5, 19),
        "DRIVER_SHA = '892f349b140f9a77fde37fc490d7cbb078cfdb21f8b31b7743e50ec6cf5712a8'\n",
        (20, 21),
        "CACHE_SHA = '50a9a4802fb23d01659de4a5ff2e1429f52837c59d6b4c563ae72f54836a4abe'\n",
        "DERIVER_SHA = '424311d2a85ab74e14a8aeb3bdb3a0bf4f4cad07fd0abee6e4c4adef6113bacd'\n",
        "REPORT_SCHEMA = 'complete-normalized-parent-cached-interior-separated-SOC-v1'\n",
        (30, 343),
        (599, 692),
        (694, 938),
        "    driver = topic/'scripts/resume_20261126/fullclosed_so3_cached_interior_separation_soc.py'\n",
        "    deriver_path = topic/'scripts/resume_20261126/derive_normalized_parent_cached_soc.py'\n",
        (940, 942),
        "    spec = importlib.util.spec_from_file_location('_normalized_cached_post_ray_SOC_deriver', deriver_path)\n",
        (943, 988),
        (989, 1023),
        "    return dict(schema='actual-complete-normalized-parent-cached-interior-backtracked-SOC-readout-v1',\n",
        (1024, 1025),
        (1032, 1099),
    )).encode()
    assert len(src) == 55153
    assert hashlib.sha256(src).hexdigest() == '009e1e1d54ccd41e8ac2b4e6efe43541ebc327b7a6f3d4fa743e145517c897e6'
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
