"""Relax the actual 0.1 mm canonical five-degree state with one measured displacement chord."""
import json
from pathlib import Path
import shutil
from types import SimpleNamespace

import numpy as np
import amplitude_H010_two_space_chord_from_signed_W1_4f20805d as measured
import amplitude_H010_measured_chord_column_4f20805d as column
import amplitude_H060_five_joint_half_material_corrections_4f20805d as joint
from amplitude_stride_preserving_samples_4f20805d import StridePreservingSampleCache

chord,data=measured.chord,measured.chord.data
radial,require=chord.radial,chord.require
native=joint.survey.history
signature=native.nested.signature


def actual_records(a,p,physical,c,w,tmp):
    cfg=data.read(a.base,*p['prior_registration'])
    run,att,case,_,_=cfg['producer'].split('/')
    folder=a.base/'results/runs'/run/('extension-'+att+'-'+case)
    doc=data.read(folder,'run.json',cfg['manifest_sha256'])
    name='two_field_chord.json'
    require(doc['source_sha']==cfg['source_sha'] and doc['solver_step']=='success' and
            cfg['plan_sha256'] in doc['job']['args'] and doc['outputs'][name]['sha256']==p['signed_chord_result'],
            'Wrong measured feasible chord')
    work=data.read(folder/'output',name,p['signed_chord_result'])
    require(work['identity']['fields']==[v['field'] for v in (c,w)] and
            work['identity']['full_g']==[radial.digest(v['force']) for v in (c,w)] and
            all(s['feasible_energy_decrease_measured'] and s['exceeds_original_stationarity_scale'] for s in work['fields']),
            'Measured endpoint or signed earlier first variation changed')
    odd=data.read(a.base,*physical['odd_plan'])
    reg=data.read(a.base,*odd['comparison_plan'])['sources']['canonical']
    old=data.read(a.base/reg['folder']/'output',odd['point_document'],reg['documents'][odd['point_document']])
    member=old['G3_force']; path,proof=data.archive.fetch_members(a,odd['canonical_producer'],[member['member']],tmp)
    require(proof['receipt_sha256']==reg['manifest_sha256'] and member['contract']==old['node_contract'] and
            member['x_sha256']==radial.digest(c['x']) and member['npz_sha256']==proof['members'][member['member']],
            'Different canonical G3 force or actual plus-five field')
    with np.load(path/member['member'],allow_pickle=False) as z:
        g3=z['g'].copy()
    require(g3.shape==(3009,) and radial.digest(g3)==member['g_payload_sha256'],'Changed canonical G3 vector')
    arc=data.read(a.base,*physical['combined_registration'])['angular']
    parent=data.read(a.base/arc['directory']/'output','common_angular_read.json',arc['inputs']['common_angular_read.json'])
    require(parent['original_field']==old['field'] and parent['gradient_archive']['combined']==radial.digest(c['force']),
            'The original common-grid field or G5 force changed')
    return old,g3,work,parent


def restored(a,node,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    folder=a.base/'results/runs'/run/('extension-'+attempt+'-'+case)
    m=json.loads((folder/'run.json').read_bytes())
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Wrong continuation or physical-chord request')
    names=[n for n in m['outputs'] if n in ('identity.json','natural_border.npz') or n.startswith(('correction/','sources/'))]
    require('identity.json' in names,'Missing previous state identity')
    src,proof=data.archive.fetch_members(a,a.resume,names,tmp)
    require(json.loads((src/'identity.json').read_bytes())['contract']==node,'Different physical-chord coefficients')
    for n in names:
        if n=='identity.json':continue
        dst=a.out/native.safe(n)
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src/n,dst)


