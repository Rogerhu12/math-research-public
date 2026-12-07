"""Resume the five actual G5/4096 trials on the changed 270-degree soft/free field."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import traceback
from zipfile import ZipFile

import contact_soft_free270_from_retained_4096_trial_integrals_4f20805d as continuation


ROOT = Path(__file__).resolve().parents[1]


def signed(pair):
    return continuation.signed(ROOT / pair[0], pair[1])


def checksum(b):
    return sha256(b).hexdigest()


def restore(a, request):
    import read_H080_soft_free_270_actual_material_progress_after_the_five_field_3744_tile_checkpoint_4f20805d as inspection

    check = continuation.require
    measured = signed(request['published_recovery'])
    inspection_plan = signed(request['inspection_plan'])
    previous_job = signed(inspection_plan['submitted_plan'])
    previous_field = signed(previous_job['published_recovery'])
    previous_reader = signed(previous_job['reader_plan'])
    check(measured['original_archive'] == inspection_plan['archive'] == request['archive']
          and inspection_plan['submitted_plan'] == measured['request']
          and inspection_plan['submitted_worker'] == measured['submitted']
          and checksum(Path(continuation.__file__).read_bytes()) == measured['submitted'][1]
          and checksum(Path(inspection.__file__).read_bytes()) == request['inspection_worker'][1]
          and checksum(Path(inspection.measured.__file__).read_bytes()) == previous_job['reader'][1]
          and measured['physical'] == previous_job['producer'] == request['producer']
          and measured['physical_plan'] == previous_job['physical_plan'] == request['physical_plan']
          and measured['incoming_archive'] == previous_field['original_archive'] == previous_job['archive']
          and measured['actual_timeout'] and measured['terminal'] is None,
          'Different physical run, readback, source, or stopping condition')

    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    archive = a.grid_dir / 'changed_field_and_two_material_groups.zip'
    inspection.measured.transport.archive_download(request['archive'], archive)
    check(archive.stat().st_size == request['archive']['archive_bytes']
          and checksum(archive.read_bytes()) == request['archive']['archive_sha256'], 'Different 305 material archive')
    with ZipFile(archive) as z:
        stop_name = 'retained_270_source_stop.json'
        stop_bytes = z.read(stop_name)
        stop = json.loads(stop_bytes)
        check(measured['original_stops'][stop_name] == dict(bytes=len(stop_bytes), sha256=checksum(stop_bytes), actual=stop)
              and stop['type'] == 'TimeoutError', 'Different original source stop')
        groups = inspection.members(z, previous_field)
        state = inspection.read_state(z, previous_reader, inspection_plan, previous_field)
        current = state['current']
        record = measured['current']
        check(state['source_members'] == measured['original_source_records'] and groups == measured['joint_groups']
              and state.get('terminal') is None and state.get('independent_rules', {}) == measured['independent_sources'] == {}
              and all(current[k] == record[k] for k in ('state', 'state_sha256', 'x', 'd', 'actual', 'origin',
                                                        'spring_travel_mm', 'saved_shell_gradient'))
              and {k:current['material_frame'][k] for k in ('A','W','H0')} == record['frame']
              and current['x'] == request['expected_x'] and current['d'] == request['expected_travel']
              and current['state_sha256'] == request['expected_endpoint']
              and current['saved_shell_gradient']['raw'] == request['expected_material_gradient']
              and current['actual']['source_rule'] == 'g5t4096' and current['actual']['projected_inf'] > 2e-5,
              'Different current field, spring coordinates, material work, or frame')
        by_parent = {r['owner']:r for r in groups}
        check(len(groups) == len(by_parent) == 2, 'Different material trial ancestry')
        previous = by_parent[measured['incoming_x']]
        active = by_parent[current['x']]
        check(previous['count'] == 5 and previous['done'] == previous['total'] == 4436
              and previous['travel'] == previous_field['current']['d'] and previous['states'][0] == current['x']
              and active['count'] == 5 and active['travel'] == current['d']
              and active['total'] == previous['total'] and active['done'] == request['completed_current_tiles']
              and active['remaining'] == active['total']-active['done'] == 1684
              and active['accumulators'] == state['current_group']['accumulators']
              and active['states'] == state['current_group']['state_sha256'],
              'Different retained trial parents, accumulated responses or remaining source')
        frames = measured['retained_frame_members']
        check(len(frames) == 9 and all(ref == state['source_members'][name] for name,ref in frames.items()),
              'Different natural frame or material-work members')
        for name, ref in state['source_members'].items():
            path = Path(name)
            if path.parts[0] not in ('new_material_work','new_natural_frame','peak_field'):
                continue
            check(not path.is_absolute() and '..' not in path.parts and path.suffix in ('.json','.npz'),
                  'Invalid physical restart member')
            b = z.read(name)
            check(len(b) == ref['bytes'] and checksum(b) == ref['sha256'], 'Different retained ' + name)
            dest = a.out / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(b)
    summary = dict(archive=request['archive'], x=current['x'], d=current['d'],
                   endpoint=current['state_sha256'], shell_gradient=current['saved_shell_gradient'],
                   operator=current['actual']['operator_identity'], projected_inf=current['actual']['projected_inf'],
                   previous_group=previous, active_group=active, original_timeout=measured['original_stops'][stop_name]['sha256'])
    (a.out/'restored_270_changed_field_material_progress.json').write_text(json.dumps(summary,allow_nan=False)+'\n')
    return state


def run(a):
    # Match the original worker before importing numpy or the signed physical model.
    profile = {'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
               'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
    if any(os.environ.get(k) != v for k,v in profile.items()):
        env = os.environ.copy()
        env.update(profile)
        os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
    request = continuation.signed(a.plan,a.plan_sha256)
    state = restore(a,request)
    return continuation.continue_material(a,request,state)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        cli.add_argument('--'+key,required=True,type=Path)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=2)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args = cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'retained_270_source_stop.json').write_text(json.dumps(dict(
            type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]),allow_nan=False)+'\n')
        raise
