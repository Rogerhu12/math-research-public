"""Continue the accepted H060 two-radius G5/4096 iterate using the original constrained model."""
import argparse
import json
import os
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_H040_force_surface_signed_terminals_4f20805d import branch_archive
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_measured_force_phase_continue_4f20805d import save_gradient
from contact_held_source_event_continuation_4f20805d import gradient_first
import contact_H060_pressure36_add_second_radius_4f20805d as producer
import contact_source_predict_correct_4f20805d as mechanics


def read_budget_state(reg,folder,verified=None):
    if verified is None:
        r,z=branch_archive(reg,folder)
    else:
        from zipfile import ZipFile
        manifest,zipfile=verified
        check(digest(manifest)==reg['receipt_sha256'] and digest(zipfile)==reg['zip_sha256'] and
              zipfile.stat().st_size==reg['zip_bytes'],'Different registered artifact or manifest')
        r=json.loads(manifest.read_bytes());z=ZipFile(zipfile)
        check(r['solver_step']==reg['producer_solver_step']=='failure' and r['source_sha']==reg['source_sha'] and
              r['case']==reg['case'] and r['run_id']==reg['run'],'Different received terminal owner')
    with z:
        regplan=r['job']['args']
        check(r['script_sha256']==reg['producer_sha256'] and
              regplan[regplan.index('--plan-sha256')+1]==reg['original_plan_sha256'] and
              regplan[regplan.index('--plan')+1]=='{task}/'+reg['original_plan'] and
              r['outputs']['nested_reference.json']['sha256']==reg['reference_sha256'] and
              all(r['outputs'][k]['sha256']==v for k,v in reg['joined_arrays'].items()),
              'Different measured two-radius native controls or virtual work')
        names={'progress.json':'progress_sha256','failure_small.json':'failure_sha256','pressure_radii_summary.json':'summary_sha256'}
        docs={name:json.loads(member(z,r,name)) for name in names}
        check(all(r['outputs'][name]['sha256']==reg[key] for name,key in names.items()),'Wrong progress, failure or measurement')
        p=docs['progress.json'];s=docs['pressure_radii_summary.json'];f=docs['failure_small.json']
        data=raw_arrays(z,r,p['file']);md=json.loads(data['metadata'].item());ob=p['observed'];c=p['model_contract']
        check(r['outputs'][p['file']]['sha256']==p['state_sha256']==s['last_field']['state_sha256']==reg['state_sha256'] and
              p['file']==reg['endpoint'] and p['previous']==reg['previous_state_sha256'] and
              r['outputs']['states/'+p['previous']+'.npz']['sha256']==p['previous'] and
              all(p[k]==md[k] for k in ('origin','rule','model_contract','observed','x_sha256','d_sha256')) and
              raw(data['x'])==p['x_sha256']==reg['x_sha256'] and data['x'].shape==(4191,) and
              raw(data['d'])==p['d_sha256']==reg['d_sha256'] and np.array_equal(data['d'],np.zeros(2)) and
              p['rule']==ob['source_rule']==c['source']=='g5t4096' and f['error']=='TimeoutError' and
              s['old_dimensions']==[4155,4149] and s['new_dimensions']==[4191,4185] and s['old_spectrum']['dimension']==4149 and
              s['stage']=='complete enlarged virtual work' and c['producer']==r['script_sha256'] and
              ob['proper_pose'] and ob['constraint_residual']<1e-7 and ob['projected_inf']>2e-5 and
              abs(ob['projected_inf']-reg['accepted_projected_inf'])<1e-15,'Wrong numerical seed or earlier stopping event')
        return p,s


def write_bytes(path,content):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_bytes(content);tmp.replace(path)


def restore_later(a,plan):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different new-source continuation registration')
    q=json.loads(a.resume.read_bytes());r,z=branch_archive(q,a.grid_dir/'continuations')
    with z:
        att=json.loads(member(z,r,'continuation.json'));p=json.loads(member(z,r,'progress.json'))
        check(r['script_sha256']==att['continuation_implementation']==digest(__file__) and
              att['continuation_plan']==a.plan_sha256 and att['source']==plan['actual'] and
              r['outputs'][p['file']]['sha256']==p['state_sha256']==q['state_sha256'],'Different continued physical process')
        members=['continuation.json','progress.json',p['file']]
        # A prior stop after the state atomically moved may lack its derivative; that state is still usable.
        gname='saved_g5_'+p['x_sha256']+'.npz'
        for key in (gname,'pressure_radii_summary.json','current_4185_spectrum.json','actual_contact_indentation.json','iteration_events.json'):
            if key in r['outputs'] and key in z.namelist():members.append(key)
        members.extend(k for k in z.namelist() if k.startswith('reference_arrays/') and k.endswith('.npz'))
        for key in members:
            path=Path(key);check(not path.is_absolute() and '..' not in path.parts,'Invalid checkpoint path')
            write_bytes(a.out/path,member(z,r,key))


