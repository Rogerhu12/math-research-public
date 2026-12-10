"""Continue the original F51 search and deliver a bounded number of committed material tiles."""
import argparse
import gc
import inspect
import json
import os
from pathlib import Path
import resource
import time
import traceback
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
DELEGATE = ['scripts/contact_H060_F51_mobile_field_in_the_measured_six_pose_rows_4f20805d.py',
            'afa8bfb617a427c22063792e0adc435882f4398bd14a33018be1af08dae41bfa']
NUMERICAL_PLAN = ['parameters/contact_H060_F51_move_the_545_field_from_the_verified_84_batch_M28_matrix_4f20805d.json',
                  'be5827d48d15b2799f045443174f66050d4ac189ff4b73f40818d17156dcf7d2']
PAIRED = ['scripts/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d.py',
          '3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6']
ACCUMULATOR = ['scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py',
               'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e']
ATOMIC = ['scripts/contact_multiple_source_tiles_4f20805d.py',
          '59ebee12c57568607da8feff70e896134d7105198479229c3c705a28ffeadfdd']
ORIGIN = 'H060_mobile_F51_producer.json'
RECEIPT = 'H060_F51_committed_material_stage.json'
POLICY = dict(schema='q151-H060-F51-committed-material-stage-v1', delegate=DELEGATE,
              numerical_plan=NUMERICAL_PLAN, paired=PAIRED, accumulator=ACCUMULATOR, atomic=ATOMIC,
              maximum_new_paired_tiles=128, soft_minutes_after_input_delivery=20,
              numerical_minutes=270, stop_only_after_original_paired_checkpoint=True)
ABSENT = object()


class StageComplete(Exception):
    pass


def contract(p):
    reference = io.doc(NUMERICAL_PLAN)
    unchanged = {k: v for k, v in p.items() if k not in ('resource_stage', 'entry', 'continued')}
    io.require(unchanged == {k: v for k, v in reference.items() if k not in ('entry', 'continued')}
               and reference['entry'] == DELEGATE and p['paired_response'] == PAIRED and
               p['resource_stage'] == POLICY and io.signed(p['entry']) == HERE,
               'Different original F51 numerical or resource contract')
    return reference


def mark(ref, run, source, attempt):
    return io.module(DELEGATE).mark(ref, run, source, attempt)


def reference(root, path):
    return [path.relative_to(root).as_posix(), path.stat().st_size, io.digest(path)]


