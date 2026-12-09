"""Continue the signed 657 field; only absent future directions use recent TOTAL pairs."""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H080_soft_sync90_657_reuse_the_signed_membrane_geometry_and_measure_new_direction_quality_4f20805d as legacy

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-657-recent-total-physical-v1'
ORIGIN='H080_657_recent_total_physical_origin.json'
RESTORED='H080_657_recent_total_restored_workspace.json'
STOP='H080_657_recent_total_physical_stop.json'
LEGACY=['scripts/contact_H080_soft_sync90_657_reuse_the_signed_membrane_geometry_and_measure_new_direction_quality_4f20805d.py',
        '290470a49ae544e3cf87b01eed78082958ddf6d4655b0a64a46637fbcacadd3c']
LEGACY_PLAN=['parameters/contact_H080_soft_sync90_657_reuse_the_signed_membrane_geometry_and_measure_new_direction_quality_4f20805d.json',
             '2e486726e627abcbaef2a2144e7de2ef52f274aa16175f2430898faa5b709c3a']
HELPER=["scripts/propose_H080_soft_sync90_657_from_recent_total_gradients_in_652_coordinates_4f20805d.py","3f62743aa932993a5874a0d9e9b3a67eabadedae3e2a403f54ef1e9186f216b5"]
POLICY=["parameters/contact_H080_soft_sync90_657_recent_total_gradient_policy_4f20805d.json","1540edddcaa9c5c001d740e3531e329d6105b25fda0f1ec5eeeae11f6534756d"]
check,signed,script=legacy.check,legacy.signed,legacy.script
digest,actual=legacy.digest,legacy.actual


def plan(ref):
    p=json.loads(signed(ref))
    check(p['schema']==SCHEMA and p['entry']==[HERE.relative_to(BASE).as_posix(),digest(HERE.read_bytes())] and
          p['legacy_worker']==LEGACY and p['legacy_plan']==LEGACY_PLAN and
          p['proposal_helper']==HELPER and p['proposal_policy']==POLICY and p['initial_restore'],
          'Different or unbound recent-TOTAL physical request')
    signed(LEGACY);signed(HELPER);signed(POLICY);signed(p['initial_restore'])
    old=legacy.plan(LEGACY_PLAN)
    check(old['entry']==LEGACY,'Different frozen-geometry source')
    return p


def epoch(p,ref):
    return dict(schema=SCHEMA,entry=p['entry'],request=ref,helper=p['proposal_helper'],
                policy=p['proposal_policy'],legacy_worker=p['legacy_worker'],legacy_plan=p['legacy_plan'])


def marker(p,ref,resume,run,attempt,source,case):
    old=legacy.plan(p['legacy_plan'])
    return dict(epoch(p,ref),initial_restore=p['initial_restore'],resume=resume,
                inner_worker=old['inner_worker'],inner_plan=old['inner_plan'],
                execution=dict(run_id=run,attempt=attempt,source_commit=source,case=case),
                existing_directions='original signed route and quality',
                new_material_integrations_for_proposal=0)


def cli_args(ref,resume):
    return ['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}','--grid-dir','{grid}',
            '--out','{out}','--tile-rings','4','--minutes','270','--kernel-cache-mib','0',
            '--resume','{task}/'+resume[0],'--resume-sha256',resume[1]]


def prior_origin(z,receipt,p,ref,resume):
    if ORIGIN not in z.namelist():
        check(receipt.get('recent_total_producer') is None and resume==p['initial_restore'],
              'Missing actual prior recent-TOTAL producer')
        old=legacy.plan(p['legacy_plan'])
        legacy.prior_origin(z,receipt,old,p['legacy_plan'])
        check(receipt.get('measured_radius_producer') is not None,
              'Missing signed initial measured-radius producer')
        return dict(kind='original signed geometry and measured radius',
                    source=receipt['measured_radius_producer'],resume=resume)
    body=z.read(ORIGIN);proof=receipt.get('recent_total_producer')
    check(proof and proof['entry']==p['entry'] and proof['plan']==ref and
          proof['origin']==[ORIGIN,len(body),digest(body)],'Different prior TOTAL producer evidence')
    old=json.loads(body);arc=receipt['archive'];job=json.loads(signed(proof['job']))
    check(job['script']==HERE.name and job['args']==cli_args(ref,old['resume']) and
          proof['execution']==[arc[k] for k in ('run_id','job_id','source_commit')] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          old==marker(p,ref,old['resume'],arc['run_id'],1,arc['source_commit'],job['name']),
          'Different previous real TOTAL job, plan or archive')
    return dict(kind='recent-TOTAL continuation',source=proof,resume=resume)


