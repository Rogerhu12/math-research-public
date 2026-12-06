"""Read the stopped 295-degree material sweep and continue an unfinished source at its actual cursor."""
import argparse
import json
import traceback
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import contact_H020_soft_free295_original_4096_trials_and_resumable_material_sums_4f20805d as source


check, digest, raw, save = source.check, source.digest, source.raw, source.save
ORIGINAL_RECORD = source.original_record


def state_array(z, path, pointer):
    data = z.read(path)
    check(sha256(data).hexdigest() == pointer['state_sha256'], 'Different current shell and finger state')
    with np.load(BytesIO(data), allow_pickle=False) as saved:
        x, d = saved['x'], saved['d']
        check(x.shape == (1935,) and d.shape == (2,) and raw(x) == pointer['x_sha256']
              and raw(d) == pointer['d_sha256'] and np.isfinite(x).all() and np.isfinite(d).all(),
              'Different 1935 shell coefficients or two finger travels')
    return dict(member=path, bytes=len(data), sha256=pointer['state_sha256'])


def accumulated(z, name):
    data = z.read(name)
    with np.load(BytesIO(data), allow_pickle=False) as saved:
        metadata = json.loads(saved['metadata'].item())
        check({key:raw(saved[key]) for key in metadata['payload']} == metadata['payload'],
              'Different material candidate or accumulated array')
        result = dict(member=name, bytes=len(data), sha256=sha256(data).hexdigest(),
                      raw_arrays=metadata['payload'], identity=metadata['identity'])
        if name.endswith('/actual_tiles.npz'):
            ident = metadata['identity']
            done, total = metadata['done'], ident['schedule_length']
            n = len(ident['state_sha256'])
            check(type(done) is int and 0 <= done <= total and n in (1,2) and
                  saved['U'].shape == (n,2) and saved['G'].shape == (n,1935) and
                  saved['area'].shape == (n,) and saved['valid'].shape == (n,) and
                  saved['lo'].shape == saved['hi'].shape == (n,3), 'Different true material-tile cursor')
            result.update(done=done, total=total, remaining=total-done,
                          fields=ident['state_sha256'], valid=saved['valid'].tolist())
        else:
            check(saved['X'].shape == (2,1935) and saved['D'].shape == (2,2) and
                  saved['delta'].shape == saved['projected'].shape == (1931,),
                  'Different two actual shell and spring reference proposals')
            result.update(fields=[raw(x) for x in saved['X']], travel=[raw(d) for d in saved['D']])
    return result


