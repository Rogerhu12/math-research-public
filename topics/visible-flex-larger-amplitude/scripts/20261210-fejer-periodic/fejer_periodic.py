# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/20261210-fejer-periodic/fejer_periodic_024.py','1ccda689cb279c008bc8c47fd79e2f80b7e528b3896ab7ce9a84a7b51a20c174','d780b3508cf1b673621336587929d0f693ca386519a14f58d1786a8059039988',[[15, 16, 'A = .14\n'], [167, 168, '    # The longitudinal frequency of a field is at most 2K and |kappa|<=1.14.\n'], [174, 175, '                scaled_Gram_tail_bound=3*raw_tail/(1-RHO*1.14),\n'], [183, 184, '    budgets=([(n,s,m) for n,s in [(10,4),(18,7),(28,10)] for m in range(4)]\n'], [185, 186, '             [(4,6,(39,123),(89,421)),(7,12,(51,153),(127,547)),(10,18,(65,183),(149,683))])\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
