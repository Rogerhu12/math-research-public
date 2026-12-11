# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/resume_20261130/r1221_static_gram_model.py','ce0418137e43ea4104d91285632e666a905534a17b1bc8daa3110a9e076d4a3a','0045e56e1567ec31e56f3c59469d2ad38c5bd4c377b1bf9bad712a3fb38984f7',[[1, 2, '"""Run154 static full-Cartesian annular solve and one frozen rotational metric.\n'], [12, 13, 'import r1216_ellipse_static_seed as seed\n'], [90, 93, ''], [126, 127, '            seed.ACTIVE_END,seed.W])\n'], [134, 135, '    def freeze(self,path_goal=2.34):\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
