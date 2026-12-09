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
import contact_H080_sync657_from_48_steps_with_positive32_paired_work_and_coupled_directions_4f20805d as producer

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-sync657-positive32-paired-coupled-readback-v1'
OUT='actual_H080_sync657_positive32_paired_coupled_epoch.json'
RESTORE='restore_H080_sync657_positive32_paired_coupled_epoch.json'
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


def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=json.loads(signed(request));core=producer.module(producer.CORE)
    p=json.loads(signed(q['physical_plan']))
    check(q['schema']==SCHEMA and q['entry']==actual() and q['producer']==producer.actual() and
          p['schema']==core.SCHEMA and p['entry']==q['producer'] and
          p['core']==producer.CORE and q['transport']==TRANSPORT,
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
              mark['primary_order']==32 and mark['initial_radius']==1.e-8,
              'Different real new-source origin')
        old_names=sorted(name for name in bank.names if name.startswith('middle_membrane_657/') and
            not z.getinfo(name).is_dir() and name!='middle_membrane_657/surface_source_trials.jsonl')
        old_records=[bank.ref(name) for name in old_names]
        check(len(old_records)==old_restore['work_members']==740 and
              sha256(core.encoded(old_records)).hexdigest()==p['retained_inventory_sha256']==old_restore['inventory_sha256'],
              'Changed original740 accepted, pending or source members')
        root=core.FOLDER
        initial=bank.document(root+'/initial_positive_sources.json')
        initial['point']=p['current_point']
        completed=json.loads(signed(p['completed_actual']))
        check(initial['completed_observation']==p['completed_actual'] and initial['new_material_integrations']==0 and
              initial['uniform_source']==old['current_sources']['g5t512']['uniform'] and
              initial['original_row0_source']==old['current_sources']['g5t512']['rectangles'],
              'Different reused initial material work')
        for n in ('16','32'):
            row=initial['orders'][n];original=completed['positive_sources']['orders'][n]
            check(all(row[k]==v for k,v in original.items()),'Changed actual completed initial positive source')
            bank.endpoint(root,initial,n)
        retire=bank.document(root+'/retired_rect8_pending_i48.json')
        check(retire['old_archive']==old_restore['archive'] and retire['old_current_point']==p['current_point'] and
              retire['accepted_count']==48 and retire['immutable_members']==740 and
              retire['old_pending_integration_not_relabelled'] is True and
              retire['old_decisions_not_revised'] is True and retire['fresh_total_history_count']==0 and
              retire['initial_radius']==1.e-8,'Different explicit old-source retirement')
        frame=bank.document(root+'/unchanged_frame.json')
        fm,fa=named_arrays(bank.relative(root,frame['source']))
        W,A=fa['W'],fa['A']
        check(W.shape==(657,650) and A.shape==(7,657) and
              raw(W)==old['registered_geometry_and_frame']['frame']['W'] and
              raw(A)==old['registered_geometry_and_frame']['frame']['A'] and
              frame['original']==old['registered_geometry_and_frame'],
              'Changed retained physical coordinates or allowed projection')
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
        epoch=None;directions={};trial_audit=[];decision_audit=[];update_audit=[];length_audit=[]
        dir_names=sorted((name for name in bank.names if name.startswith(root+'/surface_search/') and
                         name.endswith('/direction.npz')),key=lambda name:int(Path(name).parent.name))
        for name in dir_names:
            meta,arr=named_arrays(bank.get(name));i=int(Path(name).parent.name)
            check(48<=i<=48+n and meta['i']==i and meta['plan']==q['physical_plan'][1] and
                  meta['endpoint']==p['completed_actual_member'][2] and
                  meta['operator']==old['registered_geometry_and_frame']['operator'] and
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
            check(mm['owner']['epoch']==epoch and mm['owner']['owner']==expected_owner and
                  mm['owner']['original_seed']==seed and mm['owner']['source_order']==32 and
                  mm['owner']['shift_method']==core.DIRECTION and
                  ma['matrix'].shape==(652,652) and raw(ma['matrix'])==model['matrix_sha256'] and
                  np.array_equal(ma['g'],arr['g']) and np.array_equal(ma['delta'],arr['delta']) and
                  model['norm']==float(np.linalg.norm(arr['delta'])) and
                  model['slope_Nmm']==float(arr['delta']@arr['g']) and
                  model['curvature_Nmm']==(float(arr['delta']@(ma['matrix']@arr['delta']))
                    if np.isfinite(float(arr['delta']@(ma['matrix']@arr['delta']))) else None),
                  'Different actual complete proposal inputs or original scalar model')
            if i==48:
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
            work=data['paired_totals']['32']['paired_work_Nmm'];slope=float(da['delta']@da['g'])
            ok=bool(observed['actual']['proper_pose'] and observed['actual']['constraint_residual']<1.e-7 and
                    np.isfinite(observed['projected_total']).all() and work<=1.e-4*alpha*slope)
            quality=producer.module(core.QUALITY);policy=quality.policy()
            prediction=quality.scalar_model(alpha,slope,model['curvature_Nmm'],0.,work)
            radius,reason=(quality.quality_radius(policy,core.MODE,alpha,model['norm'],dm['radius'],prediction)
                           if ok else (None,None))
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
            slope=float(da['delta']@da['g']);work=trial['paired_totals']['32']['paired_work_Nmm']
            curved=[(float(observed['projected_total']@da['delta'])-slope)/alpha,
                    2*(work-alpha*slope)/alpha**2]
            known=[b for b in curved if np.isfinite(b) and b>0]
            following=min(alpha/2,-slope/max(known)) if known else alpha/2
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
            shell_y=W.T@(observed['shell_gradient']-parent['shell_gradient'])
            check(pairs['s'].shape==pairs['y'].shape==(652,) and
                  np.array_equal(pairs['s'],s) and np.array_equal(pairs['y'],y) and
                  np.array_equal(pairs['parent_g'],parent['projected_total']) and
                  np.array_equal(pairs['trial_g'],observed['projected_total']) and
                  np.array_equal(pairs['shell_s'],S[j]) and np.array_equal(S[j],s[:650]) and
                  np.array_equal(pairs['shell_y'],Y[j]) and np.array_equal(Y[j],shell_y) and
                  update['new_total_curvature']==float(s@y) and update['old_total_pairs_used']==0 and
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
                  all(owner[key]==epoch['unchanged_frame'][key] for key in ('W','A','H0')),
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
        expected_radius=(1.e-8 if n==0 else update_audit[-1]['actual']['next_radius'])
        check(accepted_meta['radius']==expected_radius,'Different current radius')
        new_names=sorted(name for name in bank.names if name.startswith(root+'/') and
            not z.getinfo(name).is_dir() and Path(name).suffix in ('.npz','.json','.jsonl'))
        unfinished_temporary_members=[bank.ref(name) for name in bank.names if name.startswith(root+'/') and
            not z.getinfo(name).is_dir() and name not in new_names]
        records=[bank.ref(name) for name in new_names]
        origin_ref=bank.ref(producer.ORIGIN)
        stop=bank.document(producer.STOP) if producer.STOP in bank.names else None
        final=bank.document(root+'/final_sources.json') if root+'/final_sources.json' in bank.names else None
        direction_rows=[dict(i=i,source=bank.ref(root+'/surface_search/'+str(i)+'/direction.npz'),
            original=dm,model=model) for i,(dm,da,model,parent) in directions.items()]
    inv=pages(core,a.out,'H080_657_positive32_inventory',records,core.SCHEMA+'/inventory-page')
    direction_pages=pages(core,a.out,'H080_657_positive32_directions',direction_rows,SCHEMA+'/direction-page')
    trial_pages=pages(core,a.out,'H080_657_positive32_trials',trial_audit,SCHEMA+'/trial-page')
    decision_pages=pages(core,a.out,'H080_657_positive32_decisions',decision_audit,SCHEMA+'/decision-page')
    update_pages=pages(core,a.out,'H080_657_positive32_accepted',update_audit,SCHEMA+'/accepted-page')
    partial_pages=pages(core,a.out,'H080_657_positive32_material_progress',partial,SCHEMA+'/material-progress-page')
    length_pages=pages(core,a.out,'H080_657_positive32_length_feedback',length_audit,SCHEMA+'/length-page')
    received=dict(schema=SCHEMA,entry=actual(),request=request,producer=p['entry'],physical_plan=q['physical_plan'],
        physical_job=q['physical_job'],execution=execution,archive=arc,actual_official_job=executed,
        original_members_unchanged=True,original_member_count=740,retained_inventory_sha256=p['retained_inventory_sha256'],
        inherited_accepted_count=48,accepted_count=len(history),new_accepted_count=n,
        literal_prior_accepted_prefix_verified=True,prior_readback=p['received'],
        old_pending_i48_retired_without_relabelling=True,
        current=current['actual'],current_point=[raw(current_x),raw(current_d)],
        radius=accepted_meta['radius'],primary_source='g5t512_rect32',adjacent_source='g5t512_rect16',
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
        readback=core.ref(a.out/OUT,a.out),new_source_order=32)
    core.save(a.out/RESTORE,receipt)
    return received


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
