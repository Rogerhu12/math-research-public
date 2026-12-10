#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_frozen_amplitude_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Read only an actual byte-bound complete amplitude-design report.\n',
        (2, 16),
        "SCHEMA='complete-mean-design-with-held-amplitude-budgets-v2'\n",
        (17, 18),
        " 'driver':('fullclosed_mean_metric_amplitude_qp_v2.py','970f03adc4b11a85f13de9e9d13dcbcb7fef0dce4ab79c0d17b62bd0ed34c775'),\n",
        (19, 21),
        " 'mean_coarse':('mean_metric_coarse_moments.py','9e7ca6ba0cf3821ab8498226354d8422c2cfacee1ef07dafb8fc5868968fb9e3'),\n",
        " 'mean_transform':('mean_metric_design.py','b7eb35d5e7c1d32baf8d4e94c0c9651d46d5cbfea65a6c1c098ae24d42f0b624'),\n",
        (23, 122),
        "            current_mean_coarse={key:d['mean_coarse_preconditioner'].get(key) for key in\n",
        (123, 127),
        "    summary=dict(schema='complete-held-amplitude-design-actual-summary-v2',\n",
        (128, 132),
        "        actual_final_bundle_sha256=r['final_bundle_sha256'],mean_averaging=r['mean_metric_design']['averaging'],\n",
        (137, 152),
        '        final_metric_frozen=False,fixed_g_refinement=False,\n',
        (156, 162),
        (163, 169),
    )).encode()
    assert len(src) == 10204
    assert hashlib.sha256(src).hexdigest() == 'b5b757f23fb82608ffcd9d6b379bee6547c689d5465e5cc4f79af7f0b5ff43ff'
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
