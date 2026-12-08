"""Read measured H040 free270 model feedback alongside the original material search."""
import argparse
import math
from pathlib import Path
import re
from unittest.mock import patch

import contact_H040_soft_free270_measured_model_quality_on_new_fine_gram_directions_4f20805d as w
import read_H040_soft_free270_field_after_either_verified_git_cycle_producer_4f20805d as base

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-h040-free270-new-direction-model-quality-v1'
BASE_READER = ['scripts/read_H040_soft_free270_field_after_either_verified_git_cycle_producer_4f20805d.py',
               'de1b6480682a12200bdda69cef2ef53f986174208b7ca0bbb378862c16212723']
first = base.first


def actual_at(book, point):
    name = 'fields/'+'_'.join(point)+'/g5t4096/observed.json'
    document, ref = book.doc(name)
    actual = document['actual']
    w.check([actual['x_sha256'],actual['d_sha256']] == point and
            actual['source_rule'] == document['rule'] == 'g5t4096',
            'Different measured physical point for direction feedback')
    return actual, ref


def inspect_quality(book, result, epoch, previous, prior_restore, out):
    functions, settings = w.signed_feedback()
    rows = {row['i']:row for row in result['directions']}
    pages, evidence, directions = [], {}, {}
    for i, row in rows.items():
        meta, _, ref = first.h4.arrays(book,row['member'][0],
                                      {'x':(2457,), 'd':(2,), 'g':(2453,), 'delta':(2453,)})
        proof = meta.get(w.KEY)
        if proof is None:
            continue
        curvature = proof['curvature_Nmm']
        w.check(proof['schema'] == w.SCHEMA+'/direction' and proof['epoch'] == epoch and
                proof['owner'] == w.direction_owner(meta) and proof['delta'] == row['delta'] and
                proof['matrix_shape'] == [2453,2453] and proof['generated_shift'] == row['shift'] and
                re.fullmatch(r'[0-9a-f]{64}',proof['unshifted_matrix_sha256']) and
                math.isfinite(proof['direction_norm']) and proof['direction_norm'] > 0 and
                (curvature is None or math.isfinite(curvature)) and
                meta['proposal_model']['frame'] == epoch['frame'] and
                meta['proposal_model']['i'] == i and row['member'] == ref,
                'Different original direction or frozen scalar curvature')
        directions[i] = dict(direction=ref, model=proof, observations=[])

    for name in sorted(book.names):
        match = re.fullmatch(r'surface_search/(\d+)/quality_(.+)_(\d+|local)_(\d+)\.json',name)
        if not match:
            continue
        i = int(match[1])
        rec, ref = book.doc(name)
        page, row = directions[i], rows[i]
        alpha = float.fromhex(match[2])
        w.check(rec['schema'] == w.SCHEMA+'/trial' and rec['direction'] == row['member'] and
                rec['i'] == i and rec['alpha'] == alpha and (match[3],match[4]) == (rec['run_id'],rec['attempt']) and
                name == w.record_name(i,alpha,rec['run_id'],rec['attempt']) and
                rec['parent'] == page['model']['owner'] and rec['delta'] == row['delta'] and
                rec['curvature_Nmm'] == page['model']['curvature_Nmm'] and
                rec['radius_before'] == row['radius'] and math.isfinite(rec['slope_Nmm']) and
                rec['slope_Nmm'] < 0 and math.isfinite(rec['direction_norm']) and rec['direction_norm'] > 0 and
                math.isfinite(rec['tested_step_norm']) and rec['tested_step_norm'] >= 0,
                'Different evaluated trial or original direction metadata')
        trial = next((t for t in row['trials'] if t['alpha'] == alpha and t['point'] == rec['trial']),None)
        w.check(trial is not None, 'Missing original candidate for quality observation')
        par, parent_ref = actual_at(book,row['parent'])
        obs, trial_ref = actual_at(book,trial['point'])
        # The original G5/4096 measure reads this persisted J value and returns
        # exactly 1000*obs['total_potential_J'] to solve for both v[0] and other[0].
        expected = functions.scalar_model(alpha,rec['slope_Nmm'],rec['curvature_Nmm'],
                                          1000*par['total_potential_J'],1000*obs['total_potential_J'])
        accepted = bool(obs['proper_pose'] and obs['constraint_residual'] < 1e-7 and
                        rec['trial_Nmm']-rec['parent_Nmm'] <= 1e-4*alpha*rec['slope_Nmm'])
        after, why = (functions.quality_radius(settings,w.MODE,alpha,rec['direction_norm'],row['radius'],expected)
                      if accepted else (None,None))
        w.check([rec['parent_Nmm'],rec['trial_Nmm']] ==
                [1000*par['total_potential_J'],1000*obs['total_potential_J']] and
                expected == rec['model'] and accepted is rec['accepted'] and
                [after,why] == [rec['radius_after'],rec['radius_reason']],
                'Different physical energies, Armijo decision or recorded radius rule')
        page['observations'].append(dict(source=ref,trial=trial['member'],parent_observation=parent_ref,
                                         trial_observation=trial_ref,actual=rec))
        evidence[name] = dict(bytes=ref[1],sha256=ref[2])

    for prev in previous.get('measured_model_quality',{}).get('directions',[]):
        name, size, checksum = prev['direction']
        w.check(result['members'].get(name) == dict(bytes=size,sha256=checksum),
                'Different previously measured quality direction')
    prefix = re.compile(r'surface_search/\d+/quality_.+\.json')
    for name, identity in prior_restore['members'].items():
        if prefix.fullmatch(name):
            w.check(evidence.get(name) == identity, 'Lost original quality observation')

    for i,page in sorted(directions.items()):
        hist = result['accepted_updates']
        step = hist[i] if i < len(hist) else None
        page['committed_step'] = step
        if step is not None:
            accepted_rows = [v['actual'] for v in page['observations'] if v['actual']['accepted'] and
                v['actual']['alpha'] == step['alpha'] and v['actual']['trial'] == [step['x'],step['d']]]
            w.check(bool(accepted_rows), 'Missing measured model decision for committed step')
            radius = rows[i+1]['radius'] if i+1 in rows else result['accepted_member']['radius']
            w.check(any(v['radius_after'] == radius for v in accepted_rows),
                    'Accepted checkpoint radius differs from its measured update')
        file = 'H040_free270_measured_direction_quality_%03d.json' % i
        first.files.save(out/file,page)
        data = (out/file).read_bytes()
        pages.append(dict(i=i,direction=page['direction'],page=[file,len(data),first.sha256(data).hexdigest()],
                          observations=len(page['observations'])))
    result['measured_model_quality'] = dict(verified=True,epoch=epoch,directions=pages,
        legacy_directions_without_quadratic_feedback=len(rows)-len(directions),
        observed_evaluations=len(evidence),new_material_integrations_for_quality=0,
        matrix_evidence='Original producer stored the unshifted matrix digest and scalar work at direction creation.')


