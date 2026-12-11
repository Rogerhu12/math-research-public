# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/resume_20261120/fullclosed_point_cotangent.py','de5b520b73282f00121c9f50e981097a24f322d82bbe09ef77c58e9981c34726','582321af3a041448fdb6dfd88e285ece357e60e9083161666e1cc3a3a9e2d0d9',[[12, 14, '    co=q.cos[angle];si=q.sin[angle];nu=q.freq\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