def model_contract(compact,p,ref,direction,delta,proposal):
    check(compact['schema']==proposal.SCHEMA+'/direction' and compact['epoch']==epoch(p,ref) and
          compact['delta']==delta and compact['g']==direction['g'] and
          compact['radius']==direction['radius'] and compact['shift']==direction['shift'] and
          compact['source_rule']=='g5t512_rect8' and
          compact['route'] in ('recent TOTAL','original fallback') and
          compact['mode']==(proposal.MODE if compact['route']=='recent TOTAL' else legacy.quality.MODE),
          'Different current signed TOTAL proposal owner')


def participation(inner,helper,proposal,p,ref):
    old=legacy.plan(p['legacy_plan']);thresholds=json.loads(signed(old['radius_policy']))
    old_feedback=legacy.quality.participation(inner,helper,old,p['legacy_plan'])
    def feedback(folder,i,alpha,step):
        path=folder/'surface_search'/str(i)/'direction.npz'
        with inner.np.load(path,allow_pickle=False) as f:
            direction=json.loads(f['metadata'].item())
        compact=direction.get(proposal.KEY)
        if compact is None:
            # The existing direction and its old quality record remain under
            # their real original source; no current-worker label is substituted.
            return old_feedback(folder,i,alpha,step)
        model_contract(compact,p,ref,direction,inner.raw(step),proposal)
        read=proposal.local_reader(folder.parent)
        model,arrays=proposal.read_model(inner.np,inner.raw,read,compact['inputs'],inner.WORK)
        check(model['epoch']==epoch(p,ref) and model['owner']=={k:direction[k] for k in model['owner']} and
              inner.raw(arrays['gradient'])==direction['g'] and inner.raw(arrays['delta'])==inner.raw(step) and
              compact['curvature_Nmm']==model['algorithm']['curvature_Nmm'] and
              compact['norm']==model['algorithm']['norm'],
              'Different saved direction/model input binding')
        decision_path=path.parent/('decision_'+float(alpha).hex()+'.json')
        body=decision_path.read_bytes();decision=json.loads(body)
        value=proposal.feedback_value(helper,thresholds,compact,direction,decision)
        value.update(schema=proposal.SCHEMA+'/quality',i=i,alpha=alpha,
                     direction_sha256=digest(path.read_bytes()),decision_sha256=digest(body),
                     proposal=compact['inputs'],epoch=epoch(p,ref))
        out=folder/proposal.QUALITY/str(i)/('trial_'+float(alpha).hex()+'.json')
        if out.exists():
            check(json.loads(out.read_bytes())==value,'Changed actual TOTAL model quality on resume')
        else:inner.save(out,value)
        return value['next_radius']
    return feedback


NEW_DIRECTION='            delta,shift=direction(h,v[1],radius)'
WRITE_DIRECTION='            journal.write_arrays(path,dict(owner,shift=float(shift)),x=x,d=d,g=v[1],delta=delta)'
ENV_LINE='    env=dict(original_after_globals,shell_model=shell_model,step_slope=step_slope,write_decision=write_decision,assemble_loaded=assemble_loaded,saved_direction=saved_direction,'
ENV_NEW='    env=dict(original_after_globals,shell_model=shell_model,step_slope=step_slope,write_decision=write_decision,assemble_loaded=assemble_loaded,saved_direction=saved_direction,measured_feedback=measured_feedback,'