def receive(a, reg):
    archive = reg['archive']
    job = json.loads((source.owner.previous.BASE / reg['producer_job'][0]).read_bytes())
    for rel, expected in (reg['producer_job'],reg['producer'],reg['trial_registration']):
        check(digest(source.owner.previous.BASE / rel) == expected, 'Different source producer or original request')
    check(job['script'] == Path(reg['producer'][0]).name and job['script'] in
          (Path(source.__file__).name,Path(__file__).name) and digest(Path(source.__file__)) == reg['physical_worker_sha256'] and
          job['args'][job['args'].index('--trial-registration-sha256')+1] == a.trial_registration_sha256 ==
          reg['trial_registration'][1] and job['args'][job['args'].index('--plan-sha256')+1] == a.plan_sha256
          and archive['archive_name'] == 'q151-extension-'+str(archive['run_id'])+'-1-'+job['name'],
          'Different completed producer or registered physical plan')
    path = a.grid_dir / ('H020_295_' + str(archive['archive_id']) + '.zip')
    if not path.is_file() or path.stat().st_size != archive['archive_bytes'] or digest(path) != archive['archive_sha256']:
        source.owner.previous.transport.archive_download(archive,path)
    check(path.stat().st_size == archive['archive_bytes'] and digest(path) == archive['archive_sha256'],
          'Different signed 295-degree archive')
    with ZipFile(path) as z:
        names = z.namelist()
        check(len(names) == len(set(names)), 'Duplicate material checkpoint member')
        def doc(name):
            value = z.read(name)
            return json.loads(value), dict(member=name,bytes=len(value),sha256=sha256(value).hexdigest())
        pointer, pfile = doc('peak_field/progress.json')
        observed = pointer['observed']
        measured, mfile = doc('actual_4096_held_correction.json')
        check(pointer['rule'] == measured['source'] == 'g5t4096' and
              observed['operator_identity'] == measured['operator'] and measured['allowed_total'] == 1931 and
              observed['x_sha256'] == pointer['x_sha256'] and observed['d_sha256'] == pointer['d_sha256']
              and measured['initial_replay_traversals'] == 0 and
              measured['initial_4096']['projected_inf'] == reg['initial_projected_inf'] and
              measured['original_endpoint'] == reg['original_endpoint'] and measured['operator'] == reg['operator'] and
              measured['gradient_4096'] == reg['initial_material_gradient'] and
              measured['initial_4096']['x_sha256'] == reg['initial_x_sha256'] and
              measured['initial_4096']['d_sha256'] == reg['initial_d_sha256'],
              'Different original 4096 force, operator or accepted 2048 parent')
        state = state_array(z,'peak_field/'+pointer['file'],pointer)
        gradient = 'peak_field/saved_g5_'+pointer['x_sha256']+'.npz'
        gdata = z.read(gradient)
        with np.load(BytesIO(gdata),allow_pickle=False) as f:
            meta = json.loads(f['metadata'].item())
            check(f['gradient'].shape == (1935,) and raw(f['gradient']) == meta['g'] and
                  meta['owner'] == measured['operator'] and meta['x'] == pointer['x_sha256'],
                  'Different saved full 4096-angle material gradient')
        failure, stop_file = doc('failure_small.json') if 'failure_small.json' in names else ({},None)
        groups = [accumulated(z,n) for n in names if n.startswith('peak_field/') and
                  n.rsplit('/',1)[-1] in ('actual_tiles.npz','candidates.npz')]
        incomplete = [row for row in groups if row.get('remaining',0)>0]
        trace = failure.get('traceback','')
        can_resume = bool(incomplete and failure.get('type') == 'TimeoutError' and
                          ('physical_source_group' in trace or 'in measured_steps' in trace or 'in evaluate' in trace))
        members = [n for n in names if n.startswith('peak_field/') and
                   PurePosixPath(n).suffix in ('.json','.jsonl','.npz')]
        info = dict(archive=archive, pointer=pfile, current_state=state,
                    target_angle_deg=295, shape_coefficients=1935, allowed_shell_directions=1929,
                    spring_coordinates=2, measured_response=mfile,
                    stage=measured['stage'], source_rule=pointer['rule'], current=observed,
                    gradient=dict(member=gradient,bytes=len(gdata),sha256=sha256(gdata).hexdigest(),raw_sha256=meta['g']),
                    original_2048_endpoint=measured['original_endpoint'],initial_4096=measured['initial_4096'],
                    source_groups=groups, original_stop=dict(member=stop_file,details=failure),
                    resume_incomplete_source=can_resume, new_equilibria=0, new_source_integrations=0)
        save(a.out/'received_295_actual_4096_material_cursor.json',info)
        if not can_resume:
            return None
        for name in members:
            rel = PurePosixPath(name)
            check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==name,
                  'Unexpected relative material checkpoint path')
        return path,members


def run(a):
    check(a.resume and digest(a.resume)==a.resume_sha256, 'Different signed stopped-material archive')
    reg = json.loads(a.resume.read_bytes())
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    received = receive(a,reg)
    if received is None:
        return 0
    archive, members = received
    def restore(args, original_request):
        pointer, events = ORIGINAL_RECORD(args,original_request)
        with ZipFile(archive) as z:
            for name in members:
                target = args.out / name
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(z.read(name))
        return pointer,events
    # Keep the original source identity in accumulator keys and numerical checkpoints.
    a.resume = a.resume_sha256 = None
    with patch.object(source,'original_record',restore):
        return source.run(a)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir','trial-registration'):
        ap.add_argument('--'+key,type=Path,required=True)
    for key in ('plan-sha256','trial-registration-sha256'):
        ap.add_argument('--'+key,required=True)
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--kernel-cache-mib',type=float,default=0.)
    ap.add_argument('--tile-rings',type=int,default=4)
    args=ap.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3000:]))
        raise
