"""Continue one measured H020 free-pole or H080 fixed/synchronous first-return history."""
import argparse
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free_H080_soft_sync_archived_first_return_4f20805d as archived

BASE = Path(__file__).resolve().parents[1]
check, digest = archived.check, archived.digest
PARENT = '9d1cb198e32b18155365a97cec3ab3fe4944cc3621091da487a27a149e4a1b68'
OWNER = 'contact_H020_free_H080_fixed_sync_natural_histories_4f20805d'
OWNER_SHA = '6ca823e471c267e9523e1a18176336f11be3d2b35370378d2bb65a00ab1066e3'
SOURCE_SHA = 'ab4caec17e7e9b4d4f3c7af8fe7ccc63e4f92626b836ccb2cdbbcfacf88c13ed'


def restore_released_yaw(a):
    # The complete source archive was already checked by restore_archive in this call.
    # The original polar_frame then validates all four raw parents, null direction and natural metric.
    import json
    evidence = json.loads(a.resume.read_bytes())
    path = a.grid_dir / ('original_' + str(evidence['archive_id']) + '.zip')
    check(path.stat().st_size == evidence['archive_bytes'] and digest(path) == evidence['archive_sha256'],
          'Different archive for the released lower yaw')
    with ZipFile(path) as source:
        check(source.namelist().count('polar_direction.npz') == 1, 'Expected a single original released yaw direction')
        original = source.read('polar_direction.npz')
    (a.out / 'polar_direction.npz').write_bytes(original)


def continue_actual(a, receiving, physical, owner):
    import contact_639_first_return_4f20805d as chronology
    fixture = tuple(physical['fixture'])
    model = receiving['physical_model']
    expected = {(.2,'fixed','free'):(633,0), (.2,'compliant','free'):(633,2), (.8,'fixed','sync'):(632,0)}
    check(fixture in expected and tuple(model['fixture']) == fixture and
          (receiving['allowed_shell'], receiving['spring_coordinates']) == expected[fixture] and
          model['pad'] == [96,3072,physical['penalty']] and
          digest(chronology.__file__) == archived.COMMON_SHA, 'Different held model or released shape space')

    def verify(hist, bind, high, ctrl_class, shell, ex, cp, W, param, identity):
        import numpy as np
        index = max(map(int,hist.doc['nodes']))
        x,d,row = hist.restore(index)
        check(hist.doc['physical_model'] == model and (param.gap == 'compliant' or not np.any(d)),
              'Different receiving history or fixed gap')
        bind(x)
        control = ctrl_class(shell,ex,cp,W,param,np.deg2rad(row['theta_deg']),identity)
        before = high.traversals
        now = control.read(high,x,d)[2]
        former = row['actual']
        quantities = ('membrane_J','bending_J','shell_J','total_potential_J','projected_inf','finger_N',
                      'finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        check(high.traversals == before and control.allowed(now) and control.operator_identity == row['operator_identity']
              and now['x_sha256'] == former['x_sha256'] and now['d_sha256'] == former['d_sha256']
              and all(np.allclose(now[k],former[k],atol=2.e-8,rtol=2.e-7) for k in quantities),
              'The accepted held field, current material derivative, forces or moments do not replay')
        archived.shared.save(a.out/'same_field_return_start.json',dict(index=index,original=former,current=now,
                             operator=control.operator_identity,extra_shell_traversals=0))

    def pad(args, Contact, shell, radius):
        spec = dict(receiving,physical_model=dict(centers=model['centers'],original_source=model['geometry']))
        check(receiving['fine_weights'] == model['reference_weights'], 'Different receiving 25-band rule')
        return archived.shared.receiving_pads(args,spec,Contact,shell,96,3072,radius)

    declared = '        declared=np.zeros(639);travel=np.zeros(2)'
    follow = archived.changed(chronology.follow,[(declared,
                  '        verify(hist,bind,high,LoadedControl,sh,ex,cp,W,param,identity)\n'+declared)],verify=verify)
    old_yaw = """        registration=json.loads(a.resume.read_bytes())
        r,z=branch_archive(registration,a.grid_dir/'restart')
        with z:(a.out/'polar_direction.npz').write_bytes(member(z,r,'polar_direction.npz'))"""
    edits = [('def run(a):','def run(a, unused_registration, unused_profile):'),
             (old_yaw,'        restore_released_yaw(a)'),
             ('cp=Contact(sh,96,3072,param.radius)','cp=pad(a,Contact,sh,param.radius)')]
    target = archived.changed(owner.run, edits, follow=follow, restore_released_yaw=restore_released_yaw,
                              pad=pad, restore=lambda *argv: owner.restore(*argv))
    return archived.carry.execute_with_previous_material(archived.shared,a,receiving,owner,physical,None,target)


def main(a):
    import importlib
    import json
    check(digest(archived.__file__) == PARENT and digest(archived.shared.__file__) == archived.SHARED_SHA and
          digest(archived.previous.__file__) == archived.DIRECT_SHA and
          digest(archived.carry.__file__) == archived.previous.CARRY and
          digest(archived.carry.MATRIX) == archived.carry.MATRIX_SHA and
          digest(a.registration) == a.registration_sha256 and digest(a.resume) == a.resume_sha256,
          'Different saved material continuation or request')
    physical = json.loads(a.registration.read_bytes())
    receiving = json.loads(a.resume.read_bytes())
    owner = importlib.import_module(OWNER)
    check(receiving['owner_module'] == OWNER and digest(owner.__file__) == OWNER_SHA and
          receiving['source_registration_sha256'] == a.registration_sha256 and
          receiving['producer_entry'][1] == SOURCE_SHA and a.through_index == 144,
          'Different source history, chart or optimizer entry')
    for path, expected in archived.shared.HELPERS.items():
        check(digest(BASE/'scripts'/path) == expected, 'Different physical history helper '+path)
    with patch.object(archived.shared,'restore_path',archived.restore):
        return continue_actual(a,receiving,physical,owner)


if __name__ == '__main__':
    import traceback
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume'):
        parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args = parser.parse_args()
    try:
        main(args)
    except Exception as err:
        archived.shared.save(args.out/'failure_multiple_archive_continuation.json',
                             dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
