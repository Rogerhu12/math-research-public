# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/root_actual_A_tail_cardinal_nonplanarity.py','3e5b35f14590050184c557587c7cfabebb0045140e9533fdd9c1b852b3ea2945','aac5e78c3cb6f15cce68280cdaec0f2a4aa531eade50292b68335c55acd01595',[[22, 23, 'READER_SHA = "aa6678f2411b1f4f106b64c75c25a3961cb680d8ba80f23b6218a3694527b0d2"\n'], [27, 28, 'READER_NAME = "geometry_20261114_actual_A_tail_allnodes_firstjet_readout.mjs"\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
