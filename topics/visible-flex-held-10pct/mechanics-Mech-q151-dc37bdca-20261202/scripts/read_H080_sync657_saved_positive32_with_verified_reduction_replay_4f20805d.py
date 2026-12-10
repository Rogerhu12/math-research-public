"""Receive an actual positive32 paired/coupled 657 epoch without evaluating a material or contact kernel."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import math
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import contact_H080_sync657_with_saved_basis_and_original_capture_containers_4f20805d as producer

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-sync657-saved-basis-positive32-readback-v1'
OUT='actual_H080_sync657_saved_basis_positive32_epoch.json'
RESTORE='restore_H080_sync657_saved_basis_positive32_epoch.json'
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
check=producer.check
signed=producer.signed
raw=lambda x:sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def list_arrays(data,keys):
    with np.load(BytesIO(data),allow_pickle=False) as z:
        check(set(z.files)=={'metadata',*keys},'Different original list-payload array inventory')
        m=json.loads(z['metadata'].item());values=[z[k].copy() for k in keys]
    check(m['payload']==[raw(v) for v in values] and all(np.isfinite(v).all() for v in values),
          'Different complete list payload')
    return m,values


def named_arrays(data):
    with np.load(BytesIO(data),allow_pickle=False) as z:
        m=json.loads(z['metadata'].item());arrays={k:z[k].copy() for k in z.files if k!='metadata'}
    check(isinstance(m['payload'],dict) and m['payload']=={k:raw(v) for k,v in arrays.items()} and
          all(np.isfinite(v).all() for v in arrays.values()),'Different named array payload')
    return m,arrays


def values(data,expected,shape):
    with np.load(BytesIO(data),allow_pickle=False) as z:
        v=z['values'].copy()
    check(v.shape==shape and v.dtype==np.dtype('float64') and np.isfinite(v).all() and raw(v)==expected,
          'Different source vector raw/shape')
    return v


class Archive:
    def __init__(self,z):
        self.z=z;self.names=z.namelist()
        check(len(self.names)==len(set(self.names)),'Repeated original ZIP names')
        for name in self.names:
            path=Path(name)
            check(not path.is_absolute() and '..' not in path.parts and
                  path.as_posix()+('/' if z.getinfo(name).is_dir() else '')==name,
                  'Unsafe original archive member')
    def get(self,name,reference=None):
        check(name in self.names and not self.z.getinfo(name).is_dir(),'Missing actual member '+name)
        data=self.z.read(name)
        if reference:
            check([name,len(data),sha256(data).hexdigest()]==list(reference[:3]),'Different member '+name)
        return data
    def ref(self,name):
        data=self.get(name);return [name,len(data),sha256(data).hexdigest()]
    def document(self,name):
        data=self.get(name);check(len(data)<100000,'Oversized whole producer JSON')
        return json.loads(data)
    def relative(self,prefix,r):
        path=Path(r[0]);check(not path.is_absolute() and '..' not in path.parts,'Unsafe source reference')
        return self.get((Path(prefix)/path).as_posix(),
                        [(Path(prefix)/path).as_posix(),r[1],r[2]])
    def endpoint(self,root,data,n):
        row=data['orders'][str(n)];folder=Path(root)/row['storage'];out={}
        for key,shape in (('shell_gradient',(657,)),('projected_total',(652,))):
            r=row['arrays'][key];name=(folder/r['path']).as_posix();body=self.get(name)
            check(sha256(body).hexdigest()==r['npz_sha256'],'Different material vector container')
            out[key]=values(body,r['raw_sha256'],shape)
        out['actual']=row['actual']
        return out


def pages(core,out,stem,records,schema):
    result=[];batch=[]
    def flush():
        if not batch:return
        name=stem+'_'+str(len(result)+1).zfill(3)+'.json'
        core.save(out/name,dict(schema=schema,members=batch))
        result.append(core.ref(out/name,out))
    for record in records:
        trial=batch+[record]
        if len(core.encoded(dict(schema=schema,members=trial)))>=80000:
            check(batch,'One semantic inventory record exceeds the bound');flush();batch=[]
        batch.append(record)
    flush()
    return result


def audit_field(bank,core,root,data,p,epoch,parent_data):
    for n in ('16','32'):
        item=data['orders'][n];obs=item['actual']
        value=bank.endpoint(root,data,n)
        check((obs['x_sha256'],obs['d_sha256'],obs['source_rule'])==
              (*data['point'],'g5t512_rect'+n) and obs['operator_identity']==epoch['operator'] and
              float(np.max(abs(value['projected_total'])))==obs['projected_inf'],
              'Different actual positive source owner or residual')
    um,uv=list_arrays(bank.relative(root,data['uniform_checkpoint']),('sums','gradient','peaks','work'))
    sums,gradient,peaks,uw=uv
    check(sums.shape==(3,) and gradient.shape==(657,) and peaks.shape==(3,2) and uw.shape==(2,2) and
          um['owner']==data['uniform_owner'] and um['owner']['source_epoch']==epoch and
          um['next_tile']==um['owner']['uniform_tiles']==2218 and raw(uw)==data['uniform_work_raw'],
          'Different complete paired uniform input')
    rm,rv=list_arrays(bank.relative(root,data['rectangle_checkpoint']),('energy','gradient','counters','work'))
    energy,rg,counters,rw=rv;owner=json.loads(rm['field'])
    check(rm['done']==rm['total']==95 and energy.shape==(3,2) and rg.shape==(3,657) and
          counters.shape==(5,) and rw.shape==(3,2,2) and owner['paired_owner']==um['owner'] and
          owner['orders']==[16,32] and raw(rw)==data['rectangle_work_raw'] and
          owner['material_gradient']==raw(gradient) and
          owner['base_energy']==[data['uniform']['membrane_J'],data['uniform']['bending_J']],
          'Different complete paired positive rectangle input')
    check(um['owner']['parent']==data['trial_owner']['parent'] and
          um['owner']['trial']==data['point'] and
          data['contact_and_springs']['owner']==um['owner']['contact'],
          'Different real parent/trial or contact/spring owner')
    for ri,n in enumerate(('16','32'),1):
        expected=[[float(uw[0,k]),float(uw[1,k]),-float(rw[0,0,k]),-float(rw[0,1,k]),
                   float(rw[ri,0,k]),float(rw[ri,1,k])] for k in range(2)]
        check(data['shell_work_terms_Nmm'][n]==expected,'Changed final compensated work summands')
        total=data['paired_totals'][n];contact=data['contact_and_springs']
        actual=math.fsum([t for component in expected for t in component]+
                        [contact['contact_work_Nmm'],contact['spring_work_Nmm']])
        ordinary=1000*data['orders'][n]['actual']['total_potential_J']-1000*parent_data['orders'][n]['actual']['total_potential_J']
        check(total['ordinary_energy_difference_Nmm']==ordinary and
              total['paired_work_Nmm']==actual and total['source_owner']==um['owner'] and
              total['membrane_work_Nmm']==math.fsum(expected[0]) and
              total['bending_work_Nmm']==math.fsum(expected[1]) and
              total['contact_work_Nmm']==contact['contact_work_Nmm'] and
              total['spring_work_Nmm']==contact['spring_work_Nmm'] and
              total['acceptance_decided'] is False and data['rounding_error_bound'] is None,
              'Different finite-precision paired work or invented error bound')
        endpoint=bank.endpoint(root,data,n)
        check(np.array_equal(endpoint['shell_gradient'],gradient+rg[ri]-rg[0]),
              'Different original uniform-minus-row0-plus-positive source')
        e=1000*np.array([data['uniform']['membrane_J'],data['uniform']['bending_J']])+energy[ri]-energy[0]
        obs=endpoint['actual']
        check(obs['membrane_J']==float(e[0]/1000) and obs['bending_J']==float(e[1]/1000) and
              obs['shell_J']==float(e.sum()/1000),'Different positive material energy components')
    return dict(owner=data['trial_owner'],uniform=data['uniform_checkpoint'],
        rectangles=data['rectangle_checkpoint'],orders=[16,32],work=data['paired_totals']['32'],
        compensation_preserved_to_final_fsum=True,strict_error_bound=None)



def audit_saved_physical_inputs(bank,core,p,old,root,grid_dir):
    frame=bank.document(root+'/actual_physical_frame.json')
    fm,fa=named_arrays(bank.relative(root,frame['source']));W,A=fa['W'],fa['A']
    model=frame['physical_model'];ref=frame['reference_inputs']
    definition=json.loads(bank.get(ref[0],ref))
    check(ref[0]==producer.INPUTS+'/physical_definition.json' and
          frame['natural_reference'] is None and model['natural_reference'] is None and
          model['original_natural_reference_recovered'] is False and
          frame['original_W_raw_verified'] is True and frame['original_A_or_H0_recreated'] is False and
          frame['historical_frame']==old['registered_geometry_and_frame'] and
          definition['physical_model']==model and definition['complete_original84_verified'] is True and
          definition['new_material_integrations']==definition['new_equilibria']==0 and
          W.shape==(657,650) and A.shape==(7,657) and raw(W)==old['registered_geometry_and_frame']['frame']['W'] and
          model['frame']==dict(A=raw(A),W=raw(W),H0=None) and
          fm['owner']['physical_model']==model and fm['owner']['operator']==frame['operator'],
          'Different true original allowed basis or new physical-source registration')
    native=json.loads(signed(producer.PARAMETER_EVIDENCE))['native_parameters']
    params=native['parameters']
    check(model['original_frozen_sources']==native['model'] and model['fixture']==[.8,'compliant','sync',18] and
          model['contact']==[96,3072,128.,1.,10.] and model['physical_coordinates']==657 and
          model['allowed_coordinates']==650 and model['capture']==producer.CAPTURE and
          model['original_W_source']==producer.W_REQUEST,'Different original mechanical construction')
    owner=dict(signed_model=sha256(core.encoded(model)).hexdigest(),theta_radians=float(np.deg2rad(90.)).hex(),
        W=raw(W),A=raw(A),gap=params['gap'],end=params['end'],penalty=params['penalty'],
        finger_stiffness=params['finger_stiffness'])
    operator=sha256(json.dumps(owner,separators=(',',':'),sort_keys=True).encode()).hexdigest()
    check(operator==frame['operator'],'Different actual original LoadedControl identity')
    cap_body=signed(producer.CAPTURE);cap=json.loads(cap_body)
    prefix=producer.INPUTS+'/native/'
    check(bank.get(prefix+'captured_native/capture.json')==cap_body and len(cap['arrays'])==84 and
          model['original84_raw']=={k:v['raw_sha256'] for k,v in cap['arrays'].items()} and
          model['original_geometry']==cap['owner']['source_geometry'],
          'Different complete signed native physical source')
    rows=[['captured_native/capture.json',len(cap_body),producer.CAPTURE[1]]]
    exported=rows.copy();external=[]
    target,delivery=producer.original_capture_archive(p,grid_dir)
    with ZipFile(target) as original:
        check(len(original.namelist())==len(set(original.namelist())) and
              original.read('captured_native/capture.json')==cap_body,
              'Different complete original geometry archive')
        for name,r in cap['arrays'].items():
            info=original.getinfo(r['path'])
            check(not info.is_dir() and info.file_size>0,'Missing complete original captured container')
            if info.file_size<5000000:
                data=bank.get(prefix+r['path'])
            else:
                check(prefix+r['path'] not in bank.names,'Large original capture must remain external')
                data=original.read(r['path'])
            check(len(data)==info.file_size and sha256(data).hexdigest()==r['npz_sha256'],
                  'Different original physical container '+name)
            with np.load(BytesIO(data),allow_pickle=False) as f:v=f['values'].copy()
            check(list(v.shape)==r['shape'] and v.dtype.str==r['dtype'] and
                  raw(v)==r['raw_sha256'] and np.isfinite(v).all(),'Different native physical array '+name)
            reference=[r['path'],len(data),r['npz_sha256']]
            rows.append(reference)
            if len(data)<5000000:
                exported.append(reference)
            else:
                external.append(dict(array=name,archive=p['geometry_original'],member=r['path'],
                    bytes=len(data),sha256=r['npz_sha256'],shape=r['shape'],dtype=r['dtype'],
                    raw_sha256=r['raw_sha256'],storage='Complete original geometry ZIP only',
                    body_exported=False,fragmented=False))
    verified=bank.document(prefix+'verified_original_84_arrays.json')
    check(verified['capture']==producer.CAPTURE and verified['members']==rows==definition['native_members'] and
          verified['original_geometry']==p['geometry_original'] and verified['exported_members']==exported and
          verified['external_members']==external and verified['storage_policy']==producer.CAPTURE_STORAGE and
          verified['members_are_original_source_identities'] is True and
          verified['large_member_bodies_exported'] is False and
          verified['fragmented_original_containers'] is False and
          verified['count']==84 and verified['all_container_shape_dtype_raw_verified'] is True,
          'Incomplete saved or external physical inputs')
    wloader=producer.module(producer.W_LOADER)
    read_body=signed(wloader.REPORT);read=json.loads(read_body)
    base=producer.INPUTS+'/original_W/'
    check(bank.get(base+Path(wloader.REPORT[0]).name)==read_body,'Different original W extraction evidence')
    for row in [read['preserved_complete_W'],*read['preserved_source_documents']]:
        bank.get(base+row[0],[base+row[0],*row[1:]])
    source=read['preserved_complete_W']
    wm,wa=named_arrays(bank.get(base+source[0],[base+source[0],*source[1:]]))
    check(wm==read['source_owner'] and np.array_equal(wa['W'],W) and raw(W)==wloader.FULL_RAW,
          'Different actual complete saved W657')
    for key,n,m in (('W627',627,620),('W639',639,632)):
        r=read['arrays'][key];data=bank.get(base+r['member'],[base+r['member'],r['bytes'],r['sha256']])
        meta,arr=named_arrays(data);v=arr['values']
        check(v.shape==(n,m) and raw(v)==r['raw_sha256']==wloader.RAW[key] and
              np.array_equal(v,W[:n,:m]) and not np.any(W[n:,:m]) and
              meta['original_raw_sha256']==wloader.RAW[key],
              'Changed exact original nested columns')
    pose=bank.document(producer.INPUTS+'/actual_pose_rows.json')
    am,av=named_arrays(bank.get(pose['source'][0],pose['source']))
    check(np.array_equal(av['A'],A) and pose['original_historical_A_recreated'] is False and
          am['owner']==dict(source=p['entry'],capture=producer.CAPTURE,W=raw(W),
                            formula='original six upper means and lower yaw'),
          'Different separately measured seven physical control rows')
    old_meta,old_arrays=list_arrays(bank.get(old['accepted_state']['source'][0],old['accepted_state']['source']),
                                   ('x','d','secant_s','secant_y'))
    x,d=old_arrays[:2];normalized=A/np.linalg.norm(A,axis=1)[:,None]
    aw=float(np.max(abs(normalized@W)));constraint=float(np.max(abs(normalized@x)))
    check([raw(x),raw(d)]==p['current_point'] and aw<1e-7 and constraint<1e-7 and
          definition['current_point']==p['current_point'] and definition['pose']['proper_pose'],
          'Original seven-control tolerance was not retained at the actual field')
    return frame,W,A,x,d,dict(original_W_raw=raw(W),actual_A_raw=raw(A),
        old_A_raw=old['registered_geometry_and_frame']['frame']['A'],natural_reference=None,
        normalized_AW_inf_readback=aw,current_constraint_residual_readback=constraint,
        physical_definition=ref,all84_original_arrays_verified=True,
        exported_capture_members=exported,external_capture_members=external,
        original_geometry_archive=p['geometry_original'],original_geometry_archive_reverified=True,
        capture_storage_policy=producer.CAPTURE_STORAGE,large_capture_bodies_exported=False,
        original_natural_reference_recovered=False)


def audit_initial_sources(bank,core,p,old,root,frame,W,A,x,d):
    initial=bank.document(root+'/initial_positive_sources.json')
    completed=json.loads(signed(p['completed_actual']))
    check(initial['point']==p['current_point'] and initial['operator']==frame['operator'] and
          initial['completed_observation']==p['completed_actual'] and initial['new_material_integrations']==0 and
          initial['uniform_source']==old['current_sources']['g5t512']['uniform'] and
          initial['original_row0_source']==old['current_sources']['g5t512']['rectangles'] and
          initial['natural_reference'] is None and initial['source_shell_energy_and_gradient_reused'] is True and
          initial['old_observations_relabelled'] is False and set(initial['orders'])=={'16','32'},
          'Different inherited source sums or actual new-control anchor')
    closed=lambda a,b:bool(np.allclose(a,b,rtol=2e-7,atol=2e-8))
    audits={}
    for n in ('16','32'):
        row=initial['orders'][n];original=completed['positive_sources']['orders'][n]
        replay=initial['contact_replays'][n]
        check(row['historical_source']==original and replay['same_point_tolerance_source']==p['same_point_tolerance_source'] and
              (replay['relative_tolerance'],replay['absolute_tolerance'])==(2e-7,2e-8) and
              replay['material_traversals']==0 and replay['contact_reads']==2,
              'Different signed initial-only replay source')
        historical={}
        for key,shape in (('shell_gradient',(657,)),('projected_total',(652,))):
            r=original['arrays'][key];name=root+'/'+row['historical_storage']+'/'+r['path']
            data=bank.get(name)
            check(sha256(data).hexdigest()==r['npz_sha256'],'Different preserved historical source bytes')
            historical[key]=values(data,r['raw_sha256'],shape)
        endpoint=bank.endpoint(root,initial,int(n));meta,arrays=named_arrays(bank.relative(root,replay['arrays']))
        check(set(arrays)=={'x','d','shell_gradient','historical_projected','contact_gradient','contact_travel',
              'physical_total','travel_total','projected','repeated_contact_gradient','repeated_contact_travel',
              'repeated_physical_total','repeated_travel_total','repeated_projected'} and
              meta['owner']['point']==p['current_point'] and meta['owner']['operator']==frame['operator'] and
              meta['owner']['W']==raw(W) and meta['owner']['A']==raw(A) and meta['owner']['natural_reference'] is None and
              np.array_equal(arrays['x'],x) and np.array_equal(arrays['d'],d) and
              np.array_equal(arrays['shell_gradient'],historical['shell_gradient']) and
              np.array_equal(arrays['historical_projected'],historical['projected_total']) and
              np.array_equal(endpoint['shell_gradient'],historical['shell_gradient']) and
              np.array_equal(endpoint['projected_total'],arrays['projected']),
              'Different initial source arrays or live-control owner')
        for lead in ('','repeated_'):
            gc=arrays[lead+'contact_gradient'];gd=arrays[lead+'contact_travel']
            phys=arrays['shell_gradient']+gc;travel=gd+d
            projected=np.r_[W.T@phys,travel]
            check(np.array_equal(phys,arrays[lead+'physical_total']) and
                  np.array_equal(travel,arrays[lead+'travel_total']) and
                  closed(projected,arrays[lead+'projected']),'Different original TOTAL assembly at the initial point')
        live,repeat=replay['live'],replay['repeated']
        check(live==row['actual'] and live['operator_identity']==repeat['operator_identity']==frame['operator'] and
              [live['x_sha256'],live['d_sha256']]==[repeat['x_sha256'],repeat['d_sha256']]==p['current_point'] and
              live['source_rule']==repeat['source_rule']=='g5t512_rect'+n and
              live['proper_pose'] and repeat['proper_pose'] and
              live['constraint_residual']<1e-7 and repeat['constraint_residual']<1e-7 and
              live['projected_inf']==float(np.max(abs(arrays['projected']))) and
              repeat['projected_inf']==float(np.max(abs(arrays['repeated_projected']))) and
              row['allowed']==bool(live['proper_pose'] and live['constraint_residual']<1e-7 and
                                   live['projected_inf']<=2e-5),
              'Different actual force residual or original stationarity gate')
        for key in ('membrane_J','bending_J','shell_J'):
            check(live[key]==repeat[key]==original['actual'][key],'An accepted material sum was replaced')
        shell=1000*original['actual']['shell_J'];spring=.5*float(d@d)
        check(replay['source_shell_Nmm']==shell and replay['spring_Nmm']==spring and
              replay['live_total_potential_Nmm']==shell+replay['live_contact_Nmm']+spring and
              replay['repeated_total_potential_Nmm']==shell+replay['repeated_contact_Nmm']+spring and
              live['total_potential_J']==replay['live_total_potential_Nmm']/1000 and
              repeat['total_potential_J']==replay['repeated_total_potential_Nmm']/1000 and
              live['contact_J']==replay['live_contact_Nmm']/1000 and
              repeat['contact_J']==replay['repeated_contact_Nmm']/1000 and
              live['finger_J']==repeat['finger_J']==spring/1000 and
              live['finger_N']==(-arrays['contact_travel']).tolist() and
              repeat['finger_N']==(-arrays['repeated_contact_travel']).tolist(),
              'Different measured initial contact or spring energy')
        keys=('total_potential_J','contact_J','finger_J','finger_N','finger_travel_mm',
              'projected_C_mm','projected_S_mm','amplitude_ratio',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        expected={key:dict(historical=original['actual'][key],live=live[key],
            maximum_absolute_difference=float(np.max(abs(np.asarray(live[key])-np.asarray(original['actual'][key])))),
            within_original_same_point_tolerance=closed(live[key],original['actual'][key])) for key in keys}
        check(replay['historical_observable_comparisons']==expected and
              all(r['within_original_same_point_tolerance'] for r in expected.values()) and
              closed(arrays['projected'],historical['projected_total']) and
              closed(arrays['projected'],arrays['repeated_projected']) and
              closed(arrays['contact_gradient'],arrays['repeated_contact_gradient']) and
              closed(arrays['contact_travel'],arrays['repeated_contact_travel']) and
              closed(replay['live_total_potential_Nmm'],replay['repeated_total_potential_Nmm']),
              'Different same-point physical response; exception does not apply to future trials')
        audits[n]=dict(arrays=replay['arrays'],observables=expected,
            historical_projected_max_abs=float(np.max(abs(arrays['projected']-historical['projected_total']))),
            repeated_projected_max_abs=float(np.max(abs(arrays['projected']-arrays['repeated_projected']))),
            material_traversals=0,actual_contact_reads=2,energy_unit='Nmm',
            live_contact_Nmm=replay['live_contact_Nmm'],repeated_contact_Nmm=replay['repeated_contact_Nmm'],
            live_total_potential_Nmm=replay['live_total_potential_Nmm'],
            repeated_total_potential_Nmm=replay['repeated_total_potential_Nmm'])
    return initial,audits


def audit_initial_radius(bank,core,p,root,epoch,initial,W):
    """Verify the committed first search scale using its actual model and positive32 source."""
    path=root+'/initial_model_radius.json'
    if path not in bank.names:
        check(root+'/surface_search/48/direction.npz' not in bank.names,
              'A committed first direction has no initial scale')
        return None,dict(committed=False,selected_radius=None)
    row=bank.document(path)
    frame=bank.document(root+'/actual_physical_frame.json')
    mark=bank.document(producer.ORIGIN)
    retirement=bank.document(root+'/retired_rect8_pending_i48.json')
    expected_epoch=dict(schema=core.SCHEMA,entry=p['entry'],plan=mark['request'],paired_helper=core.PAIR,
        primary='g5t512_rect32',adjacent='g5t512_rect16',current_source=p['completed_actual'],
        physical_frame=dict(W=raw(W),A=frame['physical_model']['frame']['A'],H0=None),
        historical_frame=frame['historical_frame']['frame'],natural_reference=None,
        operator=frame['operator'],retained_archive=retirement['old_archive'],initial_point=p['current_point'])
    policy=core.INITIAL_RADIUS_POLICY
    check(row['schema']==core.SCHEMA+'/initial-model-radius' and
          row['policy']==p['initial_radius_policy']==policy and row['epoch']==expected_epoch and
          (epoch is None or epoch==expected_epoch) and row['point']==p['current_point'] and
          row['source_order']==32 and row['base_radius']==policy['base_radius']==1.e-8 and
          policy['original_radius_cap']==100 and row['selection_is_a_search_setting'] is True and
          row['actual_direction_still_uses_original_solver_at_selected_radius'] is True and
          row['new_material_traversals']==0 and row['paired_Armijo_and_original_scientific_gates_unchanged'] is True,
          'Different initial scale source, policy or point')
    meta,arrays=named_arrays(bank.relative(root,row['arrays']))
    check(set(arrays)=={'matrix','gradient','at_original_cap','cauchy'},'Different initial model inventory')
    H,g,cap,C=(arrays[k] for k in ('matrix','gradient','at_original_cap','cauchy'))
    endpoint=bank.endpoint(root,initial,32)
    owner=dict(epoch=expected_epoch,i=48,point=p['current_point'],gradient=raw(g),
               matrix=raw(H),base_radius=1.e-8,source_order=32,policy=policy)
    check(H.shape==(652,652) and g.shape==(652,) and W.shape==(657,650) and
          C.shape in ((0,),(652,)) and cap.shape in ((0,),(652,)) and
          all(a.dtype==np.float64 for a in arrays.values()) and meta['owner']==row['owner']==owner and
          row['matrix']==owner['matrix'] and row['gradient']==owner['gradient'] and
          raw(g)==raw(endpoint['projected_total']),'Different coupled matrix or true positive32 total gradient')
    error=row['diagnostic_error']
    check(error is None or (set(error)=={'type','message'} and isinstance(error['type'],str) and
          isinstance(error['message'],str)),'Different initial-scale diagnostic record')

    # Comparison allowances concern reductions in this reader. The stored scalar
    # values determine the selected radius by the producer's exact min/max rule.
    eps=np.finfo(np.float64).eps
    allowance=8*(max(H.shape)+2)*eps
    def near(saved,observed,absolute_scale):
        a,b,s=float(saved),float(observed),float(absolute_scale)
        if not math.isfinite(a) or not math.isfinite(b) or not math.isfinite(s) or s<0:return False
        return abs(a-b)<=allowance*s+4*max(math.ulp(a),math.ulp(b))

    with np.errstate(over='ignore',invalid='ignore',under='ignore',divide='ignore'):
        sym=(H+H.T)*.5
        gg=float(g@g)
        denominator=float(g@(sym@g))
        denom_scale=float(abs(g)@(abs(sym)@abs(g)))
    den=row['Cauchy_denominator']
    if den is not None:
        check(near(den,denominator,denom_scale),'Different curvature of the negative-gradient ray')
    if C.size:
        check(den is not None and den>0 and math.isfinite(gg) and gg>0,
              'A saved Cauchy step has no positive finite denominator')
        # Use the recorded denominator after the independent reduction check.
        # This does not amplify a last-bit change in a near-cancelling g.T H g.
        with np.errstate(over='ignore',invalid='ignore',under='ignore',divide='ignore'):
            expected=-g*(gg/den)
        check(np.isfinite(expected).all() and all(near(a,b,abs(b)) for a,b in zip(C,expected)),
              'Different saved Cauchy step')
    elif den is not None and den>0 and math.isfinite(gg) and gg>0 and error is None:
        with np.errstate(over='ignore',invalid='ignore',under='ignore',divide='ignore'):
            expected=-g*(gg/den)
        check(not np.isfinite(expected).all(),'A finite computed Cauchy vector was omitted')
    elif den is None and error is None:
        check(not math.isfinite(denominator),'A finite evaluated curvature was omitted')

    def step_scalars(step,record,norm):
        if not step.size:
            check(record is None and norm is None,'Diagnostics claim an absent model vector')
            return
        with np.errstate(over='ignore',invalid='ignore',under='ignore'):
            n=float(np.linalg.norm(step));s=float(step@g);q=float(step@(H@step));pred=-s-.5*q
            physical=W@step[:650];travel=float(np.linalg.norm(step[-2:]))
            vals=[n,s,q,pred,float(np.linalg.norm(physical)),float(np.max(abs(physical))),travel]
        if math.isfinite(n):
            check(norm is not None and near(norm,n,n),'Different recorded model step length')
        else:check(norm is None,'Nonfinite model length recorded as finite')
        check(record is not None and record['finite_scalar_diagnostics']==bool(np.isfinite(vals).all()),
              'Different available model-step diagnostics')
        if not record['finite_scalar_diagnostics']:return
        with np.errstate(over='ignore',invalid='ignore'):
            slope_scale=float(abs(step)@abs(g))
            q_scale=float(abs(step)@(abs(H)@abs(step)))
            physical_scale=abs(W)@abs(step[:650])
            scales=[n,slope_scale,q_scale,slope_scale+.5*q_scale,float(np.linalg.norm(physical_scale)),
                    float(np.max(physical_scale)),travel]
        keys=('norm','slope_Nmm','model_quadratic_Nmm','predicted_decrease_Nmm','physical_coefficient_l2',
              'physical_coefficient_max_abs','finger_travel_increment_l2_mm')
        check(all(near(record[k],v,sc) for k,v,sc in zip(keys,vals,scales)),
              'Different saved model prediction or physical coefficient increment')

    step_scalars(cap,row['capped_model_step'],row['original_cap_norm'])
    step_scalars(C,row['Cauchy_model_step'],row['Cauchy_norm'])
    check(row['original_cap_shift'] is None or math.isfinite(row['original_cap_shift']),
          'Nonfinite reported original-cap shift')
    nc,ng=row['original_cap_norm'],row['Cauchy_norm']
    available=(error is None and cap.size==652 and C.size==652 and nc is not None and nc>0 and
               ng is not None and ng>0 and den is not None and den>0)
    selected=max(1.e-8,min(nc,ng,100.)) if available else 1.e-8
    check(type(row['candidate_available']) is bool and row['candidate_available']==bool(available) and
          row['selected_radius']==selected,'Different selected initial radius or original baseline fallback')
    return row,dict(committed=True,source=bank.ref(path),arrays=row['arrays'],matrix=raw(H),gradient=raw(g),
        original_direction_method=core.DIRECTION,cap_step_raw=raw(cap),Cauchy_step_raw=raw(C),
        candidate_available=bool(available),base_radius=1.e-8,selected_radius=selected,
        original_cap_norm=nc,Cauchy_norm=ng,Cauchy_denominator=den,
        original_cap_shift=row['original_cap_shift'],diagnostic_error=error,
        capped_model_step=row['capped_model_step'],Cauchy_model_step=row['Cauchy_model_step'],
        physical_coefficients_from_original_W=True,model_solve_repeated=False,
        curvature_measured_by_material_traversal=False)


def audit_radius_fallback(bank, core, root, epoch, directions, choice,
                          decision_audit, length_audit):
    """Replay saved alpha/decision records only; do not evaluate a field or a direction.

    The caller already audits each direction/model and measured decision/length row.
    named_arrays is the caller's strict named-payload reader.  Bank references here
    are complete ZIP references; the core's fallback evidence is relative to root.
    """
    import math

    check, raw = core.check, core.raw
    root = str(root).rstrip('/')
    check(root != '', 'Missing radius-fallback archive root')
    prefix = root + '/surface_search/'
    names = set(bank.names)
    definitions = {
        'trial': ('trial_', '.npz'),
        'unmeasured': ('unmeasured_rejection_', '.json'),
        'decision': ('decision_', '.json'),
        'length': ('length_after_', '.json'),
    }
    files = {kind: {} for kind in definitions}
    allowed_errors = {
        'Degenerate or nonfinite fine-rule field',
        'Invalid deformed material shoulder',
        'Invalid material shell evaluation',
        'Invalid original material rectangle',
    }

    def positive_alpha(value):
        check(type(value) in (int, float) and math.isfinite(value) and value > 0,
              'Invalid saved radius-fallback alpha')
        return float(value)

    def owner_key(row):
        check(type(row['i']) is int and row['i'] in directions,
              'Saved fallback record has no audited direction')
        return row['i'], positive_alpha(row['alpha'])

    def relative_ref(name):
        check(name.startswith(root + '/'), 'Fallback evidence is outside its epoch')
        r = bank.ref(name)
        return [name[len(root) + 1:], r[1], r[2]]

    for name in bank.names:
        if not name.startswith(prefix):
            continue
        parts = name[len(prefix):].split('/')
        if len(parts) != 2:
            continue
        iteration, leaf = parts
        for kind, (stem, suffix) in definitions.items():
            if not (leaf.startswith(stem) and leaf.endswith(suffix)):
                continue
            check(iteration.isdecimal() and str(int(iteration)) == iteration,
                  'Noncanonical saved fallback iteration')
            i = int(iteration)
            check(i in directions, 'Saved fallback trial has no audited direction')
            token = leaf[len(stem):-len(suffix)]
            try:
                alpha = float.fromhex(token)
            except ValueError as exc:
                raise ValueError('Invalid saved fallback alpha filename') from exc
            positive_alpha(alpha)
            check(alpha.hex() == token, 'Noncanonical saved fallback alpha filename')
            key = (i, alpha)
            check(key not in files[kind], 'Duplicate saved fallback record')
            files[kind][key] = name

    trials = {}
    for key, name in files['trial'].items():
        i, alpha = key
        meta, arrays = named_arrays(bank.get(name))
        dm, da, model, parent = directions[i]
        check(set(arrays) == {'x', 'd'} and
              arrays['x'].shape == da['x'].shape and
              arrays['d'].shape == da['d'].shape,
              'Different original saved trial array layout')
        check(meta['i'] == i and meta['alpha'] == alpha and
              meta['plan'] == dm['plan'] and meta['operator'] == dm['operator'] and
              meta['parent'] == raw(da['x']) and meta['travel'] == raw(da['d']) and
              meta['delta'] == raw(da['delta']) and dm['g'] == raw(da['g']),
              'Different original trial owner in fallback replay')
        trials[key] = dict(
            name=name, source=bank.ref(name), relative=relative_ref(name),
            point=[raw(arrays['x']), raw(arrays['d'])],
            parent=[raw(da['x']), raw(da['d'])], delta=raw(da['delta']),
            parent_g=raw(da['g']))

    def tied_row(row, key):
        check(key in trials, 'Saved fallback decision has no complete original trial')
        t = trials[key]
        check(row['epoch'] == epoch and row['parent'] == t['parent'] and
              row['trial'] == t['point'] and row['delta'] == t['delta'],
              'Different fallback decision endpoints or epoch')
        return t

    def audited_map(items, kind, schema):
        out = {}
        for item in items:
            row = item['actual']
            key = owner_key(row)
            check(key in files[kind] and key not in out,
                  'Missing or duplicate audited fallback record')
            name = files[kind][key]
            check(list(item['source'][:3]) == bank.ref(name) and
                  row == bank.document(name) and row['schema'] == schema,
                  'Audited fallback record differs from its saved bytes')
            t = tied_row(row, key)
            check(row['parent_g'] == t['parent_g'],
                  'Different original decision gradient in fallback replay')
            out[key] = item
        check(set(out) == set(files[kind]),
              'A saved measured fallback record was not audited')
        return out

    decisions = audited_map(decision_audit, 'decision', core.SCHEMA + '/decision')
    lengths = audited_map(length_audit, 'length', core.SCHEMA + '/length-feedback')
    unmeasured = {}
    unmeasured_rows = []
    for key, name in sorted(files['unmeasured'].items()):
        row = bank.document(name)
        check(owner_key(row) == key and
              row['schema'] == core.SCHEMA + '/unmeasured-rejection' and
              row['accepted'] is False and row['original_gate_unchanged'] is True and
              row['material_trial_not_declared_complete'] is True,
              'Different original unmeasured-rejection registration')
        tied_row(row, key)
        if row['kind'] == 'pose':
            pose, residual = row['pose'], row['constraint_residual']
            check(isinstance(pose, dict) and type(pose.get('proper_pose')) is bool and
                  type(residual) in (int, float) and math.isfinite(residual) and
                  residual >= 0 and
                  (pose['proper_pose'] is False or residual >= 1e-7) and
                  row['error'] is None,
                  'Unmeasured pose rejection does not satisfy the original guard')
        else:
            check(row['kind'] == 'original_material_exception' and
                  row['error'] in allowed_errors and row['pose'] is None and
                  row['constraint_residual'] is None,
                  'Unregistered original material rejection')
        item = dict(source=bank.ref(name), actual=row)
        unmeasured[key] = item
        unmeasured_rows.append(item)

    for key, item in decisions.items():
        check(type(item['actual']['accepted']) is bool,
              'Nonboolean original measured decision')

    fallback_name = root + '/initial_radius_fallback.json'
    fallback = bank.document(fallback_name) if fallback_name in names else None
    fallback_used = False
    segments = []

    def fallback_start(i, da, model, evidence, following):
        nonlocal fallback_used
        check(fallback is not None and i == 48 and choice is not None and
              choice['selected_radius'] > choice['base_radius'] and
              len(evidence) == 13,
              'Fallback requires thirteen actual first-segment rejections')
        norm = model['norm']
        check(type(norm) in (int, float) and math.isfinite(norm) and norm > 0,
              'Missing audited saved-direction norm')
        start = min(float(following), choice['base_radius'] / norm)
        check(math.isfinite(start) and start > 0 and
              start < evidence[-1]['alpha'],
              'Invalid original same-direction fallback start')
        check(fallback['schema'] == core.SCHEMA + '/initial-radius-fallback' and
              fallback['epoch'] == epoch and fallback['i'] == i and
              fallback['parent'] == [raw(da['x']), raw(da['d'])] and
              fallback['delta'] == raw(da['delta']) and
              fallback['direction_norm'] == norm and
              fallback['initial_radius_source'] ==
                  relative_ref(root + '/initial_model_radius.json') and
              fallback['selected_radius'] == choice['selected_radius'] and
              fallback['base_radius'] == choice['base_radius'] and
              fallback['alpha_after_first_segment'] == following and
              fallback['starting_alpha'] == start and
              fallback['first_segment'] == evidence and
              fallback['fallback_limit'] == 13,
              'Different saved first-to-second-segment fallback boundary')
        fallback_used = True
        return start

    for i in sorted(directions):
        dm, da, model, parent = directions[i]
        eligible = (i == 48 and choice is not None and
                    choice['selected_radius'] > choice['base_radius'])
        alpha = 1.
        seen = set()
        used = set()
        evidence = []
        for segment_index in range(2 if eligible else 1):
            segment = dict(
                i=i, segment=segment_index + 1, limit=13, starting_alpha=alpha,
                trial_sources=[], yielded_alphas=[], rejected_count=0,
                measured_rejections=0, unmeasured_rejections=0,
                last_alpha=None, next_alpha=None, terminal=None,
                terminal_source=None)
            segments.append(segment)
            complete = True
            for position in range(13):
                key = (i, alpha)
                segment['next_alpha'] = alpha
                if key not in trials:
                    segment['terminal'] = 'pending_trial'
                    complete = False
                    break
                check(key not in used, 'Repeated alpha in original fallback replay')
                used.add(key)
                t = trials[key]
                segment['trial_sources'].append(t['source'])
                segment['last_alpha'] = alpha
                point = tuple(t['point'])
                d = decisions.get(key)
                u = unmeasured.get(key)
                length = lengths.get(key)
                if point == tuple(t['parent']) or point in seen:
                    check(d is None and u is None and length is None,
                          'Terminal duplicate trial has a later rejection or decision')
                    segment['terminal'] = 'original_duplicate_point_stop'
                    segment['terminal_source'] = t['source']
                    segment['next_alpha'] = None
                    complete = False
                    break
                seen.add(point)
                segment['yielded_alphas'].append(alpha)
                if d is not None and d['actual']['accepted'] is True:
                    check(length is None,
                          'Accepted trial has post-acceptance length feedback')
                    segment['terminal'] = 'accepted'
                    segment['terminal_source'] = d['source']
                    segment['next_alpha'] = None
                    complete = False
                    break
                # The actual core gives an existing measured decision priority over
                # an older unmeasured-rejection record at the same immutable trial.
                rejection = d if d is not None else u
                if rejection is None:
                    check(length is None,
                          'Length feedback exists before any original rejection')
                    segment['terminal'] = 'pending_material_or_decision'
                    segment['terminal_source'] = t['source']
                    complete = False
                    break
                check(rejection['actual']['accepted'] is False,
                      'Fallback followed an accepted original trial')
                segment['rejected_count'] += 1
                if d is not None:
                    segment['measured_rejections'] += 1
                else:
                    segment['unmeasured_rejections'] += 1
                if segment_index == 0:
                    rejection_name = rejection['source'][0]
                    evidence.append(dict(
                        alpha=alpha, point=t['point'], trial=t['relative'],
                        rejection=relative_ref(rejection_name)))
                if length is not None:
                    following = length['actual']['next_alpha']
                    segment['terminal_source'] = length['source']
                elif d is not None:
                    segment['terminal'] = 'pending_length_feedback'
                    segment['terminal_source'] = d['source']
                    complete = False
                    break
                else:
                    following = alpha / 2
                    segment['terminal_source'] = u['source']
                if following is None:
                    segment['terminal'] = 'original_invalid_following_stop'
                    segment['next_alpha'] = None
                    complete = False
                    break
                check(type(following) in (int, float),
                      'Invalid original next-alpha type')
                if not math.isfinite(following) or following <= 0:
                    segment['terminal'] = 'original_invalid_following_stop'
                    segment['next_alpha'] = None
                    complete = False
                    break
                check(following <= alpha / 2,
                      'Recorded following alpha exceeds original adaptive feedback')
                alpha = float(following)
                segment['next_alpha'] = alpha
            if not complete:
                break
            check(segment['rejected_count'] == 13,
                  'Incomplete first segment treated as a complete rejection sequence')
            if segment_index == 0 and eligible:
                if fallback is None:
                    segment['terminal'] = 'pending_fallback_boundary'
                    break
                alpha = fallback_start(i, da, model, evidence, alpha)
                segment['terminal'] = 'same_direction_fallback_started'
                segment['next_alpha'] = alpha
                segment['terminal_source'] = bank.ref(fallback_name)
            else:
                segment['terminal'] = 'original_segment_limit_reached'
                break
        actual = {key for key in trials if key[0] == i}
        check(used == actual,
              'Saved trials extend beyond the replayed original decision or stop')
    check(fallback is None or fallback_used,
          'Fallback boundary exists without thirteen completed original rejections')
    return dict(unmeasured_rejections=unmeasured_rows,
                segments=segments, fallback=fallback)


class ReductionAudit:
    """Independent arithmetic readback, not a tolerance on the measured work or a new decision."""
    def __init__(self,core,out):
        self.core=core;self.out=out;self.rows=[]
    def add(self,record):
        self.rows.append(record)
        if not record['verified']:
            self.core.save(self.out/'H080_sync657_readback_offending_check.json',record)
            raise ValueError('Different stored proposal or arithmetic reproduction: '+record['label']+
                             ' at i='+str(record['i']))
    def exact(self,i,label,fields):
        tests={k:bool(v) for k,v in fields.items()}
        self.add(dict(i=i,label=label,exact=tests,verified=all(tests.values())))
    def reduction(self,i,label,n,saved,observed,scale,alpha=None):
        # Same readback envelope as audit_initial_radius.near.  In particular,
        # scale is the *absolute summand* reduction; it is not the actual work.
        a,b,s=float(saved),float(observed),float(scale)
        check(all(math.isfinite(z) for z in (a,b,s)) and s>=0 and n==652,
              'Unexpected dimensions or nonfinite scalar in '+label)
        allowance=8*(n+2)*float(np.finfo(np.float64).eps)*s+4*max(math.ulp(a),math.ulp(b))
        sign=lambda x: (x>0)-(x<0)
        self.add(dict(i=i,alpha=alpha,label=label,terms=n,saved=a,recomputed=b,
                      absolute_scale=s,allowance=allowance,absolute_difference=abs(a-b),
                      exact=a==b,same_sign=sign(a)==sign(b),
                      verified=sign(a)==sign(b) and abs(a-b)<=allowance))
    def projection(self,i,W,physical,saved,observed):
        check(W.shape==(657,650) and physical.shape==(657,) and saved.shape==observed.shape==(650,),
              'Different old W columns or SHELL update dimension')
        scales=abs(W).T@abs(physical)
        check(np.isfinite(observed).all() and np.isfinite(scales).all(),'Nonfinite SHELL projection')
        bounds=np.array([8*(657+2)*np.finfo(np.float64).eps*float(s)+
                         4*max(math.ulp(float(a)),math.ulp(float(b)))
                         for s,a,b in zip(scales,saved,observed,strict=True)])
        errors=abs(saved-observed);ratios=errors/bounds
        j=int(np.argmax(ratios));same_sign=bool(np.array_equal(np.sign(saved),np.sign(observed)))
        self.add(dict(i=i,label='W.T @ (gs_trial - gs_parent)',terms=657,columns=650,
            physical_difference=raw(physical),W=raw(W),saved_sha256=raw(saved),
            recomputed_sha256=raw(observed),scale_formula='abs(W).T @ abs(gs_trial - gs_parent)',
            exact=bool(np.array_equal(saved,observed)),same_sign=same_sign,
            differing_entries=int(np.count_nonzero(errors)),max_absolute_difference=float(np.max(errors)),
            worst_relative_to_allowance=dict(column=j,saved=float(saved[j]),recomputed=float(observed[j]),
                absolute_scale=float(scales[j]),allowance=float(bounds[j]),absolute_difference=float(errors[j])),
            verified=same_sign and bool(np.all(errors<=bounds))))


def prediction_branch(result,policy):
    ratio=result['ratio']
    prediction=result['predicted_decrease_Nmm']
    sign=None if prediction is None else (prediction>0)-(prediction<0)
    return (sign,result['positive_finite_prediction'],ratio is None,
            ratio is not None and ratio<policy['poor_model_ratio'],
            ratio is not None and ratio>policy['good_model_ratio'])


def feedback_branch(curves,alpha,slope):
    usable=[(i,x) for i,x in enumerate(curves) if x is not None and np.isfinite(x) and x>0]
    if not usable:return ((),(),True)
    selected=max(x for i,x in usable)
    return tuple(i for i,x in usable),tuple(i for i,x in usable if x==selected),alpha/2<=-slope/selected


def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=json.loads(signed(request));core=producer.module(producer.CORE)
    p=json.loads(signed(q['physical_plan']))
    check(q['schema']==SCHEMA and q['entry']==actual() and q['producer']==producer.actual() and
          p['schema']==core.SCHEMA and p['entry']==q['producer'] and
          p['core']==producer.CORE and q['transport']==TRANSPORT and p['natural_reference'] is None and
          p['physical_implementations']==producer.METHODS and p['W_input_library']==producer.W_LOADER and
          p['W_input_request']==producer.W_REQUEST and p['captured_native']==producer.CAPTURE and
          p['captured_container_storage']==producer.CAPTURE_STORAGE and
          p['initial_radius_policy']==core.INITIAL_RADIUS_POLICY,
          'Different pure reader and actual physical producer')
    execution=q['expected_execution'];arc=q['archive'];job=json.loads(signed(q['physical_job']))
    check(execution==[arc[k] for k in ('run_id','job_id','source_commit')] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          job['script']==Path(p['entry'][0]).name and job['name']==p['case'],
          'Different actual physical job or archive identity')
    required=['--plan','{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--tile-rings','4',
        '--minutes','270','--kernel-cache-mib','0']
    args=job['args']
    check(args==required or (args[:len(required)]==required and len(args)==len(required)+4 and
          args[len(required)]=='--resume' and args[len(required)+2]=='--resume-sha256'),
          'Different original physical CLI')
    binding=dict(original_execution=dict(run_id=arc['run_id'],job_id=arc['job_id'],
        source_commit=arc['source_commit'],attempt=1,case=job['name']),
        original_step_conclusions=q['original_step_conclusions'],archive=arc)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),'Original archives must remain outside published output')
    pack=a.grid_dir/'actual_positive32_epoch.zip'
    executed=producer.module(TRANSPORT).original_download(binding,pack)
    check(pack.stat().st_size==arc['archive_bytes'] and sha256(pack.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different complete numerical epoch ZIP')
    old=json.loads(signed(p['received']));old_restore=json.loads(signed(p['restore']))
    with ZipFile(pack) as z:
        bank=Archive(z)
        mark=bank.document(producer.ORIGIN)
        check(mark['entry']==p['entry'] and mark['request']==q['physical_plan'] and
              mark['execution']=={k:binding['original_execution'][k] for k in ('run_id','attempt','source_commit','case')} and
              mark['core']==p['core'] and mark['paired_helper']==p['paired_helper'] and
              mark['primary_order']==32 and mark['initial_radius']==1.e-8 and mark['natural_reference'] is None and
              mark['original_W_retained'] is True and mark['old_pending_retired'] is True and
              mark['initial_radius_policy']==core.INITIAL_RADIUS_POLICY and
              mark['initial_radius_role']=='Historical baseline before the first measured-model search scale',
              'Different real new-source origin')
        old_names=sorted(name for name in bank.names if name.startswith('middle_membrane_657/') and
            not z.getinfo(name).is_dir() and name!='middle_membrane_657/surface_source_trials.jsonl')
        old_records=[bank.ref(name) for name in old_names]
        check(len(old_records)==old_restore['work_members']==740 and
              sha256(core.encoded(old_records)).hexdigest()==p['retained_inventory_sha256']==old_restore['inventory_sha256'],
              'Changed original740 accepted, pending or source members')
        root=core.FOLDER
        frame,W,A,anchor_x,anchor_d,physical_audit=audit_saved_physical_inputs(bank,core,p,old,root,a.grid_dir)
        initial,initial_audit=audit_initial_sources(bank,core,p,old,root,frame,W,A,anchor_x,anchor_d)
        retire=bank.document(root+'/retired_rect8_pending_i48.json')
        check(retire['old_archive']==old_restore['archive'] and retire['old_current_point']==p['current_point'] and
              retire['accepted_count']==48 and retire['immutable_members']==740 and
              retire['old_pending_integration_not_relabelled'] is True and
              retire['old_decisions_not_revised'] is True and retire['fresh_total_history_count']==0 and
              retire['initial_radius']==1.e-8,'Different explicit old-source retirement')
        seed=retire['old_shell_seed']
        seed_meta,seed_arrays=named_arrays(bank.relative(root,seed['matrix']))
        pair_meta,pair_arrays=named_arrays(bank.relative(root,seed['donor_pairs']))
        check(seed_arrays['H'].shape==(650,650) and
              pair_arrays['old_shell_s'].shape==pair_arrays['old_shell_y'].shape==(48,650) and
              seed_meta['owner']==pair_meta['owner'] and seed_meta['owner']['old_total_pairs_used']==0 and
              seed_meta['owner']['secants_used_once']==48 and seed_meta['owner']['current_exact_hessian'] is False,
              'Different explicitly approximate initial SHELL seed')
        old_meta,old_arrays=list_arrays(bank.get(old['accepted_state']['source'][0],old['accepted_state']['source']),
            ('x','d','secant_s','secant_y'))
        check(np.array_equal(pair_arrays['old_shell_s'],old_arrays[2]) and
              np.array_equal(pair_arrays['old_shell_y'],old_arrays[3]),'Different donated original SHELL pairs')
        accepted_meta,accepted_arrays=list_arrays(bank.get(root+'/accepted_material_field.npz'),
            ('x','d','secant_s','secant_y'))
        current_x,current_d,S,Y=accepted_arrays;history=accepted_meta['history'];n=len(history)-48
        check(history[:48]==old['accepted_updates'] and n>=0 and S.shape==Y.shape==(n,650) and
              accepted_meta['origin']==p['completed_actual_member'][2] and
              accepted_meta['plan']==q['physical_plan'][1] and old_meta['history']==old['accepted_updates'],
              'Changed accepted prefix or new source history')
        current=(bank.endpoint(root,initial,32) if n==0 else None)
        epoch=dict(schema=core.SCHEMA,entry=p['entry'],plan=q['physical_plan'],paired_helper=core.PAIR,
            primary='g5t512_rect32',adjacent='g5t512_rect16',current_source=p['completed_actual'],
            physical_frame=dict(W=raw(W),A=raw(A),H0=None),
            historical_frame=old['registered_geometry_and_frame']['frame'],natural_reference=None,
            operator=frame['operator'],retained_archive=old_restore['archive'],initial_point=p['current_point'])
        choice,radius_audit=audit_initial_radius(bank,core,p,root,epoch,initial,W)
        reductions=ReductionAudit(core,a.out)
        repeated={}
        directions={};trial_audit=[];decision_audit=[];update_audit=[];length_audit=[]
        dir_names=sorted((name for name in bank.names if name.startswith(root+'/surface_search/') and
                         name.endswith('/direction.npz')),key=lambda name:int(Path(name).parent.name))
        for name in dir_names:
            meta,arr=named_arrays(bank.get(name));i=int(Path(name).parent.name)
            check(48<=i<=48+n and meta['i']==i and meta['plan']==q['physical_plan'][1] and
                  meta['endpoint']==p['completed_actual_member'][2] and
                  meta['operator']==frame['operator'] and
                  arr['x'].shape==(657,) and arr['d'].shape==(2,) and arr['g'].shape==arr['delta'].shape==(652,) and
                  raw(arr['x'])==meta['x'] and raw(arr['d'])==meta['d'] and raw(arr['g'])==meta['g'] and
                  float(arr['delta']@arr['g'])<0,'Different saved new direction and source')
            model=meta['positive32_coupled_model']
            if epoch is None:epoch=model['epoch']
            check(model['epoch']==epoch and epoch['entry']==p['entry'] and epoch['plan']==q['physical_plan'] and
                  epoch['current_source']==p['completed_actual'] and epoch['initial_point']==p['current_point'] and
                  model['mode']==core.MODE and model['radius']==meta['radius'] and
                  model['g']==meta['g'] and model['delta']==raw(arr['delta']) and
                  model['shift']==meta['shift'] and model['exact_current_hessian'] is False and
                  model['new_material_hessian_integrations']==0 and model['original_seed']==seed,
                  'Different stored coupled proposal route or seed')
            mm,ma=named_arrays(bank.relative(root,model['matrix']))
            expected_owner={key:meta[key] for key in ('i','plan','endpoint','operator','x','d','g','radius','potential_Nmm')}
            reductions.exact(i,'proposal source and actual matrix',dict(
                epoch=mm['owner']['epoch']==epoch,owner=mm['owner']['owner']==expected_owner,
                seed=mm['owner']['original_seed']==seed,source_order=mm['owner']['source_order']==32,
                shift_method=mm['owner']['shift_method']==core.DIRECTION,
                matrix_shape=ma['matrix'].shape==(652,652),matrix_raw=raw(ma['matrix'])==model['matrix_sha256'],
                same_g=np.array_equal(ma['g'],arr['g']) and raw(ma['g'])==meta['g'],
                same_delta=np.array_equal(ma['delta'],arr['delta']) and raw(ma['delta'])==model['delta'],
                binary64=all(b.dtype==np.float64 for b in (ma['matrix'],ma['g'],ma['delta'],arr['g'],arr['delta']))))
            v,g,H=arr['delta'],arr['g'],ma['matrix']
            nr=float(np.linalg.norm(v));sl=float(v@g);cv=float(v@(H@v))
            reductions.reduction(i,'||delta||_2',652,model['norm'],nr,nr)
            reductions.reduction(i,'delta.T @ g',652,model['slope_Nmm'],sl,float(abs(v)@abs(g)))
            if not math.isfinite(cv):
                check(model['curvature_Nmm'] is None,'Nonfinite model curvature was stored as finite')
                cv=None
            else:
                reductions.reduction(i,'delta.T @ H @ delta',652,model['curvature_Nmm'],cv,
                                     float(abs(v)@(abs(H)@abs(v))))
            repeated[i]=(nr,sl,cv)
            if i==48:
                check(choice is not None and meta['radius']==choice['selected_radius'] and
                      model['matrix_sha256']==choice['matrix'],
                      'First direction did not use its committed initial matrix and search radius')
                parent=bank.endpoint(root,initial,32)
            else:
                previous=bank.document(root+'/accepted_updates/'+str(i-1)+'.json')
                previous_source=json.loads(bank.relative(root,previous['source_record']))
                parent=bank.endpoint(root,previous_source,32)
            check(np.array_equal(parent['projected_total'],arr['g']) and
                  parent['actual']['x_sha256']==meta['x'] and parent['actual']['d_sha256']==meta['d'],
                  'Direction gradient is not its true positive32 current source')
            directions[i]=(meta,arr,model,parent)
        trial_names=sorted(name for name in bank.names if name.startswith(root+'/paired_trials/') and name.endswith('.json'))
        for name in trial_names:
            data=bank.document(name);owner=data['trial_owner'];i=owner['i'];alpha=owner['alpha']
            check(i in directions and data['schema']==core.SCHEMA+'/paired-trial' and
                  data['epoch']==epoch and data['point']==owner['trial'],'Different new paired trial')
            dm,da,model,parent=directions[i]
            trial_name=root+'/surface_search/'+str(i)+'/trial_'+float(alpha).hex()+'.npz'
            tm,ta=named_arrays(bank.get(trial_name))
            check(tm['i']==i and tm['plan']==q['physical_plan'][1] and tm['operator']==epoch['operator'] and
                  tm['parent']==dm['x'] and tm['travel']==dm['d'] and tm['delta']==raw(da['delta']) and
                  tm['alpha']==alpha and owner['parent']==[dm['x'],dm['d']] and
                  owner['trial']==[raw(ta['x']),raw(ta['d'])] and owner['delta']==raw(da['delta']),
                  'Different actual two-point trial arrays')
            parent_data=(initial if i==48 else json.loads(bank.relative(root,
                bank.document(root+'/accepted_updates/'+str(i-1)+'.json')['source_record'])))
            trial_audit.append(dict(source=bank.ref(name),audit=audit_field(bank,core,root,data,p,epoch,parent_data)))
            decision_name=root+'/surface_search/'+str(i)+'/decision_'+float(alpha).hex()+'.json'
            if decision_name not in bank.names:continue
            decision=bank.document(decision_name);observed=bank.endpoint(root,data,32)
            work=data['paired_totals']['32']['paired_work_Nmm'];slope=model['slope_Nmm']
            ok=bool(observed['actual']['proper_pose'] and observed['actual']['constraint_residual']<1.e-7 and
                    np.isfinite(observed['projected_total']).all() and work<=1.e-4*alpha*slope)
            quality=producer.module(core.QUALITY);policy=quality.policy()
            prediction=quality.scalar_model(alpha,slope,model['curvature_Nmm'],0.,work)
            radius,reason=(quality.quality_radius(policy,core.MODE,alpha,model['norm'],dm['radius'],prediction)
                           if ok else (None,None))
            # The archived slope, norm and curvature remain the inputs to the
            # exact decision, scalar prediction and radius comparisons below.
            nr,sl,cv=repeated[i]
            independent=quality.scalar_model(alpha,sl,cv,0.,work)
            replay_reason=(quality.quality_radius(policy,core.MODE,alpha,nr,dm['radius'],independent)[1]
                           if ok else None)
            reductions.exact(i,'paired decision '+float(alpha).hex(),dict(
                descent=sl<0 and slope<0,
                armijo=(work<=1.e-4*alpha*sl)==(work<=1.e-4*alpha*slope),
                prediction_class=prediction_branch(independent,policy)==prediction_branch(prediction,policy),
                radius_branch=reason==replay_reason,
                short_floor=(not ok or alpha>=.5 or
                    (2*alpha*nr<=policy['minimum_radius'])==
                    (2*alpha*model['norm']<=policy['minimum_radius'])),
                short_step_limit=(not ok or alpha>=.5 or
                    (dm['radius']*policy['shrink_factor']<=2*alpha*nr)==
                    (dm['radius']*policy['shrink_factor']<=2*alpha*model['norm']))))
            check(decision['epoch']==epoch and decision['accepted'] is ok and
                  decision['slope_Nmm']==slope and decision['paired_work_Nmm']==work and
                  decision['armijo_work_Nmm']==1.e-4*alpha*slope and
                  decision['parent_g']==raw(parent['projected_total']) and
                  decision['trial_g']==raw(observed['projected_total']) and
                  decision['parent']==owner['parent'] and decision['trial']==owner['trial'] and
                  decision['source_record']==[name[len(root)+1:],*bank.ref(name)[1:]] and
                  decision['model_prediction']==prediction and
                  decision['next_radius']==radius and decision['reason']==reason and
                  decision['radius_policy']==core.POLICY and decision['rounding_error_bound'] is None,
                  'Different original paired Armijo or measured-quality update')
            decision_audit.append(dict(source=bank.ref(decision_name),actual=decision))
        for name in sorted(bank.names):
            if not name.startswith(root+'/surface_search/') or '/length_after_' not in name or not name.endswith('.json'):
                continue
            row=bank.document(name);i=row['i'];alpha=row['alpha']
            dm,da,model,parent=directions[i]
            trial=json.loads(bank.relative(root,row['source_record']))
            observed=bank.endpoint(root,trial,32)
            slope=model['slope_Nmm'];work=trial['paired_totals']['32']['paired_work_Nmm']
            trial_g=observed['projected_total'];v=da['delta'];archived=row['curvature_estimates'][0]
            trial_dot=float(trial_g@v)
            estimate=(trial_dot-slope)/alpha
            if np.isfinite(estimate):
                reductions.reduction(i,'(trial_g.T @ delta - saved_slope)/alpha',652,archived,estimate,
                                     (float(abs(trial_g)@abs(v))+abs(slope))/alpha,alpha)
            else:check(archived is None,'Different nonfinite first curvature')
            # The second estimate has no local reduction. Check it exactly.
            curved=[archived if archived is not None else math.nan,2*(work-alpha*slope)/alpha**2]
            known=[b for b in curved if np.isfinite(b) and b>0]
            following=min(alpha/2,-slope/max(known)) if known else alpha/2
            sl=repeated[i][1]
            independent=[(trial_dot-sl)/alpha,2*(work-alpha*sl)/alpha**2]
            reductions.exact(i,'length feedback '+float(alpha).hex(),dict(
                same_positive_and_selected_curvature_and_cap=
                feedback_branch(independent,alpha,sl)==feedback_branch(curved,alpha,slope)))
            check(row['epoch']==epoch and row['parent']==[dm['x'],dm['d']] and
                  row['trial']==trial['point'] and row['delta']==raw(da['delta']) and
                  row['parent_g']==raw(parent['projected_total']) and
                  row['trial_g']==raw(observed['projected_total']) and
                  row['slope_Nmm']==slope and row['paired_work_Nmm']==work and
                  row['curvature_estimates']==[float(t) if np.isfinite(t) else None for t in curved] and
                  row['next_alpha']==(float(following) if np.isfinite(following) else None),
                  'Different original13-length paired curvature feedback')
            length_audit.append(dict(source=bank.ref(name),actual=row))
        for j,row in enumerate(history[48:]):
            i=48+j;dm,da,model,parent=directions[i]
            update=bank.document(root+'/accepted_updates/'+str(i)+'.json')
            source=bank.relative(root,update['source_record']);data=json.loads(source)
            observed=bank.endpoint(root,data,32)
            decision=bank.document(root+'/surface_search/'+str(i)+'/decision_'+float(row['alpha']).hex()+'.json')
            check(decision['accepted'] is True and row['i']==i and update['i']==i and
                  update['alpha']==row['alpha']==decision['alpha'] and
                  row['x']==observed['actual']['x_sha256'] and row['d']==observed['actual']['d_sha256'] and
                  row['residual']==observed['actual']['projected_inf'] and row['shift']==dm['shift'] and
                  update['next_radius']==decision['next_radius'],
                  'Accepted history is not a true accepted paired decision')
            pair_meta,pairs=named_arrays(bank.relative(root,update['total_pair']))
            s=row['alpha']*da['delta'];y=observed['projected_total']-parent['projected_total']
            physical_difference=observed['shell_gradient']-parent['shell_gradient']
            shell_y=W.T@physical_difference
            reductions.projection(i,W,physical_difference,Y[j],shell_y)
            reductions.reduction(i,'s.T @ y',652,update['new_total_curvature'],float(s@y),float(abs(s)@abs(y)))
            check(pairs['s'].shape==pairs['y'].shape==(652,) and
                  np.array_equal(pairs['s'],s) and np.array_equal(pairs['y'],y) and
                  np.array_equal(pairs['parent_g'],parent['projected_total']) and
                  np.array_equal(pairs['trial_g'],observed['projected_total']) and
                  np.array_equal(pairs['shell_s'],S[j]) and np.array_equal(S[j],s[:650]) and
                  np.array_equal(pairs['shell_y'],Y[j]) and raw(pairs['shell_y'])==raw(Y[j]) and
                  update['old_total_pairs_used']==0 and
                  pair_meta['owner']['source_order']==32,
                  'New TOTAL endpoints or SHELL update were mixed with a previous source')
            update_audit.append(dict(source=bank.ref(root+'/accepted_updates/'+str(i)+'.json'),actual=update))
            current=observed
        partial=[]
        for name in sorted(bank.names):
            if not name.startswith(root+'/paired_material_source/') or z.getinfo(name).is_dir():
                continue
            if name.endswith('/uniform_paired_tiles.npz'):
                m,vs=list_arrays(bank.get(name),('sums','gradient','peaks','work'))
                owner=m['owner'];done=m['next_tile'];total=owner['uniform_tiles']
                check(vs[0].shape==(3,) and vs[1].shape==(657,) and vs[2].shape==(3,2) and
                      vs[3].shape==(2,2) and type(done) is int and 0<done<=total==2218 and
                      vs[0][2]>0 and np.all(vs[2][:,0]<=vs[2][:,1]),
                      'Different retained partial paired uniform payload')
                kind='uniform'
            elif name.endswith('/material_rectangles.npz'):
                m,vs=list_arrays(bank.get(name),('energy','gradient','counters','work'))
                field=json.loads(m['field']);owner=field['paired_owner'];done=m['done'];total=m['total']
                check(vs[0].shape==(3,2) and vs[1].shape==(3,657) and vs[2].shape==(5,) and
                      vs[3].shape==(3,2,2) and type(done) is int and 0<done<=total==95 and
                      field['orders']==[16,32] and field['model']==owner['operator'],
                      'Different retained partial paired rectangle payload')
                kind='positive16_32'
            else:continue
            check(epoch is not None and owner['source_epoch']==epoch and owner['entry']==p['paired_helper'] and
                  owner['operator']==epoch['operator'] and
                  all(owner[key]==epoch['physical_frame'][key] for key in ('W','A','H0')) and
                  owner['H0'] is None and epoch['natural_reference'] is None,
                  'Different actual partial source owner')
            matches=[]
            for i,(dm,da,model,parent) in directions.items():
                if owner['parent']!=[dm['x'],dm['d']]:continue
                for trial_name in bank.names:
                    if not trial_name.startswith(root+'/surface_search/'+str(i)+'/trial_') or not trial_name.endswith('.npz'):
                        continue
                    tm,ta=named_arrays(bank.get(trial_name))
                    if owner['trial']==[raw(ta['x']),raw(ta['d'])] and tm['delta']==raw(da['delta']):
                        matches.append([i,tm['alpha'],bank.ref(trial_name)])
            check(len(matches)>=1,'Partial source has no actual new trial owner')
            partial.append(dict(source=bank.ref(name),kind=kind,done=done,total=total,
                                owner=owner,matching_original_trials=matches,payload=m['payload']))
        check(current is not None and [raw(current_x),raw(current_d)]==
              [current['actual']['x_sha256'],current['actual']['d_sha256']],
              'Different current accepted field')
        radius_commit_pending=False
        expected_radius=((choice['selected_radius'] if choice is not None else 1.e-8)
                         if n==0 else update_audit[-1]['actual']['next_radius'])
        if accepted_meta['radius']!=expected_radius:
            check(n==0 and choice is not None and 48 not in directions and
                  accepted_meta['radius']==choice['base_radius'],
                  'Different current radius or a direction preceding its initial-radius commit')
            radius_commit_pending=True
        radius_search=audit_radius_fallback(bank,core,root,epoch,directions,choice,decision_audit,length_audit)
        new_names=sorted(name for name in bank.names if
            (name.startswith(root+'/') or name.startswith(producer.INPUTS+'/') or name in old_names) and
            not z.getinfo(name).is_dir() and Path(name).suffix in ('.npz','.json','.jsonl'))
        unfinished_temporary_members=[bank.ref(name) for name in bank.names if name.startswith(root+'/') and
            not z.getinfo(name).is_dir() and name not in new_names]
        records=[bank.ref(name) for name in new_names]
        origin_ref=bank.ref(producer.ORIGIN)
        stop=bank.document(producer.STOP) if producer.STOP in bank.names else None
        final=bank.document(root+'/final_sources.json') if root+'/final_sources.json' in bank.names else None
        direction_rows=[dict(i=i,source=bank.ref(root+'/surface_search/'+str(i)+'/direction.npz'),
            original=dm,model=model) for i,(dm,da,model,parent) in directions.items()]
    inv=pages(core,a.out,'H080_657_saved_basis32_inventory',records,core.SCHEMA+'/inventory-page')
    direction_pages=pages(core,a.out,'H080_657_saved_basis32_directions',direction_rows,SCHEMA+'/direction-page')
    trial_pages=pages(core,a.out,'H080_657_saved_basis32_trials',trial_audit,SCHEMA+'/trial-page')
    decision_pages=pages(core,a.out,'H080_657_saved_basis32_decisions',decision_audit,SCHEMA+'/decision-page')
    update_pages=pages(core,a.out,'H080_657_saved_basis32_accepted',update_audit,SCHEMA+'/accepted-page')
    partial_pages=pages(core,a.out,'H080_657_saved_basis32_material_progress',partial,SCHEMA+'/material-progress-page')
    length_pages=pages(core,a.out,'H080_657_saved_basis32_length_feedback',length_audit,SCHEMA+'/length-page')
    radius_rejection_pages=pages(core,a.out,'H080_657_saved_basis32_unmeasured_rejections',
        radius_search['unmeasured_rejections'],SCHEMA+'/unmeasured-rejection-page')
    radius_segment_pages=pages(core,a.out,'H080_657_saved_basis32_search_segments',
        radius_search['segments'],SCHEMA+'/search-segment-page')
    arithmetic=pages(core,a.out,'H080_657_saved_basis32_readback_arithmetic',reductions.rows,
                     SCHEMA+'/readback-arithmetic')
    received=dict(schema=SCHEMA,entry=actual(),request=request,producer=p['entry'],physical_plan=q['physical_plan'],
        recomputed_reductions=dict(pages=arithmetic,
            rule='8*(n+2)*eps64*absolute_scale + 4*max(ulp(saved),ulp(recomputed)) as in audit_initial_radius',
            scope='Only independent recomputation of reductions; identical signs and same decisions required',
            decisions_use_exact_archived_scalars=True,scientific_gates_unchanged=True,
            strict_rounding_error_bound=None),
        physical_job=q['physical_job'],execution=execution,archive=arc,actual_official_job=executed,
        original_members_unchanged=True,original_member_count=740,retained_inventory_sha256=p['retained_inventory_sha256'],
        natural_reference=None,original_W_retained=True,actual_physical_inputs=physical_audit,
        initial_contact_replays=initial_audit,old_A_H0_not_fabricated=True,
        inherited_accepted_count=48,accepted_count=len(history),new_accepted_count=n,
        literal_prior_accepted_prefix_verified=True,prior_readback=p['received'],
        old_pending_i48_retired_without_relabelling=True,
        current=current['actual'],current_point=[raw(current_x),raw(current_d)],
        radius=accepted_meta['radius'],primary_source='g5t512_rect32',adjacent_source='g5t512_rect16',
        historical_initial_radius=1.e-8,initial_radius_policy=core.INITIAL_RADIUS_POLICY,
        initial_search_scale=radius_audit,initial_radius_commit_pending=radius_commit_pending,
        initial_radius_fallback=radius_search['fallback'],
        unmeasured_rejection_pages=radius_rejection_pages,search_segment_pages=radius_segment_pages,
        model_role='Original coupled proposal with explicit donated rect8 shell seed and new32 shell updates; not an exact current Hessian',
        seed=seed,new_total_history_count=n,old_total_pairs_used=0,
        paired_work_accumulator_second_row='Neumaier compensation',strict_rounding_error_bound=None,
        original_scientific_thresholds=dict(stationarity=2e-5,adjacent_relative_change=.02),
        direction_pages=direction_pages,trial_pages=trial_pages,decision_pages=decision_pages,
        accepted_pages=update_pages,material_progress_pages=partial_pages,length_pages=length_pages,
        inventory_pages=inv,unfinished_temporary_members=unfinished_temporary_members,stop=stop,final_sources=final,
        read_complete=True,new_material_integrations=0,new_equilibria=0)
    core.save(a.out/OUT,received)
    receipt=dict(schema=core.SCHEMA+'/restore',entry=p['entry'],plan=q['physical_plan'],
        archive=arc,execution_binding=binding,origin=origin_ref,initial_point=p['current_point'],
        original_members_unchanged=True,retained_inventory_sha256=p['retained_inventory_sha256'],
        members=len(records),inventory_sha256=sha256(core.encoded(records)).hexdigest(),inventory_pages=inv,
        current_point=[raw(current_x),raw(current_d)],accepted_count=len(history),radius=accepted_meta['radius'],
        readback=core.ref(a.out/OUT,a.out),new_source_order=32,natural_reference=None,
        original_W_retained=True,all_physical_input_identities_verified=True,
        exported_capture_members=physical_audit['exported_capture_members'],
        external_capture_members=physical_audit['external_capture_members'],
        external_geometry_archive=p['geometry_original'],capture_storage_policy=producer.CAPTURE_STORAGE,
        large_capture_bodies_in_current_archive=False)
    core.save(a.out/RESTORE,receipt)
    return received


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as error:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        failure=dict(entry=actual(),request_sha256=args.plan_sha256,
            error_type=type(error).__name__,message=str(error)[:1200] if isinstance(error,(ValueError,KeyError)) else None,
            locations=[[Path(frame.filename).name,frame.lineno,frame.name]
                for frame in traceback.extract_tb(error.__traceback__)[-12:]],
            read_complete=False,new_equilibria=0,new_material_integrations=0)
        (args.out/'H080_sync657_stored_reduction_readback_stop.json').write_text(
            json.dumps(failure,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')
        raise
