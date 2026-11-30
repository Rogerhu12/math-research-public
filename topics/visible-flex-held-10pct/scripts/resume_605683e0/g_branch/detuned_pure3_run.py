"""Continue the detuned pure-three design through the original M24 prefix solver."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

import numpy as np
from scipy.interpolate import PPoly

from detuned_pure3_seed import PROFILE,PROFILE_SHA
from frequency_fixed import HERE,REPO,SCRIPTS,TARGET,digest,load,write

sys.path.insert(0,str(SCRIPTS/'resume_f9f458c8_gauge'))
from accepted import accepted_gauge


def snapshot(out,kind,stage,g,files,details):
    folder=out/f'{stage.name}-{kind}'
    folder.mkdir()
    for src in files:
        dest=folder/src.name
        if dest.exists():raise ValueError('Ambiguous archive path')
        shutil.copyfile(src,dest)
    hashes={p.name:digest(p) for p in folder.iterdir()}
    write(folder/'return.json',dict(kind=kind,stage=stage.name,G=g,sha256=hashes,details=details,
          finite_prefix_accepted=kind=='finite-accept',actual_full_DN=False,fixed_metric_refinement=False))
    print(json.dumps(dict(event='detuned_snapshot',folder=folder.name)),flush=True)


def prepare_init(prior,previous,g,raw):
    last,z=prior
    x,y,p,ps=[z[k].copy() for k in ('x','y','p','pscale')]
    if previous:
        old,a=previous
        if not np.array_equal(a['pscale'],ps):raise ValueError('Changed control coordinates')
        pp=PPoly.construct_fast(a['cubic_c'],a['cubic_x'],axis=1,extrapolate=False)
        ratio=(g-last)/(last-old)
        y+=ratio*(y-pp(x))
        p+=ratio*(p-a['p'])
    else:
        ratio=g/last
        y*=ratio
        p[1:]*=ratio**np.arange(2,25)
        p[0]+=.06604343201*(g*g-last*last)
    if not np.isfinite(y).all() or not np.isfinite(p).all():raise ValueError('Nonfinite predictor')
    np.savez_compressed(raw,x=x,y=y,p=p,pscale=ps)


def original_stage(stage,out,common,options,raw,g,runner=None):
    core=stage/'core.json';write(core,dict(homotopy=0.,gauge_design=g,q_scale=.012))
    cmd=stage/'command.json';opts=options.copy()
    opts[opts.index('--core-config')+1]=str(core)
    write(cmd,dict(command=opts,raw_sha256=digest(raw)))
    shared=[core,cmd,*common]
    snapshot(out,'predictor',stage,g,[raw,*shared],dict(role='unaccepted original initial full field'))
    local=stage/'solve';field=local/'original-prefix'
    journals={'nodal-checkpoints.jsonl':'pre-j','accepted-newton-nodal-checkpoints.jsonl':'post-step'}
    seen=set()
    def collect():
        records=[]
        for jf,prefix in journals.items():
            src=field/jf
            if not src.exists():continue
            for line in src.read_bytes().splitlines(keepends=True):
                if not line.endswith(b'\n'):continue
                r=json.loads(line);name=r['file']
                if name in seen:continue
                rawfile=field/name
                if rawfile.parent!=field or digest(rawfile)!=r['sha256']:raise ValueError('Mutated stage field')
                records.append((rawfile.stat().st_mtime_ns,prefix,r,rawfile))
        for _,prefix,r,src in sorted(records,key=lambda v:v[0]):
            snapshot(out,f'{prefix}-{r["checkpoint_ordinal"]:04d}',stage,g,[src,*shared],r)
            seen.add(src.name)
    with (stage/'solver-stdout.log').open('wb') as log:
        proc=subprocess.Popen([sys.executable,'-u',runner or SCRIPTS/'resume_f9f458c8_gauge_run.py',cmd,raw,local],
                              stdout=log,stderr=subprocess.STDOUT)
        try:
            while proc.poll() is None:
                collect()
                time.sleep(.5)
            collect()
        finally:
            if proc.poll() is None:proc.terminate();proc.wait()
    runfile=field/'run.json'
    returned=load(runfile) if runfile.exists() else {}
    records=[p for p in (runfile,field/'gauge-first-boundary.json',local/'linear-events.jsonl',local/'linear-solves.jsonl',stage/'solver-stdout.log') if p.is_file()]
    try:
        if proc.returncode:raise ValueError(f'Original process returned {proc.returncode}')
        rec,z=accepted_gauge(runfile,REPO,g)
        if rec['modes']!=24 or digest(PROFILE)!=PROFILE_SHA:raise ValueError('Different fixed M24 problem')
    except (KeyError,ValueError,FileNotFoundError) as err:
        files=records+[p for p in (field/(returned.get('raw_return') or {}).get('file',''),field/'physical.npz') if p.is_file()]
        snapshot(out,'unaccepted-return',stage,g,[*files,*shared],dict(reason=str(err),original_returncode=proc.returncode))
        return None
    snapshot(out,'finite-accept',stage,g,[raw,field/rec['raw_return']['file'],field/'physical.npz',*records,*shared],
             dict(rms=float(z['rms'].max()),metric=rec['prefix_audit']['metric_l1'],nodes=len(z['x']),
                  signed_odd_support_sum=rec['odd_support_coordinates']['signed_odd_support_sum']))
    return z


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('archive','physics','work','save'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args()
    archive,physics,work,out=[getattr(args,k).resolve() for k in ('archive','physics','work','save')]
    if any(p.is_relative_to(REPO) or p.exists() for p in (work,out)):raise ValueError('Use new external directories')
    work.mkdir(parents=True);out.mkdir(parents=True)
    chart=archive/'resonant-reference-chart.json';port=archive/'m24-linear-port.json';design=work/'design.json'
    subprocess.run(['node',HERE/'detuned_pure3_design.mjs',port,design],check=True)
    last=load(design)['levels'][-1];k3,k6,k9=last['physical_inlet_ratios']
    if not (last['N']==15360 and abs(k3)<1e-11 and -.010<k6<-.008 and -.005<k9<-.004 and
            abs(last['alpha']+1.25)<.001 and abs(last['beta']-6.5)<.001):raise ValueError('Detuned 3/6/9 ray check failed')
    seed=work/'seed'
    subprocess.run([sys.executable,HERE/'detuned_pure3_seed.py','--archive',archive,'--work',physics,'--outdir',seed],check=True)
    report=seed/'seed-report.json'
    if not load(report)['initializer_within_original_RMS_BC']:raise ValueError('Physical small-amplitude warm field differs')
    options=load(archive/'command.json')['command']
    for k,p in {'source-topic':physics/'multistage-source','short-bridge':physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
                'profile':PROFILE,'chart':chart,'port':port,'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py'}.items():
        options[options.index('--'+k)+1]=str(p)
    common=[chart,port,PROFILE,design,report]
    prior=previous=None;g=.0004;step=.0002
    for ordinal in range(96):
        stage=work/f'stage-{ordinal:03d}';stage.mkdir();raw=stage/'initial.npz'
        if prior:prepare_init(prior,previous,g,raw)
        else:shutil.copyfile(seed/'initial.npz',raw)
        z=original_stage(stage,out,common,options,raw,g)
        # The immutable nonlinear tuples and returns were archived. Only regenerable J/QR workspace is reclaimed.
        for folder in (stage/'solve').glob('linear-[0-9][0-9][0-9]'):
            (folder/'all-arrays.bin').unlink(missing_ok=True)
            for factor in (folder/'qr').glob('pair-*.npz'):factor.unlink()
        if z is None:
            if prior is None or step/2<.000025:raise RuntimeError('Original finite prefix not accepted')
            step/=2
        else:
            previous,prior=prior,(g,z)
            if g==TARGET:return
            if previous:step=min(.012,1.35*step)
        g=min(TARGET,prior[0]+step)
    raise RuntimeError('Stage budget reached')


if __name__=='__main__':main()
