"""Measure the saved reduced forces and read the line searches at four fixed H.1/45 degree controls."""
from collections import Counter
from copy import copy
import csv
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as curve
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

shared, require, radial = curve.shared, curve.require, curve.radial
IDS = (0,3,4,5)


def history_rows(rec,initial,final_l2):
    rows=[]
    for k,h in enumerate(rec['history']):
        require(h['iteration']==k and h['rule']=='G3' and h['step']>0 and h['slope_Nmm']<0,
                'Different accepted G3 search history')
        actions=h['real_actions']
        normal=None
        if actions and 'step' in actions[0]:
            first=actions[0]
            require(first['source_blocks']==328 and first['d_H_d_Nmm']>0 and first['step']>0,
                    'Different first physical Krylov action')
            # The original NaturalInverse is identity in these natural coordinates.
            normal=float(np.sqrt(first['step']*first['d_H_d_Nmm']))
        fallback=float(np.sqrt(-h['slope_Nmm'])) if h['search']=='natural' else None
        agreement=None if normal is None or fallback is None else abs(normal-fallback)
        rows.append(dict(iteration=k,source=h['rule'],gradient_l2_before=normal if normal is not None else fallback,
            gradient_l2_after=None,alpha=h['step'],energy_after_J=h['energy_J'],slope_Nmm=h['slope_Nmm'],
            search=h['search'],real_HVP_count=len(actions),source_blocks=sum(r['source_blocks'] for r in actions),
            last_linear_residual_ratio=actions[-1].get('remaining_linear_residual_l2_ratio') if actions else None,
            status=h['search_status'],two_l2_reconstructions_absolute_difference=agreement))
    require(len(rows)==80,'Different number of original iterations')
    for row,nxt in zip(rows[:-1],rows[1:],strict=True):
        row['gradient_l2_after']=nxt['gradient_l2_before']
    rows[-1]['gradient_l2_after']=final_l2
    observed=rows[0]['gradient_l2_before']
    return rows,None if observed is None else abs(observed-initial)