@contextmanager
def future_directions(inner,helper,proposal,p,ref):
    original_solver=inner.material_solver
    original_method=inner.native.native_method
    feedback=participation(inner,helper,proposal,p,ref)
    ep=epoch(p,ref)
    def choose(a,ctrl,i,owner,x,d,v,h,radius,direction):
        check(a.out.name==inner.WORK,'Different material workspace for TOTAL proposal')
        return proposal.proposed(inner,a.out.parent,inner.WORK,ep,ctrl,i,owner,x,d,v,h,radius,
                                 direction,legacy.quality.MODE)
    def build(*args):
        def method(path,name,edits,env):
            check(name=='solve' and 'signed_after' in env,'Different original 657 solver binding')
            env=dict(env)
            body=inner.change_once(env['signed_after'],legacy.quality.DECISION,
                                  legacy.quality.DECISION+'\n                corrected_radius=measured_feedback(a.out,it,alpha,delta)')
            env['signed_after']=inner.change_once(body,legacy.quality.LEGACY_RADIUS,legacy.quality.CAPTURE_RADIUS)
            env.update(new_total_direction=choose,measured_feedback=feedback)
            replace=[
                (NEW_DIRECTION,'            delta,shift,proposal_record=new_total_direction(a,ctrl,i,owner,x,d,v,h,radius,direction)'),
                (WRITE_DIRECTION,'            journal.write_arrays(path,dict(owner,shift=float(shift),recent_total_model=proposal_record),x=x,d=d,g=v[1],delta=delta)'),
                (ENV_LINE,ENV_NEW)]
            return original_method(path,name,[*edits,*replace],env)
        with patch.object(inner.native,'native_method',method):
            return original_solver(*args)
    with patch.object(inner,'material_solver',build):
        yield


def run(a):
    ref=actual(a.plan,a.plan_sha256);p=plan(ref)
    resume=actual(a.resume,a.resume_sha256);r=json.loads(signed(resume))
    old=legacy.plan(p['legacy_plan'])
    check(r['plan']==old['inner_plan'] and r['entry']==old['inner_worker'] and r['work_members']>0 and
          (a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),
          'Different previous physical field or registered schedule')
    inner=script(old['inner_worker'])
    helper=script(old['radius_helper'])
    proposal=script(p['proposal_helper'])
    check(proposal.POLICY==p['proposal_policy'] and
          proposal.policy()['original_inner']==old['inner_worker'] and
          proposal.policy()['original_radius_helper']==old['radius_helper'] and
          proposal.policy()['original_radius_policy']==old['radius_policy'],
          'Different numerical proposal components')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    mark=marker(p,ref,resume,int(os.environ['GITHUB_RUN_ID']),int(os.environ['GITHUB_RUN_ATTEMPT']),
                os.environ['GITHUB_SHA'],os.environ['CASE'])
    inner.save(a.out/ORIGIN,mark)
    child=copy(a);child.plan,child.plan_sha256=BASE/old['inner_plan'][0],old['inner_plan'][1]
    original_restore=inner.restore_work
    def restore(opts,physical,physical_ref):
        got=original_restore(opts,physical,physical_ref)
        check(got==resume,'Different actual restored workspace')
        with ZipFile(opts.grid_dir/'resume657.zip') as z:
            proof=prior_origin(z,r,p,ref,resume)
        inner.save(a.out/RESTORED,dict(schema=SCHEMA+'/restored',producer=mark,resume=resume,
            archive=r['archive'],work_members=r['work_members'],inventory_sha256=r['inventory_sha256'],
            prior_producer=proof,original_inventory_fully_verified=True,new_material_integrations=0))
        return got
    with patch.object(inner,'restore_work',restore), legacy.bind_geometry(inner,a,old), \
            future_directions(inner,helper,proposal,p,ref):
        return inner.run(child)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out','resume'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        data=dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-6000:])
        (args.out/STOP).write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf-8')
        raise
