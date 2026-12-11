# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1511-explicit-outer/ruled_cone_mean_acceleration.py','3774822ec0ff102b616f72a22ebe122f1eab391414457dcfae0b099630849f5f','10980ba34ab10d8df2e7abd80bcca82d5a9677a89d6156c27820ea64ab5480fd',[[2, 4, 'This is an independent ODE diagnostic of a necessary inequality on the\nentire fixed R1594 metric; no waist or terminal latitude data is imposed.\n'], [11, 12, 'OUT=Path("centroid_envelope_native");OUT.mkdir(exist_ok=True)\n'], [32, 43, '            if mode=="trace":\n                acc=(ceiling+K/ceiling)*normal-p*u/r\n            elif mode=="absolute":\n                acc=ceiling*normal-abs(p*u/r-K*normal/ceiling)\n            else:raise ValueError(mode)\n'], [58, 59, '            for mode in ("trace","absolute"):\n'], [61, 62, '                    print("POLE-MEAN-ENVELOPE",json.dumps({k:v for k,v in r.items() if k!="rows"}),flush=True)\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