def memory():
    current = None
    status = Path('/proc/self/status')
    if status.is_file():
        for line in status.read_text().splitlines():
            if line.startswith('VmRSS:'):
                current = int(line.split()[1])
                break
    return dict(current_resident_KiB=current, maximum_resident_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


class Stage:
    def __init__(self, out, who):
        self.out = out
        self.start = None
        self.groups = {}
        self.data = dict(policy=POLICY, producer=who, phase='restoring_inputs',
                         new_paired_tiles=0, groups=[], latest=None, elapsed_seconds=None,
                         memory=None, returned_scientific_code=None, stage_complete=False)
        self.save()

    def save(self):
        if self.start is not None:
            self.data['elapsed_seconds'] = time.monotonic() - self.start
        self.data['groups'] = list(self.groups.values())
        self.data['memory'] = memory()
        io.save(self.out/RECEIPT, self.data)

    def packed_writer(self, packed, folder, anchor):
        import numpy as np
        target = folder/'work.npz'
        name = target.relative_to(self.out).as_posix()
        initial = 0
        if target.is_file():
            with np.load(target, allow_pickle=False) as prior:
                initial = json.loads(prior['metadata'].item())['done']
        def write(path, identity, arrays, *, done):
            io.require(path == target and identity['paired'] == anchor and identity['group'] == anchor['group']
                       and identity['schedule_length'] == 4436, 'Different original F51 paired checkpoint')
            row = self.groups.get(name)
            before = row['done'] if row is not None else initial
            io.require(type(done) is int and done == before + 1 and done <= 4436,
                       'Different sequential material cursor')
            packed(path, identity, arrays, done=done)
            # The original write has flushed, fsynced and replaced the NPZ before it is counted.
            group = identity['group']
            row = dict(member=name, initial=initial if row is None else row['initial'],
                       done=done, total=4436, parent=group['parent'], direction=group['direction'],
                       index=group['index'])
            self.groups[name] = row
            self.data['new_paired_tiles'] += 1
            self.data['latest'] = reference(self.out, path)
            gc.collect()
            elapsed = time.monotonic() - self.start
            self.data['elapsed_checked_after_commit_seconds'] = elapsed
            hit = dict(new_tiles=self.data['new_paired_tiles'] >= POLICY['maximum_new_paired_tiles'],
                       soft_time=elapsed >= 60*POLICY['soft_minutes_after_input_delivery'])
            self.data['phase'] = 'paired_material'
            if any(hit.values()):
                self.data.update(phase='committed_stage_boundary', stage_complete=True, limits_reached=hit,
                                 current=reference(self.out, self.out/'search'/'current.json'),
                                 direction=reference(self.out, self.out/'search'/'directions'/(str(group['index'])+'.npz')))
            self.save()
            if any(hit.values()):
                raise StageComplete()
        return write


def temporary_forms(block, prior):
    if prior is ABSENT:
        vars(block).pop('forms_at', None)
    else:
        block.forms_at = prior


def paired_with_stage(paired, stage):
    source = inspect.getsource(paired.paired_group)
    edits = [
        ('        forms=block.forms_at', "        prior_forms=vars(block).get('forms_at', ABSENT)\n        forms=block.forms_at"),
        ('        finally:block.forms_at=forms', '        finally:temporary_forms(block,prior_forms)'),
        ('    ns=dict(shells.__globals__,paired_tile=paired_tile,anchor=anchor)',
         '    ns=dict(shells.__globals__,paired_tile=paired_tile,anchor=anchor,packed=stage.packed_writer(packed,folder,anchor))')]
    for old, new in edits:
        io.require(source.count(old) == 1, 'Different original paired tile hook')
        source = source.replace(old, new)
    env = dict(paired.paired_group.__globals__, stage=stage, temporary_forms=temporary_forms, ABSENT=ABSENT)
    exec(compile(source, str(HERE)+'::original_paired_group', 'exec'), env)
    return env['paired_group']


def staged_entry(original):
    source = inspect.getsource(original.run)
    # These functions validate the original numerical registration independently of the execution plan.
    substitutions = [('source.originals(\n                p,paths,a,prior,stage,driver)',
                      'source.originals(\n                stage_frame_registration,paths,a,prior,stage,driver)'),
                     ('source.physical_frame(a,p,paths,stage,reg,base,retained,foot,v24,guard)',
                      'source.physical_frame(a,stage_frame_registration,paths,stage,reg,base,retained,foot,v24,guard)')]
    for old, new in substitutions:
        io.require(source.count(old) == 1, 'Different original numerical frame call')
        source = source.replace(old,new)
    local = {}
    # Keep the original function globals: its imports and run-time state are shared with search().
    exec(compile(source, str(HERE)+'::original_staged_F51_entry', 'exec'), original.run.__globals__, local)
    return local['run']


def run(a):
    ref = [a.plan.resolve().relative_to(io.BASE).as_posix(), a.plan_sha256]
    p = io.doc(ref)
    numerical = contract(p)
    original = io.module(DELEGATE)
    io.require(original.ORIGIN == ORIGIN and a.minutes == POLICY['numerical_minutes'], 'Different original F51 entry')
    # Its profile may re-exec HERE. Do that before any state or stage timer is opened.
    prior = io.module(p['original_worker'])
    core = prior.module(prior.CORE)
    from types import FunctionType
    FunctionType(core.profile.__code__, dict(core.profile.__globals__, HERE=HERE))()
    a.out.mkdir(parents=True, exist_ok=True)
    who = mark(ref, os.environ['GITHUB_RUN_ID'], os.environ['GITHUB_SHA'], os.environ['GITHUB_RUN_ATTEMPT'])
    io.require(who['case'] == os.environ['CASE'], 'Different actual F51 stage job')
    stage = Stage(a.out, who)
    archives = io.archives
    search = original.search
    def inputs(*args):
        result = archives(*args)
        stage.start = time.monotonic()
        stage.data['phase'] = 'rebuilding_coordinates'
        stage.save()
        return result
    def controlled_search(args, plan, case, initial, ctrl, oracle, make, guard):
        paired = io.module(PAIRED)
        accumulator, atomic = io.module(ACCUMULATOR), io.module(ATOMIC)
        io.require(accumulator.packed.__globals__['_atomic_state'] is atomic._atomic_state,
                   'Different original fsynced material writer')
        with patch.object(paired, 'paired_group', paired_with_stage(paired, stage)):
            return search(args, plan, case, initial, ctrl, oracle, make, guard)
    try:
        call = staged_entry(original)
        with (patch.object(original, 'HERE', HERE),
              patch.object(original, 'stage_frame_registration', numerical, create=True),
              patch.object(io, 'archives', inputs), patch.object(original, 'search', controlled_search)):
            result = call(a)
        stage.data.update(phase='original_worker_returned', returned_scientific_code=int(result))
        stage.save()
        return result
    except StageComplete:
        io.require(stage.data['stage_complete'] and stage.data['latest'] is not None,
                   'Missing complete original paired checkpoint')
        return 0
    except Exception as error:
        stage.data.update(phase='original_exception', error_type=type(error).__name__, error=str(error))
        stage.save()
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, required=True)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        io.save(args.out/'H060_mobile_F51_stop.json', dict(type=type(error).__name__, error=str(error),
                trace=traceback.format_exc()[-4500:]))
        raise
