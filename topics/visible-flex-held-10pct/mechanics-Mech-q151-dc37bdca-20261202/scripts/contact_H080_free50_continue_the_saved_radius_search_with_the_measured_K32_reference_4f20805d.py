"""Retain direction 53 and restore the original conditional radius growth later.

The real outer execution is distinct from the unchanged f0bf proposal epoch.
Only accepted TOTAL directions i >= 54 use the original aa4f radius branches.
Direction 54 starts with the radius left by the unchanged direction-53 rule;
direction 55 is the first that can use a radius expanded by this policy.
"""
import argparse
import inspect
import access_H080_free50_native_controls_from_the_measured_K32_reference_4f20805d as native_reference
import json
from pathlib import Path
from types import FunctionType, MethodType

import contact_H080_fixed_free50_new_directions_from_recent_positive_total_gradient_pairs_4f20805d as original

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PARENT=['scripts/contact_H080_fixed_free50_new_directions_from_recent_positive_total_gradient_pairs_4f20805d.py',
        'f0bf2436645a28c2764ee8f0b15d241fdcd7f4a48e90bab48b0983e3d618418c']
OUTER_SCHEMA='q151-H080-free50-future-conditional-radius-outer-v1'
RADIUS_SCHEMA='q151-H080-free50-original-conditional-radius-after53-v1'
FIRST=54
DIRECTION_POLICY='future_conditional_radius_policy.json'
UPDATE_PREFIX='future_conditional_radius_accepted_'
ANCHOR=['results/runs/48327497445/extension-1-read-H080-free50-548-total-gradient-field-and-material-cursors/output/current_H080_free50_recent_total_gradient_field_and_preserved_searches.json',
        '0cb0dfa82cb3f500a41c6fc9d5a763bd9a47588db06cf9aae0dc901a2ba4c782']
ANCHOR_REQUEST=['parameters/contact_H080_fixed_free50_continue_47_accepted_steps_and_913_uniform_tiles_4f20805d.json',
                'f21e65add8169771b3b27db8eb4ab74e5557f1b0298bfcdba1f310dfe9132844']
EVIDENCE=['results/runs/48342876840/extension-1-receive-H080-free50-original-570-saved-model-JSON/output/original_570_model_reader/H080_free50_actual_saved_recent_models_and_ordinary_decisions.json',
          '5fc21814f8f43d35adb01883a6b10a905ca0c40079dd9d4b7e8c6a3fbb9e5650']
SCHEMA=original.SCHEMA
LEGACY,HELPER,POLICY,CORE,PRIOR,PHYSICAL,NATIVE=(original.LEGACY,original.HELPER,original.POLICY,
    original.CORE,original.PRIOR,original.PHYSICAL,original.NATIVE)
NATIVE_PATH=original.NATIVE_PATH
EPOCH,MODELS,ORIGIN,RESTORED,INNER=(original.EPOCH,original.MODELS,original.ORIGIN,original.RESTORED,original.INNER)
STOP='H080_free50_future_conditional_radius_outer_stop.json'
check,digest,encoded,local,signed,module,save,source_ref=(original.check,original.digest,original.encoded,
    original.local,original.signed,original.module,original.save,original.source_ref)
TOTAL='recent positive total-gradient L-BFGS'


REFERENCE_HELPER = ["scripts/access_H080_free50_native_controls_from_the_measured_K32_reference_4f20805d.py","0cb31a29e6256a7280a72ef8e59edb5fe25121a0dc528fe7d209a45edcfa86db"]
REFERENCE_REQUEST = ["parameters/access_H080_free50_native_controls_from_the_measured_K32_reference_4f20805d.json","d16b7172245b84867f9efb0104f17600721aa67032e896f78595dc04e83ddd0b"]


def entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def cloned(fn,**values):
    check(fn.__closure__ is None,'Unexpected closure in the signed original implementation')
    out=FunctionType(fn.__code__,dict(fn.__globals__,**values),fn.__name__,fn.__defaults__)
    out.__kwdefaults__=fn.__kwdefaults__
    return out


