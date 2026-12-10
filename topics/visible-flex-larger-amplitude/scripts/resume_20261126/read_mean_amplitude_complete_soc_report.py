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
        '"""Attribute one actual complete mean/amplitude/inward-SOC report, scalars only.\n',
        (2, 5),
        'R683 driver. The old pure reader supplies only final-face/preconditioner\n',
        'formatting functions after this new report has been independently bound.\n',
        (8, 20),
        "DERIVER_SHA='e731954fa5e62ec7b6bb7098f993fcc00ba03e9e924e15f7ea1d64472419d0a4'\n",
        (21, 22),
        (25, 78),
        "        model=d['complete_rows_SOC'].get('corrected_same_parent_model')\n",
        (82, 119),
        (120, 153),
        'def soc_view(d,trials):\n',
        "    soc=d.get('complete_rows_SOC') or {};projection=soc.get('constrained_projection') or {}\n",
        (155, 159),
        "        if len(selected)!=1 or selected[0]['update_kind']!='complete_rows_soc':\n",
        (161, 165),
        "    return dict(**choose(soc,('attempted','complete','proposal_available','reason','seconds',\n",
        (169, 189),
        (306, 333),
        "                'accepted_trial_index','accepted_bundle_sha256','old_merit','new_merit','damping',\n",
        (334, 337),
        "                'total_A_entry_counts_after_line_search','total_scratch_row_cache_bytes')),\n",
        (339, 351),
        '            preconditioner=old_reader.preconditioner_view(d,qp,True),\n',
        (352, 355),
        (476, 482),
        (483, 489),
        "    deriver=load_bound('complete_typed_SOC_report_body_binder',source/'derive_mean_amplitude_complete_soc.py',DERIVER_SHA)\n",
        (490, 494),
        "    if not driver.is_file() and a.driver is None:driver=source/'fullclosed_mean_amplitude_complete_soc.py'\n",
        (495, 497),
        "    result=sanitize(dict(schema='actual-complete-mean-amplitude-inward-SOC-attribution-v1',\n",
        (499, 506),
        (516, 523),
        '        speedup_claimed=False,strict_arithmetic=False))\n',
        (524, 532),
    )).encode()
    assert len(src) == 17529
    assert hashlib.sha256(src).hexdigest() == '9cd0e0f06fb7cb5b5cb97352c17595b6a80f5f681b220d3b90955955b3a202fb'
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
