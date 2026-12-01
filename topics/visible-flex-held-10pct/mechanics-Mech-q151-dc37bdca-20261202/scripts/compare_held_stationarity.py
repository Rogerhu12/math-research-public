"""Compare actual H150 and D150 controlled equilibria in the unchanged sensor metric."""
import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from q151_geometry import Q151Geometry, SharedJetQuintic, SHA
from q151_ritz import D, L, DC, partitions
from run_held_ultrafine import tag, write_json

HERE=Path(__file__).resolve().parent
LEVELS=[(80,18,80,192),(96,20,96,224)]
SOURCE=46720253136


def read(path):
    return json.loads(path.read_text())


def shoulder_source(args):
    if args.cache:
        return Q151Geometry.from_cache(args.cache)
    if args.tensor_zip is None or args.source_height is None:
        raise ValueError('Use the complete recovered cache, or a verified tensor ZIP and source q151 polar height.')
    with ZipFile(args.tensor_zip) as z:
        tensor=z.read('tensor.npz')
    if hashlib.sha256(tensor).hexdigest()!=SHA[0]:
        raise ValueError('Mismatched original tensor payload')
    # The equatorial sensor uses only the shoulder graph. No cap quantities
    # other than its independently documented physical scale enter here.
    geo=Q151Geometry.__new__(Q151Geometry)
    with np.load(BytesIO(tensor)) as z:geo.data=dict(z)
    geo.rep=SharedJetQuintic(geo.data['knots'],geo.data['jets'])
    geo.height=args.source_height
    return geo


def target(geo,level):
    _,_,nr,nt=level
    q,_=partitions(0,L,nr,[L+DC-.1*D,L+DC-.15*D])
    u=2*np.pi*np.arange(nt//2)/nt
    pos=geo.jets('shoulder',q[:1],u)[0][0]
    radial=pos[:,0]*np.cos(u)+pos[:,1]*np.sin(u)
    return dict(materialQ=float(q[0]),
                H150C=float(2*np.mean(radial*np.cos(2*u))*150/geo.height),
                originalSin=float(2*np.mean(radial*np.sin(2*u))*150/geo.height))


def record(row,original,target_c,dimensions):
    passes=row['optimizationPasses']
    key='detail' if dimensions=='H150' else 'newton'
    newton=[v[key] for v in passes if v.get(key) is not None]
    initial=newton[0]['initialResidual'] if newton else None
    errors=[v['hessianActionCenteredRelative'] for v in newton if v.get('hessianActionCenteredRelative') is not None]
    oldres=original['projectedGradientInf']
    return dict(angleDeg=row['deg'],elasticEnergyNmm=row['U'],membraneNmm=row['Um'],bendingNmm=row['Ub'],
       torqueNmmPerRad=row['torqueNmmPerRad'],amplitudeReactionN=row['amplitudeReactionN'],
       sineErrorMm=row['controlRadialSinMm'],cosineErrorMm=row['controlRadialCosMm']-target_c,
       cosineTargetMm=target_c,readCosineMm=row['controlRadialCosMm'],minAreaRatio=row['minAreaRatio'],
       projectedResidual=row['projectedGradientInf'],originalTolerance=2.e-5,
       stationarityTargetMet=row['projectedGradientInf']<=2.e-5,
       sourceH150OldResidual=oldres,firstNewtonResidual=initial,
       H150RestoredResidualAbsoluteDifference=(abs(initial-oldres) if dimensions=='H150' and initial is not None else None),
       centeredHessianActionsRelativeErrors=errors)


def metrics(rows,peaks):
    z={}
    for row in rows:
        deg=row['angleDeg']
        if deg==45:z['torque45NmmPerRad']=row['torqueNmmPerRad']
        if deg==45 and deg not in peaks:z['U45NativeNmm']=row['elasticEnergyNmm']
        z[f'amplitudeForce{deg:g}N']=row['amplitudeReactionN']
    for deg,p in peaks.items():
        z[f'U{deg:g}G4Nmm']=p['UNmm']
        z[f'faceMin{deg:g}']=p['faceMin']['strain']
        z[f'faceMax{deg:g}']=p['faceMax']['strain']
        z[f'vonMises{deg:g}MPa']=p['faceVmMax']['MPa']
    return z


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path);p.add_argument('--tensor-zip',type=Path)
    p.add_argument('--source-height',type=float)
    p.add_argument('--runs',type=Path,default=HERE.parent/'results/runs')
    p.add_argument('--h-run',type=int,default=46743470285);p.add_argument('--d-run',type=int,default=46743470377)
    p.add_argument('--sizes',nargs='+',choices=['H150','D150'],default=['H150','D150'])
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();geo=shoulder_source(a);c=geo.height/D
    audit=dict(originalTensorSHA256=SHA[0],originalPolarHeight=geo.height,D150Scale=c,
        independentSensor='Original shoulder spline and warped-material angle Fourier projection at the closest same-grid equatorial ring.',
        residual='Unchanged HeldPath two-sensor null-space projection after original natural-reference whitening.',
        originalWarmStartRun=SOURCE,cases={})
    for size in a.sizes:
        previous=None;history=[]
        for lev in LEVELS:
            k=lev[0];ref=target(geo,lev);ct=ref['H150C']*(1 if size=='H150' else c)
            original=read(a.runs/str(SOURCE)/'held-ultrafine'/(tag(lev)+'.json'))
            old={v['deg']:v for v in original['records']}
            if size=='H150':
                run=a.h_run;base=a.runs/str(run)/f'held-polish-K{k}'
                path=base/(tag(lev)+'.json')
                peak={90:read(base/f'held_K{k}_G4.json')[0]}
            else:
                run=a.d_run;base=a.runs/str(run)/'held-d150'
                path=base/f'D150-{tag(lev)}.json'
                peak={v['deg']:v for v in read(base/f'D150-K{k}-G4.json')}
            rows=[record(v,old[v['deg']],ct,size) for v in read(path)['records']]
            met=metrics(rows,peak)
            change=({n:abs(v-previous[n])/abs(v) for n,v in met.items()} if previous else {})
            tol={n:.01 if n.startswith(('U','torque')) else .02 for n in met if not n.startswith('amplitudeForce')}
            history.append(dict(run=run,K=k,M=lev[1],meridianSpans=lev[2],azimuths=lev[3],
                directNaturalSensor=ref,states=rows,currentMetrics=met,adjacentRelativeToFiner=change,
                separateCollarAndBody={str(d):dict(collarVmMPa=z['collarVmMaxMPa'],collarMin=z['collarFaceMin'],
                    collarMax=z['collarFaceMax'],peakVonMises=z['faceVmMax'],peakTension=z['faceMax'],
                    peakCompression=z['faceMin']) for d,z in peak.items()},
                observedTargets=tol,allObservableTargetsMet=all(change[n]<=v for n,v in tol.items()) if change else None,
                bothStationarityTargetsMet=all(r['stationarityTargetMet'] for r in rows),
                worstSensorErrorMm=max(max(abs(r['sineErrorMm']),abs(r['cosineErrorMm'])) for r in rows)))
            previous=met
        audit['cases'][size]=history
    write_json(a.out,audit)


if __name__=='__main__':
    main()
