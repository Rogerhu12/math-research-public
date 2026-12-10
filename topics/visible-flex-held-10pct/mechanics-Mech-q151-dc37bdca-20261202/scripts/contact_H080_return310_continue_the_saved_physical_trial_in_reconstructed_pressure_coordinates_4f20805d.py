"""Continue one signed physical trial, then search with a separately registered proposal chart.

Only a measured ordinary potential difference decides a trial. The newly generated
pressure columns are a solver choice, not the old residual coordinates. The old
pressure residual and complete scientific decision remain unavailable at new points.
"""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import os
from pathlib import Path
import time
import traceback
from unittest.mock import patch
import urllib.request
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-return310-saved-trial-and-independent-proposal-v1'
CASE='H080-return310-physical-trial1172-and-measured-pressure-coordinates'
ORIGIN='return310_change_of_proposal_execution.json'
PROGRESS='return310_current_measured_physical_field.json'
STOP='return310_physical_trial_stop.json'
PROPOSALS='new_proposal_coordinates'
FRAME=["scripts/restore_H080_return310_measured_windows_and_proposal_coordinates_4f20805d.py","50e1a03c63e529b54d4b51b571ea023daa4473555c117b82da1724a08b3e509c"]
CARRY=["scripts/carry_H080_return310_original_saved_trial_across_the_pressure_coordinate_change_4f20805d.py","d60c7b3c303cdefeeba297c170514cca3d93dda04acc243c14beb8c337499180"]
CORRECTION=["scripts/contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d.py","235b4abcd9e688f15ed918947957f23cf55fce538522da67af5319407e4750cc"]
GRAM=["scripts/contact_H080_fixed_sync_return310_registered_three_column_gram_after_the_measured_4096_search_4f20805d.py","11c966f9b37e7aab13749e50cca52866da9d2963a8beccd2466b410c208e190b"]
TRUST=['scripts/contact_phase_fine_trust_4f20805d.py',
       '2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a']
TANGENT=['scripts/contact_loaded_tangent_4f20805d.py',
         '5921a92e176f60077a028f27bb7ca49cb5f517e79bf9498430a287fa1f084f8f']
require=io.require


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def registration(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref);entry=[HERE.relative_to(BASE).as_posix(),io.digest(HERE)]
    frame=io.module(FRAME);carry=io.module(CARRY)
    old=io.doc(frame.OBSERVATION_REQUEST)
    require(p['schema']==SCHEMA and p['entry']==entry and p['case']==CASE==os.environ['CASE'] and
            p['input_observation']==frame.OBSERVATION_REQUEST and
            p['initial_field']==old['current']==carry.CURRENT and
            p['sources']==dict(frame=FRAME,carry=CARRY,correction=CORRECTION,gram=GRAM,
                               common=carry.COMMON,search=carry.SEARCH,scalar=carry.SCALAR,
                               stream=carry.STREAM,direction=TRUST,contact=TANGENT) and
            p['measured_archive'] is not None and
            (a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.) and
            (Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE,
            'Unbound return-310 proposal request or changed physical worker')
    for source in p['sources'].values():io.signed(source)
    jobpath=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    expected=dict(name=CASE,script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
        '--tile-rings','4','--minutes','270','--kernel-cache-mib','0'])
    if a.resume is not None:
        require(a.resume_sha256 is not None,'Unsigned continuation')
        expected['args']+=['--resume','{task}/'+a.resume.resolve().relative_to(BASE).as_posix(),
                           '--resume-sha256',a.resume_sha256]
    else:require(a.resume_sha256 is None,'Missing continuation')
    # The numerical request never changes when only the archive changes. A later
    # execution supplies a separately signed job alongside its resume receipt.
    if a.resume is not None:
        jobpath=Path(a.resume.resolve().relative_to(BASE)).with_name(a.resume.stem+'_job.json')
    job=[jobpath.as_posix(),io.digest(BASE/jobpath)]
    master=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    require(Path(master).name==master and master.endswith('.json') and
            io.doc(job)==expected and
            [v for v in json.loads((BASE/'parameters'/master).read_bytes())['jobs']
             if v['name']==CASE]==[expected],'Different execution or numerical CLI')
    return p,dict(schema=SCHEMA,entry=entry,plan=ref,job=job,run_id=int(os.environ['GITHUB_RUN_ID']),
        source_commit=os.environ['GITHUB_SHA'],attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),case=CASE,
        received=None if a.resume is None else
            [a.resume.resolve().relative_to(BASE).as_posix(),a.resume_sha256])


