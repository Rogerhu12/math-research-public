"""Advance from D150's accepted outgoing 40° through 42.5° and 45° using the original corrector."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np

import amplitude_canonical_D150_F5_history_4f20805d as history
import amplitude_material_increment_predictor_4f20805d as increment

radial, pilot, fields, shared = history.radial, history.pilot, history.fields, history.shared
nested, sweeps, paths, first = history.nested, history.sweeps, history.paths, history.first
require, point_record, table_row = history.require, history.point_record, history.table_row


def save_window(a, contract, rows, degrees, stop=None):
    radial.save(a.out/'local_transition/summary.json', dict(contract=contract,
        original_start_degree=40., requested_controls=degrees[1:], actual_rows=rows,
        two_increment_local_history_complete=len(rows)==3, full_fine_history_inferred=False, stop=stop))


def actual_parent(a, p, tmp):
    spec = p['parent']
    path, manifest = history.manifest_for(a, spec['producer'])
    doc_path = path.parent/'output'/spec['document']
    require(radial.sha(path)==spec['manifest_sha256'] and manifest['source_sha']==spec['source_revision'] and
            manifest['outputs'][spec['document']]['sha256']==radial.sha(doc_path)==spec['document_sha256'],
            'Different accepted D150 parent')
    doc=json.loads(doc_path.read_bytes())
    require(doc['size']=='D150' and doc['degree']==40 and doc['index']==8 and doc['source_stationarity_both']
            and doc['field']==spec['field'] and doc['node_contract']==spec['node_contract']
            and doc['contract']==spec['contract'] and doc['actual_previous_parent']['degree']==35.,
            'The first local increment must start at the actual outgoing D150 40-degree state')
    f=doc['field']
    base, proof=pilot.previous.spectrum.fetch_members(a,spec['producer'],[f['member']],tmp)
    require(proof['members'][f['member']]==f['npz_sha256'] and proof['receipt_sha256']==spec['manifest_sha256'],
            'The accepted 40-degree coefficients changed')
    x=nested.checked_x(base/history.safe(f['member']),f['x_sha256'],doc['node_contract'])
    return doc,x


def restore_local(a, contract, tmp):
    if not a.resume:
        return
    _, mf=history.manifest_for(a,a.resume)
    require(mf['script_sha256']==a.execution_entry_sha256 and a.plan_sha in mf['job']['args'],
            'Different local increment program or parameters')
    names=[n for n in mf['outputs'] if n=='local_window_identity.json' or
           (n.startswith(('local_transition/', 'source_fields/')) and n.endswith(('.npz','.json')))]
    base,proof=pilot.previous.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((base/'local_window_identity.json').read_bytes())['contract']==contract,
            'Different branch or local control sequence')
    for name in names:
        history.copy_member(base,a,name,proof['members'][name])
    radial.save(a.out/'local_window_restoration.json',dict(producer=a.resume,
        manifest_sha256=proof['receipt_sha256'],members=proof['members']))


def compare_at_45(a, p, model, x, fine_doc, temporary):
    spec=p['reference_45']
    path,mf=history.manifest_for(a,spec['producer'])
    event_path=path.parent/'output/boundary_event.json'
    require(radial.sha(path)==spec['manifest_sha256'] and
            mf['outputs']['boundary_event.json']['sha256']==radial.sha(event_path)==spec['document_sha256'],
            'Different 45-degree same-control comparator')
    event=json.loads(event_path.read_bytes())
    require(event['body_size']=='D150' and event['degree']==fine_doc['degree']==45. and
            event['event_contract']==spec['event_contract'] and event['old_path_contract']==p['parent']['contract']
            and event['source_ancestry']['accepted_previous']['field']==p['parent']['field'] and
            all(event['source'][k]['one_sided_KKT_pass'] for k in ('G3','G5')),
            'Different physical branch, control or stationary coarse field')
    f=event['corrected_field']
    folder,proof=pilot.previous.spectrum.fetch_members(a,spec['producer'],[f['member']],temporary)
    require(proof['members'][f['member']]==f['npz_sha256'] and proof['receipt_sha256']==spec['manifest_sha256'],
            'Different measured 45-degree field')
    y=nested.checked_x(folder/history.safe(f['member']),f['x_sha256'],event['event_contract'])
    u=model.jets(x)[0].reshape(-1,3)
    v=model.jets(y)[0].reshape(-1,3)
    w=np.asarray(model.weights,dtype=float).reshape(-1)
    w=w/w.sum()
    du,dv=u-w@u,v-w@v
    left,_,right=np.linalg.svd((du*w[:,None]).T@dv)
    sign=np.ones(3)
    sign[-1]=np.linalg.det(left@right)
    rotation=(left*sign)@right
    rms=lambda diff:float(np.sqrt(w@np.einsum('ij,ij->i',diff,diff)))
    keys=('C_mm','C_over_C0','total_J','membrane_J','bending_J','torque_Nm',
          'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')
    delta={k:{name:fine_doc[k][name]-event['source'][k]['phase_only'][name] for name in keys}
           for k in ('G3','G5')}
    return dict(reference=spec,coarse_field=f,fine_field=fine_doc['field'],
        signed_differences_fine_minus_coarse=delta,
        original_increment_comparison={k:paths.separate(event['source'][k]['phase_only'],fine_doc[k],fine_doc['control'])
                                       for k in ('G3','G5')},
        native_material_area_weighted_rms_mm=rms(u-v),native_rigid_registered_rms_mm=rms(du@rotation-dv),
        proper_alignment_determinant=float(np.linalg.det(rotation)),reference_field_used_as_seed=False)


def advance(a, p, tmp, model, solver, lower_solver, rules, corrector, predictor_proof):
    previous, parent_x=actual_parent(a,p,tmp)
    degrees=[40.,42.5,45.]
    require(p['local_degrees']==degrees and model.scale==p['scale'] and model.h==.6,
            'Different local D150 step')
    contract=nested.signature(dict(entry=a.execution_entry_sha256,plan=a.plan_sha,
        prior=p['parent'],degrees=degrees,scale=model.scale,h=model.h,natural=model.target_reference_contract,
        rules=[r.meta for r in rules]))
    restore_local(a,contract,tmp)
    radial.save(a.out/'local_window_identity.json',dict(contract=contract,parent=p['parent'],
        degrees=degrees,target_reference_contract=model.target_reference_contract,
        original_coarse_history_contract=previous['contract'],original_control_gate=radial.GATE))
    root=a.out/'local_transition'
    root.mkdir(exist_ok=True)
    step,target_h,nout=2.5,model.h,2
    rows=[table_row(0,40.,nout,previous,p['parent']['document'],p['parent']['document_sha256'])]
    start_index = 1
    a.current_G3_layout = nested.signature(dict(rule=rules[0].meta, layout=sweeps.bank.layout(model), h=target_h))
    q = pilot.RememberedMaterialRule(radial.SplitQuadrature(model, rules[0], False), model)
    native_zero = None
    native_args = copy(a)
    native_args.out = a.out / 'D150_native'
    native_contract = model.target_reference_contract
    for index in range(start_index, len(degrees)):
        degree = degrees[index]
        row = dict(degree=degree, target_mm=None)
        parent = dict(index=8 if index == 1 else index - 1, degree=degrees[index - 1], field=rows[-1]['field'],
                      node_contract=rows[-1]['node_contract'], document_sha256=rows[-1]['document_sha256'])
        node = nested.signature(dict(task=contract, index=index, control=row, actual_parent=parent))
        folder = a.out / 'local_transition/points' / f'cycle_{index:03d}'
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / 'point_result.json'
        if destination.exists():
            point = json.loads(destination.read_bytes())
            require(point['contract'] == contract and point['node_contract'] == node and
                    point['actual_previous_parent'] == parent and
                    point['index'] == index and point['degree'] == degree, 'Changed accepted path ancestry')
            if point['source_stationarity_both']:
                point, x = point_record(a, destination, contract)
                rows.append(table_row(index, degree, nout, point, str(destination.relative_to(a.out)),
                                      radial.sha(destination)))
                parent_x = x
                continue
            terminal = point['G3_status'] in (
                'G3_line_search_stalled', 'G3_physical_check_failed', 'G3_assessed')
            if terminal:
                point_record(a, destination, contract)
                save_window(a, contract, rows, degrees, dict(status='unchanged_physical_stop_preserved',
                    index=index, document=str(destination.relative_to(a.out)),
                    document_sha256=radial.sha(destination), G3_status=point['G3_status'],
                    same_state_source_checks_repeated=0))
                return
            # A resumed iterate may supersede the old unresolved point's array.
            # Its signed result remains in the previous artifact, not as a stale new result.
            destination.unlink()
        save_window(a, contract, rows, degrees, dict(status='point_in_progress', index=index))
        if time.monotonic() >= a.deadline:
            save_window(a, contract, rows, degrees, dict(status='time_budget_before_point', index=index))
            raise TimeoutError('Saved the actual phase-history prefix before the next control')
        _, start = increment.choose_start(a, model, solver, row, index, step, degree, parent_x, parent,
            folder, node, contract, corrector.seed, rules[0], nested.signature, sweeps.bank.layout, predictor_proof)
        rec = dict(contract=node, original=dict(index=index, physical_degree=degree, parent=parent,
                   original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
                   initial_projected_start_sha256=radial.digest(start), history=[])
        item = dict(model=model, solver=solver, old=lower_solver, row=row, h=target_h, x=start)
        pre, valid = None, False
        progress = folder / 'progress.json'
        if not progress.exists():
            pre = fields.physical(a, a.out / 'source_fields' / 'G3', model, rules[0], contract,
                                  dict(point=item))['point']
            observation, valid = shared.row_status(model, lower_solver, solver, item, start, pre)
            rec.update(projected_predictor_G3=observation, projected_predictor_G3_valid=valid)
        settled = progress.exists() and json.loads(progress.read_bytes())['status'] in (
            'G3_assessed', 'G3_line_search_stalled', 'G3_physical_check_failed')
        if not valid and not settled and native_zero is None:
            native_zero = first.native_preconditioner(native_args, model, native_contract)
        x, rec = corrector.correct(a, folder, rec, start, row, solver, lower_solver, q, native_zero, pre)
        low_force = first.saved_force(a, folder, 'G3', x, node)
        if low_force is None:
            if pre is not None and radial.digest(x) == pre['identity']:
                low_force = pre['gradient']
            elif getattr(q, 'last', (None, None))[0] == radial.digest(x):
                low_force = q.last[1]
            else:
                _, low_force, _ = q.evaluate(x)
        low = first.force_record(a, folder, 'G3', x, low_force, node)
        fine = fields.physical(a, a.out / 'source_fields' / 'G5', model, rules[1], contract,
                               dict(point=dict(x=x, h=target_h)))['point']
        high, good = shared.row_status(model, lower_solver, solver, item, x, fine)
        high_force = first.force_record(a, folder, 'G5', x, fine['gradient'], node)
        point = dict(schema='q151-D150-local-step-comparison-v1', contract=contract, node_contract=node,
            index=index, degree=degree, size='D150', scale=p['scale'], h_mm=target_h, n_coeff=model.size,
            C0_mm=model.natural_C, material_ring_q=model.grid.q[model.rings].tolist(), control=row,
            actual_previous_parent=parent, field=rec['field'], G3=rec['G3'], G5=high,
            G3_force=low, G5_force=high_force, G3_status=rec['status'],
            source_stationarity_both=bool(rec['G3_valid'] and good),
            source_quadrature=paths.separate(rec['G3'], high, row),
            same_fixed_material_dictionary_for_every_control=True, uncomputed_tail_reused=False,
            complete_deformed_stability_classification=False)
        radial.save(destination, point)
        if not point['source_stationarity_both']:
            save_window(a, contract, rows, degrees, dict(status='physical_source_point_unresolved', index=index,
                         document=str(destination.relative_to(a.out)), document_sha256=radial.sha(destination),
                         G3_status=rec['status'], G3_valid=rec['G3_valid'], G5_valid=good))
            return
        rows.append(table_row(index, degree, nout, point, str(destination.relative_to(a.out)), radial.sha(destination)))
        parent_x = x
        save_window(a, contract, rows, degrees)
    save_window(a, contract, rows, degrees)

    final,_=point_record(a,a.out/rows[-1]['document'],contract)
    require(rows[-1]['degree']==45. and final['actual_previous_parent']['degree']==42.5 and
            final['actual_previous_parent']['document_sha256']==rows[1]['document_sha256'],
            'The two local increments did not use actual successive equilibria')
    radial.save(root/'actual_45_same_control.json',compare_at_45(a,p,model,parent_x,final,tmp))
