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
        '"""Attribute one actual fixed-deep-scalar separated SOC report, scalars only.\n',
        (2, 20),
        "DERIVER_SHA='d80f9af278b89796d64cebf708080499cd44e3a8cde089be1009b7c26e2105ec'\n",
        (21, 22),
        (25, 357),
        (478, 482),
        (483, 489),
        "    deriver=load_bound('complete_typed_SOC_report_body_binder',source/'derive_deep_amplitude_separation_soc.py',DERIVER_SHA)\n",
        (490, 494),
        "    if not driver.is_file() and a.driver is None:driver=source/'fullclosed_deep_amplitude_separation_soc.py'\n",
        (495, 497),
        "    result=sanitize(dict(schema='actual-complete-fixed-deep-scalar-separated-SOC-attribution-v1',\n",
        (499, 523),
        '        speedup_claimed=False,strict_arithmetic=False))\n',
        (524, 532),
    )).encode()
    assert len(src) == 27733
    assert hashlib.sha256(src).hexdigest() == 'eb0c1f2e36d4fad37bc712bb72e26b7ca91ca6f1c7a10e9b648903df3d6b428d'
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
