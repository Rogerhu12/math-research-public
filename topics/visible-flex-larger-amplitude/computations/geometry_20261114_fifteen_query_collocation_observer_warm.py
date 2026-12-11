# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/geometry_20261115_thirty_nine_query_collocation_observer_warm.py','59fa547d08f01f43b9000f8f58bb2c3eb03cc06a3a6f92dbeeedf728b08b19ea','3e9124137fa5ff8fb81bee17bfdce9dfffca6d2e61f90f223adf7e61f34b5d23',[[1, 2, '"""Run the frozen fifteen-query warm with a read-only collocation observer.\n'], [11, 12, 'fifteen-query schema; this execution wrapper has a separate source ledger.\n'], [21, 22, 'import geometry_20261114_fifteen_query_condensed_warm as entry\n'], [25, 26, 'ENTRY_SHA = "f1310edc94fb3a9c9f95b5dad98e7073c1879997b9a9bdf06c5028e91f83351e"\n'], [77, 78, '        original_fifteen_query_entry_source_sha256=ENTRY_SHA,\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
