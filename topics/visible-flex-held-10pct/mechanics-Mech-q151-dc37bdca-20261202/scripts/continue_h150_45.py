"""Refine an actually stationary H150/45 full-lobe state by one adjacent K level."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import held_peak
from check_d45_g4_basis import BatchedHeldPeakBasis
from check_controlled_face_peaks import compare_faces
from held_path import HeldPath
from held_polish import polish
from local_replay import Inputs
from q151_geometry import Q151Geometry
from q151_ritz import Ritz
from ritz_reduced import ReducedGrid
from run_held_ultrafine import tag, write_json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = 'd668f8874c7011b867d10476c495d52e560e0f06'
START_RUN = 46743470285
AID = 15541145852
ZIP = 'd6ab1c89c10a7ff746e514639a871944295d8bee9b55d703d9a3d8a6866a4ae1'
SEED = '4ed6d1cdc3007345c3b3a373ceabbf251389094d04dc37e862608bbb3d26700b'
KS = tuple(range(96,193,16))
SETTINGS = ('widthD','bodyDivisions','collarDivisions','azimuths','reintegrationGaussOrder',
            'includedSourceKnots','scale','physicalThicknessMm')


def geometry_level(k):
    return k,20+(k-96)//8,k,224+2*(k-96)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def verified_control(source,pk,native,control):
    k=source['K']; _,m,nr,nt=geometry_level(k)
    if (native['K'],native['M'],native['nr'],native['nt'])!=(k,m,nr,nt):
        raise ValueError('Incorrect predecessor basis/grid in the native optimizer record')
    if (control.get('deg')!=45 or control.get('branch')!='forward'
            or abs(control['phaseDeg']-45)>1.e-8 or not 0<=control['projectedGradientInf']<=2.e-5):
        raise ValueError('Expected the forward, stationary 45-degree control row')
    for key,observed in (('nativeUNmm','U'),('projectedGradientInf','projectedGradientInf'),
                         ('torqueNmmPerRad','torqueNmmPerRad'),('amplitudeReactionN','amplitudeReactionN')):
        if not np.isfinite(control[observed]) or control[observed]!=source[key]:
            raise ValueError('Source summary and native control disagree: '+key)
    if not (np.isfinite(pk['UNmm']) and pk['UNmm']>0 and
            (pk['widthD'],pk['bodyDivisions'],pk['collarDivisions'],pk['azimuths'],pk['reintegrationGaussOrder'],
             pk['includedSourceKnots'])==(.05,256,96,256,4,True)):
        raise ValueError('Expected the original knot-aware independent G4 audit')


def predecessor_record(src,k):
    source=read(src/f'H150-K{k}-source.json')
    pkpath=src/f'H150-K{k}-G4.json'
    peak,=read(pkpath)
    if ((source['size'],source['phaseDeg'],source['K'],source['M']) != ('H150',45,k,geometry_level(k)[1])
            or peak['input'] != source['stateName'] or source['stateName']!=tag(geometry_level(k))+'-forward-45.npz'
            or (peak['deg'],peak['scale'],peak['physicalThicknessMm'])!=(45,1.,.6)
            or sha(pkpath)!=source['physicalG4SHA256'] or not 0<=source['projectedGradientInf']<=2.e-5):
        raise ValueError('Incorrect size, phase, G4 field identity or predecessor stationarity')
    return source,peak


def original_state(cache,baseline):
    doc,peak=predecessor_record(baseline,96)
    if (doc['originalRun'],doc['sourceCommit'],doc['artifact'],doc['archiveSHA256'],doc['stateSHA256'])!=(
            START_RUN,SOURCE,AID,ZIP,SEED):
        raise ValueError('The 45-degree G4 replay does not refer to the original H150/K96 state')
    receipt=ROOT/'results'/'runs'/str(START_RUN)/'held-polish-K96'/'run.json'
    meta=read(receipt)
    if (sha(receipt)!=doc['originalRunReceiptSHA256'] or meta['source_sha']!=SOURCE
            or meta['hashes'][doc['stateName']]!=SEED):
        raise ValueError('H150 original state receipt differs')
    native_path=receipt.parent/(tag(geometry_level(96))+'.json')
    if sha(native_path)!=meta['hashes'][native_path.name]:raise ValueError('Incorrect original H150 solve')
    native=read(native_path)
    control,=[row for row in native['records'] if row['deg']==45 and row['branch']=='forward']
    verified_control(doc,peak,native,control)
    archive=cache/f'{AID}.zip'
    if not archive.exists():
        helper=HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(helper),'--out',str(cache),str(AID)],check=True)
    if sha(archive)!=ZIP:
        raise ValueError('H150 original K96 archive SHA-256 mismatch')
    path=cache/doc['stateName']
    with ZipFile(archive) as z:
        member,=[n for n in z.namelist() if Path(n).name==path.name]
        payload=z.read(member)
    if hashlib.sha256(payload).hexdigest()!=SEED:
        raise ValueError('The K96 archive member is not the 45-degree state')
    path.write_bytes(payload)
    return path,doc,peak


def verified_replay(cache,request):
    spec=read(request)
    dest=cache/'H150-original-K80-K96-readback'
    dest.mkdir(parents=True,exist_ok=True)
    names={'comparison.json','H150-K80-G4.json','H150-K80-source.json','H150-K96-G4.json','H150-K96-source.json'}
    if set(spec['files'])!=names:raise ValueError('Incomplete H150 replay contract')
    if set(spec['readbackReceipts'])!={'80','96'}:raise ValueError('Expected both H150 readback jobs')
    for k,entry in spec['readbackReceipts'].items():
        path=ROOT/entry['path'];r=read(path)
        if (sha(path)!=entry['sha256'] or int(r['run_id'])!=entry['run'] or r['source_sha']!=entry['sourceCommit']
                or r['job']!='H15045-K'+k or not r['completeReadback'] or r['originalRun']!=START_RUN):
            raise ValueError('Incorrect H150 readback job identity')
        for name in (f'H150-K{k}-G4.json',f'H150-K{k}-source.json'):
            file=spec['files'][name]
            if ROOT/file['path']!=path.parent/name or r['hashes'][name]!=file['sha256']:
                raise ValueError('Requested baseline file differs from the readback receipt')
    for name,entry in spec['files'].items():
        raw=(ROOT/entry['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=entry['sha256']:raise ValueError('H150 replay file checksum mismatch')
        (dest/name).write_bytes(raw)
    return dest


def assess(old,oldpk,new,newpk):
    def change(a,b):
        return abs(a-b)/abs(b)
    for key in SETTINGS:
        if oldpk[key]!=newpk[key]:
            raise ValueError('Unequal G4 settings: '+key)
    native={key:change(old[key],new[key]) for key in ('nativeUNmm','torqueNmmPerRad')}
    energy=change(oldpk['UNmm'],newpk['UNmm'])
    envelope={key:change(oldpk[key][field],newpk[key][field])
              for key,field in (('faceMin','strain'),('faceMax','strain'),('faceVmMax','MPa'))}
    faces=compare_faces(oldpk,newpk)
    per_face={f'{f}/{region}/{metric}':r[region][metric]
              for f,r in faces.items() for region in ('global','collar') for metric in ('relativeAbsStrain','relativeVM')}
    stationary=all(0<=row['projectedGradientInf']<=2.e-5 for row in (old,new))
    accepted=(stationary and max(native.values())<=.01 and energy<=.01 and
              max(envelope.values())<=.02 and max(per_face.values())<=.02)
    return dict(size='H150',phaseDeg=45,coarseK=old['K'],fineK=new['K'],bothStationary=stationary,
                nativeRelative=native,G4EnergyRelative=energy,globalSignedAndVMRelative=envelope,
                byPhysicalFace=faces,perFaceRequiredRelative=per_face,
                maximumSignedDiagnostic=max(max(x['signedAndVMDeltas'].values()) for x in faces.values()),
                allCheckedTargetsPassed=bool(accepted))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--K',type=int,choices=KS[1:],required=True)
    p.add_argument('--request',type=Path,help='Identity and hashes of the frozen 45-degree G4 replay')
    p.add_argument('--previous-directory',type=Path,help='Local predecessor state, G4, source and comparison.json')
    p.add_argument('--check-only',action='store_true')
    p.add_argument('--scalar-g4',action='store_true',help='Use the original scalar harmonic evaluation for independent G4')
    a=p.parse_args()
    if bool(a.request)==bool(a.previous_directory):
        p.error('Supply exactly one of --request or --previous-directory')
    k=a.K; prior_k=k-16;src=a.previous_directory or verified_replay(a.cache,a.request)
    if src.resolve()==a.out.resolve():
        p.error('Use a separate output directory')
    if a.request:
        if prior_k!=96:p.error('The archived baseline is K96')
        path,old,oldpk=original_state(a.cache,src)
    else:
        old,oldpk=predecessor_record(src,prior_k)
        path=src/old['stateName']
        native_path=src/f'H150-K{prior_k}-solve.json'
        native=read(native_path)
        if sha(native_path)!=old['solveSHA256'] or not native['stationary']:
            raise ValueError('Local native control receipt differs')
        verified_control(old,oldpk,native,native['final'])
    inputs=Inputs()
    inputs.state(path,prior_k,geometry_level(prior_k)[1],45)
    with np.load(path,allow_pickle=False) as state:
        if 'scale' in state and float(state['scale'])!=1.:raise ValueError('A D150-normalized field is not an H150 seed')
    if inputs.files[str(path.resolve())]!=old['stateSHA256']:raise ValueError('Predecessor state checksum mismatch')
    prior=read(src/'comparison.json')
    older,olderpk=predecessor_record(src,prior_k-16)
    observed=assess(older,olderpk,old,oldpk)
    if observed['allCheckedTargetsPassed']!=prior['allCheckedTargetsPassed']:
        raise ValueError('The prior G4/native measurements disagree with the saved acceptance decision')
    if a.request:
        if prior['states'][-1]!=old['stateSHA256'] or prior['G4Outputs'][-1]!=old['physicalG4SHA256']:
            raise ValueError('The baseline comparison references a different K96 field')
    elif (prior['fineK']!=prior_k or prior['fineStateSHA256']!=old['stateSHA256']
          or prior['fineG4SHA256']!=old['physicalG4SHA256']
          or any(prior[key]!=value for key,value in observed.items())):
        raise ValueError('The comparison does not reference this local preceding level')
    if a.check_only:
        print(json.dumps(dict(size='H150',oldK=prior_k,nextK=k,stateSHA256=old['stateSHA256'],
                              previousAccepted=prior['allCheckedTargetsPassed'])))
        return
    a.out.mkdir(parents=True,exist_ok=True)
    progress=a.out/f'H150-K{k}-progress.json'
    provenance=dict(predecessorK=prior_k,predecessorStateSHA256=old['stateSHA256'],
                    predecessorG4SHA256=old['physicalG4SHA256'],precedingComparisonSHA256=sha(src/'comparison.json'),
                    predecessorIdentity=old.get('identity','archived H150 control state'))
    if prior['allCheckedTargetsPassed']:
        write_json(progress,dict(**provenance,status='previous-pair-accepted'))
        return
    write_json(progress,dict(**provenance,status='started'))
    (a.out/f'H150-K{prior_k}-G4.json').write_bytes((src/f'H150-K{prior_k}-G4.json').read_bytes())
    (a.out/f'H150-K{prior_k}-source.json').write_bytes((src/f'H150-K{prior_k}-source.json').read_bytes())
    level=geometry_level(k);_,m,nr,nt=level
    shell=Ritz(ReducedGrid.from_cache(a.cache,nr,nt,.05,2),k,m,'both','q151',a.cache)
    control=HeldPath(shell,phase_symmetry=True,fix_amplitude=True)
    with np.load(path,allow_pickle=False) as data:
        prev=data['coeff'];x=np.zeros(shell.size);x[:2]=data['x'][:2]
        x[2:].reshape(shell.basis.shape)[:prev.shape[0],:prev.shape[1]]=prev
    initial=float(shell.value(x)[0])
    state=a.out/(tag(level)+'-forward-45.npz')
    history=[]
    for method in ('Newton','quasi-Newton','Newton'):
        try:
            if method=='Newton':x,row=polish(control,x,np.pi/4)
            else:x,row=control.step(x,np.pi/4,1000,False)
        except Exception as exc:
            write_json(progress,dict(**provenance,status='interrupted',method=method,
                                     exception=type(exc).__name__,detail=str(exc),completedPasses=history))
            raise
        reached=0<=row['projectedGradientInf']<=2.e-5
        row.update(deg=45,branch='forward')
        history.append(dict(method=method,residual=row['projectedGradientInf'],energyNmm=row['U'],details=row.get('newton')))
        np.savez_compressed(state,x=x,coeff=x[2:].reshape(shell.basis.shape))
        write_json(a.out/f'H150-K{k}-solve.json',dict(size='H150',K=k,M=m,nr=nr,nt=nt,phaseDeg=45,
                   initialEnergyNmm=initial,passes=history,stationary=reached,final=row))
        if reached:break
    backend=held_peak.Basis if a.scalar_g4 else BatchedHeldPeakBasis
    with patch.object(held_peak,'Basis',backend):
        peak=held_peak.check(Q151Geometry.from_cache(a.cache),state,.05,256,96,256,knots=True,order=4)
    peak.update(deg=45,scale=1.,physicalThicknessMm=.6)
    target=a.out/f'H150-K{k}-G4.json'
    write_json(target,[peak])
    new=dict(size='H150',K=k,M=m,phaseDeg=45,physicalThicknessMm=.6,stateName=state.name,stateSHA256=sha(state),
             solveSHA256=sha(a.out/f'H150-K{k}-solve.json'),
             harmonicEvaluation='scalar' if a.scalar_g4 else 'batched SciPy, original ordering',
             physicalG4SHA256=sha(target),projectedGradientInf=row['projectedGradientInf'],nativeUNmm=row['U'],
             torqueNmmPerRad=row['torqueNmmPerRad'],amplitudeReactionN=row['amplitudeReactionN'],
             identity='Actions H150 refinement' if os.getenv('GITHUB_RUN_ID') else 'locally recomputed H150 refinement',
             sourceCommit=os.getenv('GITHUB_SHA'),run=os.getenv('GITHUB_RUN_ID'),**provenance)
    write_json(a.out/f'H150-K{k}-source.json',new)
    comp=assess(old,oldpk,new,peak)
    comp.update(fineStateSHA256=new['stateSHA256'],fineG4SHA256=new['physicalG4SHA256'],**provenance)
    write_json(a.out/'comparison.json',comp)
    write_json(progress,dict(**provenance,status='completed',stationary=reached,accepted=comp['allCheckedTargetsPassed']))
    print('H150 45',k,json.dumps(comp),flush=True)


if __name__=='__main__':
    main()
