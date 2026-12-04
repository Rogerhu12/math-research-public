"""Read the four actual preparation stops; perform no shell calculation."""
import argparse
import hashlib
import json
from pathlib import Path


def read(base, item):
    raw = (base / item['path']).read_bytes()
    assert len(raw) == item['bytes']
    assert hashlib.sha256(raw).hexdigest() == item['sha256']
    return json.loads(raw)


def receive(base, p):
    rows = []
    for case in p['cases']:
        mf, stop = read(base, case['manifest']), read(base, case['stop'])
        assert mf['run_id'] == '47270394616' and mf['attempt'] == '1'
        assert mf['source_sha'] == p['source_commit']
        assert mf['script_sha256'] == p['entry_sha256']
        assert mf['case'] == case['case'] and mf['solver_step'] == 'failure'
        assert mf['source_recovery'] == 'success'
        assert stop['status'] == 'failed' and stop['reason'] == case['reason']
        assert mf['outputs']['incomplete.json']['sha256'] == case['stop']['sha256']
        assert mf['outputs']['canonical_natural_components.json']['sha256'] == p['accepted_components_sha256']
        assert mf['outputs']['natural_references.json']['sha256'] == p['accepted_references_sha256']
        assert mf['outputs']['initial/point_result.json']['sha256'] == p['accepted_H060_point_sha256']
        assert not any(n.startswith(('points/cycle_', 'source_fields/', 'thickness_reference_cache/'))
                       for n in mf['outputs'])
        rows.append(dict(size='H150', h_mm=case['h_mm'], run=47270394616,
            job=case['job'], case=case['case'], manifest=case['manifest'], stop=case['stop'],
            reason=stop['reason'], exception=stop['exception'],
            accepted_source_components_restored=True, accepted_H060_references_restored=True,
            accepted_H060_point_is_only_an_incoming_source_record=True,
            new_target_reference_factorizations=0, new_target_equilibrium_points=0,
            actual_phase_history_complete=False))
    return dict(schema='q151-four-actual-canonical-history-preparation-stops-v1',
        session='Mech-q151-4f20805d-20261202', source_commit=p['source_commit'],
        entry_sha256=p['entry_sha256'], cases=rows,
        physical_source_integration_or_solver_failure_not_inferred=True,
        original_acceptance_thresholds_unchanged=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, required=True)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    a = parser.parse_args()
    result = receive(a.base, json.loads(a.inputs.read_bytes()))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