def read_control(a,z,idx,i,receipt,arrays,D,model,A,off,C0):
    root=Path(a.plan_dir)/idx['control_files'][str(i)]['path']
    record=shared.document(a,[str(root),idx['control_files'][str(i)]['sha256']])
    require(record['control']==i,'Different registered control')
    state=record['state'];current=state['current']
    origin=record['G3_initial_source']
    require(state['contract']==archive.signature([idx['contract'],i,state['original_x']]) and
            current['source']=='G3' and current['iteration']==80 and not state['qualified'] and
            not origin['retained_complete_original'] and origin['original_x']==state['original_x'],
            'Different source or stationary state')
    j=idx['selected_controls'].index(i)
    g0=np.r_[arrays['missing_old_g'][j],arrays['added_work'][j]]
    require(radial.digest(g0)==origin['full_g'] and radial.digest(arrays['missing_old_g'][j])==origin['old_g'],
            'Different embedded original G3 field force')
    projections=record['initial_projections']['G3']
    oldp=D.T@g0
    member=current['progress']
    data,ref=archive.raw(z,member['member'],member['sha256'])
    rec=json.loads(data)
    b,field=archive.arrays(z,current['member']['member'],current['member']['sha256'])
    with b:
        x=b['x'].copy();g=b['g'].copy();energy=float(b['energy_N_mm'])/1000.
        require(str(b['contract'])==rec['contract']==state['contract'] and int(b['iteration'])==80 and
                x.shape==g.shape==(3045,) and np.isfinite(x).all() and np.isfinite(g).all() and
                current['x']==radial.digest(x)==rec['field']['x_sha256'] and current['g']==radial.digest(g)==rec['field']['g_sha256']
                and rec['field']['sha256']==field['sha256'] and current['energy_J']==energy and
                rec['source']=='G3' and rec['field']['iteration']==80,'Different actual iteration-80 physical state')
    P=D.T@g;C,S=map(float,off+A@x)
    measured=dict(projected_inf=float(np.linalg.norm(P,np.inf)),projected_l2=float(np.linalg.norm(P)),
        retained_3001_inf=float(np.max(abs(P[:3001]))),new_36_inf=float(np.max(abs(P[3001:]))),
        C_mm=C,S_mm=S,target_C_mm=C0*(1-i/24),pose_max=float(np.max(abs(model.gauge@x))))
    measured['fixed_C_S_error_mm']=max(abs(C-measured['target_C_mm']),abs(S))
    rows,first_error=history_rows(rec,projections['projected_l2'],measured['projected_l2'])
    require(rows[-1]['energy_after_J']==energy,'Different accepted energy and final checkpoint')
    out=a.out/f'i{i:02d}';out.mkdir(exist_ok=True)
    path=out/'accepted_search.csv'
    with path.open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    sampled={str(r['iteration']):r['gradient_l2_before'] for r in rows if r['iteration']%10==0 or r['iteration']==79}
    sampled['80']=measured['projected_l2']
    comparison=dict(original=projections,replayed_projected_inf=float(np.linalg.norm(oldp,np.inf)),
        replayed_projected_l2=float(np.linalg.norm(oldp)),signed_initial_force_sha256=origin['full_g'],
        l2_difference_at_first_accepted_search=first_error,
        initial_inf_absolute_difference=abs(float(np.linalg.norm(oldp,np.inf))-projections['projected_inf']),
        initial_l2_absolute_difference=abs(float(np.linalg.norm(oldp))-projections['projected_l2']))
    result=dict(control=i,original_field=state['original_x'],contract=state['contract'],source=rec['source'],
        original_progress=ref,physical_field=current['member'],x_sha256=current['x'],g_sha256=current['g'],
        energy_J=energy,actual_projection=measured,original_tolerance=radial.GATE,
        original_G5_stationarity_measured=False,initial_projection_replay=comparison,
        observed_projected_l2_by_iteration=sampled,accepted_search_counts=dict(Counter(r['search'] for r in rows)),
        measured_HVPs=sum(r['real_HVP_count'] for r in rows),accepted_energy_change_J=energy-sum(origin['measured_same_field_energy_J']),
        original_step_lengths=dict(Counter(str(r['alpha']) for r in rows)),
        history_file=str(path.relative_to(a.out)),history_sha256=radial.sha(path),source_archive_sha256=receipt)
    curve.save_summary(out/'original_residual_and_search.json',result)
    return result


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed source or correction equations')
    idx=shared.document(a,p['index']);reg=shared.document(a,p['original_reader_plan'])
    window=shared.document(a,reg['original_window'])
    original=curve.inputs.document(a,window['original_curve_plan'])
    require(idx['archive']==reg['archive'] and idx['producer_plan']==reg['original_window'] and
            idx['selected_controls']==[0,3,4,5,24] and idx['recovered_stationary_controls']==[24] and
            (original['body'],original['h_mm'],original['degree'])==('H010',.1,45),
            'Different source history or material coordinates')
    local=copy(a);local.out=tmp/'natural';local.out.mkdir();local.tmp=tmp
    own=shared.document(a,original['own_material_plan'])
    require(all(radial.sha(a.base/k)==v for k,v in own['operators'].items()),'Different H010 material reference')
    _,model,_,rules,off,A,D,_,_,frame=curve.model_and_frames(local,own,tmp,45,.1)
    a.plan_dir=Path(p['index'][0]).parent
    path=tmp/'original_241.zip'
    shared.received.source.archive_download(reg['archive'],path)
    result=dict(archive=reg['archive'],h_mm=.1,degree=45,controls={},loaded_source_blocks=328,
                original_accepted_steps_per_control=80,new_material_integrations=0,new_nonlinear_iterations=0)
    with ZipFile(path) as z:
        axis=json.loads(archive.raw(z,idx['original_identity']['member'],idx['original_identity']['sha256'])[0])
        sig=axis['inputs'];meta=frame['material_chart']
        require(idx['contract']==axis['contract']==archive.signature(sig) and sig['old_reference']==own['accepted_joint_matrix_sha256'] and
                sig['midpoint_transform']==meta['transformation_sha256'] and sig['source_rules']==[r.meta for r in rules]
                and D.shape==(3045,3037),'Different physical frame for reduced forces')
        result.update(original_contract=idx['contract'],fixed_basis_sha256=radial.digest(D),
                      source_rules=sig['source_rules'],native_H0_3009_sha256=sig['old_reference'])
        spec=idx['sources']['G3']
        b,ref=archive.arrays(z,spec['member'],spec['sha256'])
        with b:
            require(int(b['done'])==spec['completed']==spec['total']==328 and str(b['contract'])==spec['contract']
                    and b['added_work'].shape==(5,60) and b['missing_old_g'].shape==(5,2985),
                    'Different retained G3 source bank')
            arrays={k:b[k].copy() for k in ('added_work','missing_old_g')}
        for i in IDS:
            result['controls'][str(i)]=read_control(a,z,idx,i,reg['archive']['archive_sha256'],arrays,D,model,A,off,original['C0_mm'])
            curve.save_summary(a.out/'four_saved_residuals_and_accepted_searches.json',result)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
