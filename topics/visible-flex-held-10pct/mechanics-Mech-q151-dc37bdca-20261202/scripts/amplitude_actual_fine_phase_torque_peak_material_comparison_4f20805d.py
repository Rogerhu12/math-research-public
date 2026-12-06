"""Compare actual fine-history torque peaks in the next fixed-phase, free-amplitude material space."""
import inspect
import json
from pathlib import Path
import time

import numpy as np

import amplitude_actual_fine_phase_peak_inputs_4f20805d as inputs

correction, survey = inputs.correction, inputs.survey
coordinates = correction.coordinates
history, radial, require = inputs.history, inputs.radial, inputs.require


class NaturalInverse:
    def __matmul__(self, value):
        return np.array(value, copy=True)


def restore(a,p,temporary):
    if not a.resume:
        return
    path,manifest=history.manifest_for(a,a.resume)
    require(manifest['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in manifest['job']['args'],
            'Different selected phase comparison')
    names=[name for name in manifest['outputs'] if name in
        ('selected_phase_identity.json','correction_identity.json','material_frame_response.json') or
        name.startswith(('material_midpoint_arrays/','sources/','correction/','selected_original/'))]
    root,proof=survey.archived.archive.fetch_members(a,a.resume,names,temporary)
    identity=json.loads((root/'selected_phase_identity.json').read_bytes())
    require(proof['receipt_sha256']==radial.sha(path) and identity['parameters']==a.plan_sha,
            'Different original peak or material-space continuation')
    for name in names:
        history.copy_member(root,a,name,proof['members'][name])


def allowed_spaces(model,solver,rows,cross,self_block,degree):
    off,A=model.projected_equator(np.deg2rad(degree))
    D0=solver.control(degree,False)[6]
    phase=np.deg2rad(2*degree)
    new_s=-np.sin(phase)*rows[-2]+np.cos(phase)*rows[-1]
    F,T,fixed=survey.constrained_frame(model._reference,D0,np.vstack((model.gauge,A[1])),
                                     np.vstack((rows[:6],new_s)),cross,self_block)
    P,Q,pose=survey.constrained_frame(model._reference,solver.W,model.gauge,rows[:6],cross,self_block)
    require(fixed['rank']==pose['rank']==36 and
            all(max(v['whitening_error'],v['old_to_new_natural_cross'])<=1.e-5 and
                v['constraint_error']<=1.e-8 for v in (fixed,pose)),
            'The measured 36 material directions did not meet the original frame gates')
    D=np.block([[D0,F],[np.zeros((36,D0.shape[1])),T]])
    W=np.block([[solver.W,P],[np.zeros((36,solver.W.shape[1])),Q]])
    require(D.shape==(3045,3038) and W.shape==(3045,3039),'Different phase and pose dimensions')
    return D,W,dict(fixed_S=fixed,rigid_pose=pose)


def translated(function, changes, **bindings):
    text=inspect.getsource(function)
    for before,after in changes:
        require(text.count(before)==1,'Changed original source interface '+function.__name__)
        text=text.replace(before,after)
    env=dict(function.__globals__,**bindings)
    exec(compile(text,function.__code__.co_filename+'::selected_fine_phase_peak','exec'),env)
    return env[function.__name__]


def correct(a,p,temporary,state,source_records,measured,frame_record):
    model,off,A,D,W,inverse,start,gradients,point,rules=state
    initial_digest=radial.digest(start)
    base=coordinates.column.Source

    class KnownInitialSource(base):
        def evaluate(self,x,probes=()):
            if radial.digest(x)!=initial_digest:
                return super().evaluate(x,probes)
            require(len(probes)==0,'The original source read supplies first variation only')
            tag='G'+str(self.rule.meta['order'])
            self.latest=dict(measured_same_x_source=source_records[tag],
                original_point=p['selected']['document_sha256'],
                original_gradient=point[tag+'_force']['g_payload_sha256'],
                joined_gradient_sha256=radial.digest(gradients[tag]),
                accepted_source_field_recomputed=False)
            old=point[tag]
            obs={k:old[k] for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs',
                'quadrature_exterior_abs','quadrature_interior_abs','min_area_ratio')}
            obs['maximum_surface_abs']=max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
            return obs,gradients[tag],[]

    proxy=inputs.native.proxy(coordinates,
        recover=lambda aa,pp,tt:state,
        column=inputs.native.proxy(coordinates.column,Source=KnownInitialSource))

    def restored(aa,contract,tt):
        path=aa.out/'correction_identity.json'
        if path.exists():
            require(json.loads(path.read_bytes())['contract']==contract,
                    'Different saved current-source correction contract')

    stable_sources={tag:{key:value for key,value in record.items() if key!='resumed'}
                    for tag,record in source_records.items()}
    prepared=dict(p,source=p['archive']['archive_sha256'],
                  members=dict(geometric_transform=radial.digest(model.frame['transform']),
                      geometric_projection=radial.digest(model.frame['projection']),
                      geometric_centers=radial.digest(model.frame['centers']),
                      fixed_phase_directions=radial.digest(D),rigid_pose_directions=radial.digest(W),
                      measured_source_members=stable_sources),
                  old_G3_tangent=dict(kind='unchanged_own_natural_metric_in_measured_free_S_coordinates',
                    current_natural_reference_sha256=radial.digest(model._reference),
                    old_deformed_tangent_reused=False))
    original_save=radial.save
    def save(path,value):
        if Path(path).name=='selected_fine_phase_peak_material_response.json':
            value.update(body=p['body'],size=p['size'],scale=p['scale'],
                original_fine_control=p['selected'],original_archive=p['archive'],
                actual_original_predecessor=point['actual_previous_parent'],
                refined_history_between_distinct_controls_established=False,
                no_new_whole_cycle_claim=True,frame_measurement=measured,
                scope='Same actual phase control and original fine-history field; amplitude is free. Only six rigid-pose conditions and S=0 are imposed.')
        original_save(path,value)

    runner=translated(correction.work,[
        ('fixed_phase_deg=5.0','fixed_phase_deg=p["selected"]["degree"]'),
        ('degree=5.,h_mm=model.h','degree=p["selected"]["degree"],h_mm=model.h'),
        ("'first5_corrected_material_response.json'","'selected_fine_phase_peak_material_response.json'"),
        ('range(first,first+81)','range(first,first+a.max_steps+1)'),
        ('if i==first+80 or','if i==first+a.max_steps or')
    ],coordinates=proxy,restore=restored,radial=inputs.native.proxy(radial,save=save),__file__=__file__)
    runner(a,prepared,temporary)


