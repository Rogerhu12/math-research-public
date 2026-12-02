"""Run a contact cycle and fixed-state readback, or read an existing cycle artifact.

Remaining arguments after -- are passed verbatim to contact_cycle_4f20805d.py.
With --replay-from DIR the original files stay read-only. Use --replay-releases
to relax only the representative release experiments from those loaded states.
"""
import argparse
import csv
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

import numpy as np

from contact_readback_4f20805d import sha, trace_csv


HERE = Path(__file__).resolve().parent
DRIVER = HERE/'contact_cycle_4f20805d.py'
READER = HERE/'contact_readback_4f20805d.py'


def write_json(path, value):
    path = Path(path)
    content = (json.dumps(value,allow_nan=False,indent=2) + '\n').encode()
    tmp = path.with_name(path.name+'.tmp')
    tmp.write_bytes(gzip.compress(content,mtime=0) if path.suffix=='.gz' else content)
    tmp.replace(path)


def run(argv,deadline):
    left = deadline-time.monotonic()
    if left<=0:
        raise TimeoutError('numerical time budget exhausted')
    subprocess.run(list(map(str,argv)), timeout=left, check=True)


def snapshot(directory, require_json=True):
    archive, summary = directory/'states.npz', directory/'cycle.json'
    with np.load(archive,allow_pickle=False) as z:
        meta = json.loads(z['metadata'].item()) if 'metadata' in z else None
        if summary.exists():
            doc = json.loads(summary.read_text())
            if meta is not None and doc!=meta:
                if require_json:
                    raise ValueError('Supplied cycle and checkpoint metadata differ')
                doc = meta
        elif meta is not None and not require_json:
            doc = meta
        else:
            raise ValueError('The replay needs both the cycle and its checkpoint')
        x, d = z['x'], z['d']
        n = len(doc['states'])
        if (x.shape!=(n,doc['n_shell_dofs']) or d.shape!=(n,2) or
            not np.allclose(z['theta_deg'],[r['theta_deg'] for r in doc['states']],rtol=0,atol=1e-9)):
            raise ValueError('Loaded coordinates do not match the archived state list')
        releases = len(z['release_x']) if 'release_x' in z else 0
        if 'release_x' in z and releases!=len(doc['releases']):
            raise ValueError('Release count differs in cycle and archive')
    if not require_json and (not summary.exists() or json.loads(summary.read_text())!=doc):
        write_json(summary,doc)
    return doc, archive, summary, releases


def csv_readback(path, rows):
    # A flat row per saved field fits in small Actions receipts.
    flat = []
    for rec in rows:
        row = {k:rec[k] for k in ('group','index','release','from_index','theta_deg','passes_discrete_2pct')}
        row['coefficient_raw_sha256'] = rec['coefficient_raw_sha256']
        row.update({k:rec['fine'][k] for k in ('membrane_J','bending_J','shell_J')})
        for name,hit in rec['fine']['extrema'].items():
            row.update({name+'_'+k:v for k,v in hit.items()})
        flat.append(row)
    tmp = path.with_suffix('.csv.tmp')
    with tmp.open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(flat[0]) if flat else ['group','index'])
        w.writeheader()
        w.writerows(flat)
    tmp.replace(path)


def readback(a,summary,archive,doc,nrel,receipt,deadline):
    output = a.out/'readback.json.gz'
    spec = dict(nr=a.readback_nr,nt=a.readback_nt,order=a.readback_order,
                rounds=a.hotspot_rounds,source_knots=a.source_knots,
                reader_sha256=sha(READER),state_archive_sha256=sha(archive),cycle_sha256=sha(summary))
    aggregate = None
    done = set()
    if output.exists():
        with gzip.open(output,'rt') as f:
            aggregate = json.load(f)
        if aggregate.get('wrapper_readback')!=spec:
            raise ValueError('Existing readback has different inputs or integration settings')
        done = {(r['group'],r['index']) for r in aggregate['records']}
        csv_readback(a.out/'readback.csv',aggregate['records'])
    target = len(doc['states'])+nrel
    receipt.update(planned_readbacks=target,completed_readbacks=len(done))
    with TemporaryDirectory(prefix='q151-fixed-readback-') as tmp:
        part = Path(tmp)/'part.json.gz'
        for group,count in [('loaded',len(doc['states'])),('release',nrel)]:
            todo = [idx for idx in range(count) if (group,idx) not in done]
            for start in range(0,len(todo),a.batch_size):
                indices = todo[start:start+a.batch_size]
                chosen = ','.join(map(str,indices))
                argv = [sys.executable,READER,'--cycle',summary,'--states',archive,'--cache',a.cache,
                        '--out',part,'--nr',a.readback_nr,'--nt',a.readback_nt,'--order',a.readback_order,
                        '--hotspot-rounds',a.hotspot_rounds,'--indices',chosen if group=='loaded' else 'none',
                        '--release-indices',chosen if group=='release' else 'none']
                if a.grid_dir:
                    argv += ['--grid-dir',a.grid_dir]
                if a.source_knots:
                    argv.append('--source-knots')
                run(argv,deadline)
                with gzip.open(part,'rt') as f:
                    result = json.load(f)
                records = result.pop('records')
                if [(r['group'],r['index']) for r in records]!=[(group,idx) for idx in indices]:
                    raise ValueError('Readback worker returned different state IDs')
                if aggregate is None:
                    aggregate = dict(**result,wrapper_readback=spec,records=[])
                aggregate['records'].extend(records)
                receipt['completed_readbacks'] = len(aggregate['records'])
                aggregate['all_requested_fields_read'] = len(aggregate['records'])==target
                write_json(output,aggregate)
                csv_readback(a.out/'readback.csv',aggregate['records'])
                write_json(a.out/'contact_run.json',receipt)


