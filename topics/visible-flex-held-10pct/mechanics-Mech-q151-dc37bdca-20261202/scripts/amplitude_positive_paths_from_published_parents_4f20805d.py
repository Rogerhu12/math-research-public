"""Resume the signed two-parent solver from a Git-identified published archive receipt."""
from hashlib import sha1, sha256
import json
from pathlib import Path

import amplitude_stepwise_two_parent_predictor_4f20805d as predictor

require = predictor.require


def work(args, plan, temporary):
    require(predictor.radial.sha(Path(predictor.__file__)) == plan['two_parent_worker_sha256'],
            'Different secant solver')
    identity = plan['published_parent']
    run, attempt, case, _, _ = identity['producer'].split('/')
    case_dir = args.base / 'results' / 'runs' / run / f'extension-{attempt}-{case}'
    raw = (case_dir / 'run.json').read_bytes()
    header = f'blob {len(raw)}\0'.encode('ascii')
    require(len(raw) == identity['manifest_bytes']
            and sha1(header + raw, usedforsecurity=False).hexdigest() == identity['manifest_git_blob'],
            'Different official Git object for the producer manifest')
    receipt_hash = sha256(raw).hexdigest()
    output = json.loads(raw)['outputs']
    path_summary = case_dir / 'output' / 'path_summary.json'
    summary_hash = predictor.radial.sha(path_summary)
    require(summary_hash == identity['summary_sha256'] == output['path_summary.json']['sha256'],
            'Different officially signed path summary')
    states = json.loads(path_summary.read_bytes())['states']
    for group, expected_index in [('incoming', min(plan['indices'])-1),
                                  ('secant_earlier', min(plan['indices'])-2)]:
        expected = {f'{c}-a{d}-i{expected_index:02d}' for c in plan['case_labels'] for d in plan['degrees']}
        require(set(plan[group]) == expected, 'Incomplete incoming history')
        for label, item in plan[group].items():
            state = states[label]
            field = state['field']
            require(item['producer'] == identity['producer'] and state['chain_source_qualified']
                    and item['document'] == state['result'] and item['field'] == field
                    and item['document_sha256'] == state['result_sha256'] == output[item['document']]['sha256']
                    and field['npz_sha256'] == output[field['member']]['sha256']
                    and 'manifest_sha256' not in item, 'Changed predecessor source ' + label)
            item['manifest_sha256'] = receipt_hash
    predictor.radial.save(args.out/'bound_published_parents.json',
        dict(producer=identity['producer'], manifest_git_blob=identity['manifest_git_blob'],
             manifest_sha256=receipt_hash, summary_sha256=summary_hash,
             two_parent_worker_sha256=plan['two_parent_worker_sha256']))
    # The original node and restore contracts use the file actually invoked by Actions.
    predictor.bind(predictor.work, __file__=__file__)(args, plan, temporary)


if __name__ == '__main__':
    predictor.bind(predictor.main, work=work)()
