# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1511-explicit-outer/growing_oblique_cone_folds_pre_repair.py','74bb3e9b9fbed6c10d28fc4ff8cfb566cf2654ecc4d1d4519a30a8894d457576','3b9a03c51ec6b83a2def6d39100563acc38146996ca0db352f33281d6c9b46b4',[[90, 92, '        fold_normals=np.where((t>0)[:,None],np.sin(end)[:,None]*ux+np.cos(end)[:,None]*nx,no)\n        return pos+dx[:,None]*ux-dz[:,None]*nx,fold_normals\n'], [129, 130, '                    row=ruled(alpha,lam,frac,N,data)\n                    rows.append(row)\n                    with (OUT/"partial.jsonl").open("a") as stream:\n                        stream.write(json.dumps(row)+"\\n")\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
