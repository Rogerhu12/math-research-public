# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/root_R174_owned_batch_driver.py','4460e323abaf03081b1224fa1eefab0058842b0db6165208f2e073ed5f494c15','96f816276fdfe10247f064d3f7b82838f1a5a6c7065c487cc962791a25c06d43',[[1, 2, '"""Run/recover exact R171 batches; reuse only complete matching owned exit0.\n'], [54, 55, "        atomic(a.out_dir/'progress.json',dict(schema='actual-owned-R171-batch-progress-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),plan_sha256=plan_sha,\n"], [91, 92, "    final=dict(schema='all_R171_original_leaves_in_complete_owned_batches-v1',all_required_batches_owned_zero=True,plan=str(a.plan),plan_sha256=plan_sha,\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
