"""Continue a measured fixed synchronous H020 or two-spring free-pole H040 history."""
import argparse
from contextlib import ExitStack
import importlib
import json
from pathlib import Path
from types import SimpleNamespace
import traceback
from unittest.mock import patch

import contact_H040_fixed_free_H080_soft_sync_archived_first_return_4f20805d as archives

BASE = Path(__file__).resolve().parents[1]
check, digest = archives.check, archives.digest
CASES = {
    'contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d': ('68208bff3ba58044f5004e650f32a1f1e4b2e452ee27b4fbf372c696236ad05f', 'contact_H020_fixed_sync_actual15_restore_measured_36_interior_bands_4f20805d',
        '8eef337e8205534a9ad2b1e9d68f0a6c76615b405a66f95ae4ee6bdc943229b5', 'contact_639_remaining_first_return_actual_resume_4f20805d','execute',632,0),
    'contact_H040_soft_free_A_original_penalty_repr_4f20805d': ('7cd5a5ea424dc8e33726203d4540c95322528983faa431643f9b766e19e40fb0', 'contact_H040_lower_free_measured_prefix_registered_inner_pads_4f20805d',
        '6d6790dfc9b18427685a8240842fa8b1a6b445921885d02320587ad89096828b', 'contact_639_remaining_first_return_readback_cache_4f20805d','run',633,2),
}


def verified_handoff(a, receiving, hist, bind, high, ctrl_class, shell, ex, cp, W, param, identity):
    import numpy as np
    index = max(map(int,hist.doc['nodes']))
    x,d,row = hist.restore(index)
    check(hist.doc['physical_model'] == receiving['physical_model'] and
          (receiving['spring_coordinates'] == 2 or not np.any(d)), 'Different true history or fixed gap')
    bind(x)
    control = ctrl_class(shell,ex,cp,W,param,np.deg2rad(row['theta_deg']),identity)
    before = high.traversals
    now = control.read(high,x,d)[2]
    former = row['actual']
    fields = ('membrane_J','bending_J','shell_J','total_potential_J','projected_inf','finger_N','finger_travel_mm',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')
    check(high.traversals == before and control.operator_identity == row['operator_identity'] and control.allowed(now)
          and now['x_sha256'] == former['x_sha256'] and now['d_sha256'] == former['d_sha256']
          and all(np.allclose(now[k],former[k],rtol=2.e-7,atol=2.e-8) for k in fields),
          'The original field, own material gradient, force or split moments do not replay')
    archives.shared.save(a.out/'same_field_return_start.json', dict(index=index,original=former,current=now,
                         operator=control.operator_identity,extra_shell_traversals=0))


def run(a):
    check(digest(archives.__file__) == '9d1cb198e32b18155365a97cec3ab3fe4944cc3621091da487a27a149e4a1b68' and
          digest(archives.shared.__file__) == archives.SHARED_SHA and digest(archives.previous.__file__) == archives.DIRECT_SHA
          and digest(archives.carry.__file__) == archives.previous.CARRY and
          digest(archives.carry.MATRIX) == archives.carry.MATRIX_SHA, 'Different continuation or material transport')
    check(digest(a.resume) == a.resume_sha256 and digest(a.registration) == a.registration_sha256 and
          a.through_index == 144, 'Different actual source or continuation request')
    reg = json.loads(a.resume.read_bytes())
    physical = json.loads(a.registration.read_bytes())
    owner_name = reg['owner_module']
    owner_hash, old_name, old_hash, adapter_name, method, dimension, springs = CASES[owner_name]
    owner = importlib.import_module(owner_name)
    old = importlib.import_module(old_name)
    adapter = importlib.import_module(adapter_name)
    check(digest(owner.__file__) == owner_hash and digest(old.__file__) == old_hash == reg['producer_entry'][1]
          and reg['source_registration_sha256'] == a.registration_sha256 and
          reg['allowed_shell'] == dimension and reg['spring_coordinates'] == springs, 'Different measured fixture')
    model = reg['physical_model']
    if method == 'run':
        check(model['fixture'] == 'H040-compliant-free' and model['pad'] == [96,3072,128.], 'Different H040 free-pole fixture')
    else:
        check(model['fixture'] == 'fixed-sync' and model['h_mm'] == .2 and model['contact'] == [96,3072,128.],
              'Different H020 synchronous fixture')
    for name,value in archives.shared.HELPERS.items():
        check(digest(BASE/'scripts'/name) == value, 'Different solver or material geometry helper '+name)
    previous_args = dict(vars(a),stage='select')
    for key,source in (('resume','producer_request'),('weight_plan','producer_weight_plan')):
        n,value = reg[source]
        previous_args[key] = BASE/n
        previous_args[key+'_sha256'] = value
        check(digest(BASE/n) == value, 'Different original quadrature or predecessor registration')
    if method == 'run':
        # The original H040 independent 275-degree replay, native geometric samples and fixed
        # floating-point penalty profile are checked before its call to the chronological solver.
        import contact_639_first_return_4f20805d as common
        check(digest(common.__file__) == archives.COMMON_SHA, 'Different H040 chronological implementation')
        follow = measured_function(common.follow,'        ',a,reg)
        target = archives.changed(owner.run,[('def run(a):','def run(a, unused_registration, unused_profile):')],
                                  follow=follow, restore=lambda *args: owner.restore(*args))
    else:
        target = measured_function(owner.execute,'            ',a,reg,
                    [('def execute(a):','def execute(a, unused_registration, unused_profile):')])
    def continue_after_original_quadrature(args):
        check(args.resume_sha256 == reg['producer_request'][1] and args.registration_sha256 == a.registration_sha256,
              'Different original geometry handoff')
        with ExitStack() as stack:
            stack.enter_context(patch.object(owner,method,target))
            stack.enter_context(patch.object(archives.shared,'restore_path',archives.restore))
            return archives.carry.execute_with_previous_material(archives.shared,a,reg,owner,physical,None,target)
    # The prior program replays its actual outer band/centers and original interior arrays.
    # It calls this same adapter after installing its frozen contact constructor.
    with patch.object(adapter,'run',continue_after_original_quadrature):
        return old.run(SimpleNamespace(**previous_args))


def measured_function(fn,indent,a,reg,extra=()):
    anchor=indent+'declared=np.zeros(639);travel=np.zeros(2)'
    start=indent+'verify_point(hist,bind,high,LoadedControl,sh,ex,cp,W,param,identity)\n'+anchor
    return archives.changed(fn,[*extra,(anchor,start)],verify_point=lambda *args:verified_handoff(a,reg,*args),
                            restore=lambda *args:importlib.import_module(reg['owner_module']).restore(*args))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args = parser.parse_args()
    try:
        run(args)
    except Exception as err:
        archives.shared.save(args.out/'failure_accepted_source_archive.json',dict(type=type(err).__name__,
                             error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
