"""Read the actual return-105 TOTAL-proposal producer and original material evidence.

The prior quality records and every physical decision retain their original
readers. New model records identify actual TOTAL endpoint arrays and the scalar
inverse seed. No source evaluations, equilibrium solves or Hessian probes run.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
from pathlib import Path
import re
import traceback

import read_H040_return105_actual_quality_epoch_and_original_material_sources_4f20805d as previous
import contact_H040_return105_resume_recent_total_gradients_with_the_unique_direction_record_4f20805d as worker

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-return105-recent-total-producer-material-readback-v1'
PREVIOUS=['scripts/read_H040_return105_actual_quality_epoch_and_original_material_sources_4f20805d.py',
          '6dbfd214867e127c0226489c44c4ddb1e7f307a19a46f1cc815b2b180d055fac']
WORKER=['scripts/contact_H040_return105_resume_recent_total_gradients_with_the_unique_direction_record_4f20805d.py','bc996027687b5737a867a1059a10b4f8f6dafce0dd4f6bd92dca2e5d53dd030d']
OUTER_AUDIT='H040_return105_actual_total_gradient_producer_and_records.json'
core,strict,original,physical=previous.core,previous.strict,previous.original,previous.physical
check=strict.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),strict.digest(HERE)]


class Producer(previous.Producer):
    def __init__(self,p,request):
        self.p,self.request=p,request
        check(Path(previous.__file__).resolve()==strict.fixed(PREVIOUS) and
              Path(worker.__file__).resolve()==strict.fixed(WORKER),
              'Different original quality reader or actual total producer')
        self.worker=worker
        self.context=worker.settings(p['producer_plan'])
        c=self.context
        self.q,self.parent,self.epoch=c['q'],c['parent'],c['quality_epoch']
        self.proposal,self.helper=c['helper'],c['quality']
        self.proposal_epoch=c['epoch']
        self.job_ref,self.job=worker.actual_job(p['producer_plan'])
        self.inner=worker.inner_request(c);self.legacy_ref=worker.LEGACY
        self.native=worker.imported(worker.NATIVE);self.native_contract=self.native.cycle_contract()
        check(p['producer']==WORKER==self.q['entry'] and p['producer_job']==self.job_ref and
              [p['previous_measured_run']['path'],p['previous_measured_run']['sha256']]==self.q['received'],
              'Different actual total producer, job or signed predecessor')
        arc=p['archive']
        check((arc['run_id'],arc['job_id'],arc['source_commit'])==(p['run_id'],p['job_id'],p['source_commit']),
              'Different actual total-proposal execution')
        match=re.fullmatch('q151-extension-'+str(arc['run_id'])+r'-([1-9][0-9]*)-'+re.escape(self.job['name']),
                           arc['archive_name'])
        check(match is not None,'Different actual total-proposal archive')
        self.attempt=int(match.group(1))
        old_root=worker.signed(c['base']['root_received'])
        self.old_directions={r['i'] for r in old_root['directions']}
        self.before_total={r['i'] for r in c['root']['directions']}
        self.report=dict(schema=SCHEMA,entry=entry(),request=request,archive=arc,physical_worker=WORKER,
            physical_request=p['producer_plan'],physical_job=p['producer_job'],
            original_inner_worker=self.legacy_ref,actual_inner_request=self.inner,
            received=self.q['received'],root_received=self.q['root_received'],
            epoch=self.epoch,proposal_epoch=self.proposal_epoch,
            original_quality_worker=worker.QUALITY,original_quality_readback=self.q['quality_readback'],
            actual_outer_marker=None,retained_quality_origin=None,restored_receipt=None,actual_outer_stop=None,
            native_access=worker.NATIVE,native_cycle_delivery=None,
            quality_directions=[],quality_trials=[],quality_records_verified=False,
            total_direction_records=[],total_trial_records=[],total_model_checks=[],
            total_model_members=[],uncommitted_total_models=[],incomplete_total_direction_records=[],
            total_records_verified=False,source_integrations_performed=0,equilibrium_solves_performed=0,
            unshifted_matrix_reconstructed=False,runtime_norm_reproduced=False,
            proposal_bitwise_replayed=False,stored_shell_y_relabelled_as_total=False)

    def opened(self,z,result):
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate actual total-proposal archive member')
        if worker.STOP in names:
            stop,ref=self.doc(z,worker.STOP)
            self.report['actual_outer_stop']=dict(source=ref,record=stop)
        if self.native.DELIVERY in names:
            d,ref=self.doc(z,self.native.DELIVERY);p=self.native_contract
            check(d['schema']==self.native.SCHEMA and d['entry']==worker.NATIVE and d['request']==self.native.REQUEST and
                  all(d[k]==p[k] for k in ('source_registration','source_reader','actual_consumer','native_source',
                      'original_manifest','immutable_member')) and
                  d['original_output_spec']==dict(bytes=p['immutable_member']['bytes'],sha256=p['immutable_member']['sha256']) and
                  type(d['archive_access_count']) is int and d['archive_access_count']>0 and
                  type(d['member_read_count']) is int and d['member_read_count']>=0 and
                  d['delivered_members']==(['cycle.json'] if d['member_read_count'] else []) and
                  d['old_zip_recovered'] is False and d['old_zip_hash_verified'] is False and
                  d['independent_captured_frame_anchor_bypassed'] is False and
                  d['new_integrations_in_transport']==d['new_equilibria_in_transport']==0 and
                  d['read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit') and
                  d['manifest_read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit'),
                  'Different actual original native-cycle delivery')
            self.report['native_cycle_delivery']=dict(source=ref,record=d,member_supplied=d['member_read_count']>0,
                                                      original_zip_recovered=False)
        inherited,iref=self.doc(z,worker.original.ORIGIN)
        expected=self.context['ancestry']['actual_outer_marker']
        check(iref==expected['source'] and inherited==expected['record'] and inherited['epoch']==self.epoch,
              'Different retained original quality ancestor')
        self.report['retained_quality_origin']=dict(source=iref,record=inherited,role='original ancestor only')
        mark,mref=self.doc(z,worker.ORIGIN)
        execution=dict(run_id=self.p['run_id'],source_commit=self.p['source_commit'],attempt=self.attempt,
                       case=self.job['name'])
        check(mark==worker.expected_marker(self.p['producer_plan'],self.context,self.job_ref,self.job,execution),
              'Different actual TOTAL-proposal origin')
        self.report['actual_outer_marker']=dict(source=mref,record=mark)
        if worker.RESTORED in names:
            restored,rref=self.doc(z,worker.RESTORED);current=self.parent['current']
            check(restored['archive']==self.q['archive'] and restored['received']==self.q['received'] and
                  restored['epoch']==self.proposal_epoch and restored['original_quality_epoch']==self.epoch and
                  restored['accepted_state_copied_exactly'] is True and restored['retained_models_copied_exactly'] is True and
                  restored['accepted_count']==len(self.parent['accepted_steps']) and
                  restored['state_member']==current['accepted_state_member'] and
                  restored['source_field']==[current['x'],current['d']] and
                  restored['radius']==current['accepted_state_member']['radius'] and
                  restored['previous_readback']==self.q['previous_readback'],
                  'Different actual accepted-field and proposal restoration')
            self.report['restored_receipt']=dict(source=rref,record=restored)
        result['actual_quality_producer']=dict(marker=self.report['actual_outer_marker'],
            restored=self.report['restored_receipt'],outer_worker=WORKER,inner_worker=self.legacy_ref,
            retained_quality_origin=self.report['retained_quality_origin'])

    def read_model(self,z,name):
        data,ref=physical.blob(z,name);np=physical.np
        check(Path(name).name==self.proposal.MODEL+ref['sha256']+'.npz','Different content-addressed model name')
        with np.load(BytesIO(data),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item());a={k:f[k].copy() for k in f.files if k!='metadata'}
        k=m['algorithm']['selected_pairs']
        check(set(a)=={'gradient','steps','total_differences','unscaled','delta'} and
              m['schema']==self.proposal.SCHEMA+'/model' and m['epoch']==self.proposal_epoch and
              type(k) is int and 1<=k<=4 and
              m['payload']=={key:physical.raw(v) for key,v in a.items()} and
              a['gradient'].shape==a['unscaled'].shape==a['delta'].shape==(650,) and
              a['steps'].shape==a['total_differences'].shape==(k,650) and all(np.isfinite(v).all() for v in a.values()),
              'Different actual total model payload')
        return m,a,ref

    def verify_model(self,z,i,m,v,ref,model,arrays,history,accepted_steps):
        np,raw=physical.np,physical.raw;alg=model['algorithm'];p=model['parent']
        owner={key:m[key] for key in ('i','x','d','gradient','radius','operator','W','A','H0')}
        check(p==owner and m['mode']==self.proposal.MODE and m['shift']==0. and
              m['total_gradient_model']==ref and alg['method']==self.proposal.MODE and
              alg['outcome']=='recent total-gradient direction' and alg['stored_shell_secant_y_used'] is False and
              alg['legacy_matrix_used'] is False and alg['new_material_integrations']==0 and
              alg['inverse_seed']=='positive scalar identity' and
              raw(arrays['gradient'])==m['gradient']==alg['gradient'] and
              raw(arrays['delta'])==m['delta']==alg['delta'] and
              raw(arrays['unscaled'])==alg['unscaled_direction'] and
              raw(arrays['steps'])==alg['steps'] and raw(arrays['total_differences'])==alg['total_differences'],
              'Different actual total proposal and original direction')
        check(math.isfinite(alg['gamma']) and alg['gamma']>0 and
              math.isfinite(alg['scale']) and 0<alg['scale']<=1 and
              math.isfinite(alg['unscaled_norm']) and alg['unscaled_norm']>0 and
              alg['scale']==min(1.,m['radius']/alg['unscaled_norm']) and alg['radius']==m['radius'] and
              np.array_equal(arrays['delta'],alg['scale']*arrays['unscaled']) and
              math.isfinite(alg['actual_slope_Nmm']) and alg['actual_slope_Nmm']<0 and
              math.isfinite(alg['unscaled_slope_Nmm']) and alg['unscaled_slope_Nmm']<0 and
              math.isfinite(alg['selected_norm']) and alg['selected_norm']>0 and
              alg['curvature_Nmm']==-alg['scale']*alg['actual_slope_Nmm']>0 and
              alg['curvature_definition']=='-scale * actual_slope_Nmm',
              'Different scalar inverse seed, radius scaling or model curvature')
        checks=alg['pair_checks'];chosen=[r for r in checks if r['selected']]
        check(len(checks)<=4 and len(chosen)==alg['selected_pairs'] and
              [r['source'] for r in chosen]==alg['selected_sources'],
              'Different recorded recent positive-pair selection')
        seen=[]
        for index,row in enumerate(chosen):
            s=arrays['steps'][index];y=arrays['total_differences'][index];source=row['source'];j=source['i']
            check(max(0,i-4)<=j<i and j not in seen and j<len(history) and
                  all(math.isfinite(row[k]) for k in ('s_norm','total_y_norm','s_total_y','total_y_squared','selection_bound')) and
                  row['s_norm']>0 and row['total_y_norm']>0 and row['total_y_squared']>0 and
                  row['selection_bound']==1.e-9*row['s_norm']*row['total_y_norm'] and
                  row['s_total_y']>row['selection_bound'],
                  'Different original positive-curvature filter or history window')
            seen.append(j)
            pm,pv,pref=physical.bank(z,physical.HISTORY+str(j)+'/direction.npz',
                                     dict(x=(657,),d=(2,),gradient=(650,),delta=(650,)))
            check(source['parent']==pref and source['alpha']==history[j]['alpha'] and
                  source['accepted_x']==history[j]['x'] and source['d']==history[j]['d'] and
                  raw(s)==raw(accepted_steps[j])==raw(source['alpha']*pv['delta'])==source['step'] and
                  raw(pv['gradient'])==source['parent_gradient'],
                  'Different actual accepted step or total parent endpoint')
            if j+1==i:
                following=v['gradient']
                expected=dict(current_direction=True,i=i,x=m['x'],d=m['d'],gradient=raw(following))
                check(source['following']==expected and history[j]['x']==m['x'],'Different current total endpoint')
            else:
                nm,nv,nref=physical.bank(z,physical.HISTORY+str(j+1)+'/direction.npz',
                                         dict(x=(657,),d=(2,),gradient=(650,),delta=(650,)))
                following=nv['gradient']
                check(source['following']==dict(current_direction=False,source=nref) and
                      nm['x']==history[j]['x'],'Different saved total endpoint')
            check(raw(following)==source['following_gradient'] and
                  raw(y)==raw(following-pv['gradient'])==source['total_difference'],
                  'A stored shell difference was substituted for a true TOTAL difference')
        check(seen==sorted(seen) and alg['gamma']==chosen[-1]['s_total_y']/chosen[-1]['total_y_squared'],
              'Different chronological inverse update or scalar seed')
        return dict(i=i,model=ref,selected_pairs=len(chosen),selected_sources=alg['selected_sources'],
                    gamma=alg['gamma'],scale=alg['scale'],curvature_Nmm=alg['curvature_Nmm'],
                    actual_slope_Nmm=alg['actual_slope_Nmm'],inputs_and_recorded_scalars_verified=True,
                    two_loop_bitwise_replayed=False,legacy_matrix_used=False)

    def records(self,z,marker,result):
        # The original class checks all pre-existing and fallback quality files.
        previous.Producer.records(self,z,marker,result)
        names=set(z.namelist());np=physical.np;raw=physical.raw
        history=result['persisted']['actual_updates']
        data=z.read('accepted_material_field.npz')
        with np.load(BytesIO(data),allow_pickle=False) as f:
            am=json.loads(f['metadata'].item())
            accepted=[f[k].copy() for k in ('x','d','secant_s','secant_y')]
        check(am['payload']==[raw(v) for v in accepted] and accepted[2].shape==(len(history),650),
              'Different accepted shell-step payload used only for true coordinate steps')
        models={}
        for name in sorted(n for n in names if n.startswith(physical.HISTORY) and
                           Path(n).name.startswith(self.proposal.MODEL)):
            it=int(Path(name).parts[-2])
            check(name.startswith(physical.HISTORY+str(it)+'/') and it not in self.before_total and
                  0<=it<=len(history),'A total model was attached to a retained original direction')
            m,a,ref=self.read_model(z,name)
            check(m['parent']['i']==it,'Different actual model index')
            models[name]=(m,a,ref);self.report['total_model_members'].append(ref)
        before=self.parent.get('actual_total_gradient_producer',{}).get('model_members',[])
        table={r['member']:r for r in self.report['total_model_members']}
        check(all(table.get(r['member'])==r for r in before),'A retained committed or uncommitted model changed')
        qualities={};used=set();seen=set()
        for name in sorted(n for n in names if n.startswith(physical.HISTORY) and n.endswith('/direction.npz')):
            i=int(Path(name).parts[-2]);m,v,dref=physical.bank(z,name,dict(x=(657,),d=(2,),gradient=(650,),delta=(650,)))
            if m['mode']!=self.proposal.MODE:continue
            check(i not in self.before_total and physical.HISTORY+str(i)+'/quality_direction.json' not in names,
                  'A retained direction or old model was relabelled as a new total proposal')
            ref=m['total_gradient_model'];model,arrays,mref=models[ref['member']]
            check(ref==mref,'Different true model reference in direction metadata')
            audited=self.verify_model(z,i,m,v,ref,model,arrays,history,accepted[2])
            self.report['total_model_checks'].append(audited);used.add(ref['member'])
            alg=model['algorithm'];owner={k:m[k] for k in
                ('i','x','d','gradient','energy_Nmm','radius','operator','W','A','H0','delta','mode')}
            expected=dict(schema=self.proposal.SCHEMA+'/direction',epoch=self.proposal_epoch,owner=owner,
                direction_member=dref,model_member=ref,curvature_Nmm=alg['curvature_Nmm'],
                curvature_definition=alg['curvature_definition'],curvature_origin=alg['curvature_origin'],
                gamma=alg['gamma'],scale=alg['scale'],selected_norm=alg['selected_norm'],generated_shift=0.,
                new_material_integrations=0)
            qname=physical.HISTORY+str(i)+'/'+self.proposal.DIRECTION
            if qname not in names:
                check(i==len(history) and not any(n.startswith(physical.HISTORY+str(i)+'/decision_') or
                      n.startswith(physical.HISTORY+str(i)+'/'+self.proposal.TRIAL) for n in names),
                      'An accepted total direction lacks its actual quality record')
                self.report['incomplete_total_direction_records'].append(dict(i=i,direction=dref,model=ref,
                    status='direction saved; quality record not yet committed'))
                continue
            q,qref=self.doc(z,qname)
            check(q==expected,'Different inverse-model directional curvature record')
            qualities[i]=(q,qref);seen.add(qname)
            self.report['total_direction_records'].append(dict(i=i,source=qref,direction=dref,model=ref,
                curvature_Nmm=q['curvature_Nmm'],gamma=q['gamma'],scale=q['scale'],owner=owner))
        for name in sorted(n for n in names if n.startswith(physical.HISTORY) and
                           Path(n).name.startswith(self.proposal.TRIAL)):
            i=int(Path(name).parts[-2]);t,tref=self.doc(z,name)
            check(i in qualities and name==physical.HISTORY+str(i)+'/'+self.proposal.TRIAL+float(t['alpha']).hex()+'.json',
                  'Total quality trial has no matching actual direction')
            q,qref=qualities[i];owner=q['owner'];alpha=t['alpha']
            dec,dref=self.doc(z,physical.HISTORY+str(i)+'/decision_'+float(alpha).hex()+'.json')
            check(t['schema']==self.proposal.SCHEMA+'/trial' and t['epoch']==self.proposal_epoch and
                  (t['i'],t['parent_x'],t['parent_d'],t['delta'])==(i,owner['x'],owner['d'],owner['delta']) and
                  (t['trial_x'],t['trial_d'],alpha)==(dec['x'],dec['d'],dec['alpha']) and
                  t['total_direction_sha256']==qref['sha256'] and t['curvature_Nmm']==q['curvature_Nmm'] and
                  t['parent_energy_Nmm']==dec['parent_Nmm'] and t['trial_energy_Nmm']==dec['measured_Nmm'] and
                  type(t['original_accepted']) is bool and t['original_accepted']==dec['accepted'] and
                  math.isfinite(t['actual_slope_Nmm']) and dec['armijo_work_Nmm']==1.e-4*alpha*t['actual_slope_Nmm'] and
                  t['radius_before']==owner['radius'] and t['new_material_integrations']==0,
                  'Different original total-proposal Armijo decision')
            model=self.helper.scalar_model(alpha,t['actual_slope_Nmm'],t['curvature_Nmm'],
                                           t['parent_energy_Nmm'],t['trial_energy_Nmm'])
            check(t['model']==model,'Different recorded inverse-model quality arithmetic')
            committed=i<len(history) and (history[i]['x'],history[i]['d'],history[i]['alpha'])==(
                t['trial_x'],t['trial_d'],alpha)
            if committed:check(t['original_accepted'] is True and t['radius_after'] is not None,
                               'Committed total-proposal step lacks its radius update')
            if not t['original_accepted']:check(t['radius_after'] is None,'Rejected trial changed the radius')
            if t['radius_after'] is not None:
                check(t['original_accepted'] is True and math.isfinite(t['radius_update_norm']) and
                      t['radius_update_norm']>=0 and t['radius_update_mode']==self.proposal.MODE,
                      'Different actual protected mode or norm')
                value,reason=self.proposal.protected_radius(self.helper,self.helper.policy(),t['radius_update_mode'],
                    alpha,t['radius_update_norm'],t['radius_before'],model)
                check((t['radius_after'],t['radius_reason'])==(value,reason),'Different protected quality radius')
                if committed and i==len(history)-1:
                    check(t['radius_after']==result['persisted']['accepted_state_member']['radius'],
                          'Different current accepted radius')
            else:
                check(t['radius_update_norm'] is None and t['radius_update_mode'] is None,
                      'Pending radius record claims completed inputs')
            seen.add(name)
            self.report['total_trial_records'].append(dict(i=i,alpha=alpha,source=tref,decision=dref,
                original_accepted=t['original_accepted'],committed_in_history=committed,model=model,
                radius_before=t['radius_before'],radius_after=t['radius_after'],radius_reason=t['radius_reason']))
        actual={n for n in names if n.startswith(physical.HISTORY) and
                (Path(n).name==self.proposal.DIRECTION or Path(n).name.startswith(self.proposal.TRIAL))}
        check(seen==actual,'Unmatched total-gradient quality metadata')
        self.report['uncommitted_total_models']=[r for r in self.report['total_model_members'] if r['member'] not in used]
        self.report['total_records_verified']=True

    def summary(self,ref):
        stop=self.report['actual_outer_stop']
        return dict(source=ref,worker=WORKER,request=self.p['producer_plan'],job=self.p['producer_job'],
            original_quality_worker=worker.QUALITY,original_quality_readback=self.q['quality_readback'],
            records_verified=self.report['total_records_verified'],model_members=self.report['total_model_members'],
            uncommitted_models=self.report['uncommitted_total_models'],
            incomplete_direction_records=self.report['incomplete_total_direction_records'],
            outer_stop=None if stop is None else dict(source=stop['source'],type=stop['record'].get('type'),
                error=stop['record'].get('error')),
            proposal_bitwise_replayed=False,stored_shell_secant_y_used_as_total=False)


def run(a):
    helper=worker.imported(worker.HELPER)
    body=inspect.getsource(previous.run)
    replacements=[
      ("prior = json.loads(prior_path.read_bytes())",
       "prior = proposal_helper.expand_receipt([prior_ref['path'],prior_ref['sha256']])"),
      ('[("registered = physical_reader.signed(p[\'producer_plan\'])", "registered = quality_inner")],\n        dict(quality_inner=producer.inner,baseline_from_receipt=core.baseline_from_receipt))',
       '[("registered = physical_reader.signed(p[\'producer_plan\'])", "registered = quality_inner"),\n'
       '         ("prior = physical_reader.signed([source[\'path\'], source[\'sha256\']])", "prior = expand_previous([source[\'path\'], source[\'sha256\']])"),\n'
       '         ("        data = json.dumps(summary, ensure_ascii=False, separators=(\',\', \':\')).encode() + b\'\\\\n\'\\n        check(len(data) < 100000, \'Large material-search summary\')\\n        out.write_bytes(data)", "        write_received(out, summary)")],\n'
       '        dict(quality_inner=producer.inner,baseline_from_receipt=core.baseline_from_receipt,\n'
       '             expand_previous=proposal_helper.expand_receipt,write_received=proposal_helper.write_receipt))'),
      ("('quality_directions','quality_trials'))",
       "('quality_directions','quality_trials','total_direction_records','total_trial_records','total_model_checks'))"),
      ("            summary['document_generators']=",
       "            summary['actual_total_gradient_producer']=producer.summary(producer_ref)\n            summary['document_generators']="),
      ("[core.STRICT,CORE,own]", "[core.STRICT,CORE,PREVIOUS,own]"),
      ("            strict.write(output,summary)",
       "            proposal_helper.write_receipt(output,summary)")
    ]
    before=body
    for old,new in replacements:
        check(body.count(old)==1,'Different original quality-reader adaptation point')
        body=body.replace(old,new)
    reverse=body
    for old,new in reversed(replacements):reverse=reverse.replace(new,old)
    check(reverse==before,'Unexpected original scientific-reader change')
    scope=dict(previous.run.__globals__,HERE=HERE,SCHEMA=SCHEMA,WORKER=WORKER,OUTER_AUDIT=OUTER_AUDIT,
               Producer=Producer,entry=entry,proposal_helper=helper,PREVIOUS=PREVIOUS)
    exec(compile(body,str(HERE)+'::original_material_with_explicit_total_producer','exec'),scope)
    return scope['run'](a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
