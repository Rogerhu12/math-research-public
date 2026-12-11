# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1511-explicit-outer/first_drop_cauchy_stability_original.py','21652f81044105445176162565eb0a696d8f96b2e7a97b3631a340de89815862','d85a1b8541fda32df1ef30884bbf485bbc73b4c637791ab52bc9d29f5df78dfe',[[158, 159, '    recovered=Path("first_drop_previous")/f"model_{tag}.npz"\n    if tag=="L24":\n        raw=np.load(recovered)\n        patches=[(float(a),float(b),co) for (a,b),co in zip(raw["bounds"],raw["coeffs"])]\n        assert all(c.shape==(2,L+1,2*J+1) for _,_,c in patches)\n    else:patches=make_model(lam,J,N,L)\n'], [175, 176, '        segments.append([i,trial,A,B,e,iv,bool(ok)])\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
