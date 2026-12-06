"""Relax the H150/.1 or .2 mm zero-angle curve, reusing its own natural A and accepted half field."""
from copy import copy
import csv
import json
from pathlib import Path
import time

import numpy as np

import amplitude_H010_H020_zero_angle_preserved_curves_and_natural_origin_4f20805d as inputs
import amplitude_H010_H020_zero_angle_original_material_sweep_4f20805d as material
import amplitude_H010_own_saved_material_border_4f20805d as own_H010

shared = inputs.shared
joint, mid, radial, require = shared.joint, shared.mid, shared.radial, shared.require
METRICS = ('total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N',
           'S_constraint_reaction_N','torque_Nm','quadrature_mid_abs',
           'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')
PRIORITY = (13,11,1,23,24,6,18,2,3,4,5,7,8,9,10,14,15,16,17,19,20,21,22)


def restore(a,tmp):
    if not a.resume:
        return None
    path,manifest = mid.history.manifest_for(a,a.resume)
    require(manifest['script_sha256'] == radial.sha(Path(__file__)) and
            a.plan_sha in manifest['job']['args'], 'Different fixed-curve continuation')
    names = [n for n in manifest['outputs']
             if n == 'curve_identity.json' or n.startswith(('curve_sources/','fields/'))]
    root,proof = mid.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256'] == radial.sha(path), 'Different actual continuation manifest')
    old_identity = json.loads((root/'curve_identity.json').read_bytes())
    for name in names:
        mid.history.copy_member(root,a,name,proof['members'][name])
    return old_identity


def model_and_frames(a,physical,tmp,degree,h_mm):
    make = own_H010.owner.own_model if h_mm == .1 else shared.old_model
    old,solver,rules,reference = make(a,physical,tmp)
    frame,selected,correction,record = shared.measure.frame(a,physical,tmp,old)
    rows,_,_,_ = mid.angles.native_rows(old.canonical,frame)
    border = (own_H010.original_border(a,physical,tmp,rules,record) if h_mm == .1
              else shared.existing_border(a,physical,tmp))
    require(border is not None and old.size == 3009 and old.legacy.size == 2985 and old.h == h_mm and
            old.scale == 1 and np.array_equal(old.canonical_indices,np.arange(15,39)),
            'Different own-thickness retained physical dictionary or missing measured natural border')
    model = joint.combined(old,frame,rows,border['cross'],border['self_block'])
    off0,A0 = model.projected_equator(0.)
    D0 = solver.control(0.,True)[6]
    def augment(original,upper,lower,constraints):
        added = np.vstack((border[upper],border[lower]))
        require(added.shape == (3045,36), 'Different actual natural complement')
        action = model._reference @ added
        cross = float(np.max(abs(original.T@action[:3009])))
        gram = float(np.max(abs(added.T@action-np.eye(36))))
        constraint = float(np.max(abs(constraints@added)))
        require(cross <= 1.e-5 and gram <= 1.e-5 and constraint <= 1.e-8,
                'Original material complement changed its physical metric or constraints')
        basis = np.block([[original,border[upper]],[np.zeros((36,original.shape[1])),border[lower]]])
        return basis,dict(retained_cross=cross,whitening_error=gram,constraint_error=constraint)
    if h_mm == .1:
        off0,A0,D,W,checked = joint.frames(model,solver,rows,border['cross'],border['self_block'])
        fixed,body = checked['fixed_C_S'],checked['six_pose']
    else:
        D,fixed = augment(D0,'fixed_old','fixed_new',np.vstack((model.gauge,A0)))
        W,body = augment(solver.W,'pose_old','pose_new',model.gauge)
    require(D.shape == (3045,3037) and W.shape == (3045,3039), 'Different fully resolved physical ranks')
    feasible = np.vstack((np.zeros((3009,36)),np.eye(36)))
    feasible[selected] = correction
    remainder = feasible-D@(D.T@(model._reference@feasible))
    off,A = model.projected_equator(np.deg2rad(degree))
    before,old_A = old.projected_equator(np.deg2rad(degree))
    angle = np.deg2rad(2*degree)
    rotation = np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    require(np.max(abs(A[:,:3009]-old_A)) < 1.e-9 and np.max(abs(off-before)) < 1.e-9 and
            np.max(abs(A-rotation@A0)) < 1.e-9 and np.max(abs(off-rotation@off0)) < 1.e-9 and
            np.max(abs(A@D)) < 1.e-8 and np.max(abs(A@feasible)) < 1.e-8,
            'Original amplitude and phase controls differ after frame augmentation')
    return old,model,frame,rules,off,A,D,W,remainder,dict(
        original_natural_reference=reference,material_chart=record,
        fixed_C_S=fixed,six_pose=body,old_natural_entries_reused=True,
        measured_natural_border=border['provenance'] if h_mm == .1 else physical['natural_archive'])


