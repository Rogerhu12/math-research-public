# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/remove_completed_old_m28_geometry_arrays.py','0d972990a379071a31ae5083779d6107d6a7abd3c607714cb849993da8ecbbec','da9ccbab0a4e4bd283fbecca70d8264fd724cbac7b07c42c013c0146a83ff5a2',[[18, 28, ''], [60, 61, "        if owned['exitcode']!=0 or not owned['wait4_observed'] or not m['complete']:\n"], [69, 70, "        if (owned['exitcode']!=0 or not owned['wait4_observed'] or owned['termination_signal'] is not None or\n"], [72, 74, "                not manifest['complete'] or sha(row['field'])!=screen['geometry_fields']['sha256']):\n"], [102, 103, '']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