def load_local_pointer(folder,origin,contract,operator):
    p=json.loads((folder/'progress.json').read_bytes());file=folder/p['file']
    check(digest(file)==p['state_sha256'] and p['origin']==origin and p['model_contract']==contract and
          p['rule']=='g5t4096' and p['observed']['operator_identity']==operator,'Different physical path or saved state')
    with np.load(file,allow_pickle=False) as z:
        x=z['x'].copy();d=z['d'].copy();meta=json.loads(z['metadata'].item())
    check(all(meta[k]==p[k] for k in ('origin','model_contract','rule','observed','x_sha256','d_sha256')) and
          x.shape==(4191,) and raw(x)==p['x_sha256'] and np.array_equal(d,np.zeros(2)) and raw(d)==p['d_sha256'],
          'Changed stored displacement or finger position')
    return x,d,p


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different continuation input');plan=json.loads(a.plan.read_bytes());reg=plan['actual']
    original_plan=BASE/reg['original_plan']
    check(digest(original_plan)==reg['original_plan_sha256'] and digest(producer.__file__)==reg['producer_sha256'],'Different original experiment')
    for name,expected in plan['operators'].items():check(digest(BASE/'scripts'/name)==expected,'Changed method '+name)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    seed,stat=read_budget_state(reg,a.grid_dir/'later');restore_later(a,plan)
    contract=seed['model_contract'];origin=seed['origin'];operator=seed['observed']['operator_identity']
    receipt=a.out/'continuation.json'
    doc=json.loads(receipt.read_bytes()) if receipt.exists() else dict(
        continuation_plan=a.plan_sha256,continuation_implementation=digest(__file__),source=reg,operator=operator,
        previous_observation=seed['observed'],inherited_first_4149_inf=stat['first_4149_inf'],inherited_added_36_inf=stat['added_36_inf'])
    check(doc['continuation_plan']==a.plan_sha256 and doc['source']==reg and doc['operator']==operator and
          doc['continuation_implementation']==digest(__file__),'Changed registered continuation')
    save(receipt,doc)
    # Each adapter is scoped to this one process. The original shell, contact, independent grids,
    # full Hessian, true energy line searches and peak measurements remain the producer's own functions.
    inner=SimpleNamespace(**vars(a));inner.plan=original_plan;inner.plan_sha256=reg['original_plan_sha256']
    inner.resume=a.grid_dir/'registered_budget.json';save(inner.resume,reg);inner.resume_sha256=digest(inner.resume)
    original_restore=producer.restore_stage;original_snapshot=producer.snapshot;original_relax=mechanics.relax
    rules={}
    class StoredRule(mechanics.ShellRule):
        def __init__(self,stream,name,keep=16):
            super().__init__(stream,name,keep)
            if name=='g5t4096':rules['fine']=self
        def __call__(self,x):
            k=raw(x);gp=a.out/('saved_g5_'+k+'.npz')
            if self.name=='g5t4096' and k not in self.values and gp.is_file():
                with np.load(gp,allow_pickle=False) as z:
                    g=z['gradient'].copy();meta=json.loads(z['metadata'].item())
                check(meta['owner']==operator and meta['x']==k and meta['g']==raw(g) and g.shape==x.shape==(4191,) and
                      meta['numeric_shape']==list(g.shape),'Wrong retained physical G5 derivative')
                self.bind_signed(x,meta['Nmm'],g,meta['material'])
            return super().__call__(x)
    def recovered(runtime,owner):
        other=SimpleNamespace(**vars(runtime));other.out=a.grid_dir/'original_checkpoint';other.out.mkdir(exist_ok=True,parents=True)
        stage,original=original_restore(other,owner)
        check(original is not None and original[2]==contract and raw(original[0])==reg['x_sha256'] and
              owner['producer_sha256']==reg['producer_sha256'] and owner['plan_sha256']==reg['original_plan_sha256'],
              'The actual two-radius accepted seed or previous chart has changed')
        pointer=a.out/'progress.json'
        if not pointer.exists():
            write_bytes(a.out/seed['file'],(other.out/seed['file']).read_bytes());write_bytes(pointer,(other.out/'progress.json').read_bytes())
        x,d,_=load_local_pointer(a.out,origin,contract,operator)
        return stage,(x,d,contract)
    def saved(folder,x,d,source,model,rule,obs):
        check(source==origin and model==contract and rule=='g5t4096' and obs['operator_identity']==operator,'Unregistered state')
        if raw(x)==reg['x_sha256']:
            old=seed['observed']
            for key in ('membrane_J','bending_J','shell_J','total_potential_J','projected_inf','drive_torque_Nm','amplitude_ratio','finger_N'):
                check(np.allclose(obs[key],old[key],rtol=2e-7,atol=2e-8),'Changed replay of genuine starting field '+key)
        measured=rules['fine'];check(raw(x) in measured.values,'Accepted source derivative was not measured')
        u,g,parts=measured(x);save_gradient(folder,x,u,g,parts,operator)
        return original_snapshot(folder,x,d,source,model,rule,obs)
    def solve(control,objective,predictor,x,d,first,keep,guard,events):
        check(control.operator_identity==operator and control.W.shape==(4191,4185) and objective.name=='g5t4096','Wrong corrector coordinates')
        x,d,trial=gradient_first(control,objective,x,d,keep,guard,plan['first_order_trials'])
        current=trial['current'];events.append(dict(stage='true 4096 source gradient line search',**trial['audit']))
        doc['gradient_search']=trial['audit'];save(receipt,doc);save(a.out/'gradient_search.json',events)
        if control.allowed(current[2]):return x,d,current
        return original_relax(control,objective,predictor,x,d,current,keep,guard,events)
    with ExitStack() as stack:
        for module,name,replacement in ((mechanics,'ShellRule',StoredRule),(mechanics,'relax',solve),
                                        (producer,'restore_stage',recovered),(producer,'snapshot',saved)):
            stack.enter_context(patch.object(module,name,replacement))
        status=producer.run(inner)
    outcome=json.loads((a.out/'pressure_radii_summary.json').read_bytes());doc['stage']=outcome['stage']
    doc['outcome_sha256']=digest(a.out/'pressure_radii_summary.json');save(receipt,doc);return status


if __name__=='__main__':
    import traceback
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','out','grid-dir'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=7500.);p.add_argument('--tile-rings',type=int,default=2)
    p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256');a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete continuation registration')
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-3500:]))
        raise