def assess(shell,solver,parent,row,x,g,obs):
    _,_,_,_,_,L,D,_=parent.control(5,False)
    d=joint.corrector.local.assess(shell,solver,D,L,row,x,g,obs)
    d['retained_canonical_3002_phase_projected_inf']=d.pop('old_L1_reference_projected_inf')
    d['retained_canonical_affine_lift_reactions_N']=d.pop('old_L1_affine_lift_reactions_N')
    d['both_projections_and_controls_pass']=bool(d['stationarity_pass'] and
          d['retained_canonical_3002_phase_projected_inf']<=radial.GATE and d['constraint_pose_pass'] and
          d['registration_min_eigen_mm2']>0 and d['min_area_ratio']>0)
    return d


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed physical-chord implementation')
    physical=data.read(a.base,*p['endpoint_plan'])
    require(all(radial.sha(a.base/n)==s for n,s in physical['sources'].items()),'Different actual endpoint reconstruction')
    c=data.canonical(data.lane(a,tmp,'canonical'),physical,tmp)
    w=measured.restored_w2(data.lane(a,tmp,'W2'),physical,tmp)
    point,g3,source,old256=actual_records(a,p,physical,c,w,tmp)
    fix,controls=chord.feasible(c,w)
    shell,check=column.build(c,w,fix,controls[0])
    fine=w['rules'][1];coarse=c['rules'][0];even=c['rules'][1]
    require(all(np.array_equal(fine.axes[k][i],even.axes[k][i]) for k in ('shoulder','cap') for i in (0,1)) and
            fine.meta['nt']==256 and np.array_equal(fine.u[::2],even.u) and
            np.array_equal(fine.wu[::2]*2,even.wu),'Different common G5 material axes')
    y=np.r_[c['x'],0.];row=point['control'];signed=source['fields'][0]
    ident=dict(plan=a.plan_sha,parent=point['field'],end=w['field'],rules=[coarse.meta,fine.meta],
             chord_parent_work=p['signed_chord_result'],canonical_reference=c['shell'].target_thickness_references['full']['contract'])
    node=signature(ident)
    restored(a,node,tmp)
    radial.save(a.out/'identity.json',dict(contract=node,inputs=ident,dimension=shell.size,
                fixed_phase_directions=3003,old_phase_directions=3002,phase_control=row,physical_registration=check,
                old_chord_pose_correction_sha256=source['identity']['correction'],
                actual_pose_correction_sha256=radial.digest(fix),full_union_stationarity_assessed=False))
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    parent=radial.PathSolver(c['shell'],opts);cache=None
    try:
        try:
            cache=StridePreservingSampleCache(shell,{'actual_chord':node},a.out/'cache.json',parent=tmp)
            cache.original=shell.uncached_sample;shell.sample_cache=cache
        except OSError as exc:radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        H,g0,border=column.reference(a,shell,c,g3,point,coarse,ident,signed)
        norm=column.natural.extend(shell,H,parent)
        radial.save(a.out/'one_column_natural.json',dict(physical_border=border,frame=norm,
                    physical_new_source_columns=1,used_old_true_G3_gradient=radial.digest(g3)))
        solver=radial.PathSolver(shell,opts)
        q3=column.Source(shell,coarse,a,node);q5=column.Source(shell,fine,a,node)
        # The raw displacement difference is fixed by the two signed fields.
        # If reconstructing the tiny rigid/S correction changes its last bits,
        # its work is obtained directly from the archived *physical* full force.
        corrected_work=signed['analytic_total_work_Nmm']-signed['rigid_and_S_correction_work_Nmm']+float(c['force']@fix)
        fine_g=np.r_[c['force'],corrected_work]
        parent_obs=old256['union_observables']
        original=dict(old256['combined_phase_projection'],total_J=parent_obs['energy_J'],membrane_J=parent_obs['membrane_J'],
                bending_J=parent_obs['bending_J'],min_area_ratio=parent_obs['min_area_ratio'],
                quadrature_mid_abs=parent_obs['mid_abs'],quadrature_exterior_abs=parent_obs['exterior_abs'],
                quadrature_interior_abs=parent_obs['interior_abs'],maximum_surface_abs=parent_obs['surface_abs'])
        initial={lab:assess(shell,solver,parent,row,y,g,obs) for lab,g,obs in
                 [('G3',g0,point['G3']),('G5_256',fine_g,original)]}
        radial.save(a.out/'initial_field.json',dict(x_sha256=radial.digest(y),assessments=initial,
                    G3_extra_work_Nmm=float(g0[-1]),G5_extra_work_Nmm=corrected_work,
                    old_G5_source_work_Nmm=signed['analytic_total_work_Nmm'],
                    old_G5_measurement_reused=True))
        folder=a.out/'correction';folder.mkdir(exist_ok=True)
        rec=dict(contract=node,actual_previous_parent=point['field'],original=dict(field=point['field'],
                 history_parent=point['actual_previous_parent']),history=[])
        a.current_G3_layout=signature(coarse.meta)
        z,rec=joint.corrector.correct(a,folder,rec,y,row,solver,parent,q3,H,
                   dict(identity=radial.digest(y),gradient=g0,observables=point['G3']))
        if rec['status']=='G3_iteration_budget':raise TimeoutError('Saved the true one-chord field at its G3 budget')
        values={};archives={}
        for name,q,oldg,oldobs in [('G3',q3,g0,point['G3']),('G5_256',q5,fine_g,original)]:
            if np.array_equal(z,y):
                g,obs=oldg,oldobs;archives[name]=dict(inherited_same_physical_field=True,gradient=radial.digest(g))
            else:
                obs,g,_=q.evaluate(z);archives[name]=q.latest
            values[name]=assess(shell,solver,parent,row,z,g,obs)
        reference_w2={k:v['W2_256'] for k,v in old256['crossed_quantities'].items()}
        data.paired.scalar_atomic_json(a.out/'first_phase_chord_result.json',
             dict(contract=node,field=rec['field'],parent=point['field'],original_W2=w['field'],h_mm=.1,degree=5,
                  C_control='free nonnegative',S_control_mm=0,physical_dimension=3010,allowed=3003,
                  status=rec['status'],source=values,gradient_archives=archives,
                  both_sources_stationary=all(v['both_projections_and_controls_pass'] for v in values.values()),
                  old_canonical_to_corrected_common_G5=joint.comparisons(original,values['G5_256']),
                  independent_W2_to_corrected_common_G5=joint.comparisons(reference_w2,values['G5_256']),
                  source_G3_128_to_G5_256=joint.comparisons(values['G3'],values['G5_256']),
                  complete_join_of_both_endpoint_bases_assessed=False,deformed_stability_assessed=False))
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    from amplitude_archived_canonical_material_frame_4f20805d import bind
    bind(joint.main,run=run)()