def adapted(fn,changes,**values):
    before=inspect.getsource(fn);body=before
    for old,new in changes:
        check(body.count(old)==1,'Different original future-radius adaptation point')
        body=body.replace(old,new)
    reverse=body
    for old,new in reversed(changes):
        check(reverse.count(new)==1,'Ambiguous original future-radius adaptation')
        reverse=reverse.replace(new,old)
    check(reverse==before,'Changed an unregistered original implementation')
    scope=dict(fn.__globals__,**values)
    exec(compile(body,str(HERE)+'::'+fn.__name__,'exec'),scope)
    out=scope[fn.__name__]
    out.__defaults__,out.__kwdefaults__=fn.__defaults__,fn.__kwdefaults__
    return out


def radius_epoch(p):
    check(p['proposal_source']==PARENT and p['radius_first_direction']==FIRST and
          p['radius_anchor']==ANCHOR and p['radius_evidence']==EVIDENCE,
          'Different future-only conditional-radius contract')
    return dict(schema=RADIUS_SCHEMA,entry=entry(),proposal_source=PARENT,proposal_helper=HELPER,
        proposal_policy=POLICY,original_corrector=PRIOR,original_physical_corrector=PHYSICAL,
        anchor_received=ANCHOR,anchor_producer_request=ANCHOR_REQUEST,evidence=EVIDENCE,
        first_updated_direction=FIRST,protected_through_direction=FIRST-1,
        first_possible_expanded_input_direction=FIRST+1,
        growth=dict(alpha=1.,minimum_norm_over_radius=.65,multiplier=2.,maximum_radius=100.),
        initial_radius_reset=False,proposal_algorithm_changed=False,scientific_acceptance_changed=False,
        energy_difference='original ordinary trial-minus-parent potential; no paired work')


def proposal_stable(p):
    q={k:v for k,v in original.stable_plan(p).items()
       if k not in ('proposal_source','radius_first_direction','radius_anchor','radius_evidence')}
    q.update(schema=original.SCHEMA,entry=PARENT)
    return q


def job_registration(ref):
    return cloned(original.job_registration,HERE=HERE,BASE=BASE)(ref)


def marker(ref,p,epoch,run,source):
    reg,job=job_registration(ref)
    check(signed(ref)==p,'Different actual future-radius request')
    return dict(schema=OUTER_SCHEMA,entry=entry(),epoch=epoch,request=ref,job=reg,case=job['name'],
        run_id=int(run),source_commit=source,proposal_source=PARENT,radius_policy_epoch=radius_epoch(p))


def read_plan(ref):
    check(Path(original.__file__).resolve()==local(PARENT),'Different original TOTAL proposal implementation')
    p=signed(ref)
    check(p['schema']==OUTER_SCHEMA and p['entry']==entry(),'Different true future-radius producer')
    radius=radius_epoch(p)
    before,inner,root,_,frozen,old_epoch,epoch=original.read_plan(ANCHOR_REQUEST)
    check(proposal_stable(p)==original.stable_plan(before),'Changed the original proposal or physical contract')
    anchor=signed(ANCHOR);previous=signed(p['received'])
    anchor_field,last_field=original.accepted(anchor),original.accepted(previous)
    anchor_marker=original.marker(ANCHOR_REQUEST,before,epoch,anchor['archive']['run_id'],
                                  anchor['archive']['source_commit'])
    check(anchor['producer']==PARENT and anchor['producer_request']==ANCHOR_REQUEST and
          anchor['producer_job']==anchor_marker['job'] and anchor['recent_total_gradient_origin']==anchor_marker and
          len(anchor_field['history'])==53 and
          last_field['history'][:53]==anchor_field['history'] and
          p['archive']==previous['archive'] and
          p['expected_parent_execution']==[p['archive'][k] for k in ('run_id','job_id','source_commit')],
          'Different real fifty-three-step source or accepted lineage')
    evidence=signed(EVIDENCE)
    check(evidence['received']==ANCHOR and evidence['physical_archive']==anchor['archive'] and
          evidence['original_producer']==anchor_marker and evidence['accepted_steps']==53 and
          evidence['current_point']==anchor['current_x_d'] and evidence['current_radius']==anchor_field['state']['radius'] and
          evidence['retained_current_direction']==anchor['search']['latest_direction'] and
          evidence['model_count']==19 and len(evidence['models'])==19 and
          evidence['models'][-1]['i']==53 and evidence['models'][-1]['decisions']==[] and
          evidence['new_integrations']==evidence['new_equilibria']==evidence['new_directions']==0,
          'Different actual saved-model evidence')
    if p['received']==ANCHOR:
        check(previous==anchor and p['previous_outer_request']==ANCHOR_REQUEST,
              'Different first future-radius predecessor')
    else:
        prior_ref=p['previous_outer_request'];prior=signed(prior_ref)
        check(original.stable_plan(prior)==original.stable_plan(p) and
              previous['producer']==entry() and previous['producer_request']==prior_ref and
              previous['radius_policy_epoch']==radius and previous['radius_policy_records_verified'] is True,
              'Different resumed future-radius producer')
        expected=marker(prior_ref,prior,epoch,p['archive']['run_id'],p['archive']['source_commit'])
        check(previous['recent_total_gradient_origin']==expected and previous['producer_job']==expected['job'],
              'Different real resumed outer execution')
    return p,inner,root,previous,frozen,old_epoch,epoch


