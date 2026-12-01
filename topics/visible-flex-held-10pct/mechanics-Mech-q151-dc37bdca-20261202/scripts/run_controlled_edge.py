"""Check one-sided clamp curvature freedom at the measured 90-degree full-lobe state."""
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
from scipy.linalg import eigh
from clamped_edge_modes import edge_knots, shell_for, transfer
from held_path import HeldPath
from held_polish import polish
from held_peak import check
from q151_geometry import Q151Geometry
from q151_ritz import D
from ritz_tangent import reference_tangent
from run_held_d150 import mapped_record
from run_held_ultrafine import write_json

HERE=Path(__file__).resolve().parent
GLOBAL=(96,20,96,224)


def recover(cache,out,req):
    aid=int(req['artifact'])
    archive=cache/f'{aid}.zip'
    if not archive.exists():
        subprocess.run([sys.executable,str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                        '--out',str(cache),str(aid)],check=True)
    with archive.open('rb') as stream:
        digest=hashlib.file_digest(stream,'sha256').hexdigest()
    if digest!=req['sha256']:raise ValueError('Controlled-state ZIP checksum mismatch')
    with ZipFile(archive) as z:
        def source(name):
            matches=[a for a in z.namelist() if Path(a).name==name]
            if len(matches)!=1:raise ValueError(f'Expected one {name}, found {matches}')
            return z.read(matches[0])
        payload=source(req['state'])
        if hashlib.sha256(payload).hexdigest()!=req['state_sha256']:
            raise ValueError('Controlled-state NPZ checksum mismatch')
        state=cache/f"{req['size']}-C2-{req['state']}"
        state.write_bytes(payload)
        old=json.loads(source(req['path']))
        base,=[v for v in old['records'] if v['deg']==90]
        peaks=json.loads(source(req['peak']))
        peak,=[v for v in peaks if v.get('deg',90)==90]
    write_json(out/'controlled-C2-source.json',dict(request=req,control=base,peak=peak))
    return state,base,peak


def active(b,k,local_m):
    ids=[1]
    for h,m in enumerate(b.m):
        for j in range(b.shape[1]):
            if j>=k and m>local_m:continue
            for c in range(3):
                if (c==2 and m%2==0 and j%2==1) or (c<2 and m%2==1 and j%2==0):
                    ids.append(2+(h*b.shape[1]+j)*3+c)
    return np.array(ids)


def observation(energy,row):
    return dict(G4UNmm=energy['UNmm'],surfaceMin=energy['faceMin']['strain'],
                surfaceMax=energy['faceMax']['strain'],surfaceVonMisesMPa=energy['faceVmMax']['MPa'],
                collarMin=energy['collarFaceMin'],collarMax=energy['collarFaceMax'],
                collarVonMisesMPa=energy['collarVmMaxMPa'],amplitudeReactionN=row['amplitudeReactionN'])


def changes(current,prev):
    return {key:abs(val-prev[key])/abs(val) for key,val in current.items()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--request',type=Path,required=True);p.add_argument('--elements',type=int,choices=(12,24),required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    req=json.loads(a.request.read_text());k,m,nr,nt=GLOBAL;ne=a.elements;local_m=8 if ne==12 else 10
    if req['size'] not in ('H150','D150'):raise ValueError('Unknown size')
    src,baseline,oldpeak=recover(a.cache,a.out,req)
    geom=Q151Geometry.from_cache(a.cache)
    c=1. if req['size']=='H150' else geom.height/D
    level=(*GLOBAL,ne)
    shell=shell_for(a.cache,level,natural='q151',quadrant=False)
    shell.Cm*=c*c
    ind=active(shell.basis,k,local_m)
    H=reference_tangent(shell,shell.xrest,ind)
    val,P=eigh(H);del H
    floor=max(1.e-5,1.e-8*np.max(abs(val)))
    P/=np.sqrt(np.maximum(abs(val),floor))
    shell.conditioner=lambda *args,**kwargs:(ind,P,val)
    control=HeldPath(shell,phase_symmetry=True,fix_amplitude=True)
    edges=edge_knots(ne)
    x=transfer(src if ne==12 else a.out/'C1-E12.npz',shell,k,edges)
    initial,grad=shell.value(x)
    oldpart=ind>=2
    oldpart[oldpart]=(np.mod((ind[oldpart]-2)//3,shell.basis.shape[1])>=k)
    localforce=float(np.max(abs(grad[ind[oldpart]])))
    phases=[]
    for mode in ('Newton','quasi-Newton','Newton'):
        if mode=='Newton':x,row=polish(control,x,np.pi/2)
        else:x,row=control.step(x,np.pi/2,500,False)
        done=row['projectedGradientInf']<=2.e-5
        phases.append(dict(mode=mode,U=row['U'],residual=row['projectedGradientInf'],
                           numericalHistory=row.get('newton')))
        if done:break
    final=mapped_record(shell,x,row,c)
    state=a.out/f'C1-E{ne}.npz'
    coeff=x[2:].reshape(shell.basis.shape)
    np.savez_compressed(state,x=x,coeff=coeff,globalK=k,edgeKnotsD=edges)
    write_json(a.out/f'solve-C1-E{ne}.json',dict(size=req['size'],globalK=k,M=m,localElements=ne,
        activeLocalAzimuthalOrder=local_m,activeDofs=len(ind)-2,fieldSupportPoleD=[.1,.4],
        retained='All original symmetric K96 modes and the selected Cartesian local modes are jointly relaxed.',
        analyticControl='Same C2-clamped original F90 preload, sine zero and full cosine amplitude.',
        initialUNmm=initial,initialLocalRawGradientInf=localforce,passes=phases,final=final,stationarityTargetMet=done))
    physical=SimpleNamespace(height=geom.height/c,data=geom.data,jets=geom.jets)
    with TemporaryDirectory() as temp:
        xpath=Path(temp)/f"{req['size']}-s{nr}-u{nt}-edge{ne}.npz"
        physical_x=x.copy();physical_x[2:]*=c
        np.savez_compressed(xpath,x=physical_x,coeff=c*coeff,globalK=k,edgeKnotsD=edges,auditEdgeKnotsD=edge_knots(24))
        peak=check(physical,xpath,.05,256,96,256,knots=True,order=4)
    write_json(a.out/f'C1-E{ne}-peak.json',peak)
    vals=observation(peak,final);baseline_metrics=observation(oldpeak,baseline)
    summary=a.out/'C1-controlled-comparison.json'
    prior=json.loads(summary.read_text()) if summary.exists() else dict(size=req['size'],phaseDeg=90,
           source=req,C2Global=baseline_metrics,unchangedFixedPatchRadiusD=.1,
           exactC2EdgeMoment='The C2 trial displacement has zero second derivative on the clamp edge.',
           levels=[])
    adjacent=changes(vals,prior['levels'][-1]['metrics']) if prior['levels'] else None
    prior['levels'].append(dict(elements=ne,activeLocalM=local_m,metrics=vals,relativeToC2=changes(vals,baseline_metrics),
          adjacentRelativeToFiner=adjacent,projectedGradientInf=final['projectedGradientInf'],
          sineMm=final['controlRadialSinMm'],cosineMm=final['controlRadialCosMm'],
          minAreaRatio=final['minAreaRatio'],nativeVsG4Relative=abs(final['U']-peak['UNmm'])/peak['UNmm'],
          oneSidedClampTraces=peak['oneSidedClampTraces'],globalHotspot=peak['faceVmMax']))
    write_json(summary,prior)
    print('CONTROLLED C1',req['size'],ne,json.dumps(prior['levels'][-1]),flush=True)


if __name__=='__main__':main()