def read(a):
    q = first.producer.signed([str(a.plan),a.plan_sha256])
    w.check(q['base_reader'] == BASE_READER and w.digest(Path(base.__file__)) == BASE_READER[1] and
            q['producer'] == w.self_ref() and q['engine'] == w.ENGINE,
            'Different measured quality reader or physical producer')
    reg = w.expected_origin(q['physical_request'])
    inner = w.signed(reg['inner_request'])
    previous = w.signed(inner['continued_receipt'])
    previous_restore = w.signed(inner['continued_restore'])
    native_read = first.h4.read
    quality_errors = []

    def measured(book, phys, parent):
        result = native_read(book,phys,parent)
        try:
            inspect_quality(book,result,reg['quality_epoch'],previous,previous_restore,a.out)
        except Exception as exc:
            issue = dict(verified=False,error_type=type(exc).__name__,error=str(exc),epoch=reg['quality_epoch'])
            result['measured_model_quality'] = issue
            quality_errors.append(issue)
        return result

    with patch.object(first.h4,'read',measured):
        outcome = base.call_in_scope(base.read, HERE=HERE, SCHEMA=SCHEMA, continued=w)(a)
    # At this point the original source/field reader has written its measured field
    # and any valid restore receipt. An incomplete auxiliary audit stays visible.
    if quality_errors:
        raise ValueError('Measured model quality was not verified: '+quality_errors[0]['error'])
    return outcome


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    read(cli.parse_args())
