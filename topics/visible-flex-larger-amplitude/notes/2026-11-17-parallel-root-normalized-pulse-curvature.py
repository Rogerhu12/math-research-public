# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'notes/2026-11-17-parallel-root-normalized-component-curvature.py','582b22d61404467dba1d25f448fedcb7907b935995decd53ff2353649249531b','0a37e776b74a7fdaa87f7b5015500d24609303ebdc5783f7dca682b8657dfb46',[[1, 2, '"""Consume actual strict scaling two-jets in the frozen raw curvature kernel.\n'], [3, 5, 'The exact G, G_s and G_ss formulas are substituted before its invariant\nproducts. Scaling jets are interval parameters, never differentiated as\n'], [11, 13, "PARENT_SHA='8fceba9ac17a3dc79ad4d35b6e38767007f1b45179c59f9589a7ff050349efb3'\nSCALING_SHA='83ee1ba24ee0c68be8b92369cd10ee8d6932d7e480efee11caff4ddf2a550cf0'\n"], [77, 78, " replace('full_prefix=False)', 'full_prefix=False,raw_curvature_source_sha256=PARENT_SHA,scaling_source_sha256=SCALING_SHA,scaling_certificates=scaling_records,generated_kernel_sha256=GENERATED_SHA)')\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