def short_result(doc,path=None):
    pair = doc['original_2985_to_3045'] if 'original_2985_to_3045' in doc else doc['held_and_midpoint_comparison']
    return dict(C_mm=doc['target_C_mm'],x=doc['actual_field']['x_sha256'],
        stationary=doc['source_stationarity'],reused=doc['original_field_reused'],
        iterations=doc['correction_iterations'],spaces=doc['displacement_spaces'],
        G5={k:doc['measured_sources']['G5'][k] for k in METRICS},
        spatial_G5={k:[pair['G5'][k]['abs_difference'],pair['G5'][k]['relative_to_second'],
                       pair['G5'][k]['passes_2pct'],pair['G5'][k]['zero_denominator']] for k in METRICS},
        quadrature={k:[doc['between_two_integrations'][k]['abs_difference'],
                      doc['between_two_integrations'][k]['relative_to_second'],
                      doc['between_two_integrations'][k]['passes_2pct'],
                      doc['between_two_integrations'][k]['zero_denominator']] for k in METRICS},
        file=path)


def save_summary(path,value):
    text = json.dumps(value,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n'
    pending = path.with_suffix('.pending')
    pending.write_text(text,encoding='utf8')
    pending.replace(path)


def write_csv(a,summary):
    columns=['i','C_mm','stationary','coarse_coefficients','fine_coefficients','field_sha256']
    columns += [key for key in METRICS if key != 'C_mm']
    columns += [k+'_spatial_2pct' for k in METRICS]
    columns += [k+'_source_2pct' for k in METRICS]
    path = a.out/(summary['body']+'_'+str(summary['degree'])+'_fixed_amplitude_material_curve.csv')
    temporary = path.with_suffix('.pending')
    with temporary.open('w',newline='',encoding='utf8') as stream:
        writer = csv.DictWriter(stream,fieldnames=columns)
        writer.writeheader()
        for i,value in sorted(summary['results'].items(),key=lambda item:int(item[0])):
            row=dict(value['G5'],i=int(i),stationary=value['stationary'],
                     coarse_coefficients=value['spaces'][0],fine_coefficients=value['spaces'][1],
                     field_sha256=value['x'])
            for family,suffix in [('spatial_G5','_spatial_2pct'),('quadrature','_source_2pct')]:
                for key,result in value[family].items():
                    row[key+suffix] = '' if result[3] else result[2]
            writer.writerow(row)
    temporary.replace(path)


def run(a,p,tmp):
    require(p['body'] in ('H010','H020') and p['h_mm'] == {'H010':.1,'H020':.2}[p['body']] and p['degree'] == 0 and
            tuple(p['priority']) == PRIORITY and set(PRIORITY) == set(inputs.TARGETS),
            'Different physical curve or scheduled controls')
    require(all(radial.sha(a.base/name) == value for name,value in p['operators'].items()),
            'Changed registered field or material implementation')
    a.tmp = tmp
    previous = restore(a,tmp)
    fields,records,midpoint,physical = inputs.original_fields(a,p,tmp)
    require(all(radial.sha(a.base/name) == value for name,value in physical['operators'].items()),
            'Changed original own-thickness material implementation')
    old,model,frame,rules,off,A,D,W,remainder,reference = model_and_frames(a,physical,tmp,p['degree'],p['h_mm'])
    for tag,rule in zip(('G3','G5'),rules,strict=True):
        measured = (midpoint['original_source_rules'][tag] if p['body'] == 'H020' else
                    midpoint['measured_sources'][tag]['current_force_provenance']['shared_sweep']['source'])
        require(rule.meta == measured, 'Different original own-thickness material source rule')
    signature = dict(plan=a.plan_sha,body=p['body'],degree=p['degree'],h_mm=p['h_mm'],
        old_reference=physical['accepted_joint_matrix_sha256'],
        midpoint_transform=reference['material_chart']['transformation_sha256'],
        source_rules=[rule.meta for rule in rules],
        original_fields={str(i):records[i]['x_sha256'] for i in range(25)},
        coarse_coefficients=2985,fine_coefficients=3045,fine_fixed_directions=3037)
    contract = shared.half.screen.signature(signature)
    require(previous is None or previous['contract'] == contract, 'Different resumed actual material curve')
    radial.save(a.out/'curve_identity.json',dict(contract=contract,inputs=signature,reference=reference,
                existing_midpoint=p['accepted_midpoint'],existing_midpoint_recomputed=False))
    summary = dict(contract=contract,body=p['body'],h_mm=p['h_mm'],degree=p['degree'],original_control_count=25,
        new_controls=list(inputs.TARGETS),accepted_midpoint_recomputed=False,
        comparison_columns=['absolute_difference','relative_to_fine','passes_2pct','zero_reference'],
        results={'0':inputs.analytic_natural_summary(p,records,model,off,A,METRICS),
                 '12':short_result(midpoint,p['accepted_midpoint'])},pending=list(PRIORITY),
        original_parent_chain_preserved=True,refined_path_continuation_between_distinct_C_established=False,
        scope='Same fixed C/S with only six overall pose conditions. Each unaccepted control relaxes from its own saved original field. Report each response and its two-level difference separately.')
    output = a.out/(p['body']+'_'+str(p['degree'])+'_actual_fixed_curve_material_comparison.json')
    save_summary(output,summary)
    write_csv(a,summary)
    states = {}
    for rule in rules:
        tag = 'G'+str(rule.meta['order'])
        states[tag] = material.evaluate(a,p,old,frame,rule,fields,records,contract)
    initial = {}
    for i in inputs.TARGETS:
        x = np.r_[fields[i]['x'],np.zeros(60)]
        initial[i] = {}
        for tag in ('G3','G5'):
            obs = {k:states[tag][i][2][k] for k in (*METRICS,'min_area_ratio')}
            initial[i][tag] = joint.observe(model,off,A,D,W,x,states[tag][i][0],fields[i]['controls'],obs)
    radial.save(a.out/'original_fields_in_the_full_material_space.json',dict(contract=contract,
        actual_original_2985_hashes={str(i):records[i]['x_sha256'] for i in inputs.TARGETS},
        projected={str(i):{tag:{k:value[k] for k in
            ('projected_inf','projected_l2','pose_error','constraint_error_mm','qualified','C_reaction_N',
             'S_constraint_reaction_N','torque_Nm')} for tag,value in item.items()} for i,item in initial.items()}))
    cache = None
    try:
        try:
            cache = shared.correct.transport.MappedSampleCache(model,dict(contract=contract,size=3045),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original = model.uncached_sample
            model.sample_cache = cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        complete = [i for i in PRIORITY if (a.out/'fields'/('i%02d'%i)/'material_midpoint_responses.json').is_file()]
        rest = [i for i in PRIORITY if i not in complete]
        qualified = lambda i: all(value['qualified'] for value in initial[i].values())
        order = complete+[i for i in rest if qualified(i)]+[i for i in rest if not qualified(i)]
        summary['correction_order'] = order
        for i in order:
            if time.monotonic() >= a.deadline:
                raise TimeoutError('Saved all shared sources and the completed fixed-amplitude controls')
            folder = a.out/'fields'/('i%02d'%i)
            folder.mkdir(parents=True,exist_ok=True)
            branch = copy(a)
            branch.out = folder
            own = shared.half.screen.signature([contract,i,records[i]['x_sha256']])
            destination = folder/'material_midpoint_responses.json'
            value = json.loads(destination.read_bytes()) if destination.is_file() else None
            require(value is None or value['contract'] == own, 'Different saved amplitude control')
            if value is None or not value['source_stationarity']:
                point = dict(controls=fields[i]['controls'],
                    source={tag:{k:states[tag][i][2][k] for k in (*METRICS,'min_area_ratio')}
                            for tag in ('G3','G5')})
                gradients = {tag:states[tag][i][0] for tag in ('G3','G5')}
                owners = {tag:states[tag][i][1] for tag in ('G3','G5')}
                try:
                    shared.correct_field(branch,model,off,A,D,W,np.r_[fields[i]['x'],np.zeros(24)],
                        gradients,point,owners,rules,own,remainder)
                except TimeoutError as exc:
                    summary.setdefault('stopped',{})[str(i)] = str(exc)
                    save_summary(output,summary)
                    if time.monotonic() >= a.deadline:
                        raise
                value = json.loads(destination.read_bytes()) if destination.is_file() else None
            if value is not None:
                require(value['contract'] == own, 'Different actual corrected field')
                value.pop('held_and_midpoint_comparison',None)
                value['original_2985_to_3045'] = {
                    tag:shared.held.joint.comparisons(fields[i]['source'][tag],value['measured_sources'][tag])
                    for tag in ('G3','G5')}
                value['displacement_spaces'] = [2985,3045]
                value['original_2985_parent'] = records[i]
                value['scope'] = ('H150/'+str(p['h_mm'])+' mm at '+str(p['degree'])+' degrees and this actual fixed amplitude. Original2985 coefficients extended by the own24 material directions and36 native midpoint directions. The natural matrices and accepted i12 are reused.')
                for observation in value['measured_sources'].values():
                    observation['stationarity_pass'] = observation['qualified']
                radial.save(destination,value)
                summary['results'][str(i)] = short_result(value,dict(
                    path=str(destination.relative_to(a.out)),sha256=radial.sha(destination)))
            summary['pending'] = [k for k in PRIORITY if str(k) not in summary['results'] or
                                  not summary['results'][str(k)]['stationary']]
            save_summary(output,summary)
            write_csv(a,summary)
    finally:
        model.sample_cache = None
        if cache is not None:
            cache.close()


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
