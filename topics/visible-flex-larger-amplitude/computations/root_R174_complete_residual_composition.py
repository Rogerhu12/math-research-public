# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/root_R171_complete_residual_composition.py','2b807f283b1fb51173f2799a20efd9d92418251c175ee0178c474d0412abb84d','4a78d0a3f09420719262cf1b302d25a734e2c9bf1480c9e323005c10dfa788cf',[[1, 2, '"""Compose the 65 actual R174 residual batches on the full R173 domain.\n'], [38, 39, "    gate('all_actual_batches_recorded',complete['all_required_batches_owned_zero'] and len(complete['batches'])==len(plan['batches'])==65)\n"], [40, 42, "    ids=read(plan['input_manifest']); mean_ref=ids['files']['R173']\n    gate('R173_identity',sha(mean_ref['path'])==mean_ref['sha256'])\n"], [43, 44, "    gate('R173_complete_domain',mean['all_gates'] and mean['candidate_degree']==5 and mean['original_background_leaves']==3940 and len(domain)==3976)\n"], [97, 98, "    result=dict(schema='R174-all-original-background-complete-continuous-residual-v1',author='/root (GPT-6 Astra Pro; AI-assisted)',source_sha256=sha(__file__),\n"], [99, 100, "        worker_sha256=plan['worker_sha256'],input_manifest_sha256=plan['input_manifest_sha256'],R173_sha256=mean_ref['sha256'],\n"], [105, 106, "        result_scope='Continuous residual of the exact R173 candidate in the original complete equations; unweighted source-x L1. No Green-operator error, nonlinear self-map, actual R143 membership, or closed surface completion is claimed.',\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
