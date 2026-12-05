"""Complete the H.6 midpoint section from its measured current-field forces and natural action."""
from copy import copy
import inspect
from io import BytesIO
import json
from pathlib import Path
import time
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H060_half0_actual_equator_rows_and_material_phase_midpoints_4f20805d as equator
import read_H060_actual_half0_source_rows_and_material_cursors_4f20805d as audit
from amplitude_source_section_4f20805d import forms

old = equator.previous
mid, radial, require = old.mid, old.radial, old.require
GROUPS = {'bulk_2970': (0, 2970), 'legacy_15': (2970, 2985),
          'canonical_24': (2985, 3009), 'midpoint_36': (3009, 3045)}
GATE = 2.e-8


def recover(a, p, request, report, tmp):
    archive_plan = json.loads(audit.original(a.base / p['source_request'][0], p['source_request'][1]))
    require(archive_plan['archive_id'] == report['archive'] == p['source_archive_id'] and
            archive_plan['source_plan'] == p['physical_request'] and report['contract'] == p['source_contract']
            and report['accepted_correction'] is None and report['stored_response'] is None and
            report['original_stopping_records']['incomplete.json']['reason'] ==
            'Different assembled full natural action on these physical directions',
            'Different measured stop or source contract')
    path = tmp / 'original_material_work.zip'
    audit.archive_download(archive_plan, path)
    with ZipFile(path) as archive:
        require(audit.read_case(archive, archive_plan, request) == report,
                'Archived current-field work differs from its accepted readback')
        for tag, total in [('G3', 328), ('G5', 556)]:
            name = 'sources/' + tag + '_increment.npz'
            record = report['cursor_by_source'][tag]
            body = archive.read(name)
            require(record['blocks'] == record['total'] == total and
                    audit.digest(body) == record['sha256'] == report['members'][name]['sha256'],
                    'Different finished source payload ' + tag)
            target = a.out / name
            target.parent.mkdir(exist_ok=True, parents=True)
            tmp_file = target.with_suffix('.part')
            tmp_file.write_bytes(body)
            tmp_file.replace(target)
    path.unlink()
    if a.resume:
        target, manifest = old.survey.history.manifest_for(a, a.resume)
        require(manifest['script_sha256'] == radial.sha(Path(__file__)) and
                a.plan_sha in manifest['job']['args'], 'Different restart of the natural border')
        names = [name for name in manifest['outputs']
                 if name == 'identity.json' or name.startswith(('natural_border/', 'correction/'))]
        if names:
            root, source = old.native.archive.fetch_members(a, a.resume, names, tmp)
            require(source['receipt_sha256'] == radial.sha(target) and
                    json.loads((root/'identity.json').read_bytes())['contract'] == report['contract'],
                    'Different field in the border restart')
            for name in names:
                if name != 'identity.json':
                    old.survey.history.copy_member(root, a, name, source['members'][name])


def material_block(model, rule, chart, side, part, frame):
    tile = mid.pieces.ChartBlock(rule, chart, side, part)
    views = []
    sampler = model.canonical.sample
    def capture(*args, **kwargs):
        view = sampler(*args, **kwargs)
        views.append(view)
        return view
    with patch.object(model.canonical, 'sample', capture):
        (block, jacobian, _), = radial.SplitQuadrature(model, tile, False).blocks()
    require(len(views) == 1 and block.h == .6 and len(block.basis.extra) == 39 and
            block.basis.size == 2970, 'Different physical midpoint tangent')
    view = views[0]
    q, w, u, wu = tile.integration(chart, side)
    require(np.array_equal(q, block.grid.q) and np.array_equal(u, block.grid.u)
            and np.array_equal(q, view.grid.q) and np.array_equal(u, view.grid.u),
            'Canonical and joined sources use different material samples')
    q_weight = w[:, None] * wu[None, :]
    can_jac = forms(view.grid.y0)[3]
    weights = block.s.weights
    require(np.allclose(weights, jacobian*q_weight, rtol=1e-14, atol=0.) and
            np.isfinite(can_jac).all(), 'Unexpected source measure')
    y0 = block.grid.y0
    jet_diff = np.max(abs(y0-view.grid.y0), axis=(1,2,3))/np.maximum(1., np.max(abs(y0), axis=(1,2,3)))
    metrics = np.r_[jet_diff, np.max(abs(weights-can_jac*q_weight)) /
                    max(1., np.max(abs(weights)))]
    columns, err, replay, _ = mid.angles.block_columns(model.canonical, view, chart, side, frame)
    require(np.max(jet_diff) < 1.e-9 and max(np.max(err), np.max(replay)) <= mid.angles.material.SAMPLER_GATE,
            'Different reference surface or material six-jets')
    return block, columns, metrics, (radial.digest(weights), radial.digest(can_jac*q_weight))


