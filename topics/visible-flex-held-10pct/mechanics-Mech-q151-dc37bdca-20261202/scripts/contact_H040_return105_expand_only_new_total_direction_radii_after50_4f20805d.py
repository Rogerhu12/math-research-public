"""Use the original model-quality radius rule for future TOTAL directions.

The signed proposal epoch, all completed states and direction 50 retain their
original source. A separate radius-policy epoch starts only at direction 51.
The original scalar model, thresholds, material work and acceptance are used.
"""
import argparse
import inspect
import json
from pathlib import Path
import traceback
from types import FunctionType
from zipfile import ZipFile

import contact_H040_return105_resume_recent_total_gradients_with_the_unique_direction_record_4f20805d as prior

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H040-return105-total-radius-continuation-v1'
RADIUS_SCHEMA='q151-H040-return105-total-radius-policy-epoch-v1'
RADIUS_DIRECTION='total_radius_policy_direction.json'
PARENT=['scripts/contact_H040_return105_resume_recent_total_gradients_with_the_unique_direction_record_4f20805d.py',
        'bc996027687b5737a867a1059a10b4f8f6dafce0dd4f6bd92dca2e5d53dd030d']
RADIUS_POLICY=["parameters/contact_H040_return105_allow_measured_radius_expansion_after_direction50_policy_4f20805d.json","b3aa5aef40dbe23330b4789b4f59c8e862e353bc460c7a56fb841b6b8fd4ee8d"]
QUALITY,READER,HELPER,POLICY,LEGACY,NATIVE=(prior.QUALITY,prior.READER,prior.HELPER,prior.POLICY,prior.LEGACY,prior.NATIVE)
ORIGIN,RESTORED,STOP=prior.ORIGIN,prior.RESTORED,prior.STOP
original=prior.original
check,digest,save,encoded,fixed,signed,imported=(prior.check,prior.digest,prior.save,prior.encoded,
    prior.fixed,prior.signed,prior.imported)
inner_request=prior.inner_request


def own():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def adapted(fn,changes,**values):
    body=inspect.getsource(fn);before=body
    check(fn.__closure__ is None,'Unexpected closure in the registered original entry')
    for old,new in changes:
        check(body.count(old)==1,'Different original radius adaptation point')
        body=body.replace(old,new)
    reverse=body
    for old,new in reversed(changes):
        check(reverse.count(new)==1,'Ambiguous original radius adaptation')
        reverse=reverse.replace(new,old)
    check(reverse==before,'Unexpected retained scientific implementation change')
    scope=dict(fn.__globals__,**values)
    exec(compile(body,str(HERE)+'::'+fn.__name__,'exec'),scope)
    result=scope[fn.__name__]
    result.__defaults__,result.__kwdefaults__=fn.__defaults__,fn.__kwdefaults__
    return result


def radius_contract(c):
    check(Path(prior.__file__).resolve()==fixed(PARENT),'Different original TOTAL producer')
    q=c['q'];p=signed(RADIUS_POLICY)
    check(q['radius_policy']==RADIUS_POLICY and
          p['schema']=='q151-H040-return105-total-radius-policy-v1' and
          (p['first_new_direction'],p['protected_through_direction'])==(51,50) and
          p['actual_total_direction_mode']==c['helper'].MODE and
          p['proposal_worker']==PARENT and p['proposal_helper']==HELPER and p['proposal_policy']==POLICY and
          p['radius_implementation']==c['quality_epoch']['helper'] and
          p['radius_thresholds']==c['quality_epoch']['policy'] and
          p['new_total_protected_radius_mode'] is False and
          p['proposal_algorithm_changed'] is False and p['existing_direction_changed'] is False and
          p['current_radius_changed'] is False and p['source_integrations_for_policy']==0 and
          p['scientific_acceptance_changed'] is False,
          'Different future-only radius contract')
    anchor=c['helper'].expand_receipt(p['anchor_received'])
    check(anchor['source_read_complete'] is True and anchor['source_reader_error'] is None and
          anchor['accepted_prefix_matches'] is True and len(anchor['accepted_steps'])==50 and
          anchor['physical_archive']==p['anchor_archive'] and
          c['parent']['accepted_steps'][:50]==anchor['accepted_steps'],
          'Different real fifty-step source or retained accepted prefix')
    epoch=dict(schema=RADIUS_SCHEMA,entry=own(),policy=RADIUS_POLICY,
        proposal_worker=PARENT,proposal_helper=HELPER,proposal_policy=POLICY,
        original_radius_helper=p['radius_implementation'],original_radius_policy=p['radius_thresholds'],
        anchor_received=p['anchor_received'],anchor_archive=p['anchor_archive'],first_new_direction=51,
        protected_through_direction=50,proposal_algorithm_changed=False,scientific_acceptance_changed=False)
    previous=c['previous']
    if q['received']==p['anchor_received']:
        check(q['archive']==p['anchor_archive'] and q['previous_readback']==p['anchor_readback'] and
              previous['physical_worker']==PARENT,
              'Different first radius-policy predecessor')
    else:
        check(previous['physical_worker']==own() and previous['radius_policy_epoch']==epoch and
              previous['radius_policy_records_verified'] is True,
              'Different resumed radius-policy producer')
    return dict(policy=p,epoch=epoch)


