"""Read the original 0.2 mm fixed/free outgoing-90 material-phase budget archive without equilibrium integration."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile


def digest(data):
    return sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def receive(root, plan, archive):
    source = plan['source']
    received = (root / source['receipt_path']).read_bytes()
    require(digest(received) == source['receipt_sha256'], 'The official run manifest differs')
    run = json.loads(received)
    require(run['solver_step'] == 'failure' and run['source_sha'] == source['source_sha'] and
            run['run_id'] == source['run'] and run['case'] == source['case'], 'The archived calculation differs')
    require(archive.stat().st_size == source['zip_bytes'] and digest(archive.read_bytes()) == source['zip_sha256'],
            'The original signed ZIP differs')
    with ZipFile(archive) as pack:
        names = sorted(pack.namelist())
        def member(key):
            data = pack.read(key)
            check = run['outputs'][key]
            require(check['bytes'] == len(data) and check['sha256'] == digest(data), 'Different member '+key)
            return data
        for name in names:
            member(name)
        same = json.loads(member('same_field.json'))
        progress = json.loads(member('field/progress.json'))
        summary = json.loads(member('phase_work_summary.json'))
        failure = json.loads(member('failure_small.json'))
        frame = json.loads(member('phase_frame.json'))
    require(source['producer_sha256'] == run['script_sha256'] == summary['producer'] and
            progress['state_sha256'] == source['endpoint_sha256'] and
            progress['observed']['x_sha256'] == source['accepted_x_sha256'] and
            progress['observed']['d_sha256'] == source['accepted_d_sha256'] and
            source['endpoint'] == 'field/'+progress['file'] and failure['type'] == 'TimeoutError' and
            max(map(abs, same['new_allowed_work'])) == summary['added_work_inf'] == source['added_work_inf'] and
            progress['observed']['projected_inf'] > 2e-5 and 'field/terminal.json' not in names,
            'The registered endpoint, budget exit, or added virtual work differs')
    fields = ('x_sha256','d_sha256','source_rule','projected_inf','projected_l2','membrane_J','bending_J','shell_J',
              'contact_J','finger_J','total_potential_J','finger_N','finger_travel_mm','drive_torque_Nm',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','projected_C_mm','projected_S_mm','amplitude_ratio',
              'constraint_residual','proper_pose')
    def small(ob):
        return {key:ob[key] for key in fields}
    return dict(source=source,original_parent=same['origin'],original_restricted_field=small(same['original']),
                added_direct_phases_deg=[float(label[6:]) for label in same['new_material_labels']],
                same_field_in_augmented_space=small(same['augmented']),added_allowed_work=same['new_allowed_work'],
                virtual_work_inf=summary['added_work_inf'],signed_augmented_frame={key:frame[key] for key in ('A','W','H0')},
                last_actual_trial=small(progress['observed']),previous=progress['previous'],
                actual_zip_members=names,indexed_logs_absent_from_zip=sorted(set(run['outputs'])-set(names)),
                budget_failure=dict(type=failure['type'],message=failure['message']),
                source_evaluated=True,stationary_in_1245_dimensions=False,terminal_spectrum_available=False,
                scope='The recorded forces and energy at the last accepted step describe a nonstationary field. The completed material-work bank, natural border, and allowed columns can be recovered. The archive predates retaining the complete terminal G5 shell gradient.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--zip',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    data = receive(args.root,json.loads(args.plan.read_bytes()),args.zip)
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')