def group_actions(full_B, Q, action, probe):
    predicted = np.r_[full_B@probe, Q@probe]
    scale = max(1., np.linalg.norm(action))
    details = {}
    for key, (first, last) in GROUPS.items():
        known, reconstructed = action[first:last], predicted[first:last]
        diff = np.linalg.norm(known-reconstructed)
        details[key] = dict(row_range=[first,last], actual_norm=float(np.linalg.norm(known)),
                            predicted_norm=float(np.linalg.norm(reconstructed)),
                            absolute_difference=float(diff), difference_over_full_action=float(diff/scale),
                            actual_sha256=radial.digest(known), predicted_sha256=radial.digest(reconstructed))
    return details, float(np.linalg.norm(action-predicted)/scale)


def selected_groups(details, total_error):
    if total_error <= GATE:
        return []
    remaining = dict((k, v['difference_over_full_action']) for k, v in details.items())
    result = []
    # Keep the already measured 15-by-36 block whenever the remaining error budget permits.
    ordering = sorted(remaining, key=remaining.get, reverse=True)
    if remaining['legacy_15'] < .9*GATE:
        ordering.remove('legacy_15')
        ordering.append('legacy_15')
    for key in ordering:
        if np.linalg.norm(list(remaining.values())) <= .9*GATE:
            break
        result.append(key)
        remaining.pop(key)
    return result


def compare_two_thicknesses(a, model, frame, rows, rule, actual, B, Q, probe):
    data = []
    for spec in a.donor_specs:
        h = spec['h_mm']
        replay = equator.read_record(a, spec['rule_replay'])
        record = equator.read_record(a, spec['source_frame'])
        if h == .2:
            require(record['contract'] == spec['contract'] and record['all_old_square_entries_reused']
                    and record['natural_block_action_relative'] <= GATE,
                    'Different H.2 raw natural block')
            chart = record['geometric_reconstruction']
        else:
            require(h == .8 and record['contract'] == spec['contract'] and record['h_mm'] == .8,
                    'Different H.8 raw natural block')
            chart = record['field_and_midpoint_chart']
        require(replay['h_mm'] == h and replay['single_natural_reference']['old_matrix_sha256'] ==
                spec['reference_sha256'], 'Different reference coordinates in the thickness comparison')
        path = a.donor_tmp / ('natural_'+str(h)+'.zip')
        audit.archive_download(spec['archive'], path)
        try:
            with ZipFile(path) as ar:
                body = ar.read(spec['member'])
            require(audit.digest(body) == spec['member_sha256'], 'Changed signed natural cross or self block')
            with np.load(BytesIO(body), allow_pickle=False) as z:
                require(str(z['contract']) == spec['contract'] and
                        str(z[spec['reference_key']]) == spec['reference_sha256'] and
                        z['cross'].shape == (3009,36) and z['self_block'].shape == (36,36) and
                        np.isfinite(z['cross']).all() and np.isfinite(z['self_block']).all(),
                        'Wrong unwhitened physical border')
                data.append((z['cross'].copy(), z['self_block'].copy(), dict(h_mm=h,
                    archive=spec['archive']['archive_id'], signed_member_sha256=spec['member_sha256'],
                    measured_chart=chart, source_rule_equal=replay['source_rules'][0] == rule.meta,
                    transform_equal=chart['transformation_sha256'] == radial.digest(frame['transform']),
                    centers_equal=chart['canonical_centers_sha256'] == radial.digest(frame['centers']),
                    same_raw_old_rows=chart['joint_rows_sha256'] == radial.digest(np.vstack((model.gauge,model.observables))),
                    same_raw_midpoint_rows=chart['raw_extra_rows_sha256'] == radial.digest(rows))))
        finally:
            path.unlink(missing_ok=True)
    require([x['h_mm'] for _,_,x in data] == [.2,.8], 'Wrong thickness order')
    Bp = 1.4*data[0][0]+.4*data[1][0]
    Qp = 1.4*data[0][1]+.4*data[1][1]
    groups, error = group_actions(Bp,Qp,actual['action'],probe)
    difference = Bp[2970:2985]-actual['cross15']
    return dict(source_records=[z for _,_,z in data], weights=[1.4,.4], physical_h_mm=.6,
                group_action_comparison=groups, full_action_difference_relative=error,
                difference_from_15_measured_rows_norm=float(np.linalg.norm(difference)),
                difference_from_15_measured_rows_max_abs=float(np.max(abs(difference))),
                difference_from_original_cross_norm=float(np.linalg.norm(Bp-B)),
                difference_from_original_self_block_norm=float(np.linalg.norm(Qp-Q)),
                used_as_target_operator=False)