def restore(a,origin,provider):
    if a.resume is None:return
    receipt=io.doc(origin['received'])
    require(receipt['schema']==SCHEMA+'/restore' and receipt['archive_read_complete'] is True and
            receipt['plan']==origin['plan'] and receipt['entry']==origin['entry'] and
            receipt['original_pressure_reference_recovered'] is False,
            'Different verified cursor or numerical producer')
    arc=receipt['archive']
    saved=provider.archive_to(receipt,a.grid_dir/'search_parent')
    with ZipFile(saved) as bank:
        require(len(bank.namelist())==len(set(bank.namelist())),'Repeated continuation members')
        original=json.loads(provider.read_member(bank,receipt['origin'],100000))
        require(receipt['origin']['member']==ORIGIN and original['entry']==origin['entry']
                and original['plan']==origin['plan'] and original['job']==receipt['job']
                and original['run_id']==arc['run_id'] and original['source_commit']==arc['source_commit']
                and arc['archive_name']=='q151-extension-%d-%d-%s'%(arc['run_id'],original['attempt'],CASE),
                'Different preceding job or execution')
        records=[]
        for r in receipt['inventory_pages']:records+=io.doc(r)['members']
        require(len(records)==receipt['member_count']==len({r['member'] for r in records}) and
                sha256(io.module(CARRY).encode(records).encode()).hexdigest()==receipt['inventory_sha256'],
                'Different signed continuation inventory')
        for r in records:
            path=io.safe(r['member'])
            require(path.parts[0] in ('measured_i13',PROPOSALS) and path.suffix in ('.json','.npz','.jsonl'),
                    'Unexpected physical search member')
            body=provider.read_member(bank,r,5000000 if path.suffix=='.npz' else 100000)
            target=a.out/path
            if target.exists():require(target.read_bytes()==body,'Different previously saved material work')
            else:io.write(target,body)


def measurements(pp):
    retained=np.r_[pp[:3548],pp[3584:]]
    require(pp.shape==(3599,) and retained.shape==(3563,) and np.isfinite(pp).all(),
            'Different complete measured forces')
    return dict(known_original_3563_inf=float(np.max(abs(retained))),
        known_original_3548_inf=float(np.max(abs(pp[:3548]))),
        known_original_12_inf=float(np.max(abs(pp[3584:3596]))),
        known_original_3_inf=float(np.max(abs(pp[3596:]))),
        calculated_pressure36_inf=float(np.max(abs(pp[3548:3584]))),
        new_projected_inf=float(np.max(abs(pp))),original_pressure36_inf=None,
        unsupported_original_stationarity=True,original_scientific_acceptance=None)


def endpoint_arrays(a,probe,item):
    path=a.out/io.safe(item['member'])
    require(path.stat().st_size==item['bytes'] and probe.digest(path)==item['sha256'],
            'Different measured coefficient/gradient container')
    with np.load(path,allow_pickle=False) as b:
        require(set(b.files)==set(item['arrays'])==
                {'x','d','shell_gradient','new_projected_total'},'Different measured coefficient members')
        values={k:b[k].copy() for k in b.files}
    for key,v in values.items():
        require(item['arrays'][key]['raw']==raw(v) and np.isfinite(v).all(),
                'Different retained physical payload '+key)
    x,d,gs,pp=(values[k] for k in ('x','d','shell_gradient','new_projected_total'))
    require(x.shape==gs.shape==(3606,) and np.array_equal(d,np.zeros(2)) and pp.shape==(3599,),
            'Different retained point dimensions')
    return x,d,gs,pp


