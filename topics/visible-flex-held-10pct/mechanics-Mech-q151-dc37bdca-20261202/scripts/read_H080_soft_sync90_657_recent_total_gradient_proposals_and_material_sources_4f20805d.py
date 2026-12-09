"""Read the real 657 TOTAL-proposal producer and its unchanged material evidence."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from unittest.mock import patch

import contact_H080_soft_sync90_657_continue_with_recent_total_gradient_proposals_4f20805d as producer

HERE=Path(__file__).resolve()
SCHEMA='q151-read-H080-657-recent-total-v1'
OUT='actual_H080_soft_sync90_657_recent_total_gradient_field_and_models.json'
WORKER=["scripts/contact_H080_soft_sync90_657_continue_with_recent_total_gradient_proposals_4f20805d.py","6f7d9c85fb6321f0ba78240e6ec0e22560c9379e2a8828c09417dbf66e62d0b2"]
BASE_READER=['scripts/read_H080_soft_sync90_657_middle_membrane_work_and_common_grid_4f20805d.py',
             '0469c139fd57b912077f0080e10b38b6adc11523b685c316b6fe83779c8d4047']
GEOMETRY_READER=['scripts/read_H080_soft_sync90_657_field_after_signed_membrane_geometry_replay_4f20805d.py',
                 '2960043a218c710f5007188c722daf0a3b8ed74157effcf26c5856e29bfa8cf9']
RADIUS_READER=['scripts/read_H080_soft_sync90_657_field_and_signed_direction_model_quality_4f20805d.py',
               '1cab8c34396fa5be05f6ba5115b1b8da7cd37078e6373597cf966b007ae4d153']
check=producer.check


def zip_reader(z):
    names=set(z.namelist())
    def read(name):
        if name not in names:return None
        body=z.read(name)
        return body,[name,len(body),sha256(body).hexdigest()]
    return read


def geometry_record(z,base,old,parent,read_numeric,args):
    legacy=producer.legacy
    _,reg=legacy.registration(old);audit={}
    if legacy.COMPARISON in z.namelist():
        value,member=base.document(z,legacy.COMPARISON)
        check(value['schema']=='q151-h080-657-registered-geometry-comparison-v1' and
              value['source']==old['geometry_readback'] and value['geometry_member']==reg['geometry_source'] and
              value['signed_geometry']==reg['geometry'] and value['old_operator']==parent['operator'] and
              value['parent_point']==parent['current_point'] and value['parent_frame']==parent['frame'] and
              value['expected_657_operator']==reg['operator'] and value['expected_657_frame']==reg['frame'],
              'Different observed geometry owner or retained field')
        flags=value['checks']
        check(type(value['complete']) is bool and all(type(v) is bool for v in flags.values()),
              'Invalid geometry replay record')
        if value['complete']:
            keys={'parent_x','parent_H0','live_parent_face','frozen_member','retained_members',
                  'original_peak_eigenstrain','peak','site_fields','site_owner','source_radius',
                  'tensor','frozen_principal_equation','principal_direction','linear_direction',
                  'g_sigma_sigma','g_sigma_u','g_u_u','sigma_bound','three_columns','zero_at_peak',
                  'jets_match_registered','derivative_matches_registered','original_unit_derivative',
                  'returned_registered_geometry'}
            check(keys<=flags.keys() and all(flags.values()),'Incomplete registered geometry checks')
        audit=dict(source=member,actual=value)
    data=read_numeric(z,*args)
    frame=data.get('registered_geometry_and_frame',{})
    if frame.get('embedded_field'):
        check(all(frame[k]==reg[k] for k in ('geometry','geometry_source','embedded_field',
              'parent_slices','frame','operator','point')),'Changed signed geometry or embedded frame')
        check(all(frame['registration'].get(k)==value for k,value in reg['registration'].items()),
              'Changed original natural, material or shell proposal arrays')
    return data,audit or None


def model_input_audit(z,inner,proposal,p,ref,record,meta,v,model,arrays,accepted,result):
    np,raw=inner.np,inner.raw
    am,av,aref=accepted;hist=am['history'];i=meta['i'];algorithm=model['algorithm']
    owner={k:meta[k] for k in ('i','plan','endpoint','operator','x','d','g','radius','potential_Nmm')}
    frame=result['registered_geometry_and_frame']
    expected_frame=dict(frame['frame'],operator=frame['operator'],source_rule='g5t512_rect8')
    check(model['epoch']==producer.epoch(p,ref) and model['owner']==owner and model['frame']==expected_frame and
          meta['plan']==producer.legacy.plan(p['legacy_plan'])['inner_plan'][1] and
          model['accepted_prefix']==dict(count=i,history=sha256(proposal.encoded(hist[:i])).hexdigest(),
                                         shell_steps=raw(av['secant_s'][:i])) and
          raw(arrays['gradient'])==meta['g']==raw(v['g']) and raw(arrays['delta'])==raw(v['delta']),
          'Different actual TOTAL model, retained frame or accepted prefix')
    samples,missing=proposal.recent(np,raw,zip_reader(z),inner.WORK,i,owner,arrays['gradient'],
                                   av['secant_s'][:i],hist[:i])
    expected_s=np.stack([s for s,y,r in samples]) if samples else np.empty((0,652))
    expected_y=np.stack([y for s,y,r in samples]) if samples else np.empty((0,652))
    checks=algorithm['pair_checks'];selected=[row for row in checks if row['selected']]
    check(raw(arrays['steps'])==raw(expected_s) and raw(arrays['total_differences'])==raw(expected_y) and
          [row['source'] for row in checks]==[r for s,y,r in samples] and
          algorithm['missing_endpoints']==missing and algorithm['stored_shell_secant_y_used'] is False and
          algorithm['new_material_integrations']==0 and algorithm['method']==proposal.MODE and
          algorithm['inverse_seed']=='positive scalar identity' and algorithm['selected_pairs']==len(selected) and
          algorithm['selected_indices']==[j for j,row in enumerate(checks) if row['selected']],
          'Different complete 652 TOTAL pairs, original shell-step prefix or missing endpoint account')
    for row in checks:
        scalars=[row[k] for k in ('s_norm','total_y_norm','s_total_y','total_y_squared','selection_bound')]
        finite=all(v is not None and math.isfinite(v) for v in scalars)
        eligible=bool(finite and row['s_norm']>0 and row['total_y_norm']>0 and
                      row['total_y_squared']>0 and row['s_total_y']>row['selection_bound'])
        check(type(row['selected']) is bool and row['selected']==eligible and
              (not finite or row['selection_bound']==1.e-9*row['s_norm']*row['total_y_norm']),
              'Different original positive-curvature selection')
    check(record['route']==algorithm['route'] and record['mode']==algorithm['mode'] and
          record['curvature_Nmm']==algorithm['curvature_Nmm'] and record['norm']==algorithm['norm'] and
          record['shift']==algorithm['shift']==meta['shift'] and algorithm['radius']==meta['radius'] and
          math.isfinite(algorithm['norm']) and algorithm['norm']>0 and
          math.isfinite(algorithm['actual_slope_Nmm']) and algorithm['actual_slope_Nmm']<0,
          'Different saved route, radius or actual model scalars')
    if algorithm['route']=='recent TOTAL':
        check(selected and algorithm['legacy_matrix_used'] is False and
              algorithm['gamma']==selected[-1]['s_total_y']/selected[-1]['total_y_squared'] and
              math.isfinite(algorithm['gamma']) and algorithm['gamma']>0 and
              math.isfinite(algorithm['unscaled_norm']) and algorithm['unscaled_norm']>0 and
              math.isfinite(algorithm['scale']) and 0<algorithm['scale']<=1 and
              algorithm['scale']==min(1.,meta['radius']/algorithm['unscaled_norm']) and
              np.array_equal(arrays['delta'],algorithm['scale']*arrays['unscaled']) and
              math.isfinite(algorithm['unscaled_slope_Nmm']) and algorithm['unscaled_slope_Nmm']<0 and
              algorithm['curvature_Nmm']==-algorithm['scale']*algorithm['actual_slope_Nmm']>0 and
              algorithm['curvature_definition']=='-scale * actual_slope_Nmm' and meta['shift']==0.,
              'Different scalar inverse seed, radius scaling or directional inverse-model curvature')
    else:
        check(algorithm['route']=='original fallback' and algorithm['legacy_matrix_used'] is True and
              algorithm['mode']==producer.legacy.quality.MODE and
              algorithm['matrix_shape']==[652,652] and re.fullmatch(r'[0-9a-f]{64}',algorithm['matrix_sha256']) and
              algorithm['curvature_definition']=='delta @ (legacy_h @ delta)' and
              (algorithm['curvature_Nmm'] is None or math.isfinite(algorithm['curvature_Nmm'])),
              'Different original complete direction fallback or unshifted model')
    return dict(i=i,model=record['inputs'],route=record['route'],mode=record['mode'],
                complete_pairs=len(samples),positive_pairs=len(selected),missing_endpoints=missing,
                gamma=algorithm.get('gamma'),scale=algorithm.get('scale'),
                proposal_slope_Nmm=algorithm['actual_slope_Nmm'],curvature_Nmm=algorithm['curvature_Nmm'],
                input_arrays_and_recorded_scalar_relations_verified=True,decision_slope_checked_by_original_reader=True,
                two_loop_bitwise_replayed=False,floating_reductions_independently_replayed=False,
                original_matrix_reconstructed=False,new_material_integrations=0)


def quality_records(z,previous,base,inner,proposal,helper,p,ref,result,stage):
    names=set(z.namelist());root=inner.WORK+'/surface_search/'
    old=producer.legacy.plan(p['legacy_plan'])
    thresholds=json.loads(producer.signed(old['radius_policy']))
    quality=producer.legacy.quality
    oldroot=inner.WORK+'/direction_model_quality/'
    newroot=inner.WORK+'/'+proposal.QUALITY+'/'
    accepted=proposal.accepted(inner.np,inner.raw,zip_reader(z),inner.WORK)
    history=result.get('accepted_updates',[])
    check(accepted is not None and accepted[0]['history']==history,'Different actual accepted history for proposal readback')
    rows=[];directions={};old_accounted=set();new_accounted=set();models=set()
    for path in sorted(n for n in names if n.startswith(root) and n.endswith('/direction.npz')):
        i=int(path.split('/')[-2])
        m,a,dref=proposal.array_bank(inner.np,inner.raw,zip_reader(z),path,
                                    dict(x=(657,),d=(2,),g=(652,),delta=(652,)))
        directions[i]=m
        oldmodel=m.get('measured_radius_model');model=m.get(proposal.KEY)
        check(not(oldmodel is not None and model is not None),'Ambiguous saved proposal model')
        if model is None and oldmodel is None:
            check(path in previous,'New direction lacks its actual model')
            rows.append(dict(i=i,direction=dref,mode='inherited original radius',trials=[]))
            continue
        if model is not None:
            producer.model_contract(model,p,ref,m,inner.raw(a['delta']),proposal)
            full,arrays=proposal.read_model(inner.np,inner.raw,zip_reader(z),model['inputs'],inner.WORK)
            audit=model_input_audit(z,inner,proposal,p,ref,model,m,a,full,arrays,accepted,result)
            models.add(model['inputs'][0])
            row=dict(i=i,direction=dref,mode=model['mode'],model=model['inputs'],audit=audit,trials=[])
            qroot=newroot;accounted=new_accounted
        else:
            quality.check_model(oldmodel,old,p['legacy_plan'],m,inner.raw(a['delta']))
            check(inner.raw(a['g'])==oldmodel['g'],'Different source gradient in inherited measured direction')
            row=dict(i=i,direction=dref,mode=oldmodel['mode'],proposal=oldmodel,trials=[])
            qroot=oldroot;accounted=old_accounted
        prefix=path.rsplit('/',1)[0]+'/decision_'
        for name in sorted(n for n in names if n.startswith(prefix) and n.endswith('.json')):
            dec,dec_ref=base.document(z,name);alpha=dec['alpha']
            target=qroot+str(i)+'/trial_'+float(alpha).hex()+'.json'
            if target not in names:
                check(i==len(history),'Committed direction lost its recorded radius feedback')
                row['trials'].append(dict(decision=dec_ref,feedback=None))
                continue
            measured,measured_ref=base.document(z,target)
            if model is None:
                expected=quality.feedback_value(helper,thresholds,oldmodel,m,dec)
                expected.update(i=i,alpha=alpha,dir_sha256=dref[2],decision_sha256=dec_ref[2])
            else:
                expected=proposal.feedback_value(helper,thresholds,model,m,dec)
                expected.update(schema=proposal.SCHEMA+'/quality',i=i,alpha=alpha,
                                direction_sha256=dref[2],decision_sha256=dec_ref[2],
                                proposal=model['inputs'],epoch=producer.epoch(p,ref))
            check(measured==expected,'Different original acceptance, actual energy change or model-radius feedback')
            accounted.add(target);row['trials'].append(dict(decision=dec_ref,feedback=measured_ref,record=measured))
        rows.append(row)
    check(old_accounted=={n for n in names if n.startswith(oldroot) and not n.endswith('/')} and
          new_accounted=={n for n in names if n.startswith(newroot) and not n.endswith('/')},
          'Unowned or changed radius feedback')
    for row in rows:
        i=row['i']
        if i>=len(history) or row['mode']=='inherited original radius':continue
        selected=[t['record'] for t in row['trials'] if t.get('record',{}).get('accepted')]
        next_radius=directions[i+1]['radius'] if i+1 in directions else result['accepted_state']['radius']
        check(len(selected)==1 and selected[0]['next_radius']==next_radius,
              'Different radius actually committed after original acceptance')
    modelroot=inner.WORK+'/'+proposal.MODELS+'/'
    orphans=[]
    for name in sorted(n for n in names if n.startswith(modelroot) and not n.endswith('/')):
        body,src=base.member(z,name)
        model,arrays=proposal.read_model(inner.np,inner.raw,zip_reader(z),src,inner.WORK)
        check(model['epoch']==producer.epoch(p,ref) and str(model['owner']['i'])==Path(name).parent.name,
              'Different uncommitted model namespace or actual producer')
        if name in models:continue
        i=model['owner']['i']
        check(0<=i<=len(history),'Invalid uncommitted proposal index')
        frame=result['registered_geometry_and_frame'];owner=model['owner']
        point=frame['point'] if i==0 else [history[i-1]['x'],history[i-1]['d']]
        check(model['frame']==dict(frame['frame'],operator=frame['operator'],source_rule='g5t512_rect8') and
              owner['operator']==frame['operator'] and [owner['x'],owner['d']]==point and
              owner['plan']==old['inner_plan'][1] and inner.raw(arrays['gradient'])==owner['g'] and
              model['accepted_prefix']==dict(count=i,history=sha256(proposal.encoded(history[:i])).hexdigest(),
                                             shell_steps=inner.raw(accepted[1]['secant_s'][:i])),
              'Different uncommitted model field or retained source frame')
        if i in directions:
            check(owner=={k:directions[i][k] for k in owner},'Different uncommitted proposal parent')
        else:
            current=result['current_sources']['g5t512']['orders']['8']
            check(i==len(history) and owner['g']==current['projected_total'][3] and
                  owner['radius']==result['accepted_state']['radius'] and
                  owner['potential_Nmm']==current['actual']['total_potential_J']*1000,
                  'Different uncommitted current TOTAL source')
        # A model may be written just before direction.npz, then interrupted.
        # Its immutable content remains present even if a later proposal wins.
        orphans.append(dict(i=i,source=src,owner=model['owner'],route=model['algorithm'].get('route'),
                            state='uncommitted model only; no accepted direction inferred'))
    return dict(records=base.pages(stage,'H080_657_recent_total_direction_quality_',rows),
                uncommitted_models=base.pages(stage,'H080_657_uncommitted_total_models_',orphans),
                direction_count=len(rows),total_proposal_direction_count=len(models),uncommitted_model_count=len(orphans),
                legacy_feedback_count=len(old_accounted),total_feedback_count=len(new_accounted),
                source_rule='g5t512_rect8',total_size=652,retained_shell_step_size=650,
                both_spring_steps_retained=True,stored_shell_secant_y_used=False,
                two_loop_bitwise_replayed=False,new_material_integrations=0)


def write_result(a,p,outer,inner,base,physical,parent,original,arc,stage,folder):
    old=producer.legacy.plan(outer['legacy_plan'])
    result=dict(schema=SCHEMA,physical_plan=p['physical_plan'],physical_job=p['physical_job'],archive=arc,
                request=p['expected_execution'],previous_restore=p['previous_restore'],
                read_complete=False,continuation=None,restore_to_use=p['previous_restore'],
                new_source_integrations=0,new_equilibria=0)
    with inner.archive(folder,'actual657.zip',arc) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate current physical member')
        for name,key in ((producer.STOP,'outer_stop'),(producer.RESTORED,'outer_restoration')):
            if name in z.namelist():
                result[key],result[key+'_source']=base.document(z,name)
        if producer.ORIGIN not in z.namelist():
            result['stage']='No actual recent-TOTAL producer origin'
            return result
        mark,origin=base.document(z,producer.ORIGIN)
        job=json.loads(producer.signed(p['physical_job']))
        check(mark==producer.marker(outer,p['physical_plan'],p['previous_restore'],arc['run_id'],1,
                                    arc['source_commit'],job['name']),
              'Different actual recent-TOTAL job or origin')
        proof=dict(entry=outer['entry'],plan=p['physical_plan'],job=p['physical_job'],
                   origin=origin,execution=p['expected_execution'])
        previous=set();old_coverage=base.old_work_coverage
        def covered(before,current,prev,section,params):
            coverage=old_coverage(before,current,prev,section,params)
            producer.prior_origin(before,prev,outer,p['physical_plan'],p['previous_restore'])
            previous.update(inner.work_names(before))
            return coverage
        numeric=dict(p,physical_plan=old['inner_plan'])
        with patch.object(base,'old_work_coverage',covered):
            data,geometry=geometry_record(z,base,old,parent,base.receive,
                (stage,numeric,physical,parent,original,arc,folder))
        check(data['physical_plan']==old['inner_plan'] and data['physical_job']==p['physical_job'] and
              data['archive']==arc and data['new_source_integrations']==data['new_equilibria']==0,
              'Different original numerical readback')
        data['inner_plan']=data.pop('physical_plan')
        data['inner_origin']=data.pop('physical_origin')
        result.update(data)
        result.update(schema=SCHEMA,physical_plan=p['physical_plan'],physical_origin=origin,
                      recent_total_producer=proof,geometry_replay=geometry,
                      geometry_readback=old['geometry_readback'],
                      document_generators=[p['entry'],p['original_reader']],
                      retained_radius_contract=p['radius_reader'],geometry_contract=p['geometry_reader'])
        if not result['read_complete']:return result
        proposal=producer.script(outer['proposal_helper'])
        helper=producer.script(old['radius_helper'])
        result['proposal_readback']=quality_records(z,previous,base,inner,proposal,helper,
                                                   outer,p['physical_plan'],result,stage)
        if result.get('continuation'):
            path=stage/base.RESTORE;receipt=json.loads(path.read_bytes())
            check(receipt['entry']==old['inner_worker'] and receipt['plan']==old['inner_plan'] and
                  receipt['archive']==arc,'Different original work restoration')
            receipt['recent_total_producer']=proof
            inner.save(path,receipt)
            result['continuation']=[base.RESTORE,path.stat().st_size,inner.digest(path)]
        result.pop('restore_to_use',None)
    return result


def run(a):
    own=producer.actual(a.plan,a.plan_sha256);p=json.loads(producer.signed(own))
    check(p['schema']==SCHEMA and p['entry']==[HERE.relative_to(producer.BASE).as_posix(),
          producer.digest(HERE.read_bytes())] and p['producer']==WORKER and
          p['original_reader']==BASE_READER and p['geometry_reader']==GEOMETRY_READER and
          p['radius_reader']==RADIUS_READER and p['archive'] and p['physical_plan'] and
          p['physical_job'] and p['previous_restore'] and p['expected_execution'],
          'Different or unbound actual TOTAL readback request')
    for key in ('producer','original_reader','geometry_reader','radius_reader'):producer.signed(p[key])
    outer=producer.plan(p['physical_plan']);check(outer['entry']==p['producer'],'Different actual outer producer')
    old=producer.legacy.plan(outer['legacy_plan'])
    inner=producer.script(old['inner_worker']);base=producer.script(p['original_reader'])
    physical,parent,original=inner.inputs(old['inner_plan'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with patch.object(base,'w',inner),TemporaryDirectory(dir=a.grid_dir) as temp:
        arc=base.check_job(p,outer)
        folder=Path(temp);stage=folder/'verified';stage.mkdir()
        try:
            result=write_result(a,p,outer,inner,base,physical,parent,original,arc,stage,folder)
            inner.save(stage/OUT,result)
        except Exception as exc:
            inner.save(a.out/OUT,dict(schema=SCHEMA,physical_plan=p['physical_plan'],
                physical_job=p['physical_job'],archive=arc,request=p['expected_execution'],
                read_complete=False,continuation=None,restore_to_use=p['previous_restore'],
                new_source_integrations=0,new_equilibria=0,
                error=dict(type=type(exc).__name__,message=str(exc))))
            raise
        for source in sorted(stage.glob('*.json'),key=lambda path:(path.name==base.RESTORE,path.name==OUT,path.name)):
            target=a.out/source.name;tmp=target.with_suffix('.tmp')
            tmp.write_bytes(source.read_bytes());tmp.replace(target)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
