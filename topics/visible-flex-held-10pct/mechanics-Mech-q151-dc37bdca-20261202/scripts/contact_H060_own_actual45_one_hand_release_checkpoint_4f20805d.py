"""Resume one real release from the accepted 45-degree H060 fixed/free parent."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H060_one_release_from_actual_out45_4f20805d as original
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives

held = original.held
RELEASE_SOURCE = '1fd29d32d4a6018009b3ef7e60b0889d800a60711fbb3a1d8f3afb3c8919e8af'


def source_archive(a, req):
    check = held.check
    job_name, job_sha = req['producer_job']
    job_file = held.BASE / job_name
    check(held.digest(job_file) == job_sha, 'Different release job registration')
    job = json.loads(job_file.read_bytes())
    args = job['args']
    owner = job['script']
    entry_sha = held.digest(held.BASE / 'scripts' / owner)
    check(owner in (Path(original.__file__).name, Path(__file__).name) and
          entry_sha == req['producer_entry_sha256'] and
          held.digest(original.__file__) == RELEASE_SOURCE and
          args[args.index('--plan-sha256')+1] == a.plan_sha256 and
          args[args.index('--resume-sha256')+1] == a.resume_sha256 and
          args[args.index('--release-hand')+1] == a.release_hand and
          args[args.index('--release-action')+1] == 'only' and
          args[args.index('--through-index')+1] == '144',
          'The archived release used another hand, material, or held parent')
    spec = req['source_archive']
    check(spec['archive_name'] == 'q151-extension-'+str(spec['run_id'])+'-1-'+job['name'],
          'The release archive and producer job differ')
    dest = a.grid_dir / 'source-path-restart' / (str(spec['archive_id'])+'.zip')
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.is_file() or dest.stat().st_size != spec['archive_bytes'] or held.digest(dest) != spec['archive_sha256']:
        archives.archive_download(spec, dest)
    return dest


def restore(a, req, history, index, kind, experiment, p, physical, fine):
    import numpy as np
    check, raw = held.check, held.raw
    root = 'release_source/%03d-%s/' % (index,kind)
    folder = history.out / root
    folder.mkdir(parents=True, exist_ok=True)
    replay = json.loads((history.out/'release_parent_replay.json').read_bytes())
    x0, d0, node = history.restore(index)
    check((index,kind) == (9,a.release_hand) and (p.h,p.end,p.gap,p.penalty) == (.6,'free','fixed',256.) and
          experiment.W.shape == (4131,4125) and fine.name == 'g5t512' and
          replay['source']['x_sha256'] == raw(x0) and replay['source']['d_sha256'] == raw(d0),
          'Changed loaded state or release dimensions')
    npose = 6 if kind == 'polar' else 0
    n = 4125+npose
    accepted_blocks = 0
    states = {}
    with ZipFile(source_archive(a,req)) as z:
        names = set(z.namelist())
        check(len(names) == len(z.namelist()), 'Duplicate release ZIP member')
        check(json.loads(z.read('release_parent_replay.json')) == replay,
              'The original release did not replay this held field, gradient and hand')
        progress = z.read(root+'progress.json')
        state = json.loads(progress)
        origin = state['origin']
        check(state['schema'] == 'q151-true-held-source-release-v1' and not state.get('complete') and
              origin['parent_index'] == index and origin['parent_endpoint'] == node['endpoint'] and
              origin['release'] == kind and origin['theta_deg'] == node['theta_deg'] == 45. and
              origin['physical'] == physical and (origin['loaded_x'],origin['loaded_fingers']) == (raw(x0),raw(d0)),
              'Changed release progress, hand or chronological parent')
        if 'failure_small.json' in names:
            failure=json.loads(z.read('failure_small.json'))
            check(failure['type'] == 'TimeoutError','The original release stopped for a different reason')
        def copy_member(name, data):
            target=folder/name
            if target.is_file():
                check(held.digest(target) == sha256(data).hexdigest(),'A different release checkpoint already exists')
            else:
                target.parent.mkdir(parents=True,exist_ok=True)
                held.put(target,data)
        def object_data(name):
            check(re.fullmatch(r'[0-9a-f]{64}[.]npz',name), 'Invalid release object name')
            b=z.read(root+name)
            check(sha256(b).hexdigest() == name[:-4], 'Changed release object')
            return b
        prefixes={}
        for label,record in state['attempts'].items():
            name=record['state']
            b=object_data(name)
            with np.load(BytesIO(b),allow_pickle=False) as f:
                x,e=f['x'],f['extra']
                check(x.shape==(4131,) and e.shape==(npose,) and np.isfinite(x).all() and np.isfinite(e).all() and
                      (raw(x),raw(e)) == (record['x_sha256'],record['extra_sha256']), 'Different release iterate')
            copy_member(name,b)
            if 'final' in record:
                final=record['final']
                check(final['operator_identity']==origin['operator'] and final['source_rule']==fine.name and
                      (final['x_sha256'],final['extra_sha256']) == (raw(x),raw(e)) and
                      final['proper_pose'] and final['constraint_residual']<1e-7 and final['projected_inf']<=p.gtol,
                      'The registered final release field or admissible gradient changed')
            spectrum=record.get('spectrum')
            if spectrum is not None:
                name=record['lowest_mode']
                b=object_data(name)
                with np.load(BytesIO(b),allow_pickle=False) as f:
                    check(f['mode'].shape==(n,) and np.isfinite(f['mode']).all() and
                          spectrum['dimension']==n and len(spectrum['complete_eigenvalues'])==n and 'final' in record,
                          'Incomplete saved release eigensystem')
                copy_member(name,b)
            prefix=sha256(held.encoded(dict(operator=origin['operator'],x=raw(x),extra=raw(e),
                                            step=p.hessian_step,source=fine.name))).hexdigest()
            prefixes[prefix]=label
            states[label]=dict(x=raw(x),extra=raw(e),rule=record['rule'],projected_inf=record['projected_inf'],
                               final='final' in record,spectrum=spectrum['classification'] if spectrum else None)
        check('from_loaded' in states,'No genuine released-hand iterate to continue')
        columns=root+'matrix_columns/'
        for path in sorted(s for s in names if s.startswith(columns) and not s.endswith('/')):
            basename=path[len(columns):]
            match=re.fullmatch(r'([0-9a-f]{64})-(0x[0-9a-f.]+p[+-][0-9]+)-([0-9]+)[.]npz',basename)
            check(match is not None,'Invalid release column checkpoint')
            prefix,t,first=match.group(1),float.fromhex(match.group(2)),int(match.group(3))
            if prefix not in prefixes:
                continue
            check(t in (p.hessian_step,p.hessian_step/2) and first%32==0 and 0<=first<n,
                  'Different released tangent increment or first column')
            b=z.read(path)
            with np.load(BytesIO(b),allow_pickle=False) as f:
                vals=f['values']
                check(str(f['prefix'].item()) == prefix and int(f['first'])==first and
                      vals.shape==(n,min(32,n-first)) and np.isfinite(vals).all() and
                      raw(vals)==str(f['raw_sha256'].item()),'Different original release tangent columns')
            copy_member('matrix_columns/'+basename,b)
            accepted_blocks+=1
        copy_member('progress.json',progress)
        report=dict(original_archive=req['source_archive'],held_parent=replay['source'],origin=origin,
                    original_stage=state['stage'],progress_sha256=sha256(progress).hexdigest(),
                    attempts=states,retained_contact_column_blocks=accepted_blocks)
        held.put(history.out/'original_out45_release_checkpoint.json',held.encoded(report))
        print('ORIGINAL_4131_HELD_OUT45_RELEASE '+json.dumps(report,sort_keys=True),flush=True)


def run(a):
    check=held.check
    check(held.digest(a.release_progress)==a.release_progress_sha256 and
          held.digest(original.__file__)==RELEASE_SOURCE and
          a.release_action=='only' and a.through_index==144,'Different one-hand release registration')
    request=json.loads(a.release_progress.read_bytes())
    sample=original.releases.sample_parent
    def current(history,index,kind,sh,experiment,cp,p,physical,low,high,probe,guard):
        restore(a,request,history,index,kind,experiment,p,physical,high)
        return sample(history,index,kind,sh,experiment,cp,p,physical,low,high,probe,guard)
    with patch.object(original.releases,'sample_parent',current):
        return original.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('out','grid-dir','cache','plan','resume','release-progress'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('plan-sha256','resume-sha256','release-progress-sha256'):
        parser.add_argument('--'+name,required=True)
    parser.add_argument('--release-action',choices=('only',),required=True)
    parser.add_argument('--release-hand',choices=('waist','polar'),required=True)
    parser.add_argument('--through-index',type=int,required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        args.out.mkdir(parents=True,exist_ok=True)
        held.save(args.out/'failure_small.json',dict(type=type(error).__name__,message=str(error)[:500],
                                                     traceback=traceback.format_exc()[-2500:]))
        raise