def is_radius_member(name):
    path=Path(name)
    return (path.parts[:1]==(EPOCH,) and len(path.parts)==3 and
            (path.name==DIRECTION_POLICY or path.name.startswith(UPDATE_PREFIX)))


def member_location(name):
    path=Path(name)
    check(is_radius_member(name) and path.as_posix()==name and not path.is_absolute() and
          '..' not in path.parts and path.parts[1].isdigit() and int(path.parts[1])>=FIRST and
          path.suffix=='.json','Different conditional-radius member location')
    return int(path.parts[1])


def restore_epoch(z,folder,p,inner,root,previous,frozen,old_epoch,epoch,legacy):
    original.restore_epoch(z,folder,p,inner,root,previous,frozen,old_epoch,epoch,legacy)
    expected=previous.get('radius_policy_members',[]) if previous['producer']==entry() else []
    actual=[]
    for name in sorted(n for n in z.namelist() if is_radius_member(n)):
        member_location(name)
        data=z.read(name)
        check(len(data)<100000,'Oversize conditional-radius member')
        actual.append([name,len(data),original.sha256(data).hexdigest()])
        check(source_ref(folder/name,folder)==actual[-1],'Changed retained conditional-radius bytes')
    check(actual==sorted(expected,key=lambda row:row[0]),'Different retained radius-policy source members')
    path=folder/RESTORED;proof=json.loads(path.read_bytes())
    proof.update(actual_outer_entry=entry(),proposal_source=PARENT,radius_policy_epoch=radius_epoch(p),
                 retained_radius_policy_members=actual,protected_through_direction=FIRST-1)
    save(path,proof)


def immutable(path,value):
    if path.is_file():
        check(path.read_bytes()==encoded(value),'Changed a retained conditional-radius record')
    else:
        save(path,value)


def direction_record(owner,ref,epoch):
    check(owner['mode']==TOTAL and owner['i']>=FIRST and owner['selector']==PARENT,
          'A legacy proposal was relabelled as a future-radius direction')
    return dict(schema=RADIUS_SCHEMA+'/direction',epoch_sha256=original.sha256(encoded(epoch)).hexdigest(),
        radius_producer=entry(),proposal_producer=PARENT,i=owner['i'],mode=owner['mode'],
        parent=[owner['x'],owner['d']],delta=owner['delta'],radius=owner['radius'],
        direction=ref,model=owner['choice']['model'])


def expected_radius(radius,alpha,norm):
    if alpha<.5:
        return max(1e-8,min(radius*.5,2*alpha*norm)),'original short-step contraction'
    if alpha==1 and norm>=.65*radius:
        return min(100.,2*radius),'original full boundary-step expansion'
    return radius,'original unchanged radius'