def work(a,p,temporary):
    require(p['body'] in ('H010','H020','H040','H080','D150') and
            p['controls']=='fixed_S_free_positive_C' and p['stationarity_gate']==radial.GATE
            and p['adjacent_relative_tolerance']==.02 and not p['pointwise_displacement_constraints'],
            'Different engineering phase comparison')
    require(all(radial.sha(a.base/name)==digest for name,digest in p['operators'].items()),
            'Changed selected-peak operator')
    a.tmp=temporary
    a.max_steps=int(p['max_correction_steps'])
    require(0<a.max_steps<=160,'Invalid source-correction iteration budget')
    restore(a,p,temporary)
    coarse,execution,point,x,old_gradients,material,owner=inputs.original_point(a,p,temporary)
    old,solver,lower,rules=inputs.physical_model(a,p,coarse,execution,material,temporary)
    require(old.grid.q[old.rings].tolist()==point['material_ring_q'] and
            abs(old.natural_C-point['C0_mm'])<=1.e-9,'Different measured material rings')
    for tag in ('G3','G5'):
        assessed=radial.assess(old,solver,point['control'],x,old_gradients[tag])
        require(assessed['stationarity_pass'] and assessed['constraint_pose_pass']
                and not assessed['active_C_nonnegative']
                and abs(assessed['C_mm']-point[tag]['C_mm'])<=1.e-8,
                'The accepted positive-amplitude peak changed its original control or gradient')
    identity=dict(parameters=a.plan_sha,entry=radial.sha(Path(__file__)),body=p['body'],
        size=p['size'],scale=p['scale'],h_mm=p['h_mm'],selected=p['selected'],
        archive=p['archive']['archive_sha256'],original_field=radial.digest(x),
        old_reference=radial.digest(old._reference),source_rules=[rule.meta for rule in rules],
        physical_controls='six_pose_and_S_only',old_coefficients=3009,new_coefficients=3045)
    contract=history.nested.signature(identity)
    saved_identity=a.out/'selected_phase_identity.json'
    if saved_identity.exists():
        require(json.loads(saved_identity.read_bytes())['contract']==contract,
                'Different resumed material field, natural reference or source rules')
    radial.save(saved_identity,dict(identity,contract=contract))
    frame,rows,frame_record=inputs.geometric_frame(a,p,old,temporary,contract)
    require(frame['rank']==36 and rows.shape==(8,36),'Incomplete actual next material dictionary')
    folder=a.out/'material_midpoint_arrays'
    values,sources={},{}
    for tag,rule in zip(('G3','G5'),rules,strict=True):
        values[tag],sources[tag]=survey.accumulate(a,folder,old,x,old_gradients[tag],rule,frame,contract)
        require(np.allclose(values[tag]['energy_Nmm']/1000.,
                            [point[tag]['membrane_J'],point[tag]['bending_J']],rtol=1.e-8,atol=1.e-13),
                'The original same-field potential changed under source reconstruction')
    allowed_file=folder/'current_allowed_coordinates.npz'
    measured_file=a.out/'material_frame_response.json'
    if allowed_file.exists():
        require(measured_file.exists(),'Missing accepted measured coordinate receipt')
        prior=json.loads(measured_file.read_bytes())
        require(prior['contract']==contract,'Different saved material coordinate owner')
        with np.load(allowed_file,allow_pickle=False) as saved:
            require(str(saved['contract'])==contract,'Different saved natural complement')
            D,W=saved['D'].copy(),saved['W'].copy()
        require(D.shape==(3045,3038) and W.shape==(3045,3039),'Different saved physical ranks')
        allowed=prior['allowed']
    else:
        D,W,allowed=allowed_spaces(old,solver,rows,values['G3']['cross'],values['G3']['self_block'],
                                  p['selected']['degree'])
    model=coordinates.joined(old,frame,rows,values['G3'])
    off,A=model.projected_equator(np.deg2rad(p['selected']['degree']))
    require(max(np.max(abs(A[1]@D)),np.max(abs(model.gauge@D)),np.max(abs(model.gauge@W)))<=1.e-8,
            'Joined directions left the original free-amplitude section')
    start=np.r_[x,np.zeros(36)]
    gradients={tag:np.r_[old_gradients[tag],values[tag]['new_force']] for tag in ('G3','G5')}
    states={tag:correction.assess(model,off,A,D,W,start,g) for tag,g in gradients.items()}
    require(all(v['constraint_pose_pass'] and v['positive_amplitude'] for v in states.values()),
            'A new fixed-amplitude or rigid-body constraint was introduced')
    replay=np.maximum(values['G3']['all36_rebuild_error'],values['G5']['all36_rebuild_error'])
    normalized=np.maximum(values['G3']['normalized_error'],values['G5']['normalized_error'])
    require(max(float(np.max(replay)),float(np.max(normalized)))<=survey.angles.material.SAMPLER_GATE,
            'Actual midpoint jets did not replay on both physical integration sources')
    measured=dict(contract=contract,original_field=radial.digest(x),new_field=radial.digest(start),
        h_mm=p['h_mm'],degree=p['selected']['degree'],leg=p['selected']['leg'],
        old_physical_coordinates=3009,new_physical_coordinates=3045,fixed_S_directions=3038,
        old_natural_matrix_recomputed=False,new_natural_cross_shape=list(values['G3']['cross'].shape),
        new_natural_self_shape=list(values['G3']['self_block'].shape),
        geometric_frame=frame_record,allowed=allowed,by_rule=states,sources=sources,
        same_field_two_source_stationarity=all(v['projected_inf']<=radial.GATE for v in states.values()),
        actual_original_predecessor=point['actual_previous_parent'],
        original_fine_history_recomputed=False,whole_history_space_convergence_claimed=False)
    radial.save(a.out/'material_frame_response.json',measured)
    if not allowed_file.exists():
        survey.checkpoint(allowed_file,contract=contract,D=D,W=W)
    state=(model,off,A,D,W,NaturalInverse(),start,gradients,point,rules)
    correct(a,p,temporary,state,sources,measured,frame_record)


if __name__=='__main__':
    import py_compile
    for file in (__file__,inputs.__file__):
        py_compile.compile(file,doraise=True)
    survey.archived.bind(survey.cli.main,work=work)()