def inherited_trial(a,probe,frame,carry,point,guard):
    path=a.out/carry.ROOT/'decision.json'
    if not path.is_file():
        record,gs,pp=carry.complete_pending(a,probe,frame.ctrl,frame.make,frame.origin,point,guard)
    else:record=json.loads(path.read_bytes())
    x,d,gs,pp=endpoint_arrays(a,probe,record['arrays'])
    root=a.out/carry.ROOT
    transfer=json.loads((root/'transfer.json').read_bytes())
    rule=frame.make(5,4096,32,0.)
    try:
        old_id,new_id=carry.cursor_identity(frame.ctrl,frame.origin,point,rule)
    finally:
        rule.stream.close()
    cursor=root/'physical_trial'/carry.RULE/carry.PART
    from_old,old_arrays=carry.read_cursor(point.partial,old_id)
    to_new,unchanged=carry.read_cursor(root/'transfer_initial.npz',new_id)
    finished,final=carry.read_cursor(cursor,new_id)
    require(transfer['old_identity']==probe.plain(old_id) and
            transfer['new_identity']==probe.plain(new_id) and
            from_old['next_tile']==record['original_done']==1172 and
            to_new==dict(from_old,identity=carry.encode(new_id)) and
            all(raw(old_arrays[k])==raw(unchanged[k]) for k in old_arrays) and
            record['cursor']==probe.file_ref(cursor,a.out) and
            finished['next_tile']==record['final_done']==2218 and raw(final['gradient'])==raw(gs) and
            record['original_direction']==point.audit['direction'] and
            record['old_radius']==point.owner['radius'] and
            1172<=record['entered_done']<=2218,'Different resumed physical sums or measured endpoint')
    r=record['measured'];physical=[raw(x),raw(d)];slope=point.slope
    energy=1000*r['total_potential_J']
    work=energy-point.parent_energy
    permitted=bool(r['proper_pose'] and r['constraint_residual']<1.e-7 and
                   np.isfinite(pp).all() and work<=1.e-4*point.alpha*slope)
    require(record['trial']==physical==point.audit['trial']==[r['x_sha256'],r['d_sha256']] and
            record['parent']==point.audit['parent'] and r['source_rule']==carry.RULE and
            record['slope_Nmm']==slope and record['alpha']==point.alpha and
            r['operator_identity']==frame.ctrl.operator_identity and
            r['projected_inf']==float(np.max(abs(pp))) and
            record['old_parent_energy_Nmm']==point.parent_energy and
            record['actual_trial_energy_Nmm']==energy and record['ordinary_difference_Nmm']==work and
            record['armijo_Nmm']==1.e-4*point.alpha*slope and
            record['paired_work_Nmm'] is None and record['accepted'] is permitted and
            record['physical_accepted_count']==13+int(permitted) and
            record['source_bounds_supported'] is False and
            record['retained_physical_point']==(physical if permitted else point.audit['parent']),
            'Different committed original-slope physical decision')
    return record


def epoch_seed(a,probe,frame,point,decision):
    """Never use the old reduced pairs or project an old step with the new W."""
    folder=a.out/PROPOSALS
    document=folder/'initial.json'
    if not document.exists():
        if decision['accepted']:
            item=decision['arrays']
            x,d,gs,pp=endpoint_arrays(a,probe,item)
            row=decision['measured']
            role='actual accepted short trial in its saved physical coordinates'
        else:
            from contact_source_predict_correct_4f20805d import ShellRule
            class NoMaterialPass:
                def evaluate(self,x):raise ValueError('Accepted shell integration is prohibited')
            x,d,gs=frame.x,frame.d,frame.saved_gs
            rule=ShellRule(NoMaterialPass(),'g5t4096')
            rule.bind_signed(x,1000*frame.response['shell_J'],gs,frame.response)
            _,pp,row=frame.ctrl.read(rule,x,d)
            require(rule.traversals==0 and rule.hits==1 and
                    abs(row['total_potential_J']-frame.response['total_potential_J'])<1.e-12,
                    'Different retained physical potential at the original 13-step point')
            item=probe.array_file(folder/'existing_shell_source.npz',a.out,
                                  dict(x=x,d=d,shell_gradient=gs,new_projected_total=pp))
            role='old physical 13-step point; saved shell gradient and a new contact read in the new chart'
        probe.save(document,dict(operator=frame.ctrl.operator_identity,prior_trial=decision['trial'],
            role=role,physical_point=[raw(x),raw(d)],observed=row,source=item,
            physical_prefix=decision['physical_accepted_count'],radius=decision['next_search_radius'],
            historical_reduced_pairs_used=0,old_projected_force_used_as_new=False,
            stationarity=measurements(pp)))
    registered=json.loads(document.read_bytes())
    x,d,gs,pp=endpoint_arrays(a,probe,registered['source'])
    row=registered['observed']
    require(registered['operator']==row['operator_identity']==frame.ctrl.operator_identity and
            registered['physical_prefix']==decision['physical_accepted_count'] and
            registered['radius']==decision['next_search_radius'] and
            registered['physical_point']==[raw(x),raw(d)]==decision['retained_physical_point'] and
            [row['x_sha256'],row['d_sha256']]==registered['physical_point'] and
            row['projected_inf']==float(np.max(abs(pp))) and registered['stationarity']==measurements(pp)
            and registered['historical_reduced_pairs_used']==0 and
            registered['old_projected_force_used_as_new'] is False,'Different fresh numerical epoch')
    if decision['accepted']:
        require(registered['source']==decision['arrays'] and row==decision['measured'],
                'Different accepted saved trial')
    else:
        require(raw(gs)==raw(frame.saved_gs) and raw(x)==raw(frame.x) and raw(d)==raw(frame.d),
                'Different retained old physical field or shell source')
    return registered,x,d,gs,pp


