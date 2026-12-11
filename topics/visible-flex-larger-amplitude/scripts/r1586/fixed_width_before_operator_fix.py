# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1586/fixed_width_arb.py','2c679618f1b483212ba9fd2fd6a014bec9c41403fe251794842ef27d5dc2e448','cd4a4015bcaab04fb2fa07a661df3bec64df1ed6c9abed8b7d0ccd25e7981aaf',[[45, 46, '    der=acc.derivative()/eta\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
