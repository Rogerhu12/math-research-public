"""Refine the D150 45-degree field until the observed face-strain changes pass the existing test."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile
import numpy as np
from held_path import HeldPath
from held_peak import check
from held_polish import polish
from q151_ritz import Ritz
from ritz_reduced import ReducedGrid
from run_held_d150 import initial_check,mapped_record,read_state,scale_factor
from run_held_ultrafine import tag,write_json

HERE=Path(__file__).resolve().parent
RUN=46743470377
AID=15544035672
SHA='2d2c072df4b193e79564c964f0e9110fc2b7cf92591978da831b67149f50eaff'
FIELD='5103589f1fcfd9b637a7e5e9a77b9bab3a971a5657413b4eaa645dc10d6fbb75'
LEVELS=[(96,20,96,224),(112,22,112,256),(128,24,128,288),(144,26,144,320),(160,28,160,352),
        (176,30,176,384),(192,32,192,416)]


def metrics(peak,row):
    return dict(G4UNmm=peak['UNmm'],torqueNmmPerRad=row['torqueNmmPerRad'],
                surfaceMin=peak['faceMin']['strain'],surfaceMax=peak['faceMax']['strain'],
                vonMisesMPa=peak['faceVmMax']['MPa'],amplitudeReactionN=row['amplitudeReactionN'])


def original(cache,out):
    archive=cache/f'{AID}.zip'
    if not archive.exists():
        script=HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(script),'--out',str(cache),str(AID)],check=True)
    with archive.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=SHA:raise ValueError('Bad source artifact')
    base=tag(LEVELS[0]);state=cache/f'D150-normalized-{base}-forward-45.npz'
    with ZipFile(archive) as z:
        def get(name):
            member,=[v for v in z.namelist() if Path(v).name==name]
            return z.read(member)
        payload=get(state.name)
        if hashlib.sha256(payload).hexdigest()!=FIELD:raise ValueError('Bad source field')
        state.write_bytes(payload)
        old=json.loads(get('D150-'+base+'.json'))
        row,=[v for v in old['records'] if v['deg']==45]
        peak,=[v for v in json.loads(get('D150-K96-G4.json')) if v['deg']==45]
    if row['projectedGradientInf']>2.e-5:raise ValueError('Expected stationary original state')
    return state,dict(K=96,physicalMetrics=metrics(peak,row),projectedGradientInf=row['projectedGradientInf'],
                      sourceRun=RUN,sourceArtifact=AID,sourceZipSHA256=SHA,sourceStateSHA256=FIELD)


def extension_source(cache,request,local_directory):
    """Return the stationary predecessor and the complete comparison history."""
    spec=json.loads(request.read_text())
    level=next(v for v in LEVELS if v[0]==spec['K'])
    name=f'D150-normalized-{tag(level)}-forward-45.npz'
    if local_directory is not None:
        state=local_directory/name
        memo=json.loads((local_directory/'D150-45-adjacent.json').read_text())
    else:
        aid=int(spec['artifact'])
        archive=cache/f'{aid}.zip'
        if not archive.exists():
            subprocess.run([sys.executable,str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                            '--out',str(cache),str(aid)],check=True)
        with archive.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=spec['sha256']:raise ValueError('Invalid prior D45 ZIP')
        with ZipFile(archive) as z:
            def member(filename):
                found,=[n for n in z.namelist() if Path(n).name==filename]
                return z.read(found)
            data=member(name)
            if hashlib.sha256(data).hexdigest()!=spec['state_sha256']:raise ValueError('Invalid prior D45 NPZ')
            buf=member('D150-45-adjacent.json')
            if hashlib.sha256(buf).hexdigest()!=spec['summary_sha256']:raise ValueError('Invalid prior D45 summary')
            memo=json.loads(buf)
        state=cache/f'original-{name}'
        state.write_bytes(data)
    if memo['levels'][-1]['K']!=level[0] or memo['levels'][-1]['projectedGradientInf']>2.e-5:
        raise ValueError('Prior 45-degree field is on the wrong level or lacks stationarity')
    return state,memo


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--K',type=int,choices=[v[0] for v in LEVELS[1:]],required=True)
    p.add_argument('--previous-run',type=Path);p.add_argument('--previous-directory',type=Path)
    a=p.parse_args(argv);a.out.mkdir(parents=True,exist_ok=True)
    summary=a.out/'D150-45-adjacent.json'
    if summary.exists():
        memo=json.loads(summary.read_text())
        if memo.get('accepted'):return
    i=next(idx for idx,lev in enumerate(LEVELS) if lev[0]==a.K)
    k,m,nr,nt=lev=LEVELS[i]
    if a.previous_run:
        source,prior=extension_source(a.cache,a.previous_run,a.previous_directory)
        if not summary.exists():memo=prior
    else:
        source,ref=original(a.cache,a.out)
        if not summary.exists():memo=dict(levels=[ref],accepted=False)
    if memo.get('accepted'):return
    prior_k=LEVELS[i-1][0]
    if memo['levels'][-1]['K']!=prior_k:raise ValueError(f'Missing completed K{prior_k} field')
    previous_local=a.out/f'D150-normalized-{tag(LEVELS[i-1])}-forward-45.npz'
    if previous_local.exists():source=previous_local
    elif (a.previous_run and prior['levels'][-1]['K']!=prior_k) or (i>1 and not a.previous_run):
        raise ValueError(f'Missing K{prior_k} local NPZ')
    geom,c=scale_factor(a.cache)
    hcache=a.cache/f'D150-stiffness-c{c:.12f}';hcache.mkdir(exist_ok=True)
    s=Ritz(ReducedGrid.from_cache(a.cache,nr,nt,.05,2),k,m,'both','q151',hcache);s.Cm*=c*c
    control=HeldPath(s,phase_symmetry=True,fix_amplitude=True)
    old,oc=read_state(source);x=np.zeros(s.size);x[:2]=old[:2]
    coeff=x[2:].reshape(s.basis.shape);nh,nk=oc.shape[:2];coeff[:nh,:nk]=oc
    before=initial_check(s,control,x,c);history=[];deg=45
    state=a.out/f'D150-normalized-{tag(lev)}-forward-45.npz'
    np.savez_compressed(a.out/f'D150-start-K{k}.npz',x=x,coeff=x[2:].reshape(s.basis.shape),scale=c)
    write_json(a.out/f'D150-start-K{k}.json',dict(K=k,predecessorK=prior_k,
               predecessorSHA256=hashlib.sha256(source.read_bytes()).hexdigest(),
               initialCheck=before,note='Transferred initial field, not a stationary or accepted new solution.'))
    for mode in ('Newton','quasi-Newton','Newton'):
        try:
            if mode=='Newton':x,z=polish(control,x,np.pi/4)
            else:x,z=control.step(x,np.pi/4,600,False)
        except Exception as exc:
            write_json(a.out/f'D150-interruption-K{k}.json',dict(K=k,mode=mode,
                       error=type(exc).__name__,detail=str(exc),completedPasses=history,
                       note='No acceptance is inferred from the saved starting field; inspect the structured Hessian audit in the job log.'))
            raise
        reached=z['projectedGradientInf']<=2.e-5
        history.append(dict(mode=mode,energyNmm=z['U'],residual=z['projectedGradientInf'],newton=z.get('newton')))
        row=mapped_record(s,x,z,c)
        row.update(deg=deg,branch='forward',initialCheck=before,optimizationPasses=list(history),
                   residualTargetReached=reached)
        np.savez_compressed(state,x=x,coeff=x[2:].reshape(s.basis.shape),scale=c)
        write_json(a.out/f'D150-{tag(lev)}.json',dict(K=k,nr=nr,nt=nt,M=m,records=[row]))
        print('D150 45 REFINE',k,row['U'],row['projectedGradientInf'],flush=True)
        if reached:break
    physical=SimpleNamespace(height=geom.height/c,data=geom.data,jets=geom.jets)
    with TemporaryDirectory() as temp:
        physical_x=x.copy();physical_x[2:]*=c
        f=Path(temp)/f'D150-physical-{tag(lev)}-forward-45.npz'
        np.savez_compressed(f,x=physical_x,coeff=c*x[2:].reshape(s.basis.shape))
        pk=check(physical,f,.05,256,96,256,knots=True,order=4)
    pk.update(deg=deg,scale=c,physicalThicknessMm=.6)
    write_json(a.out/f'D150-K{k}-G4.json',[pk])
    vals=metrics(pk,row);last=memo['levels'][-1]['physicalMetrics']
    delta={key:abs(v-last[key])/abs(v) for key,v in vals.items()}
    targets={key:(.01 if key in ('G4UNmm','torqueNmmPerRad') else .02) for key in vals if key!='amplitudeReactionN'}
    memo['accepted']=bool(reached and all(delta[key]<=t for key,t in targets.items()))
    memo['levels'].append(dict(K=k,physicalMetrics=vals,relativeToFiner=delta,targets=targets,
                stationarityTargetMet=reached,projectedGradientInf=row['projectedGradientInf'],
                sineErrorMm=row['controlRadialSinMm'],cosineMm=row['controlRadialCosMm'],
                minAreaRatio=row['minAreaRatio'],accepted=memo['accepted'],peakLocation=pk['faceVmMax']))
    write_json(summary,memo)
    print('D150 45 METRICS',json.dumps(memo['levels'][-1]),flush=True)


if __name__=='__main__':main()