def release_worker(a):
    """The experiment's ordinary release entry, driven by loaded coefficients only."""
    from contact_cycle_4f20805d import Experiment, save_cycle
    from contact_waist_4f20805d import Contact
    from free_shell_4f20805d import FreeShell
    doc,archive,summary,_ = snapshot(a.replay_from)
    key = dict(original_cycle_sha256=sha(summary),original_states_sha256=sha(archive),
               current_driver_sha256=sha(DRIVER),replay_stability=a.replay_stability)
    par = argparse.Namespace(**doc['parameters'])
    par.stability = a.replay_stability
    if not hasattr(par,'hessian_step'):
        par.hessian_step = 2.e-5
    base = a.out/'release-replay'
    base.mkdir(exist_ok=True)
    for name in ['free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py']:
        expected = doc.get('model_source_sha256',{}).get(name)
        if expected is not None and expected!=sha(HERE/name):
            raise ValueError('Source field basis differs: '+name)
    family_step=float(getattr(par,'family_step_deg',15.))
    shell = FreeShell(a.cache,par.nr,par.nt,par.K,par.M,par.h,
                      angles=np.arange(family_step,180.,family_step),grid_dir=a.grid_dir)
    contact = Contact(shell,par.contact_radial,par.contact_angular,par.radius)
    exp = Experiment(shell,contact,par)
    replay = dict(doc)
    replay['release_replay_source'] = key
    replay['replay_solver_sha256'] = {n:sha(HERE/n) for n in
        ('contact_cycle_4f20805d.py','contact_waist_4f20805d.py','free_shell_4f20805d.py')}
    replay['releases'] = []
    replay.pop('all_stationary',None)
    with np.load(archive,allow_pickle=False) as z:
        loaded = list(zip(z['x'],z['d']))
    released = []
    if (base/'states.npz').exists():
        saved,older,_,_ = snapshot(base,False)
        if (saved.get('release_replay_source')!=key or
                saved.get('replay_solver_sha256')!=replay['replay_solver_sha256']):
            raise ValueError('Release replay belongs to different source data or solver')
        with np.load(older,allow_pickle=False) as z:
            released = list(zip(z['release_x'],z['release_d']))
        replay = saved
    rows = doc['states']
    candidates = {int(np.argmax([r['total_potential_J'] for r in rows])),
                  int(np.argmin([r['projected_amplitude_ratio'] for r in rows]))}
    for angle in (45.,90.,360.):
        i = next((i for i,r in enumerate(rows) if abs(r['theta_deg']-angle)<1e-7),None)
        if i is not None:
            candidates.add(i)
    for i in sorted(candidates):
        for hand in ('waist','polar'):
            if any((r['from_index'],r['release'])==(i,hand) for r in replay['releases']):
                continue
            row,x,d = exp.solve(*loaded[i],np.deg2rad(rows[i]['theta_deg']),release=hand)
            row['from_index'] = i
            replay['releases'].append(row)
            released.append((x,d))
            save_cycle(base,replay,loaded,released)
    replay['all_stationary'] = all(r['stationary'] for r in rows+replay['releases'])
    save_cycle(base,replay,loaded,released)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--readback-nr',type=int,default=16)
    p.add_argument('--readback-nt',type=int,default=64)
    p.add_argument('--readback-order',type=int,default=4)
    p.add_argument('--hotspot-rounds',type=int,default=1)
    p.add_argument('--source-knots',action='store_true')
    p.add_argument('--batch-size',type=int,default=12)
    p.add_argument('--budget-minutes',type=float,default=300)
    p.add_argument('--replay-from',type=Path)
    p.add_argument('--replay-releases',action='store_true')
    p.add_argument('--replay-stability',default='all')
    p.add_argument('--release-worker',action='store_true',help=argparse.SUPPRESS)
    p.add_argument('cycle_args',nargs=argparse.REMAINDER)
    a = p.parse_args()
    a.out,a.cache = a.out.resolve(),a.cache.resolve()
    if a.grid_dir:
        a.grid_dir = a.grid_dir.resolve()
    if a.replay_from:
        a.replay_from = a.replay_from.resolve()
        if a.out==a.replay_from or a.out.is_relative_to(a.replay_from):
            p.error('Use a separate output directory for a read-only replay')
    if a.replay_releases and not a.replay_from:
        p.error('--replay-releases requires --replay-from')
    if min(a.batch_size,a.readback_nr,a.readback_nt,a.readback_order,a.budget_minutes)<=0 or a.hotspot_rounds<0:
        p.error('Expected positive quadrature counts, batch size and budget')
    a.out.mkdir(parents=True,exist_ok=True)
    if a.release_worker:
        return release_worker(a)
    cycle_args = a.cycle_args[1:] if a.cycle_args[:1]==['--'] else a.cycle_args
    if a.replay_from and cycle_args:
        p.error('Replay uses the actual archived physical parameters')
    if any(arg.split('=')[0] in ('--out','--cache','--grid-dir') for arg in cycle_args):
        p.error('Supply --out, --cache and --grid-dir before the cycle arguments')
    directory = a.replay_from or a.out
    deadline = time.monotonic()+60*a.budget_minutes
    run_file = a.out/'contact_run.json'
    original = dict(cycle_args=cycle_args,mode=('release replay' if a.replay_releases else
                'fixed readback' if a.replay_from else 'cycle'),replay_from=str(a.replay_from) if a.replay_from else None,
                driver_sha256=sha(DRIVER),readback_nr=a.readback_nr,readback_nt=a.readback_nt,
                readback_order=a.readback_order,source_knots=a.source_knots,hotspot_rounds=a.hotspot_rounds,
                replay_stability=a.replay_stability,wrapper_sha256=sha(Path(__file__)))
    if a.replay_from:
        original.update(archived_cycle_sha256=sha(directory/'cycle.json'),archived_state_sha256=sha(directory/'states.npz'))
    if run_file.exists() and json.loads(run_file.read_text()).get('request')!=original:
        raise ValueError('Output directory belongs to another immutable request')
    receipt = dict(request=original,github_source=os.getenv('GITHUB_SHA'),stage='starting',status='running')
    if not (a.out/'trace.csv').exists():
        (a.out/'trace.csv').write_text('group,index_in_group,theta_deg,release,stationary\n')
    write_json(run_file,receipt)
    try:
        if not a.replay_from:
            receipt['stage'] = 'cycle'
            write_json(run_file,receipt)
            argv = [sys.executable,DRIVER,'--cache',a.cache,'--out',a.out]
            if a.grid_dir:
                argv += ['--grid-dir',a.grid_dir]
            run([*argv,*cycle_args],deadline)
        elif a.replay_releases:
            receipt['stage'] = 'release replay'
            write_json(run_file,receipt)
            argv = [sys.executable,Path(__file__).resolve(),'--release-worker','--replay-from',directory,
                    '--replay-stability',a.replay_stability,'--out',a.out,'--cache',a.cache]
            if a.grid_dir:
                argv += ['--grid-dir',a.grid_dir]
            run(argv,deadline)
            directory = a.out/'release-replay'
        doc,archive,summary,nrel = snapshot(directory,require_json=bool(a.replay_from))
        trace_csv(doc,a.out/'trace.csv')
        receipt.update(stage='fixed readback',loaded_count=len(doc['states']),releases_saved=nrel,
                       releases_without_saved_coefficients=len(doc['releases'])-nrel,
                       original_model_source_sha256=doc.get('model_source_sha256'),
                       cycle_sha256=sha(summary),state_archive_sha256=sha(archive))
        write_json(run_file,receipt)
        readback(a,summary,archive,doc,nrel,receipt,deadline)
        receipt.update(status='completed',stage='done')
        write_json(run_file,receipt)
    except (subprocess.TimeoutExpired,TimeoutError,subprocess.CalledProcessError,OSError,ValueError,KeyError) as exc:
        receipt['status'] = ('time budget exhausted' if isinstance(exc,(subprocess.TimeoutExpired,TimeoutError))
                             else 'subprocess failed' if isinstance(exc,subprocess.CalledProcessError) else 'input/output failed')
        receipt['diagnostic'] = str(exc)
        receipt['returncode'] = getattr(exc,'returncode',None)
        partial = a.out/'release-replay' if a.replay_releases else directory
        if (partial/'states.npz').exists():
            try:
                doc,archive,summary,nrel = snapshot(partial,require_json=bool(a.replay_from and partial==a.replay_from))
                trace_csv(doc,a.out/'trace.csv')
                receipt.update(loaded_count=len(doc['states']),releases_saved=nrel,
                               state_archive_sha256=sha(archive),cycle_sha256=sha(summary))
            except (OSError,ValueError,KeyError) as err:
                receipt['partial_read_error'] = str(err)
        write_json(run_file,receipt)
        return 124 if receipt['status']=='time budget exhausted' else int(receipt['returncode'] or 1)
    return 0


if __name__=='__main__':
    sys.exit(main())
