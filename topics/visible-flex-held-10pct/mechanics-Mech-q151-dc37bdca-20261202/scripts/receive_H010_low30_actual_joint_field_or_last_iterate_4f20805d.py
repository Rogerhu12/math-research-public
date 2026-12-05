"""Read the original joint H150 0.1 mm field at 30 degrees and its two source rules."""
import argparse
import io
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source

require=source.require
FIELDS=('total_J','membrane_J','bending_J','C_mm','torque_Nm','quadrature_mid_abs',
        'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')


def registered(spec):
    return json.loads(source.original(source.BASE/spec[0],spec[1]))


def raw(a):
    return source.digest(np.ascontiguousarray(a).tobytes())


def collect(z,p,plan,old,canonical):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate original member')
    small={}
    def doc(name):
        data=z.read(name)
        small[name]=dict(bytes=len(data),sha256=source.digest(data))
        return json.loads(data)
    def data(name,sha):
        b=z.read(name)
        require(source.digest(b)==sha,'Different '+name)
        return np.load(io.BytesIO(b),allow_pickle=False)
    r=dict(run_id=p['run_id'],job_id=p['job_id'],archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],
           archive_bytes=p['archive_bytes'],body='H150',h_mm=.1,degree=30,raw_identity=small,
           original_field=old['actual_field'],state=None,sources={},comparison=None,
           deformed_stability_spectrum_computed=False,reported_stationarity=None)
    if 'incomplete.json' in names:r['stop']=doc('incomplete.json')
    if 'joint_identity.json' not in names:
        r['status']='original_joint_frame_absent'
        return r
    identity=doc('joint_identity.json')
    require(identity['old_dimension']==3711 and identity['dimension']==3735 and
            identity['allowed_C_free_S_fixed']==3728 and identity['registered_24']==list(range(15,39)) and
            identity['actual_previous_parent']==old['actual_field'] and
            old['actual_field']['x_sha256']==plan['x_sha256'] and
            old['control']==canonical['control']==dict(degree=30,target_mm=None) and
            old['h_mm']==canonical['h_mm']==.1,'Different original field or controls')
    contract=identity['contract']
    r.update(joint_contract=contract,allowed_C_free_S_fixed=3728,finite_coordinates=3735,
             source_rule=identity['rule'],registered_parent=plan['parent'])
    if 'initial_field.json' in names:
        first=doc('initial_field.json')
        require(first['field']==old['actual_field'] and first['control']==old['control'] and
                first['border']['cross_shape']==[726,24] and not first['border']['retained_3711_square_rebuilt'],
                'Different measured parent or natural border')
        border=first['border']['archive']
        with data('border.npz',border['sha256']) as b:
            require(int(b['done'])==border['blocks']==328 and str(b['contract'])==border['contract'] and
                    b['actions'].shape==(3735,3) and b['cross'].shape==b['reverse'].shape==(726,24),
                    'The natural border is incomplete')
        r['parent_projected_forces']={k:{f:v.get(f) for f in ('projected_inf','retained_3711_inf',
               'canonical_3009_projected_inf','all_three_stationary')} for k,v in first['source'].items()}
        r['natural_border']=first['border']
    if 'point/progress.json' not in names:
        r['status']='original_stationary_field_absent'
        return r
    rec=doc('point/progress.json')
    field=rec['field']; witness=rec['sample_witness']
    require(rec['contract']==contract and rec['actual_previous_parent']==old['actual_field'] and
            field['x_sha256']==witness['x_sha256'],'Different saved progress owner')
    with data(field['member'],field['npz_sha256']) as state:
        x=state['x']
        require(x.shape==(3735,) and np.isfinite(x).all() and raw(x)==field['x_sha256'] and
                str(state['contract'])==contract,'Original field array mismatch')
    with data(witness['file'],witness['sha256']) as w:
        require(w['jets'].shape[0]==6 and w['cs'].shape==(2,) and w['pose'].shape==(6,) and
                all(np.isfinite(w[k]).all() for k in ('jets','cs','pose')),'Different six-jet or controls')
        r['witness']=dict(**witness,C_mm=float(w['cs'][0]),S_mm=float(w['cs'][1]),
                         pose_max=float(np.max(abs(w['pose']))))
    r.update(state=field,progress_status=rec['status'],G3_valid=rec.get('G3_valid'),G3=rec.get('G3'),
             numerical_history_count=len(rec['history']))
    if 'point/corrector_resume_cache.json' in names:
        cache=doc('point/corrector_resume_cache.json')
        src=cache['array'];name='point/'+src['name']
        with data(name,src['sha256']) as c:
            g=c['gradient']
            same=cache['owner']['physical_state_sha256']==field['x_sha256']
            require(g.shape==(3735,) and raw(g)==src['gradient_sha256'],'Different numerical source gradient')
            r['numeric_checkpoint']=dict(same_as_current_field=same,iteration=cache['iteration'],
                 owner=cache['owner'],npz=name,**src,has_BFGS_inverse=cache['has_BFGS_inverse'])
    if 'low_well_joint_results.json' not in names:
        if 'low_well_stop.json' in names:r['source_stop']=doc('low_well_stop.json')
        r['status']='original_final_source_comparison_absent'
        return r
    result=doc('low_well_joint_results.json')
    require(result['contract']==contract and result['parent']==plan['parent'] and
            result['prior_field']==old['actual_field'] and result['field']==field and result['degree']==30 and
            result['control']==old['control'] and result['allowed_dimension']==3728 and result['h_mm']==.1 and
            not result['deformed_stability_spectrum_computed'] and rec['G3_valid'] and
            result['other_amplitude_points_recomputed']==0,'Different reported joint field or scope')
    meas=result['measured']
    for tag,blocks in [('G3',328),('G5_even',556),('G5_odd',556)]:
        ref=result['source_force_files'][tag];saved=ref['archive']
        with data(ref['file'],saved['sha256']) as v:
            require(Path(ref['file']).name==field['x_sha256']+'.npz' and int(v['done'])==blocks==saved['blocks'] and
                    str(v['contract'])==saved['contract'] and v['measured'].shape==(39,) and
                    np.array_equal(v['measured'],ref['reported_work_39']),'Different physical source work')
            verified_gradient=False
            if 'legacy' in v:
                g=np.r_[v['legacy'],v['measured'][15:]]
                require(g.shape==(3735,) and raw(g)==ref['gradient_sha256'],'Different joint force')
                verified_gradient=True
            else:
                require(ref['old_force_reused'] and tag.startswith('G5_'),'Missing original retained force')
            for k,f in enumerate(('membrane_J','bending_J')):
                require(np.isclose(v['energy'][k],meas[tag][f],rtol=2e-13,atol=2e-17),'Different energy')
        r['sources'][tag]=dict(member=ref['file'],blocks=blocks,source_hash=saved['sha256'],
           force_sha256=ref['gradient_sha256'],complete_force_payload_checked=verified_gradient,
           archived_parent_3711_force_reused=ref['old_force_reused'],new_39_work_error=ref['representation_error'])
    for f in ('membrane_J','bending_J','total_J'):
        require(np.isclose(meas['G5_256'][f],.5*(meas['G5_even'][f]+meas['G5_odd'][f]),rtol=1e-12,atol=1e-16),
                'Different combined angular energy')
    for f in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'):
        require(meas['G5_256'][f]==max(meas['G5_even'][f],meas['G5_odd'][f]),'Different combined peak')
    baseline=dict(old['source_G5_256'])
    baseline.update(old['G5_256_peaks_including_material_traces'])
    for label,ref in [('canonical_low_to_joint_G5_even_same_measure',canonical['G5']),
                      ('retained_wide_to_joint_G5_256_with_same_traces',baseline)]:
        tab=result[label]
        for f in FIELDS:
            item=tab[f];a,b=item['previous'],item['current']
            require(a==ref[f] and item['absolute']==abs(a-b) and
                    item['pass_2pct']==(bool(abs(a-b)<=.02*abs(b)) if b else None),'Different same-control response')
    for tag in ('G3','G5_even','G5_odd','G5_256'):
        v=meas[tag]
        independently=(max(v['projected_inf'],v['retained_3711_inf'],v['canonical_3009_projected_inf'])<=2e-5
                       and v['constraint_pose_pass'] and v['registration_min_eigen_mm2']>0 and v['min_area_ratio']>0)
        require(v['all_three_stationary']==independently,'Different source residual classification')
    r.update(status='read_original_joint_response',measured=meas,reported_stationarity=result['all_sources_stationary'],
             independent_three_space_projection=all(meas[k]['all_three_stationary'] for k in ('G3','G5_even','G5_256')),
             comparison={k:result[k] for k in ('G3_to_G5_even','G5_even_to_256',
             'retained_wide_to_joint_G5_256_with_same_traces','canonical_low_to_joint_G5_even_same_measure')},
             full_39_work_reconstruction=result['full_39_work_reconstruction'])
    require(r['reported_stationarity']==r['independent_three_space_projection'],'Different stationarity scope')
    return r


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args();p=registered([a.registration,a.sha256])
    source.original(source.BASE/p['producer_entry'][0],p['producer_entry'][1])
    source.original(source.BASE/p['archive_reader'][0],p['archive_reader'][1])
    plan=registered(p['producer_request']);job=registered(p['original_job'])
    require(p['producer_request'][1] in job['args'] and job['name']==p['case'] and
            job['script']==Path(p['producer_entry'][0]).name and p['original_wide_point'][1]==plan['point_sha256'],
            'Different original request')
    old=registered(p['original_wide_point']);canonical=registered(plan['canonical_low'])
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
        zpath=Path(t)/'numerical.zip';source.archive_download(p,zpath)
        with ZipFile(zpath) as z:r=collect(z,p,plan,old,canonical)
    source.save(a.out/'H010_actual_joint_low30_readback.json',r)
    print(json.dumps(dict(status=r['status'],field=r['state'],stationarity=r['reported_stationarity'],
                          spectrum=r['deformed_stability_spectrum_computed']),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
