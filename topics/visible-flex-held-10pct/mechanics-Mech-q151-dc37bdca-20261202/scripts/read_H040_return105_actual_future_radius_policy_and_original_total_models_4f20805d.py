"""Read actual future-radius records and all original return-105 science.

The original TOTAL model and material reader remain intact. Only its radius
formula audit dispatches by the separately signed per-direction policy source.
"""
import argparse
import inspect
from pathlib import Path
from types import FunctionType

import read_H040_return105_recent_total_gradients_after_the_unique_direction_record_fix_4f20805d as original
import contact_H040_return105_expand_only_new_total_direction_radii_after50_4f20805d as worker

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-return105-total-radius-producer-material-readback-v1'
ORIGINAL=['scripts/read_H040_return105_recent_total_gradients_after_the_unique_direction_record_fix_4f20805d.py',
          '05106875f342a64fa8677d6c88cc00e9b7fb8950a6c6f6329ee25cc3e855d785']
WORKER=["scripts/contact_H040_return105_expand_only_new_total_direction_radii_after50_4f20805d.py","cbd2ed6225da7288c5c901f0e2af47e73ccbcfbf4c3de4e95da53005503cec33"]
OUTER_AUDIT=original.OUTER_AUDIT
check=original.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),original.strict.digest(HERE)]


def radius_value(reader,i,t,alpha,model):
    if i<51:
        check(i not in reader.radius_directions and 'radius_policy' not in t and
              'radius_policy_direction' not in t,'A retained trial acquired a new radius rule')
        return reader.proposal.protected_radius(reader.helper,reader.helper.policy(),t['radius_update_mode'],
            alpha,t['radius_update_norm'],t['radius_before'],model)
    check(i in reader.radius_directions and t['radius_policy']==worker.RADIUS_POLICY and
          t['radius_policy_direction']==reader.radius_directions[i]['source'],
          'Different true source of the future TOTAL radius update')
    return reader.helper.quality_radius(reader.helper.policy(),t['radius_update_mode'],
        alpha,t['radius_update_norm'],t['radius_before'],model)


def producer_class():
    check(Path(original.__file__).resolve()==original.strict.fixed(ORIGINAL) and
          Path(worker.__file__).resolve()==original.strict.fixed(WORKER),
          'Different signed original reader or actual radius-policy producer')
    body=inspect.getsource(original.Producer);before=body
    old=("value,reason=self.proposal.protected_radius(self.helper,self.helper.policy(),t['radius_update_mode'],\n"
         "                    alpha,t['radius_update_norm'],t['radius_before'],model)")
    new="value,reason=radius_value(self,i,t,alpha,model)"
    check(body.count(old)==1,'Different original protected-radius audit call')
    body=body.replace(old,new)
    check(body.count(new)==1 and body.replace(new,old)==before,'Changed original material or model verification')
    scope=dict(original.Producer.__init__.__globals__,worker=worker,WORKER=WORKER,HERE=HERE,
               SCHEMA=SCHEMA,entry=entry,radius_value=radius_value)
    exec(compile(body,str(HERE)+'::original_total_producer_checks','exec'),scope)
    base=scope['Producer']

    class RadiusProducer(base):
        def __init__(self,p,request):
            super().__init__(p,request)
            self.radius_directions={}
            self.report.update(radius_policy_epoch=self.context['radius_contract']['epoch'],
                radius_policy_members=[],radius_policy_directions=[],incomplete_radius_policy_directions=[],
                radius_policy_records_verified=False,original_total_reader=ORIGINAL,
                proposal_algorithm_changed=False,scientific_acceptance_changed=False)

        def opened(self,z,result):
            super().opened(z,result)
            if self.report['restored_receipt'] is not None:
                value=self.report['restored_receipt']['record']
                check(value['retained_radius_policy_members']==
                      sorted(self.context['previous'].get('radius_policy_members',[]),key=lambda r:r['member']),
                      'Different previous radius-policy restoration')

        def records(self,z,marker,result):
            names=set(z.namelist());history=result['persisted']['actual_updates']
            for name in sorted(n for n in names if n.startswith(original.physical.HISTORY) and
                               Path(n).name==worker.RADIUS_DIRECTION):
                i=int(Path(name).parts[-2])
                check(i>=51 and name==original.physical.HISTORY+str(i)+'/'+worker.RADIUS_DIRECTION,
                      'Different future-radius direction location')
                q,qref=self.doc(z,original.physical.HISTORY+str(i)+'/'+self.proposal.DIRECTION)
                value,ref=self.doc(z,name)
                check(q['owner']['i']==i and q['owner']['mode']==self.proposal.MODE and
                      q['epoch']==self.proposal_epoch and
                      value==worker.policy_record(self.context['radius_contract'],q,qref),
                      'Different future-radius policy, direction or model source')
                self.radius_directions[i]=dict(source=ref,record=value)
                self.report['radius_policy_members'].append(ref)
                self.report['radius_policy_directions'].append(dict(i=i,source=ref,
                    direction=q['direction_member'],model=q['model_member'],
                    actual_mode=q['owner']['mode'],radius_before=q['owner']['radius']))
            inherited=self.parent.get('actual_total_gradient_producer',{}).get('radius_policy_members',[])
            actual={r['member']:r for r in self.report['radius_policy_members']}
            check(all(actual.get(r['member'])==r for r in inherited),
                  'A retained radius-policy member changed')
            for name in names:
                if name.startswith(original.physical.HISTORY) and Path(name).name.startswith(self.proposal.TRIAL):
                    i=int(Path(name).parts[-2])
                    check(i<51 or i in self.radius_directions,'A future TOTAL trial lacks its policy source')
            super().records(z,marker,result)
            totals={r['i']:r for r in self.report['total_direction_records']}
            check(set(self.radius_directions)<=totals.keys(),'A radius policy has no verified TOTAL direction')
            for i,row in totals.items():
                if i<51:
                    check(i not in self.radius_directions,'Changed an existing protected direction')
                elif i not in self.radius_directions:
                    check(i==len(history) and not any(
                        n.startswith(original.physical.HISTORY+str(i)+'/decision_') or
                        n.startswith(original.physical.HISTORY+str(i)+'/'+self.proposal.TRIAL) for n in names),
                        'A completed TOTAL direction has no committed radius-policy record')
                    self.report['incomplete_radius_policy_directions'].append(dict(
                        i=i,direction=row['direction'],model=row['model'],
                        status='direction and total model saved; radius policy not yet committed'))
            self.report['radius_policy_records_verified']=True

        def summary(self,ref):
            value=super().summary(ref)
            value.update(radius_policy=worker.RADIUS_POLICY,
                radius_policy_epoch=self.context['radius_contract']['epoch'],
                radius_policy_members=self.report['radius_policy_members'],
                incomplete_radius_policy_directions=self.report['incomplete_radius_policy_directions'],
                radius_policy_records_verified=self.report['radius_policy_records_verified'])
            return value

    return RadiusProducer


def run(a):
    fn=FunctionType(original.run.__code__,
        dict(original.run.__globals__,HERE=HERE,SCHEMA=SCHEMA,WORKER=WORKER,worker=worker,
             Producer=producer_class(),entry=entry,OUTER_AUDIT=OUTER_AUDIT),
        original.run.__name__,original.run.__defaults__,original.run.__closure__)
    fn.__kwdefaults__=original.run.__kwdefaults__
    return fn(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
