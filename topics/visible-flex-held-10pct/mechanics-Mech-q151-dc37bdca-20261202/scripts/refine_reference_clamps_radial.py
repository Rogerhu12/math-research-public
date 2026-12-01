"""Refine only the radial C1 clamp mesh of the clamped, natural-B K104 shell.

--previous-directory accepts the local output of crosscheck_reference_clamps_edge.py
(K104/E48) or the E96 directory produced here. The archived E48 is the default.
Every local and global coefficient admissible in the original symmetry space is
relaxed. The original four-point element integration, whitened stationarity
test, and independent full-sphere G4 strain/stress evaluation are used.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import clamped_revolution_audit as original_audit
from clamped_edge_modes import edge_knots
from crosscheck_reference_clamps_edge import EDGE, edge_report
from q151_geometry import Q151Geometry
from q151_ritz import D, L
from refine_reference_clamps import HERE, metrics, save
from refine_reference_clamps_edge import complete_check, solve

RUN = 46749608839
SOURCE = '5e63944290fda2e288e71b1b99f8578f07c76acc'
ARTIFACT = 15542817719
ARCHIVE = 'b47790e2f9f69016d216762d3188c7f52973c8209983e618087bf16924b5a630'
STATE = 'C1-K104.npz'
SOLVE = 'solve-C1-K104.json'
FIELD = 'fixed-local-global104-G4.json'
BASE = (104, 16, 124, 176)
LOCAL_M = 12


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def archived(cache):
    receipt = read(HERE.parent/'results'/'runs'/str(RUN)/'reference-held-edge-check'/'run.json')
    if int(receipt['run_id']) != RUN or receipt['source_sha'] != SOURCE:
        raise ValueError('Incorrect archived K104/E48 receipt')
    archive = cache/f'{ARTIFACT}.zip'
    if not archive.exists():
        recover = HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable, str(recover), '--out', str(cache), str(ARTIFACT)], check=True)
    if sha(archive) != ARCHIVE:
        raise ValueError('Incorrect K104/E48 archive')
    directory = cache/'B-K104-E48-input'
    directory.mkdir(exist_ok=True)
    with ZipFile(archive) as z:
        for name in (STATE, SOLVE, FIELD):
            match, = [p for p in z.namelist() if Path(p).name == name]
            payload = z.read(match)
            if hashlib.sha256(payload).hexdigest() != receipt['hashes'][name]:
                raise ValueError(f'Archived member mismatch: {name}')
            (directory/name).write_bytes(payload)
    return directory


def observations(geometry, state, field):
    # If each global extremizer lies in the collar, equality of the sampled
    # global and collar envelopes follows directly. Otherwise evaluate the
    # same jets on the collar subset of the original quadrature/audit grid.
    lo = EDGE-.05*D
    hits = field['hotspots']
    inside = all(v['chart']=='shoulder' and lo <= v['q'] <= EDGE for v in hits.values())
    if inside:
        collar = hits
    else:
        original_rule = original_audit._quadrature
        def collar_rule(breaks, extra, order):
            q,w = original_rule(breaks, extra, order)
            keep = (q>=lo) & (q<=EDGE) & np.isclose(max(breaks), L)
            return q[keep],w[keep]
        with patch.object(original_audit, '_quadrature', collar_rule):
            collar = original_audit.audit(geometry, state)['hotspots']
    face = edge_report(geometry, field)
    values = dict(metrics(field))
    values.update({f'collar/{name}':v['value'] for name,v in collar.items()})
    for label,row in field['oneSidedClampTraces'].items():
        for name in ('minStrain','maxStrain','vmMPa'):
            values[f'{label}/{name}'] = row[name]
    return dict(metrics=values, globalHotspots=face['hotspots'], collarHotspots=collar,
                oneSidedByFaceAndHemisphere=field['oneSidedClampTraces'],
                oneSidedEnvelope=face['oneSidedEnvelope'], globalHotspotsAllInCollar=inside,
                U_mNmm=field['UmNmm'], U_bNmm=field['UbNmm'], minAreaRatio=field['minAreaRatio'])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--elements',type=int,choices=(96,192),required=True)
    p.add_argument('--previous-directory',type=Path,help='Local K104/E48 or K104/E96 state directory')
    a=p.parse_args()
    cache,out=a.cache.resolve(),a.out.resolve()
    cache.mkdir(parents=True,exist_ok=True)
    out.mkdir(parents=True,exist_ok=True)
    n=a.elements
    if n==192 and not a.previous_directory:
        p.error('E192 requires the saved E96 output directory')
    prev=a.previous_directory.resolve() if a.previous_directory else archived(cache)
    if prev==out:
        p.error('Keep predecessor and refined state in separate directories')
    if n==192 and read(prev/'radial-convergence.json')['accepted']:
        print('E96 passed. E192 is unnecessary.',flush=True)
        return
    initial=read(prev/SOLVE)
    with np.load(prev/STATE,allow_pickle=False) as z:
        if int(z['globalK'])!=104 or not np.array_equal(z['edgeKnotsD'],edge_knots(n//2)):
            raise ValueError('Incorrect predecessor global basis or local mesh')
        coeff=z['coeff']
        if (coeff.shape != (33,104+2*(n//2-2),3) or not np.array_equal(z['x'][2:],coeff.ravel())
                or not np.isfinite(z['x']).all()):
            raise ValueError('Incorrect predecessor coefficient field')
    if (initial['M']!=16 or initial['localAngularOrder']!=LOCAL_M or
            initial['angular']!=176 or initial['radialGlobalSpans']!=124):
        raise ValueError('Incorrect predecessor space')
    input_files={name:sha(prev/name) for name in (STATE,SOLVE,FIELD)}
    source=dict(identity='local predecessor',filesSHA256=input_files)
    if not a.previous_directory:
        source.update(identity='archived K104/E48',sourceCommit=SOURCE,runId=RUN,
                      artifactId=ARTIFACT,zipSHA256=ARCHIVE)
    save(out/'predecessor.json',source)
    level=(*BASE,n)
    solve(cache,out,level,prev/STATE,LOCAL_M)
    final=read(out/SOLVE)
    geom=Q151Geometry.from_cache(cache)
    field=original_audit.audit(geom,out/STATE)
    save(out/FIELD,field)
    coarse=observations(geom,prev/STATE,read(prev/FIELD))
    fine=observations(geom,out/STATE,field)
    full=complete_check(cache,out,level,False,LOCAL_M)
    delta={k:abs(v-coarse['metrics'][k])/max(abs(v),1.e-20) for k,v in fine['metrics'].items()}
    tolerances={k:(.01 if k=='U' else .02) for k in delta}
    both_solved=all(s['solved'] and s['final']['whitenedGradInf']<=2e-6 for s in (initial,final))
    failed=[k for k,v in delta.items() if v>tolerances[k]]
    result=dict(source=source,globalK=104,globalM=16,localM=12,globalRadialSpans=124,
                nativeAngularSamples=176,originalG4Angles=256,previousLocalElements=n//2,localElements=n,
                firstElementMm=.30*D*150/(n*geom.height),clampEdgeQ=EDGE,collarRangeD=[.10,.15],
                oneSidedOffsetsFromClampD=[-1e-10,1e-10],previous=coarse,current=fine,
                relativeToFiner=delta,thresholds=tolerances,failedMetrics=failed,
                criterion='Both whitened gradients <=2e-6, relative total U <=1%, and relative signed surface, collar and all sided nonzero trace extrema <=2%.',
                originalStationarityPassed=bool(both_solved),previousWhitenedGradInf=initial['final']['whitenedGradInf'],
                currentWhitenedGradInf=final['final']['whitenedGradInf'],fullGrid=full,
                solverVsG4Relative=abs(final['final']['U']-field['UNmm'])/field['UNmm'],
                stateSHA256=sha(out/STATE),nativeG4SHA256=sha(out/FIELD),accepted=bool(both_solved and not failed))
    save(out/'radial-convergence.json',result)
    print('B radial refinement',n,'accepted',result['accepted'],'failed',failed,flush=True)


if __name__=='__main__':
    main()
