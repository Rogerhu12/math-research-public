"""Continue an archived fixed/free or compliant/synchronous first return from its own numerical field."""
import argparse
from contextlib import ExitStack
import importlib
import inspect
import json
from pathlib import Path
from types import SimpleNamespace
import traceback

import contact_190_compliant_chronological_archives_to_measured_return_4f20805d as previous
import contact_H060_soft_sync_H080_fixed_free_chronological_resume_4f20805d as shared
import contact_H020_sync_H080_free_actual_chronological_G5_material_4f20805d as carry

BASE = Path(__file__).resolve().parents[1]
digest, check = shared.digest, shared.check
DIRECT_SHA = '5fd926c193213feedd1af94034c71685c7f219a7eb76511787cad37816514178'
SHARED_SHA = 'ebae8ae6169a8fd562b79a898bf1406869a806dece93159ed7eba15bd5890e0c'
FIXED = 'contact_H040_lower_free_histories_from_A_4f20805d'
SYNCHRONOUS = 'contact_H080_compliant_natural_A_first_return_4f20805d'
FIXED_SHA = '5e703e8e81496ca17306d9c1bb409679ae17641daed97858134a239f20773b79'
COMMON_SHA = '2f7d547c81869c075e8f2a83369c54e82e965ebfa58cfd2d116a551783d1cb9f'
SYNCHRONOUS_SHA = '87d5fe66693d8c4858f3e90fc8d7c0c4beb463be9efe7f522c80052578a98058'
BAND_REPLAY_SHA = '9391d90e08a044cd91524e0f0de7f40996cce987303284e17b8059e08bbc0dc1'
BAND_EXECUTOR_SHA = '68fef94442ab3a99f49590e0bdfed10b6e920fdf37126dbc113701d20e196796'


def changed(function, replacements, **scope):
    code = inspect.getsource(function)
    for old, new in replacements:
        check(code.count(old) == 1, 'Changed original source '+function.__name__)
        code = code.replace(old, new)
    namespace = dict(function.__globals__, **scope)
    exec(compile(code, str(Path(__file__).resolve())+'::'+function.__name__, 'exec'), namespace)
    return namespace[function.__name__]


def restore(a, receiving):
    load = changed(previous.restore_archive, [("model['spring_coordinates']==2",
                   "model['spring_coordinates']==reg['spring_coordinates']"),
                   ("failure(?:_[a-z]+)?", "failure(?:_[a-z]+)*")])
    load(a, receiving)


def continue_fixed(a, receiving, physical, owner):
    import contact_639_first_return_4f20805d as common
    check(digest(common.__file__)==COMMON_SHA and digest(owner.__file__)==FIXED_SHA and
          receiving['physical_model']['fixture']=='H040-fixed-free' and
          receiving['spring_coordinates']==0 and receiving['allowed_shell']==633,
          'Different fixed 0.4 mm fixture, material or permitted coordinates')
    def verify_current(hist, bind, high, ctrl_class, shell, ex, cp, W, param, identity):
        import numpy as np
        index=max(map(int,hist.doc['nodes']))
        x,d,row=hist.restore(index)
        check(hist.doc['physical_model']==receiving['physical_model'] and not np.any(d),'Different fixed gap')
        bind(x)
        ctrl=ctrl_class(shell,ex,cp,W,param,np.deg2rad(row['theta_deg']),identity)
        before=high.traversals
        now=ctrl.read(high,x,d)[2]
        former=row['actual']
        quantities=('membrane_J','bending_J','total_potential_J','projected_inf','finger_N','finger_travel_mm',
                    'upper_drive_torque_Nm','lower_drive_torque_Nm')
        check(high.traversals==before and ctrl.allowed(now) and ctrl.operator_identity==row['operator_identity'] and
              now['x_sha256']==former['x_sha256'] and now['d_sha256']==former['d_sha256'] and
              all(np.allclose(now[k],former[k],atol=2.e-8,rtol=2.e-7) for k in quantities),
              'The measured fixed field, force or upper/lower moments do not replay')
        shared.save(a.out/'same_field_return_start.json',dict(index=index,original=former,current=now,
                    operator=ctrl.operator_identity,extra_shell_traversals=0))
    def pad(args, Contact, shell, radius):
        model=receiving['physical_model']
        spec=dict(receiving,physical_model=dict(centers=model['centers'],original_source=model['geometry']))
        check(receiving['fine_weights']==model['reference_weights'],'Different 25 actual pad weights')
        return shared.receiving_pads(args,spec,Contact,shell,96,3072,radius)
    start='        declared=np.zeros(639);travel=np.zeros(2)'
    follow=changed(common.follow,[(start,
        '        verify_current(hist,bind,high,LoadedControl,sh,ex,cp,W,param,identity)\n'+start)],
        verify_current=verify_current)
    target=changed(owner.run,[('def run(a):','def run(a, unused_registration, unused_profile):'),
                              ('cp=Contact(sh,96,3072,param.radius)','cp=pad(a,Contact,sh,param.radius)')],
                   follow=follow,pad=pad,restore=lambda *args:owner.restore(*args))
    return carry.execute_with_previous_material(shared,a,receiving,owner,physical,None,target)


