# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/parallel_20261117_weighted_tail_seed.py','c96d340f5ddb520a71e521de62ed1bce21cc16d1098f9d2a1e2c250c33ac00d0','1daac938d529a1f87f7eccba81ca4e0753fc27bbe2bfcc827d69ef0b57199746',[[1, 2, '"""Fixed physical-angle actual-prefix BVP with a weighted dynamic zero mode.\n'], [6, 9, 'homotopy and spectral refinement.  The finite deep graph is a design boundary.\n'], [36, 54, '    if a.input:\n'], [109, 110, "                deep_columns_sha256=deep_sha,fast_jacobian=a.fast_jacobian,allow_height_turn=a.allow_height_turn,height_mean_anchor=trace['height_mean'],\n"], [122, 123, "    p.add_argument('--out',type=Path,required=True);p.add_argument('--input',type=Path);p.add_argument('--modes',type=int,default=8)\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
