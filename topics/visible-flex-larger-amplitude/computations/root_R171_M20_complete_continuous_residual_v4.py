# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/root_R172_correlated_Bernstein_residual.py','290a8ebf61856eebb76e7e17664279948d33ca64152f0b68cf1829d2272bc58a','86c1a7aab0df68b5b11054a7da22b1f015035309f2e8ebd8f0a845d1c79ce671',[[1, 2, '"""Full original-equation residual of the exact R170 Hermite centre.\n'], [10, 11, ''], [44, 57, ''], [113, 114, "                dict(schema='full-original-residual-Hermite-M20-rows-v1',rows=list(buffer))))\n"], [149, 155, ''], [161, 171, ''], [215, 218, ''], [238, 239, "    result=dict(schema='R170-full-original-equation-continuous-residual-owned-batch-v1',author='/root (GPT-6 Astra Pro; AI-assisted)',\n"], [246, 247, '']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
