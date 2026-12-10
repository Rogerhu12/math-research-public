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
        "SCHEMA='complete-mean-design-with-held-amplitude-budgets-v1'\n",
        (17, 18),
        " 'driver':('fullclosed_mean_metric_amplitude_qp.py','ae6fbf5e1b1ff1b4ceb9bb1fd97d4ea6933e115946a2bc37b1b0578b9bba1db0'),\n",
        " 'amplitude_rows':('held_amplitude_inequalities.py','d06920f34b566cf6ccc4ebd0dace1a08463bee8b3f95f8b1933cdf22c15fa154'),\n",
        " 'amplitude_screen':('held_amplitude_screen.py','d9cd7ef55a92526a7cf7d9ed4a90a964fb0915713562f550cfcbe3970125d64f'),\n",
        " 'mean_coarse':('mean_metric_coarse_moments.py','9e7ca6ba0cf3821ab8498226354d8422c2cfacee1ef07dafb8fc5868968fb9e3'),\n",
        " 'mean_transform':('mean_metric_design.py','b7eb35d5e7c1d32baf8d4e94c0c9651d46d5cbfea65a6c1c098ae24d42f0b624'),\n",
        (23, 122),
        "            current_mean_coarse={key:d['mean_coarse_preconditioner'].get(key) for key in\n",
        (123, 127),
        "    summary=dict(schema='complete-held-amplitude-design-actual-summary-v1',\n",
        (128, 132),
        "        actual_final_bundle_sha256=r['final_bundle_sha256'],mean_averaging=r['mean_metric_design']['averaging'],\n",
        (137, 152),
        '        final_metric_frozen=False,fixed_g_refinement=False,\n',
        (156, 162),
        (163, 169),
    )).encode()
    assert len(src) == 10195
    assert hashlib.sha256(src).hexdigest() == '4cf90def9421393a1d318c09e285e32ca918091fc942ed6e5f093eae486c7669'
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