def continue_synchronous(a, receiving, physical, owner):
    import contact_H080_actual_path_resume_original_band_values_4f20805d as bands
    import contact_639_first_return_primary_source_disk_4f20805d as original
    from unittest.mock import patch
    check(digest(bands.__file__)==BAND_REPLAY_SHA and digest(original.__file__)==BAND_EXECUTOR_SHA and
          digest(owner.__file__)==SYNCHRONOUS_SHA and receiving['physical_model']['fixture']=='H080-compliant-sync' and
          receiving['spring_coordinates']==2 and receiving['allowed_shell']==632,
          'Different 0.8 mm synchronous springs, seven controls or original band replay')
    old=dict(vars(a))
    for dest, key in (('resume','producer_request'),('weight_plan','producer_weight_plan')):
        path, value=receiving[key]
        old[dest],old[dest+'_sha256']=BASE/path,value
        check(digest(old[dest])==value,'Different original source or weight registration')
    def resume(saved, prior, actual_owner, plan, profile):
        check(actual_owner is owner and plan==physical and prior['source_registration_sha256']==a.registration_sha256,
              'Different synchronous physical owner')
        a.weight_source=saved.weight_source
        a.profile=saved.profile
        return carry.execute_with_previous_material(shared,a,receiving,owner,plan,profile,owner.execute)
    # The old request is used only for its original quadrature profile and its material proof.
    # Its chronology entry is replaced by the whole, later archive restored above.
    with patch.object(original,'execute',resume):
        return bands.run(SimpleNamespace(**old))


def run(a):
    check(digest(previous.__file__)==DIRECT_SHA and digest(shared.__file__)==SHARED_SHA and
          digest(carry.__file__)==previous.CARRY and digest(carry.MATRIX)==carry.MATRIX_SHA and
          digest(a.resume)==a.resume_sha256 and digest(a.registration)==a.registration_sha256 and a.through_index==144,
          'Different stored history implementation, source request or angular sequence')
    receiving=json.loads(a.resume.read_bytes())
    physical=json.loads(a.registration.read_bytes())
    check(receiving['source_registration_sha256']==a.registration_sha256 and
          receiving['owner_module'] in (FIXED,SYNCHRONOUS),'Different chronological start registration')
    for name, expected in shared.HELPERS.items():
        check(digest(BASE/'scripts'/name)==expected,'Different physical continuation helper '+name)
    owner=importlib.import_module(receiving['owner_module'])
    with ExitStack() as stack:
        stack.callback(setattr,shared,'restore_path',shared.restore_path)
        shared.restore_path=restore
        if owner.__name__==FIXED:
            return continue_fixed(a,receiving,physical,owner)
        return continue_synchronous(a,receiving,physical,owner)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as err:
        shared.save(args.out/'failure_chronological_archive.json',dict(type=type(err).__name__,
                    error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