def natural_rows(a, model, rule, frame, rows, actual, full_B, Q, probe, contract):
    proof = a.out / 'natural_border'
    proof.mkdir(exist_ok=True, parents=True)
    initial, error = group_actions(full_B, Q, actual['action'], probe)
    selected = selected_groups(initial, error)
    reg = dict(contract=contract, source_rule=rule.meta, field='natural configuration',
               physical_thickness_mm=.6, chart_sha256=radial.digest(frame['transform']),
               midpoint_rows=36, cached_HVP_sha256=radial.digest(actual['action']),
               observed_cross15_sha256=radial.digest(actual['cross15']), probe_sha256=radial.digest(probe),
               original_group_work=initial, original_full_relative=error, full_relative_gate=GATE,
               measured_again=selected, G3_current_field_blocks_reused=328, G5_current_field_blocks_reused=556)
    radial.save(proof/'groups.json', reg)
    diagnostic = proof/'two_thicknesses.json'
    if not diagnostic.is_file():
        try:
            comparison = compare_two_thicknesses(a,model,frame,rows,rule,actual,full_B,Q,probe)
        except (OSError, ValueError, KeyError) as exc:
            comparison = dict(status='unavailable', reason=str(exc), used_as_target_operator=False)
        radial.save(diagnostic, dict(contract=contract, **comparison))
    if not selected:
        return full_B, Q
    all_rows = np.vstack((full_B, Q))
    ids = np.concatenate([np.arange(*GROUPS[k]) for k in selected])
    sums = np.zeros((len(ids), 36))
    zero = np.zeros(3009)
    samples = mid.blocks.spans(rule)
    require(len(samples) == 328, 'Changed order-three natural rule')
    sig = old.survey.nested.signature([contract, rule.meta, selected, reg['chart_sha256'],
                                       reg['cached_HVP_sha256'], radial.digest(all_rows), radial.sha(Path(__file__))])
    cursor = proof/'partial.npz'
    begin, chain, metrics = 0, sig, np.zeros(7)
    if cursor.is_file():
        with np.load(cursor, allow_pickle=False) as z:
            begin, chain = int(z['done']), str(z['weight_chain'])
            require(str(z['contract']) == sig and np.array_equal(z['row_ids'], ids) and
                    0 <= begin <= 328 and z['cross'].shape == sums.shape and z['metrics'].shape == metrics.shape and
                    np.isfinite(z['cross']).all() and np.isfinite(z['metrics']).all(),
                    'Different natural row checkpoint')
            sums, metrics = z['cross'].copy(), z['metrics'].copy()
    for done, (chart, side, part) in enumerate(samples[begin:], begin+1):
        block, v, measured, digests = material_block(model, rule, chart, side, part, frame)
        metrics = np.maximum(metrics, measured)
        chain = old.survey.nested.signature([chain, done, chart, int(side), *digests])
        J = mid.derivative_layout(v)
        weighted = mid.local_material_tangent(block, zero)@J
        nr, nt = weighted.shape[:2]
        offset = 0
        for key in selected:
            first, last = GROUPS[key]
            rows = sums[offset:offset+last-first]
            offset += last-first
            if key == 'bulk_2970':
                bulk = copy(block.basis)
                bulk.extra = []
                for j in range(36):
                    load = weighted[...,j].reshape(nr,nt,5,3).transpose(2,0,1,3)
                    rows[:,j] += bulk.adj(load)
            else:
                left = J if key == 'midpoint_36' else mid.derivative_layout(
                    np.stack(block.basis.extra[first-2970:last-2970]))
                rows += left.reshape(-1,last-first).T @ weighted.reshape(-1,36)
        if done % 8 == 0 or done == len(samples) or time.monotonic() >= a.deadline:
            mid.checkpoint(cursor, contract=sig, done=done, row_ids=ids, cross=sums, metrics=metrics,
                           weight_chain=chain)
            if done < len(samples) and time.monotonic() >= a.deadline:
                raise TimeoutError('Saved the measured natural rows through block '+str(done))
    all_rows[ids] = sums
    B, new_Q = all_rows[:3009], all_rows[3009:]
    final, error = group_actions(B, new_Q, actual['action'], probe)
    reg.update(final_group_work=final, final_full_relative=error, updated_cross_sha256=radial.digest(B),
               updated_self_block_sha256=radial.digest(new_Q), actual_weight_chain=chain,
               maximum_relative_reference_six_jet_difference=metrics[:6].tolist(),
               maximum_absolute_weight_difference_scaled_by_max_one_and_tile_weight=float(metrics[6]),
               completed_natural_blocks=328, saved_original_current_work_changed=False)
    radial.save(proof/'groups.json', reg)
    require(error <= GATE, 'Current natural block does not reproduce the archived full physical action')
    return B, new_Q