def settings(ref):
    fn=adapted(prior.settings,[
        ('epoch=dict(schema=SCHEMA,entry=own,helper=HELPER,policy=POLICY,native_access=NATIVE,',
         'epoch=dict(schema=LEGACY_SCHEMA,entry=LEGACY_ENTRY,helper=HELPER,policy=POLICY,native_access=NATIVE,')],
        HERE=HERE,BASE=BASE,SCHEMA=SCHEMA,LEGACY_SCHEMA=prior.SCHEMA,LEGACY_ENTRY=PARENT)
    c=fn(ref)
    c['radius_contract']=radius_contract(c)
    return c


def actual_job(ref):
    fn=FunctionType(prior.actual_job.__code__,dict(prior.actual_job.__globals__,HERE=HERE,BASE=BASE),
                    prior.actual_job.__name__,prior.actual_job.__defaults__)
    return fn(ref)


def expected_marker(ref,c,jobref,job,execution):
    fn=adapted(prior.expected_marker,[],SCHEMA=SCHEMA)
    marker=fn(ref,c,jobref,job,execution)
    marker.update(radius_policy=RADIUS_POLICY,radius_policy_epoch=c['radius_contract']['epoch'],
        original_total_producer=PARENT,
        numerical_change='Only new TOTAL directions i>=51 use the original unprotected quality-radius rule.',
        proposal_algorithm_changed=False,current_direction_or_radius_reset=False)
    return marker


def policy_record(contract,total,source):
    return dict(schema=RADIUS_SCHEMA+'/direction',epoch=contract['epoch'],owner=total['owner'],
        direction_member=total['direction_member'],model_member=total['model_member'],
        total_quality_member=source,actual_mode=total['owner']['mode'],
        radius_function='original quality_radius without TOTAL protected-mode extension',
        source_integrations_for_policy=0,scientific_acceptance_changed=False)


def checked_parent(a,c):
    proof=prior.checked_parent(a,c)
    entries=[]
    with ZipFile(a.grid_dir/'same_return105_search.zip') as z:
        for name in sorted(z.namelist()):
            if not name.startswith(c['legacy'].HISTORY+'/') or Path(name).name!=RADIUS_DIRECTION:continue
            i=int(Path(name).parts[-2]);body=z.read(name)
            check(i>=51 and name==c['legacy'].HISTORY+'/'+str(i)+'/'+RADIUS_DIRECTION and len(body)<100000,
                  'Different radius-policy member location')
            value=json.loads(body)
            check(value['epoch']==c['radius_contract']['epoch'] and value['owner']['i']==i,
                  'Different retained radius-policy direction')
            entries.append(dict(member=name,bytes=len(body),sha256=prior.sha256(body).hexdigest()))
    before=c['previous'].get('radius_policy_members',[])
    check(entries==sorted(before,key=lambda r:r['member']),'Changed signed prior radius-policy members')
    proof['retained_radius_policy_members']=entries
    return proof


def radius_search_class(legacy,quality,quality_epoch,proposal_epoch,contract):
    helper=imported(HELPER)
    base=helper.search_class(legacy,quality,quality_epoch,proposal_epoch)
    np,raw=legacy.np,legacy.raw

    class RadiusSearch(base):
        def choose(self,ctrl,x,d,v,h,radius,i,direction):
            self.radius_policy_direction=None
            result=super().choose(ctrl,x,d,v,h,radius,i,direction)
            name=self.folder/str(i)/RADIUS_DIRECTION
            if self.total_quality is None or i<51:
                check(not name.exists(),'A legacy direction was relabelled with the new radius rule')
                return result
            source=helper.reference(self.folder/str(i)/helper.DIRECTION,self.out)
            value=policy_record(contract,self.total_quality,source)
            if not name.exists():
                check(not any((self.folder/str(i)).glob(helper.TRIAL+'*.json')),
                      'A trial predates its declared future radius rule')
            helper.save(name,value,immutable=True)
            self.radius_policy_direction=helper.reference(name,self.out)
            return result

        def updated_radius(self,i,alpha,delta,radius):
            if self.total_quality is None or i<51:
                return super().updated_radius(i,alpha,delta,radius)
            check(self.radius_policy_direction is not None and
                  self.total_accepted is not None and self.record['i']==i and
                  self.record['delta']==raw(delta) and self.record['radius']==radius,
                  'Different accepted future TOTAL radius source')
            name,record=self.total_accepted
            check(record['original_accepted'] is True and record['alpha']==alpha,
                  'Different original accepted trial')
            norm=float(np.linalg.norm(delta));mode=self.record['mode']
            check(mode==helper.MODE,'Different actual TOTAL mode')
            value,reason=quality.quality_radius(quality.policy(),mode,alpha,norm,radius,record['model'])
            record.update(radius_after=float(value),radius_reason=reason,radius_update_norm=norm,
                radius_update_mode=mode,radius_policy=RADIUS_POLICY,
                radius_policy_direction=self.radius_policy_direction)
            quality.save(name,record)
            return value

    return RadiusSearch


def run(a):
    fn=adapted(prior.run,[
        ("for item in proof['retained_total_models']:",
         "for item in proof['retained_total_models']+proof['retained_radius_policy_members']:"),
        ("quality_class=helper.search_class(legacy,quality,c['quality_epoch'],c['epoch']))",
         "quality_class=radius_search_class(legacy,quality,c['quality_epoch'],c['epoch'],c['radius_contract']))")],
        HERE=HERE,settings=settings,actual_job=actual_job,expected_marker=expected_marker,
        checked_parent=checked_parent,radius_search_class=radius_search_class)
    return fn(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
