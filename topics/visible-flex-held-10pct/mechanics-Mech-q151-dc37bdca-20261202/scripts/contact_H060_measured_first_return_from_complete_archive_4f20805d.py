"""Continue a measured 0.6 mm small-space history from its own complete numerical archive."""
import argparse
from contextlib import ExitStack
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H060_small_history_measured_chord_disk_readback_4f20805d as owner

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
digest, check = owner.digest, owner.check
ORIGINAL = 'a1dda103f9e37110fdd5beefe60a4f9fc612da69a255d1aa9c5383281df8a893'
ARCHIVE = '5fd926c193213feedd1af94034c71685c7f219a7eb76511787cad37816514178'
ADAPTER = '9d1cb198e32b18155365a97cec3ab3fe4944cc3621091da487a27a149e4a1b68'
CARRY = 'ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630'
SPRINGS = 'ada87b16780766df392e7eb3148f2b45ec2ef08582a5875ac8c75bff3678a631'


def restore(a, plan, original):
    # This function is called before the original frozen geometry is imported.
    import inspect
    import json
    import contact_190_compliant_chronological_archives_to_measured_return_4f20805d as archive
    check(digest(archive.__file__)==ARCHIVE, 'Different archive inspection entry')
    before = archive.restore_archive
    code=inspect.getsource(before)
    edits=[
        ("job['args'][job['args'].index('--resume-sha256')+1]", "job['args'][job['args'].index('--plan-sha256')+1]"),
        ("job['args'][job['args'].index('--registration-sha256')+1]==a.registration_sha256==",
         "source['physical_sha256']==a.registration_sha256=="),
        ("source['source_registration_sha256']==reg['source_registration_sha256']", "source['physical_sha256']==reg['source_registration_sha256']"),
        ("len(reg['previous_nodes'])==source['accepted_count']", "len(reg['previous_nodes'])==source['parent']['last_accepted_index']+1"),
        ("model['spring_coordinates']==2", "model['spring_coordinates']==reg['spring_coordinates']"),
        ("failure(?:_[a-z]+)?", "failure(?:_[a-z]+)*"),
        ("v.get('type')=='TimeoutError'", "v.get('type',v.get('error'))=='TimeoutError'"),
    ]
    for old,new in edits:
        check(code.count(old)==1, 'Changed physical archive verification interface')
        code=code.replace(old,new)
    env=dict(before.__globals__)
    exec(compile(code,str(HERE)+'::original_archive','exec'),env)
    r=plan['actual_archive']
    check(plan['fixture'] in owner.OPTIONS and r['producer_entry'] in (['scripts/'+Path(owner.__file__).name,ORIGINAL], ['scripts/'+HERE.name,digest(HERE)]) and
          r['physical_model']==plan['parent']['physical_model'] and plan['fixture']==r['physical_model']['fixture'] and
          r['physical_model']['pad']==[96,3072,128.,1.] and r['accepted_count']-1==plan['parent']['last_accepted_index'] and
          r['archive_bytes']==plan['parent']['zip_bytes'] and
          (r['allowed_shell'],r['spring_coordinates'])==owner.OPTIONS[plan['fixture']][1:],
          'Different measured H060 history or allowed frame')
    env['restore_archive'](a,r)
    plan['producer_output_bytes']=r['producer_output_bytes']


def follow_measured(previous, follow, a, registration, plan, param, shell, ex, cp, W, geom, old, model, guard):
    # The original owner has already frozen and checked its numerical source modules.
    import numpy as np
    import contact_639_previous_accepted_G5_material_4f20805d as carry
    import contact_H040_fixed_free_H080_soft_sync_archived_first_return_4f20805d as adapter
    check(digest(adapter.__file__)==ADAPTER and digest(carry.__file__)==CARRY,
          'Different material transfer or physical continuation')

    def verify(hist,bind,high,control_class,identity):
        index=max(map(int,hist.doc['nodes']))
        x,d,row=hist.restore(index)
        check(index==plan['parent']['last_accepted_index'] and hist.doc['physical_model']==model and
              (param.gap=='compliant' or not np.any(d)),'Different measured parent field')
        bind(x)
        ctrl=control_class(shell,ex,cp,W,param,np.deg2rad(row['theta_deg']),identity)
        count=high.traversals
        now=ctrl.read(high,x,d)[2]
        src=row['actual']
        keys=('membrane_J','bending_J','total_potential_J','projected_inf','projected_l2','finger_N','finger_travel_mm',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        check(high.traversals==count and ctrl.allowed(now) and ctrl.operator_identity==row['operator_identity'] and
              (now['x_sha256'],now['d_sha256'])==(src['x_sha256'],src['d_sha256']) and
              all(np.allclose(now[k],src[k],rtol=2.e-7,atol=2.e-8) for k in keys),
              'Different current source field, projected residual, forces or torques')
        owner.save(a.out/'same_field_return_start.json',dict(index=index,prior=src,current=now,
                   operator=ctrl.operator_identity,extra_shell_traversals=0))

    start='        declared=np.zeros(639);travel=np.zeros(2)'
    target=adapter.changed(follow,[(start,'        verify(hist,bind,high,LoadedControl,identity)\n'+start)],verify=verify)
    with ExitStack() as stack:
        carry.install(stack)
        if param.gap=='compliant':
            import contact_639_ordinary_spring_search_at_fixed_field_4f20805d as springs
            check(digest(springs.__file__)==SPRINGS,'Different ordinary fixed-field travel search')
            springs.install(stack)
        from contact_639_measured_material_search_call_times_4f20805d import install as time_actual_calls
        check(digest(BASE/"scripts"/"contact_639_measured_material_search_call_times_4f20805d.py")=="44cfb9885eb2738af49e72f3946a0c7c50e17d0eacb8dc9f4898232c83c3c1ed","Different source timing reader")
        time_actual_calls(stack,a.out)
        return previous(target,a,registration,plan,param,shell,ex,cp,W,geom,old,model,guard)


def run(a):
    check(digest(owner.__file__)==ORIGINAL,'Different measured small-space continuation')
    prior=owner.follow_measured
    # The selector executes the current wrapper in its numerical-profile child.
    child=FunctionType(owner.main.__code__,dict(owner.main.__globals__,__file__=str(HERE)),
                       owner.main.__name__,owner.main.__defaults__,owner.main.__closure__)
    with patch.object(owner,'restore',restore),patch.object(owner,'follow_measured',lambda *args: follow_measured(prior,*args)):
        return child(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        owner.save(args.out/('failure_'+args.stage+'.json'),dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4000:]))
        raise
