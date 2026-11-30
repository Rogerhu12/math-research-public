"""Checkpoint the actual frontal solution, true J/JT direction and nonlinear acceptance.

Call with the same arguments and R262_FRONTAL_WORK as frontier_resume.py.
Only complete, identity-bound data are reused, leaving the independent observer
and original result writer in place. All checkpoint archives belong in scratch.
"""
import hashlib
import inspect
import json
import os
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
FRONTIER = '7067396cfc8d8bf4affef88c61e4a93dd075fcd74372394b0aaf364e94df4a04'
CORE = '771daeed3f56303b87d79323c0d04fdb9627a32c72d1dfa43d739adf9cfb27a1'
FRONTAL = 'f662017ac0c17398db1dc87bc506264c32a15a1bda21efbd4c866a06e1cf703d'


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def array_sha(x):
    return hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()


def write(path,x,metadata):
    pending=path.with_suffix('.writing')
    record=dict(metadata,array_sha256=array_sha(x))
    with pending.open('wb') as out:
        np.savez_compressed(out,x=x,meta=json.dumps(record,sort_keys=True,allow_nan=False))
    os.replace(pending,path)


def read(path):
    with np.load(path,allow_pickle=False) as a:
        x=a['x']; record=json.loads(str(a['meta']))
    if array_sha(x)!=record.pop('array_sha256'):
        raise ValueError('Physical checkpoint array SHA mismatch')
    return x,record


def location(args):
    if args.steps!=1:
        raise ValueError('The four R262 acceptance problems use one step each')
    binding={}
    for k,v in vars(args).items():
        if k in ('out','scripts'):continue
        binding[k]=sha(v) if isinstance(v,Path) and v.is_file() else str(v)
    binding['core']=CORE
    binding['front']=FRONTAL
    binding['adapter']=sha(__file__)
    sig=hashlib.sha256(json.dumps(binding,sort_keys=True).encode()).hexdigest()
    d=Path(args.out).resolve().parent/('true-step-'+sig)
    d.mkdir(exist_ok=True,parents=True)
    return d


def replay(d,stream,basis,z,w,position,initial,N,block):
    accepted=d/'accepted.npz'
    if accepted.exists():
        x,rec=read(accepted)
        return x,rec['rows'],rec['training']
    path=d/'direction.npz'
    if not path.exists():return None
    change,rec=read(path)
    current=rec['attempts'][-1];stat0=rec['training'];alpha0=current['linear_solve']['alpha_from_second_jet_screen']
    x=initial.copy();success=None
    for back in range(6):
        alpha=alpha0*2**(-back)
        stat=stream.observe(basis,z,w,position,x+alpha*change,N,block)
        current['nonlinear_trials'].append({'alpha':alpha,**stat})
        if stat['weighted_energy']<stat0['weighted_energy'] and stat['metric_peak']<=stat0['metric_peak']*1.001:
            success={'alpha':alpha,'lambda_step':current['lambda_step'],'statistics':stat}
            x+=alpha*change
            break
    if success is None:return None
    rows=[dict(step=0,before=stat0,complete_normal_assembly=rec['assembly'],
               actual_reassemblies_for_lambda_retries=rec['reassemblies'],attempts=rec['attempts'],accepted=success)]
    write(accepted,x,dict(rows=rows,training=stat0))
    return x,rows,stat0


def instrument(core):
    if sha(core.__file__)!=CORE:raise ValueError('Changed frozen equation solver')
    src=inspect.getsource(core.main)
    def replace(before,after):
        nonlocal src
        if src.count(before)!=1:raise ValueError('Changed solver stage '+before)
        src=src.replace(before,after)
    replace(' for step in range(args.steps):',
            ' d=technical_location(args)\n completed=technical_replay(d,stream,basis,z,w,position,initial,N,args.block)\n'
            ' if completed is not None:coeff,rows,initial_training=completed\n'
            ' for step in range(args.steps if completed is None else 0):')
    replace('   for back in range(6):',
            "   technical_write(d/'direction.npz',change,dict(training=initial_training,assembly=assembly,reassemblies=reassemblies,attempts=attempts))\n"
            '   for back in range(6):')
    replace("  print(json.dumps({'step':step,'before':linear.statistics,",
            "  if accepted is not None:technical_write(d/'accepted.npz',coeff,dict(training=initial_training,rows=rows))\n"
            "  print(json.dumps({'step':step,'before':linear.statistics,")
    env=vars(core)
    env.update(technical_location=location,technical_write=write,technical_replay=replay)
    exec(compile(src,core.__file__,'exec'),env)


def install(front):
    if sha(front.__file__)!=FRONTAL:raise ValueError('Changed frontal solver')
    original=front.FrontalSolve.solve
    def cached(self,rhs):
        field_dir=Path(sys.argv[sys.argv.index('--out')+1]).resolve().parent
        folder=field_dir/'technical-linear'/self.work.name
        folder.mkdir(parents=True,exist_ok=True)
        path=folder/(front.digest(np.ascontiguousarray(rhs).reshape(-1))+'.npz')
        if path.exists():
            x,self.last_stats=read(path)
            if array_sha(x)!=self.last_stats['direction_sha256']:raise ValueError('Wrong frontal solution')
            return x
        x=original(self,rhs)
        write(path,x,self.last_stats)
        return x
    front.FrontalSolve.solve=cached
    load=front.load
    def loaded(path):
        module=load(path)
        if Path(path).name=='3f95_r262_stream_linear.py':
            old=module.bounded_band_check
            def attach(core,counts):
                instrument(core)
                return old(core,counts)
            module.bounded_band_check=attach
        return module
    front.load=loaded


if __name__=='__main__':
    path=HERE/'3f95_r262_frontier_resume.py'
    if sha(path)!=FRONTIER:raise ValueError('Changed frozen frontal adapter')
    src=path.read_text()
    if src.count('front.main()')!=1:raise ValueError('Changed frontal entry')
    env={'__file__':str(path),'__name__':'__main__','technical_install':install}
    exec(compile(src.replace('front.main()','technical_install(front)\nfront.main()'),str(path),'exec'),env)