def current_measurement(old,a,frame,seed,guard):
    """Use the original 235b measured g5t4096 body for every unobserved point."""
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    start,x,d,gs,pp=seed
    r=start['observed']
    def at_start():
        return dict(rule='g5t4096',x=raw(x),d=raw(d),source=start['source']),(
            1000*r['total_potential_J'],pp,r,gs)
    text=inspect.getsource(old.correct)
    opening='    def measure(xx,dd,order,nt=4096):'
    close='    xx,dd,meta,v=trust_steps(a,p,ctrl,x,d,guard,measure,result,output)'
    require(text.count(opening)==text.count(close)==1,'Different measured correction endpoints')
    source=opening+text.split(opening,1)[1].split(close,1)[0]
    begin="        if same and tag=='g5t4096':"
    end="        record=folder/'observed.json'"
    require(source.count(begin)==source.count(end)==1,'Different genuine original field dispatch')
    before,tail=source.split(begin,1)
    removed,after=tail.split(end,1)
    added="        check(tag=='g5t4096','Changed original primary source')\n        if same:return at_start()\n"
    updated=before+added+end+after
    require(updated.replace(added,begin+removed)==source,'Unexpected original scalar integration edit')
    import textwrap
    ns=dict(old.correct.__globals__,preserve_arrays=preserve_arrays,a=a,ctrl=frame.ctrl,
            x=x,d=d,make=frame.make,origin=frame.origin,guard=guard,at_start=at_start)
    exec(compile(textwrap.dedent(updated),str(HERE)+'::original_g5t4096','exec'),ns)
    return ns['measure']