def work(a, p, tmp):
    require(list(GROUPS) == p['groups'] and all(radial.sha(a.base/n) == v for n,v in p['source_programs'].items()),
            'Different material source implementation')
    name, fingerprint = p['physical_request']
    request = json.loads(audit.original(a.base/name, fingerprint))
    report = equator.read_record(a, p['successful_archive_read'])
    recover(a, p, request, report, tmp)
    physical = copy(a)
    physical.plan_sha, physical.plan = fingerprint, a.base/name
    physical.resume = None
    physical.donor_specs, physical.donor_tmp = p['reference_comparisons'], tmp
    source_code = inspect.getsource(old.work)
    anchor = '    prediction=np.r_[full_B@probe,Q@probe]'
    update = '    full_B,Q=natural_rows(a,old,rules[0],F,rows,actual,full_B,Q,probe,contract)\n'+anchor
    require(source_code.count(anchor) == 1, 'Different original natural-action assembly')
    source_code = source_code.replace(anchor, update)
    source_code = source_code.replace('home_wall_archived_cross_rows=2994,computed_cross_shape=[15,36],',
                                      "natural_row_audit='natural_border/groups.json',original_measured_cross_shape=[15,36],")
    def restored_contract(args, contract, temp):
        require(contract == report['contract'] and all(
            radial.sha(args.out/'sources'/(tag+'_increment.npz')) == rd['sha256']
            for tag,rd in report['cursor_by_source'].items()), 'Different incoming saved current-field terms')
    scope = dict(old.work.__globals__, phase_frame=equator.phase_frame,
                 resume=restored_contract, natural_rows=natural_rows)
    exec(compile(source_code, old.__file__, 'exec'), scope)
    return scope['work'](physical, request, tmp)


if __name__ == '__main__':
    old.native.bind(old.held.joint.main, run=work)()
