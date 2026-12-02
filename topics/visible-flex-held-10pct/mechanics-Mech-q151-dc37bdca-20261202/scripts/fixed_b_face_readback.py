"""Postprocess archived fixed-patch natural-B states on both physical faces, without optimizing."""
import argparse
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile
from unittest.mock import patch

import numpy as np

from scipy.special import sph_harm_y_all
import clamped_revolution_audit as g4
import q151_ritz as ritz
from crosscheck_reference_clamps_edge import EDGE
from q151_ritz import D
from refine_reference_clamps import HERE, save
from refine_reference_clamps_radial import read, sha
from run_held_d150 import scale_factor
from solve_reference_d150 import physical_state, validate_seed

H_CASES = {
    'H72E48': (46743339795, 'reference-held-edge', 72, 48, '', 'C1-G4-K72.json'),
    'H104E48': (46749608839, 'reference-held-edge-check',104,48,'','fixed-local-global104-G4.json'),
    'H104E96': (46761461471, 'reference-held-radial',104,96,'E96/','fixed-local-global104-G4.json'),
}


def batched_basis(grid, mask, k, m):
    # All positive orders needed by the original Basis are cached per block.
    # Both scipy calls use the same normalized spherical-harmonic derivatives.
    table = sph_harm_y_all(k+m-1, m, grid.polar, 0., diff_n=2)
    def lookup(n, order, angles, azimuth, diff_n):
        if angles is not grid.polar or azimuth != 0. or diff_n != 2:
            raise ValueError('Unexpected spherical-harmonic request')
        return tuple(component[n,order] for component in table)
    with patch.object(ritz,'sph_harm_y',lookup):
        return ritz.Basis(grid,mask,k,m)


def collect(output, chart, side, face, q, u, mn, mx, vm):
    for region,keep in [('global',np.ones(len(q),dtype=bool)),
                        ('collar',(q>=EDGE-.05*D)&(q<=EDGE)&(chart=='shoulder'))]:
        rows = np.flatnonzero(keep)
        if not len(rows):
            continue
        hits = output.setdefault(region,{}).setdefault(face,{})
        for label,field,maximum in [('minStrain',mn,False),('maxStrain',mx,True),('vmMPa',vm,True)]:
            sub = field[rows]
            pos = np.argmax(sub) if maximum else np.argmin(sub)
            r,col = np.unravel_index(pos,sub.shape)
            value = float(sub[r,col])
            if label not in hits or (value > hits[label]['value'] if maximum else value < hits[label]['value']):
                hits[label] = dict(value=value, chart=chart, side=side, q=float(q[rows[r]]),
                                   materialAngleDeg=float(np.rad2deg(u[col])))