def solve_new_coordinates(a,probe,frame,carry,seed,guard):
    """Continue with fresh reduced coordinates. No proposal or secant from the old frame is used."""
    old=io.module(CORRECTION)
    recovery=io.module(carry.SEARCH);common=io.module(carry.COMMON)
    require(old.common is common and io.module(GRAM).previous is recovery,
            'Different original search, correction or radial operator')
    for ref in (TRUST,TANGENT):io.module(ref)
    initial,x,d,_,_=seed
    physical_prefix=initial['physical_prefix']
    require(physical_prefix in (13,14) and frame.ctrl.shell._reference is None,
            'Unsupported proposal chart or missing original trial decision')
    child=copy(a);child.out=a.out/PROPOSALS
    endpoint=probe.digest(child.out/'initial.json')
    p=dict(endpoint=endpoint)
    measure=current_measurement(old,child,frame,seed,guard)
    prior=io.doc(carry.CURRENT)
    # Preserve the original order of the two large products, then the measured
    # three-column Gram substitution. This matrix is solely the new BFGS seed.
    guard()
    W=frame.ctrl.W
    new_metric=W.T@frame.model_H@W
    new_metric[-3:,-3:]=frame.local.T@frame.fine_gram@frame.local
    new_metric=(new_metric+new_metric.T)/2
    require(new_metric.shape==(3599,3599) and np.isfinite(new_metric).all(),
            'Invalid new preconditioner')
    progress=dict(schema=SCHEMA,entry=frame.receipt['references'],new_model_raw=raw(new_metric),
        model_role='BFGS proposal only. No missing historic pressure column or old natural matrix is supplied.',
        endpoint=endpoint,new_coordinate_operator=frame.ctrl.operator_identity,
        inherited_physical_prefix=physical_prefix,old_reduced_directions_and_secants_used=0,
        original_scale_stationarity=None,original_pressure_reference_recovered=False,
        acceptance_final=None,accepted_updates=[])
    output=child.out/'progress.json'
    probe.save(child.out/'proposal_metric.json',progress)
    core=inspect.getsource(common.after)
    swap=recovery.replace
    # The original reader-facing single scalar controls and all trust/Armijo
    # operations remain. Only the proposal seed, indexing and optimizer-only
    # stop interpretation differ. No final scientific acceptance is called.
    edits=[
        ('    baseHs=ctrl.W.T@ctrl.shell._reference@ctrl.W','    baseHs=new_metric'),
        ('    radius=2.','    radius=starting_radius'),
        ('for it in range(len(result[\'accepted_updates\']),80):',
         'for it in range(physical_prefix+len(result[\'accepted_updates\']),80):'),
        ('            if ctrl.allowed(v[2]):break',
         '            if ctrl.allowed(v[2]):\n                result["search_stop_only"]="proposed coordinates reached solver tolerance; original pressure unresolved"\n                break')]
    for before,after in edits:core=swap(core,before,after)
    original=inspect.getsource(recovery.return310)
    begin='    latest={}'
    last='    child=copy(a);child.plan=BASE/params[\'plan\'][0];child.plan_sha256=params[\'plan\'][1]'
    require(original.count(begin)==original.count(last)==1,'Different ab27 search transaction boundary')
    body=begin+original.split(begin,1)[1].split(last,1)[0]
    body=swap(body,'    core=inspect.getsource(old.common.after)','    core=registered_core')
    # The original ab27 function supplies the generated 235b trust_steps with a
    # detached globals dictionary. Supply only the new seed, radius and offset.
    body=swap(body,"'env=dict(common.after.__globals__,proposal=proposal,search=search,decision=decision,latest=latest)'",
        "'env=dict(common.after.__globals__,proposal=proposal,search=search,decision=decision,latest=latest,new_metric=new_metric,starting_radius=starting_radius,physical_prefix=physical_prefix)'")
    body=swap(body,'scope=dict(old.trust_steps.__globals__,core=core,search=search,decision=decision,latest=latest)',
        'scope=dict(old.trust_steps.__globals__,core=core,search=search,decision=decision,latest=latest,new_metric=new_metric,starting_radius=starting_radius,physical_prefix=physical_prefix)')
    code='def build(a,receipt):\n'+body+"    return scope['trust_steps']\n"
    env=dict(recovery.return310.__globals__,old=old,cur=prior['accepted_field'],
             registered_core=core,new_metric=new_metric,starting_radius=initial['radius'],
             physical_prefix=physical_prefix)
    exec(compile(code,str(HERE)+'::reduced_search','exec'),env)
    solver=env['build'](child,prior)
    xx,dd,data,v=solver(child,p,frame.ctrl,x,d,guard,measure,progress,output)
    require(raw(xx)==v[2]['x_sha256'] and raw(dd)==v[2]['d_sha256'] and
            v[2]['operator_identity']==frame.ctrl.operator_identity and v[2]['source_rule']=='g5t4096',
            'Different current measured point')
    progress.update(new_coordinate_primary=data,new_coordinate_current=v[2],projected_components=measurements(v[1]),
                    total_physical_updates=physical_prefix+len(progress['accepted_updates']))
    probe.save(output,progress)
    probe.save(a.out/PROGRESS,progress)


def run(a):
    p,origin=registration(a)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    frame_source=io.module(FRAME);probe=io.module(frame_source.OBSERVER)
    carry=io.module(CARRY);provider=io.module(probe.PROVIDER)
    probe.save(a.out/ORIGIN,origin)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Retained the measured return-310 material cursor')
    restore(a,origin,provider)
    with frame_source.measured_frame(a,p['measured_archive'],guard) as frame:
        point=carry.inspect_trial(a,probe,frame.archive,frame.x,frame.d,frame.original_projected)
        decision=inherited_trial(a,probe,frame,carry,point,guard)
        seed=epoch_seed(a,probe,frame,point,decision)
        solve_new_coordinates(a,probe,frame,carry,seed,guard)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--tile-rings',type=int,required=True)
    parser.add_argument('--minutes',type=float,required=True)
    parser.add_argument('--kernel-cache-mib',type=float,required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    a=parser.parse_args()
    f=io.module(FRAME);probe=io.module(f.OBSERVER);provider=io.module(probe.PROVIDER)
    try:
        transport=provider.module(provider.TRANSPORT);limits=provider.module(provider.RATE)
        require(provider.digest(Path(transport.recover.__file__))==limits.ORIGINAL_SHA256,
                'Different actual archive helper')
        opener=urllib.request.OpenerDirector.open
        waiter=limits.RateWait(opener,time.time()+limits.WAIT_BUDGET_SECONDS)
        def limited(self,url,*args,**kwargs):
            return waiter.open(self,url,*args,**kwargs)
        with patch.object(urllib.request.OpenerDirector,'open',limited):run(a)
    except Exception as exc:
        probe.save(a.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
                   original_pressure_reference_recovered=False,scientific_acceptance=None))
        raise


if __name__=='__main__':
    main()
