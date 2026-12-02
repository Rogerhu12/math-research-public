"""Inspect physical-face peaks on the archived stationary H150/45 K80 and K96 states."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import held_peak
from check_controlled_face_peaks import compare_faces
from check_d45_g4_basis import BatchedHeldPeakBasis
from q151_geometry import Q151Geometry
from refine_reference_clamps import HERE, save
from refine_reference_clamps_radial import read, sha
from run_held_ultrafine import tag

RUN=46743470285
SOURCE='d668f8874c7011b867d10476c495d52e560e0f06'
CROSSCHECK='758345c42599e341ddb1d1c07ddc3b35d1283ea34c498f2109658a8b7727c0c8'
CASES={
    80: ((80,18,80,192),15537799450,'c0676af8f0bfd49fcdf30f8c2c89dce40c2eb3904cb958dcbdc778fdb5711bec',
         'aa960d58511aa1dd9684e0f35db64cce347f4f8101d0723abedcc4d01f98643b'),
    96: ((96,20,96,224),15541145852,'d6ab1c89c10a7ff746e514639a871944295d8bee9b55d703d9a3d8a6866a4ae1',
         'e8aef323f17a0f32d253bde0c92174fd0b074899ec4e63fccd170007a65d8210'),
}


def replay(cache, out, k, scalar):
    level, artifact, zip_sha, receipt_sha = CASES[k]
    _, m, _, _ = level
    folder=HERE.parent/'results/runs'/str(RUN)/f'held-polish-K{k}'
    receipt_path=folder/'run.json'
    receipt=read(receipt_path)
    if sha(receipt_path)!=receipt_sha or int(receipt['run_id'])!=RUN or receipt['source_sha']!=SOURCE:
        raise ValueError('Incorrect original run or receipt')
    archive=cache/f'{artifact}.zip'
    if sha(archive)!=zip_sha:
        raise ValueError('Incorrect original archive')
    source_name=tag(level)+'-forward-45.npz'
    archived_peaks=f'held_K{k}_G4.json'
    with TemporaryDirectory() as tmp:
        state=Path(tmp)/source_name
        with ZipFile(archive) as z:
            for name,expected in receipt['hashes'].items():
                member,=[v for v in z.namelist() if v==name or v.endswith('/'+name)]
                payload=z.read(member)
                if hashlib.sha256(payload).hexdigest()!=expected:
                    raise ValueError(f'Incorrect archived member: {name}')
                if name==source_name:
                    state.write_bytes(payload)
                if name.endswith('.json') and sha(folder/name)!=expected:
                    raise ValueError(f'Original small result differs from its archived member: {name}')
        with np.load(state,allow_pickle=False) as old:
            x=old['x']
            if (old['coeff'].shape!=(2*m+1,k,3) or not np.array_equal(x[2:],old['coeff'].ravel())
                    or not np.isfinite(x).all() or abs(x[0]-np.pi/4)>1e-10):
                raise ValueError('Incorrect 45-degree state or basis')
        natural=Q151Geometry.from_cache(cache)
        cls=held_peak.Basis if scalar else BatchedHeldPeakBasis
        with patch.object(held_peak,'Basis',cls):
            peaks=held_peak.check(natural,state,.05,256,96,256,knots=True,order=4)
    peaks.update(deg=45,scale=1.,physicalThicknessMm=.6)
    save(out/f'H150-K{k}-G4.json',[peaks])
    hist_path=HERE.parent/'results/held_stationarity_crosscheck.json'
    if sha(hist_path)!=CROSSCHECK:
        raise ValueError('Historical observable crosscheck differs')
    ledger=read(hist_path)['cases']['H150']
    historic,=[s for s in ledger if s['K']==k]
    if any('face' in name.lower() or 'mises' in name.lower() for name in historic['observedTargets'] if '45' in name):
        raise ValueError('Unexpected historical 45-degree acceptance scope')
    saved=read(folder/(tag(level)+'.json'))
    row,=[r for r in saved['records'] if r['deg']==45]
    old_g4=read(folder/archived_peaks)
    if len(old_g4)!=1 or not old_g4[0]['input'].endswith('-forward-90.npz'):
        raise ValueError('Unexpected phase in historic G4')
    doc=dict(size='H150',K=k,M=m,phaseDeg=45,physicalThicknessMm=.6,
             originalRun=RUN,sourceCommit=SOURCE,originalRunReceiptSHA256=receipt_sha,
             artifact=artifact,archiveSHA256=zip_sha,allArchivedMembersVerified=receipt['hashes'],
             stateName=source_name,stateSHA256=receipt['hashes'][source_name],originalG4Input=old_g4[0]['input'],
             historicalAcceptanceSourceSHA256=CROSSCHECK,historicalObservedTargets=historic['observedTargets'],
             historicalScope='Original 45-degree acceptance targets covered native energy and phase torque. '
                             'The original G4 min/max strains and von Mises acceptance targets were all for 90 degrees.',
             projectedGradientInf=row['projectedGradientInf'],nativeUNmm=row['U'],
             nativeSurfaceStrains=[row['faceStrainMin'],row['faceStrainMax']],
             torqueNmmPerRad=row['torqueNmmPerRad'],amplitudeReactionN=row['amplitudeReactionN'],
             relativeNativeToG4U=abs(row['U']-peaks['UNmm'])/peaks['UNmm'],
             harmonicEvaluation='scalar' if scalar else 'batched SciPy, original ordering',
             physicalG4SHA256=sha(out/f'H150-K{k}-G4.json'))
    save(out/f'H150-K{k}-source.json',doc)
    print(k,doc['stateSHA256'],peaks['UNmm'],peaks['byPhysicalFace'],flush=True)


def compare(out):
    rows=[]
    for k in sorted(CASES):
        source=read(out/f'H150-K{k}-source.json')
        path=out/f'H150-K{k}-G4.json'
        if sha(path)!=source['physicalG4SHA256']:
            raise ValueError('Changed G4 receipt')
        pk,=read(path)
        rows.append((source,pk))
    (old,a),(new,b)=rows
    faces=compare_faces(a,b)
    requested={f'{face}/{region}/{metric}':r[metric] for face,parts in faces.items()
               for region in ('global','collar') for r in (parts[region],)
               for metric in ('relativeAbsStrain','relativeVM')}
    def change(x,y):
        return abs(y-x)/abs(y)
    original=dict(U45NativeNmm=change(old['nativeUNmm'],new['nativeUNmm']),
                  torque45NmmPerRad=change(old['torqueNmmPerRad'],new['torqueNmmPerRad']))
    new_fields=dict(U45G4Nmm=change(a['UNmm'],b['UNmm']),
                    minStrain45=change(a['faceMin']['strain'],b['faceMin']['strain']),
                    maxStrain45=change(a['faceMax']['strain'],b['faceMax']['strain']),
                    vm45MPa=change(a['faceVmMax']['MPa'],b['faceVmMax']['MPa']))
    outcome=dict(sourceRun=RUN,sourceCommit=SOURCE,readOnly=True,phaseDeg=45,
                 states=[r[0]['stateSHA256'] for r in rows],G4Outputs=[r[0]['physicalG4SHA256'] for r in rows],
                 bothStationary=all(r[0]['projectedGradientInf']<=2e-5 for r in rows),
                 historical45Observables=original,historical45ObservablesWithinOnePercent=max(original.values())<=.01,
                 newG4ObservablesRelativeToFiner=new_fields,
                 newG4EnvelopePass=all(v<=(.01 if k=='U45G4Nmm' else .02) for k,v in new_fields.items()),
                 byPhysicalFace=faces,requestedPerFaceRelative=requested,
                 perFaceWithinTwoPercent=max(requested.values())<=.02,
                 maximumRequestedPerFaceRelative=max(requested.values()),
                 maximumSignedRelative=max(v for p in faces.values() for v in p['signedAndVMDeltas'].values()),
                 failedPerFace=[k for k,v in requested.items() if v>.02])
    outcome['allCheckedTargetsPassed']=all(outcome[k] for k in ['bothStationary','historical45ObservablesWithinOnePercent',
                                                                   'newG4EnvelopePass','perFaceWithinTwoPercent'])
    save(out/'comparison.json',outcome)
    print(json.dumps(outcome),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--K',type=int,choices=CASES)
    p.add_argument('--scalar-harmonics',action='store_true')
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    if a.K is None:
        compare(a.out)
    elif a.cache is None:
        p.error('Supply --cache for a G4 readback')
    else:
        replay(a.cache,a.out,a.K,a.scalar_harmonics)
