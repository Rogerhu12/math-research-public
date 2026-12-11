# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/tail_r33_refined_high_joint_box.py','a60eb9ed85b9490cfb54ee1e945457f56972635e945c94d1b1de04048192af34','b27785f57335d8e9f288f30132afc25cba51995ad87152e3242b5a5311d8e212',[[19, 20, ''], [36, 39, ''], [42, 43, '']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
