"""Verify the original F51 field and paired work with its actual stage and resource boundary."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
PHYSICAL = ["scripts/contact_H060_F51_continue_from_original_atomic_material_checkpoints_4f20805d.py","30d7ca7ff2f0b8b393501859c9242116c577a9453001383709b4d1ab18f998be"]
DELEGATE = ['scripts/read_H060_F51_mobile_field_and_six_physical_pose_moments_4f20805d.py',
            '344f7d9c21e324729607599b1baf838dbb3e582b5cf3bf6d8da944dff5dedd48']


def past_material(p):
    previous = p['continued']
    if previous is None:
        return {}
    readback = io.doc(previous['readback'])
    io.require(readback['archive_read_complete'] and readback['original_archive'] == previous['archive']
               and readback['physical'] == previous['plan'] and readback['physical_job'] == previous['job'],
               'Different preceding physical readback')
    folder = Path(previous['readback'][0]).parent
    records = {}
    for name, size, digest in readback.get('material', []):
        path = io.signed([(folder/io.safe(name)).as_posix(), digest])
        io.require(path.stat().st_size == size, 'Different preceding material page length')
        for row in json.loads(path.read_bytes())['records']:
            records[row['member'][0]] = row
    return records


def stage_receipt(b, p, report, w, job, marker):
    w.contract(p)
    name = w.RECEIPT
    receipt = b.doc(name)
    physical_job = io.doc(report['physical_job'])
    io.require(receipt['policy'] == w.POLICY and receipt['producer'] == marker and
               physical_job['script'] == Path(PHYSICAL[0]).name and physical_job['name'] == job['name'] and
               report['physical'] == marker['plan'] and report['physical_job'] == marker['job'],
               'Different actual stage producer or budget')
    previous = past_material(p)
    seen = set()
    total_new = 0
    last_name = None
    for row in receipt['groups']:
        member = row['member']
        io.require(member not in seen and member.startswith('search/step_') and member.endswith('/work.npz'),
                   'Different registered paired-work path')
        seen.add(member)
        data = b.npz(member)
        info = json.loads(data['metadata'].item())
        owner = info['identity']['group']
        done = info['done']
        n = row['index']
        io.require(type(n) is int and member.startswith('search/step_%04d/group_' % n)
                   and info['identity']['paired']['group'] == owner and owner['index'] == n
                   and owner['parent'] == row['parent'] and owner['direction'] == row['direction']
                   and owner['operator'] == report['coordinate_registration']['operator']
                   and type(done) is int and done == row['done'] and
                   row['total'] == info['identity']['schedule_length'] == 4436
                   and data['G'].shape == (2,4227) and data['work'].shape == (2,2,2),
                   'Different original material owner, cursor or dimensions')
        initial = previous.get(member)
        start = 0 if initial is None else initial['done']
        io.require((initial is None or initial['owner'] == owner) and
                   row['initial'] == start and 0 <= start < done <= 4436,
                   'Different inherited material cursor or candidate owner')
        total_new += done - start
        last_name = member
    io.require(total_new == receipt['new_paired_tiles'] and 0 <= total_new <= 128 and
               (not total_new or report['current'] is not None), 'Different count of actually committed new tiles')
    if total_new:
        io.require(receipt['latest'] == b.read[last_name] and
                   receipt['elapsed_seconds'] >= receipt['elapsed_checked_after_commit_seconds'] >= 0,
                   'Different last material commit or elapsed time')
    else:
        io.require(receipt['latest'] is None, 'Claimed a new tile without a new commit')
    if receipt['stage_complete']:
        elapsed = receipt['elapsed_checked_after_commit_seconds']
        hits = dict(new_tiles=total_new >= w.POLICY['maximum_new_paired_tiles'],
                    soft_time=elapsed >= 60*w.POLICY['soft_minutes_after_input_delivery'])
        io.require(receipt['phase'] == 'committed_stage_boundary' and report['solver_step'] == 'success'
                   and total_new > 0 and any(hits.values()) and receipt['limits_reached'] == hits
                   and receipt['returned_scientific_code'] is None and report['stop'] is None,
                   'Different resource boundary or original solver status')
        ptr = b.doc('search/current.json')
        direction = b.npz(receipt['direction'][0])
        m = json.loads(direction['metadata'].item())
        last = receipt['groups'][-1]
        io.require(receipt['current'] == b.read['search/current.json']
                   and last['parent'] == ptr['sha256'] == report['current']['source'][2]
                   and last['index'] == ptr['index'] and
                   receipt['direction'][0] == 'search/directions/%d.npz'%ptr['index']
                   and receipt['direction'] == b.read[receipt['direction'][0]]
                   and m['owner']['state'] == ptr['sha256'] and m['owner']['index'] == ptr['index']
                   and m['owner']['operator'] == report['coordinate_registration']['operator'] and
                   m['delta'] == last['direction'] == sha256(direction['delta'].tobytes(order='C')).hexdigest()
                   and m['physical_displacement'] == sha256(direction['displacement'].tobytes(order='C')).hexdigest(),
                   'Different original paired direction or current accepted field')
    elif receipt['phase'] == 'original_worker_returned':
        io.require(receipt['returned_scientific_code'] in (0,2) and
                   (receipt['returned_scientific_code']==0) == (report['solver_step']=='success'),
                   'Different completed scientific outcome')
    else:
        io.require(report['solver_step'] == 'failure' and receipt['returned_scientific_code'] is None,
                   'A resource observation is being treated as a scientific return')
    return dict(source=b.read[name], actual=receipt, numerical_delegate=w.DELEGATE,
                numerical_plan=w.NUMERICAL_PLAN, inherited_field=report['old_field'],
                budget_boundary_is_scientific_acceptance=False)


def run(a):
    request = [a.plan.resolve().relative_to(io.BASE).as_posix(), a.plan_sha256]
    q = io.doc(request)
    io.require(q['physical_entry'] == PHYSICAL, 'Different F51 staged producer')
    original = io.module(DELEGATE)
    source = inspect.getsource(original.run)
    anchor = "            report['archive_read_complete']=True"
    io.require(source.count(anchor) == 1, 'Different original F51 readback boundary')
    replacement = "            report['resource_stage']=stage_receipt(b,p,report,w,job,m)\n" + anchor
    env = dict(original.run.__globals__, HERE=HERE, stage_receipt=stage_receipt)
    exec(compile(source.replace(anchor,replacement), str(HERE)+'::original_F51_reader', 'exec'), env)
    return env['run'](a)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
