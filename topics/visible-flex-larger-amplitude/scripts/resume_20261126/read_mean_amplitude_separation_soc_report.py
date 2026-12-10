#!/usr/bin/env python3
"""Historical report reader. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone reader
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('read_refined_deep_amplitude_separation_soc_report.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Attribute one actual fixed-parent separated mean/amplitude SOC report, scalars only.\n',
        (2, 5),
        'R683 driver. The old pure reader supplies only final-face/preconditioner\n',
        'formatting functions after this new report has been independently bound.\n',
        (8, 20),
        "DERIVER_SHA='effdc5c86903442c95ff481bf92aa88eddf6fbc28adbbc04558aaebe97cf0a87'\n",
        (21, 22),
        (25, 273),
        (308, 351),
        '            preconditioner=old_reader.preconditioner_view(d,qp,True),\n',
        (352, 355),
        (476, 482),
        (483, 489),
        "    deriver=load_bound('complete_typed_SOC_report_body_binder',source/'derive_mean_amplitude_separation_soc.py',DERIVER_SHA)\n",
        (490, 494),
        "    if not driver.is_file() and a.driver is None:driver=source/'fullclosed_mean_amplitude_separation_soc.py'\n",
        (495, 497),
        "    result=sanitize(dict(schema='actual-complete-mean-amplitude-fixed-parent-separation-SOC-attribution-v2',\n",
        (499, 506),
        (516, 523),
        '        speedup_claimed=False,strict_arithmetic=False))\n',
        (524, 532),
    )).encode()
    assert len(src) == 24409
    assert hashlib.sha256(src).hexdigest() == 'c74e66265fc9b231ff32c2873c21a9ef27c8735af84a736b31671ffa25363f7d'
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
