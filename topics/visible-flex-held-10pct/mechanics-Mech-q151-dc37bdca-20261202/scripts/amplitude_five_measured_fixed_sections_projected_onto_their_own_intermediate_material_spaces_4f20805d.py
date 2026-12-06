"""Project a measured 3045-coordinate fixed section into its own 3009-coordinate material space."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as middle
import amplitude_H020_fixed60_full_intermediate_field_after_its_eightieth_measured_iterate_4f20805d as resumed
import amplitude_H040_H080_selected_fixed_curve_peak_controls_4f20805d as thick

curve, shared, archive = middle.curve, middle.shared, middle.archive
radial, require = middle.radial, middle.require
TAGS = ('G3', 'G5')
FIELDS = ('H010_60_i03', 'H010_90_i03', 'H020_90_i00', 'H040_4500', 'H080_9000')


def fine_field(a, p, tmp):
    receipt = curve.inputs.document(a, p['measured_table'])
    row = receipt['fields'][p['field']]
    control = row['control']
    body, degree, i = control['body'], control['degree'], control['control_index']
    compact = row['measurements']['material_response']
    require(control['displacement_coordinates'] == 3045 and compact['source_stationarity'] and
            compact['actual_field'] == p['fine_field'] and compact['contract'] == p['fine_contract'],
            'Different measured fine material response')
    registration = p['physical_archive']
    file = tmp / 'measured_fine_field.zip'
    shared.received.source.archive_download(registration, file)
    folder = 'fields/' + (('a%d_i%02d' % (degree,i)) if body in ('H040','H080') else ('i%02d' % i)) + '/'
    with ZipFile(file) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'Duplicate original response member')
        axis = json.loads(z.read('curve_identity.json'))
        original, response_member = archive.raw(z, folder + 'material_midpoint_responses.json')
        response = json.loads(original)
        field = response['actual_field']
        require(archive.signature(axis['inputs']) == axis['contract'] and
                response['contract'] == compact['contract'] and response['actual_field'] == compact['actual_field'] and
                response['physical_coefficients'] == 3045 and response['measured_fixed_directions'] == 3037 and
                response['degree'] == degree and response['h_mm'] == compact['h_mm'] and
                response['target_C_mm'] == compact['target_C_mm'] and response['source_stationarity'],
                'Different physical owner, fixed section or saved fine field')
        parent = response['original_2985_parent']
        material_contract = ([axis['contract'],degree,i,parent['x_sha256']] if body in ('H040','H080')
                             else [axis['contract'],i,parent['x_sha256']])
        require(archive.signature(material_contract) == response['contract'], 'Different source control or physical parent')
        for tag in TAGS:
            measured = response['measured_sources'][tag]
            require(measured['qualified'] and all(measured[k] == v for k,v in compact['measured_sources'][tag].items()),
                    'Fine response differs from the independently received source')
        arrays, field_member = archive.arrays(z, folder + field['member'], field['sha256'])
        with arrays:
            x = arrays['x'].copy()
            require(x.shape == arrays['g'].shape == (3045,) and radial.digest(x) == field['x_sha256'] and
                    radial.digest(arrays['g']) == field['g_sha256'] and str(arrays['contract']) == response['contract'],
                    'Different measured fine field vector or gradient')
    file.unlink()
    return control, axis, response, x, dict(archive=registration, response=response_member, field=field_member)


def frames(a, p, tmp, control, response, axis):
    h, degree = response['h_mm'], control['degree']
    spec = axis['inputs']
    if control['body'] in ('H040','H080'):
        wrapper = curve.inputs.document(a, p['original_model'])
        selection = curve.inputs.document(a, wrapper['original_selection'])
        require(wrapper['body'] == control['body'] and all(radial.sha(a.base / n) == v for n,v in wrapper['operators'].items()),
                'Different registered positive-control producer')
        old, model, frame, rules, full_D, full_W, _, reference = thick.frames(a, selection, tmp)
        natural = reference['old']['old_matrix_sha256']
        require(selection['body'] == control['body'] and natural == spec['reference'] and
                radial.digest(frame['transform']) == spec['transform'], 'Different original thick-shell material frame')
    else:
        physical = shared.document(a, p['original_model'])
        require(all(radial.sha(a.base/k) == v for k,v in physical['operators'].items()), 'Different thin-shell material source')
        old, model, frame, rules, _, _, full_D, full_W, _, reference = curve.model_and_frames(a, physical, tmp, degree, h)
        natural = reference['original_natural_reference']['old_matrix_sha256']
        require(natural == spec['old_reference'] == physical['accepted_joint_matrix_sha256'] and
                reference['material_chart']['transformation_sha256'] == spec['midpoint_transform'],
                'Different original thin-shell material frame')
    require(old.h == model.h == h and spec['body'] == control['body'] and old.scale == 1. and
            (old.legacy.size,old.size,model.size) == (2985,3009,3045) and
            full_D.shape == (3045,3037) and full_W.shape == (3045,3039) and
            [r.meta for r in rules] == spec['source_rules'] and [r.meta['order'] for r in rules] == [3,5] and
            np.array_equal(old.canonical_indices, np.arange(15,39)), 'Different nested material spaces or integration rules')
    # The retained columns are the original fixed-C/S and pose subspaces. All
    # angles rotate the same two physical equatorial rows without changing their null space.
    solver = radial.PathSolver(old,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    D = solver.control(degree,True)[6]
    W = solver.W
    off, A = old.projected_equator(np.deg2rad(degree))
    of, Af = model.projected_equator(np.deg2rad(degree))
    require(D.shape==(3009,3001) and W.shape==(3009,3003) and
            max(np.max(abs(off-of)),np.max(abs(A-Af[:,:3009]))) < 1e-9 and
            max(np.max(abs(A@D)),np.max(abs(old.gauge@W)),np.max(abs(Af@full_D))) < 1e-8 and
            not np.any(full_D[3009:,:3001]) and not np.any(full_W[3009:,:3003]), 'Different retained constrained subspace')
    return old, model, rules, natural, off, A, SimpleNamespace(D=D, W=W, added=full_D[:,-36:])


def project(old, model, off, A, frame, xf, target):
    added = frame.added
    coefficients = np.linalg.solve(added[3009:], xf[3009:])
    removed = added @ coefficients
    x = xf[:3009] - removed[:3009]
    actual = xf - np.r_[x,np.zeros(36)]
    tail_error = float(np.max(abs(actual-removed)))
    orthogonality = float(np.max(abs(frame.D.T @ (model._reference @ removed)[:3009])))
    allowed = float(max(np.max(abs(old.gauge@x)), np.max(abs(off+A@x-[target,0.]))))
    require(np.all(np.isfinite(x)) and tail_error <= 1e-10 and allowed <= 1e-8 and
            orthogonality <= 1e-5 * max(1.,np.linalg.norm(coefficients,1)),
            'Natural projection failed to preserve the physical section')
    return x, dict(method='Remove the original 36 H0-orthogonal fixed-section complement coefficients',
        fine_x=radial.digest(xf), projected_x=radial.digest(x), removed_coefficients=coefficients.tolist(),
        largest_tail_error=tail_error, natural_projection_cross_inf=orthogonality, constraint_error_mm=allowed)


def run(a, p, tmp):
    require(p['field'] in FIELDS and all(radial.sha(a.base/k) == v for k,v in p['operators'].items()),
            'Different measured control or numerical implementation')
    a.tmp = tmp
    control, axis, fine, xf, members = fine_field(a, p, tmp)
    old, model, rules, natural, off, A, frame = frames(a,p,tmp,control,fine,axis)
    target = dict(degree=control['degree'],target_mm=fine['target_C_mm'])
    x, projection = project(old,model,off,A,frame,xf,target['target_mm'])
    ident = dict(plan=a.plan_sha,control=control,natural_H0=natural,measured_fine=fine['actual_field'],
                 fine_contract=fine['contract'], projected_x=radial.digest(x), source_rules=[r.meta for r in rules])
    restore = shared.held.native.bind(middle.restore,__file__=__file__)
    restore(a,ident,tmp)
    radial.save(a.out/'intermediate_identity.json',ident)
    branch = copy(a)
    branch.out = a.out/'fields'/('i%02d' % control['control_index'])
    branch.out.mkdir(parents=True,exist_ok=True)
    contract = archive.signature([ident,control['control_index']])
    summary = dict(control=control,target=target,natural_H0=natural,projection=projection,original_fine=members,
        fine_field=fine['actual_field'],fine_report=members['response'],
        physical_coordinates=3009,allowed_directions=3001,max_hessian_actions=24,stationary=False)
    file = a.out/'actual_projected_middle_material_response.json'
    radial.save(file,summary)
    cache = None
    try:
        try:
            cache = shared.correct.transport.MappedSampleCache(old,dict(plan=a.plan_sha,physical=3009),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original = old.uncached_sample
            old.sample_cache = cache
        except OSError as exc:
            radial.save(a.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
        observed, gradients, origins = {}, {}, {}
        for tag,rule in zip(TAGS,rules,strict=True):
            source = shared.joint.coords.column.Source(old,rule,branch,contract)
            obs,g,_ = source.evaluate(x)
            require(g.shape == (3009,) and np.all(np.isfinite(g)), 'Different projected field source gradient')
            gradients[tag], origins[tag] = g, source.latest
            observed[tag] = shared.joint.observe(old,off,A,frame.D,frame.W,x,g,target,obs)
            observed[tag]['maximum_surface_abs'] = max(observed[tag]['quadrature_exterior_abs'],observed[tag]['quadrature_interior_abs'])
            summary['projected_initial_sources'] = dict(observed)
            summary['projected_initial_provenance'] = dict(origins)
            radial.save(file,summary)
        output = branch.out/'material_midpoint_responses.json'
        state = json.loads(output.read_bytes()) if output.exists() else None
        if state is None or not state['source_stationarity']:
            resumed.corrector()(branch,old,off,A,frame.D,frame.W,x,gradients,dict(controls=target,source=observed),
                                origins,rules,contract,np.empty((3009,0)))
        if output.exists():
            state = json.loads(output.read_bytes())
            require(state['contract']==contract and state['physical_coefficients']==3009 and
                    state['measured_fixed_directions']==3001, 'Different solved intermediate field')
            state['displacement_spaces'] = [3009,3045]
            state['scope'] = '3009-coordinate fixed-section equilibrium from the natural projection of its measured 3045 field'
            if 'held_and_midpoint_comparison' in state:
                state['projected_seed_to_relaxed_3009'] = state.pop('held_and_midpoint_comparison')
            if 'original_field_reused' in state:
                state['projected_seed_reused'] = state.pop('original_field_reused')
            radial.save(output,state)
            summary.update(stationary=bool(state['source_stationarity']),actual_field=state['actual_field'],
                           material_response=dict(member=str(output.relative_to(a.out)),sha256=radial.sha(output)))
            if summary['stationary']:
                summary['G3_to_G5'] = state['between_two_integrations']
                summary['actual_3009_to_actual_3045'] = {k:shared.held.joint.comparisons(state['measured_sources'][k],
                    fine['measured_sources'][k]) for k in TAGS}
    except TimeoutError as exc:
        summary['stop'] = str(exc)
    finally:
        old.sample_cache = None
        if cache is not None:
            cache.close()
        progress = branch.out/'correction/progress.json'
        if progress.exists():
            record = json.loads(progress.read_bytes())
            require(record['contract'] == contract, 'Different saved correction history')
            summary.update(current=record['field'],current_rule=record['source'],history_steps=len(record['history']))
            if record.get('stop'):
                summary['stop'] = record['stop']
        radial.save(file,summary)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