def comparisons(root, out):
    pairs = [('H72E48','H104E48'), ('H104E48','H104E96'),
             ('DK72','DK104'), ('DK104','DE96')]
    summary = {}
    for coarse_name,fine_name in pairs:
        files = [root/(name+'.json') for name in (coarse_name,fine_name)]
        coarse,fine = (read(f) for f in files)
        if not all(r['archivedAggregateReproduced'] for r in (coarse,fine)):
            raise ValueError('An original G4 envelope was not reproduced')
        diffs = {}
        for region,faces in fine['faces'].items():
            for face,hits in faces.items():
                prior = coarse['faces'][region][face]
                for metric in ('minStrain','maxStrain','vmMPa','maxAbsStrain'):
                    old = prior[metric] if metric=='maxAbsStrain' else prior[metric]['value']
                    val = hits[metric] if metric=='maxAbsStrain' else hits[metric]['value']
                    diffs['/'.join((region,face,metric))] = abs(val-old)/abs(val)
        wanted = {key:v for key,v in diffs.items() if key.endswith(('/vmMPa','/maxAbsStrain'))}
        summary[coarse_name+'-to-'+fine_name] = dict(
            finerReceiptsSHA256=sha(files[1]), coarserReceiptsSHA256=sha(files[0]),
            relativeToFiner=diffs, maximumForFaceAbsoluteStrainAndVM=max(wanted.values()),
            requestedPerFaceWithinTwoPercent=all(v<=.02 for v in wanted.values()),
            allSignedAndVMWithinTwoPercent=all(v<=.02 for v in diffs.values()))
    save(out,dict(scope='Physical exterior and interior original-span G4 postprocessing, '
                  '0.10D-0.15D collar and whole shell; same archived equilibrium coefficients.',
                  comparison=summary))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scalar-harmonics', action='store_true', help='Use the original per-degree SciPy calls')
    p.add_argument('--case', choices=[*H_CASES, 'DK72','DK104','DK136','DE96','DE192'])
    p.add_argument('--cache', type=Path)
    p.add_argument('--artifact', type=int)
    p.add_argument('--archive-sha256')
    p.add_argument('--compare-root', type=Path, help='Build comparisons from the six completed case JSON files')
    p.add_argument('--out', required=True, type=Path)
    a=p.parse_args()
    if a.compare_root is not None:
        comparisons(a.compare_root,a.out)
        return
    if not all((a.case, a.cache, a.artifact, a.archive_sha256)):
        p.error('A single case requires --case, --cache, --artifact and --archive-sha256')
    if a.case in H_CASES:
        run,job,k,ne,prefix,fieldname = H_CASES[a.case]
        folder = HERE.parent/'results/runs'/str(run)/job
    else:
        run,job = 46840612420,'reference-held-d150'
        folder = HERE.parent/'results/runs'/str(run)/job
        label = a.case[1:]
        stage = read(folder/label/'stage.json')
        k,ne,prefix,fieldname = stage['globalK'],stage['localElements'],label+'/','physical-G4.json'
    name=prefix+f'C1-K{k}.npz'
    receipt=read(folder/'run.json')
    old=read(folder/prefix/fieldname)
    if sha(folder/prefix/fieldname) != receipt['hashes'][prefix+fieldname]:
        raise ValueError('Archived physical G4 receipt digest differs')
    archive=a.cache/f'{a.artifact}.zip'
    if sha(archive)!=a.archive_sha256:
        raise ValueError('Archive SHA-256 mismatch')
    geom,c=scale_factor(a.cache)
    scale=1. if a.case in H_CASES else c
    geom=SimpleNamespace(height=geom.height/scale,data=geom.data,jets=geom.jets)
    faces={}
    def callback(*block):
        collect(faces,*block)
    with TemporaryDirectory() as tmp:
        state=Path(tmp)/'source.npz'
        with ZipFile(archive) as z:
            member,=[f for f in z.namelist() if f==name or f.endswith('/'+name)]
            data=z.read(member)
        digest=hashlib.sha256(data).hexdigest()
        if digest!=receipt['hashes'][name]:
            raise ValueError('Archived NPZ member SHA-256 mismatch')
        state.write_bytes(data)
        validate_seed(state,k,ne)
        if scale!=1.:
            physical=Path(tmp)/'physical.npz'
            physical_state(state,physical,scale)
            state=physical
        constructor = ritz.Basis if a.scalar_harmonics else batched_basis
        with patch.object(g4,'Basis',constructor):
            current=g4.audit(geom,state,nt=256,order=4,face_callback=callback)
    for reg,rows in faces.items():
        for hits in rows.values():
            hits['maxAbsStrain']=max(abs(hits[t]['value']) for t in ('minStrain','maxStrain'))
    differences={key:abs(old[key]-current[key]) for key in ('UNmm','UmNmm','UbNmm','minAreaRatio')}
    relative={key:differences[key]/abs(old[key]) for key in differences}
    for key in ('minStrain','maxStrain','vmMPa'):
        global_values=[hits[key]['value'] for hits in faces['global'].values()]
        reduced=(min if key=='minStrain' else max)(global_values)
        if reduced!=current['hotspots'][key]['value']:
            raise ArithmeticError('Face reduction does not reproduce the same-pass global envelope')
        differences[key]=abs(reduced-old['hotspots'][key]['value'])
        relative[key]=differences[key]/abs(old['hotspots'][key]['value'])
    passed=all(v<1e-7 for v in relative.values())
    method='scalar' if a.scalar_harmonics else 'batched, original ordering'
    result=dict(case=a.case, sphericalHarmonicEvaluation=method, run=run,source=receipt['source_sha'],artifact=a.artifact,
                archiveSHA256=a.archive_sha256,archiveMember=member,memberSHA256=digest,
                archivedG4SHA256=receipt['hashes'][prefix+fieldname],physicalScale=scale,
                physicalThicknessMm=.6,angles=256,gaussOrder=4,globalK=k,localElements=ne,
                actualG4Nmm=current['UNmm'],faces=faces,samePassAggregateAbsoluteError=differences,
                samePassAggregateRelativeError=relative,archivedAggregateReproduced=passed)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    save(a.out,result)
    print(a.case,passed,'max relative readback',max(relative.values()),flush=True)
    if not passed:
        raise ArithmeticError('Archived physical G4 envelope or energy does not match')


if __name__=='__main__':
    main()