def capture_update(search,i,alpha,delta,radius,epoch):
    owner=search.record
    if owner['mode']!=TOTAL or i<FIRST:
        return
    np=search.np
    check(owner['i']==i and search.raw(delta)==owner['delta'],'Different accepted radius direction')
    norm=float(np.linalg.norm(delta));expected,reason=expected_radius(owner['radius'],alpha,norm)
    check(np.isfinite([norm,radius,alpha]).all() and expected==radius,
          'Different original conditional-radius result')
    folder=search.folder/str(i);root=search.folder.parent
    policy=source_ref(folder/DIRECTION_POLICY,root)
    decision=folder/('decision_'+float(alpha).hex()+'.json')
    row=json.loads(decision.read_bytes())
    check(row['i']==i and row['delta']==owner['delta'] and row['alpha']==alpha and row['accepted'] is True,
          'Different accepted ordinary-Armijo decision')
    value=dict(schema=RADIUS_SCHEMA+'/accepted',epoch_sha256=original.sha256(encoded(epoch)).hexdigest(),
        i=i,alpha=alpha,delta=owner['delta'],direction_policy=policy,decision=source_ref(decision,root),
        radius_before=owner['radius'],direction_norm=norm,radius_after=radius,branch=reason,
        committed_state_is_separately_checked=True,paired_work_Nmm=None,
        scientific_acceptance_changed=False)
    immutable(folder/(UPDATE_PREFIX+float(alpha).hex()+'.json'),value)


def radius_corrector(fn,epoch):
    before="if search.record['mode']=='new diagonal descent':radius="
    after=("if search.record['mode']=='new diagonal descent' or "
           "(search.record['mode']=='recent positive total-gradient L-BFGS' and search.record['i']<54):radius=")
    scope_before="    scope=dict(original.__globals__,search=search)"
    scope_after="""    acceptance="                result['accepted_updates'].append("
    check(body.count(acceptance)==1,'Different original accepted-radius observation point')
    body=body.replace(acceptance,"                observe_radius(search,it,alpha,delta,radius)\\n"+acceptance)
    scope=dict(original.__globals__,search=search,observe_radius=observe_radius)"""
    def observe(search,i,alpha,delta,radius):
        return capture_update(search,i,alpha,delta,radius,epoch)
    corrected=adapted(fn,[(before,after),(scope_before,scope_after)],observe_radius=observe)

    def bind(original_function,search):
        choose=search.choose
        def registered(self,ctrl,x,d,v,h,radius,i,direction):
            value=choose(ctrl,x,d,v,h,radius,i,direction)
            owner=self.record
            if owner['mode']==TOTAL and i>=FIRST:
                folder=self.folder/str(i);path=folder/DIRECTION_POLICY
                record=direction_record(owner,source_ref(folder/'direction.npz',self.folder.parent),epoch)
                if not path.exists():
                    check(not any(folder.glob('trial_*.npz')) and not any(folder.glob('decision_*.json')),
                          'A trial predates its new radius-policy registration')
                immutable(path,record)
            return value
        search.choose=MethodType(registered,search)
        return corrected(original_function,search)
    return bind


def run(a):
    check((a.minutes,a.tile_rings,a.kernel_cache_mib)==(270.,4,0.),
          'Different registered runtime options')
    ref=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    p=read_plan(ref)[0];epoch=radius_epoch(p)
    # entry, SCHEMA, make_epoch, model_file and all proposal functions in this
    # scope remain the original f0bf objects. Only real execution/restoration
    # and the explicitly future-only radius policy are supplied here.
    execute=cloned(original.run,HERE=HERE,read_plan=read_plan,job_registration=job_registration,
        marker=marker,restore_epoch=restore_epoch,
        protect_new_mode=lambda fn:radius_corrector(fn,epoch))
    check(Path(native_reference.__file__).resolve() == local(REFERENCE_HELPER) and
          digest(Path(native_reference.__file__)) == REFERENCE_HELPER[1], 'Different native-reference access')
    with native_reference.source_access(REFERENCE_REQUEST, a.out):
        return execute(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        import traceback
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
