"""Solve the full-lobe two-clamp control at D=150 mm using exact uniform scaling.

Unknown Cartesian corrections use the H=150 mm coordinates to preserve a
one-to-one continuation of the original Ritz spaces. At fixed material and
physical sheet thickness the actual energy is c^2 Um + Ub. For independent
postprocessing both geometry jets and displacements are scaled to real D150
millimetres, then the unmodified shell audit uses the physical 0.6 mm sheet.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

from run_held_ultrafine import tag, write_json

HERE = Path(__file__).resolve().parent
TARGET = 2.e-5


def npath(directory, level, phase):
    return directory / f'D150-normalized-{tag(level)}-forward-{phase}.npz'


def source_path(directory, level, phase):
    return directory / f'{tag(level)}-forward-{phase}.npz'


def load_sources(cache, out, sources, levels):
    requested = {source_path(cache, level, deg).name for level in levels for deg in (45, 90)}
    fingerprints = {}
    for spec in sources:
        run, artifact, expected = spec.split(':')
        if len(expected) != 64 or len(bytes.fromhex(expected)) != 32:
            raise ValueError('Pass the verified ZIP SHA-256 for every H150 source')
        archive = cache / f'{int(artifact)}.zip'
        if not archive.exists():
            recover = HERE.parents[1] / 'scripts/resume_a1252693/recover_artifacts.py'
            subprocess.run([sys.executable, str(recover), '--out', str(cache), artifact], check=True)
        with archive.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        if digest != expected:
            raise ValueError(f'Wrong SHA-256 for source artifact {artifact}: {digest}')
        with ZipFile(archive) as z:
            for member in z.namelist():
                name = Path(member).name
                if name not in requested:
                    continue
                payload = z.read(member)
                sha = hashlib.sha256(payload).hexdigest()
                if name in fingerprints and fingerprints[name]['state_sha256'] != sha:
                    raise ValueError(f'Two source archives contain different H150 states for {name}')
                (cache / name).write_bytes(payload)
                fingerprints[name] = dict(run=int(run), artifact=int(artifact), archive_sha256=digest,
                                          member=member, state_sha256=sha)
    missing = requested - set(fingerprints)
    if missing:
        raise ValueError(f'Missing source states {sorted(missing)}')
    write_json(out / 'D150-input-states.json', fingerprints)


def scale_factor(cache):
    from q151_geometry import Q151Geometry
    from q151_ritz import D
    geom = Q151Geometry.from_cache(cache)
    return geom, geom.height / D


def mapped_record(shell, state, normalized, c):
    import numpy as np
    from q151_ritz import forms, T
    row = normalized.copy()
    for key in ('maxDispMm','equatorR2','controlRadialSinMm','controlRadialCosMm'):
        if key in row:
            row[key] *= c
    for key in ('amplitudeReactionN','observableMultiplierN','positiveAmplitudeMultiplierN'):
        if row.get(key) is not None:
            row[key] /= c
    # The natural metric and all y jets here use H150 coordinates. Normalized
    # midsurface strain is unchanged; physical curvature strain is kappa/c.
    phase, amp, _ = shell.phase_fields(state[0])
    y = shell.g.y0 + phase + state[1]*amp + shell.basis.apply(state[2:])
    row['maxDistanceToNaturalMaterialMm'] = float(c*np.max(np.linalg.norm(y[0]-shell.yN[0],axis=-1)))
    a, b, _, _ = forms(y)
    eps = [(v-w)/2 for v,w in zip(a, shell.a)]
    kap = [v-w for v,w in zip(b, shell.b)]
    extrema = []
    for h in (T/(2*c), -T/(2*c)):
        xx, xy, yy = [e + h*k for e,k in zip(eps,kap)]
        ax, axy, ay = shell.ai
        mean = (ax*xx+2*axy*xy+ay*yy)/2
        rad = np.sqrt(np.maximum(0., mean**2 - shell.detai*(xx*yy-xy**2)))
        extrema.append((float(np.min(mean-rad)),float(np.max(mean+rad))))
    row['faceStrainMin'] = min(lo for lo,_ in extrema)
    row['faceStrainMax'] = max(hi for _,hi in extrema)
    return row


def read_state(path):
    import numpy as np
    with np.load(path) as d:
        return d['x'], d['coeff']


def initial_check(shell, control, x, c):
    import numpy as np
    angle = x[0]
    energy, grad = shell.value(x)
    h = 1.e-5
    xp, xm = x.copy(), x.copy()
    xp[1] += h
    xm[1] -= h
    fd = (shell.value(xp)[0]-shell.value(xm)[0])/(2*h)
    masked_cm = shell.Cm
    try:
        shell.Cm = masked_cm/(c*c)
        unscaled = shell.value(x,True)
    finally:
        shell.Cm = masked_cm
    metric_energy = c*c*unscaled['Um'] + unscaled['Ub']
    P, ind = control.P, control.ind
    rows = [control.observable(angle,trig)[1][ind] @ P for trig in (np.sin,np.cos)]
    J = np.stack(rows)
    g = P.T @ grad[ind]
    projected = g - J.T @ np.linalg.solve(J@J.T,J@g)
    transformed_error = abs(metric_energy-energy)/max(1.,abs(energy))
    derivative_error = abs(fd-grad[1])/max(1.,abs(fd),abs(grad[1]))
    if transformed_error>1.e-11 or derivative_error>1.e-5:
        raise ArithmeticError('The D150 energy transform or starting amplitude gradient check failed')
    return dict(physicalU=energy,independentlyScaledU=metric_energy,UrelativeError=transformed_error,
                amplitudeGradientNmm=float(grad[1]),amplitudeCenteredFDNmm=float(fd),
                amplitudeDerivativeRelativeError=float(derivative_error),
                admissibleWhitenedGradientL2=float(np.linalg.norm(projected)))


def solve(cache, out, levels, i):
    import numpy as np
    from held_path import HeldPath
    from q151_ritz import Ritz
    from ritz_reduced import ReducedGrid
    geom, c = scale_factor(cache)
    del geom
    level = levels[i]
    k,m,nr,nt = level
    hcache = cache / f'D150-stiffness-c{c:.12f}'
    hcache.mkdir(exist_ok=True)
    grid = ReducedGrid.from_cache(cache, nr, nt, .05, 2)
    shell = Ritz(grid, k, m, 'both', 'q151', hcache)
    shell.Cm *= c*c
    control = HeldPath(shell, phase_symmetry=True, fix_amplitude=True)
    path = out / f'D150-{tag(level)}.json'
    rec = dict(K=k, M=m, nr=nr, nt=nt, scale=c, heightMm=150*c, diameterMm=150.,
               certifiedDiameterRangeMm=[149.995432245845,150.00456775415503],
               diameterConvention='Nominal 150 mm at the midpoint of the R154 source diameter enclosure.',
               fixedBoth=True, fullLobe=True, widthD=.05, optimizationResidualTarget=TARGET,
               normalizedState='Saved x[2:], coeff use the H150 length scale; multiply by c for physical mm.',
               physicalOutput='Displacements and reactions converted to D150 mm and N; energies in N mm.',
               records=[])
    for deg in (45,90):
        seed, _ = read_state(source_path(cache, level, deg))
        if i:
            lowD, lowcoeff = read_state(npath(out, levels[i-1], deg))
            lowH, oldcoeff = read_state(source_path(cache, levels[i-1], deg))
            # Use the actual fine H150 state plus the converged D150 correction
            # on the common low subspace. Angular and meridian bases are nested.
            seed[:2] += lowD[:2]-lowH[:2]
            z = seed[2:].reshape(shell.basis.shape)
            nh, nk = lowcoeff.shape[:2]
            z[:nh,:nk] += lowcoeff-oldcoeff
        initial = initial_check(shell, control, seed, c)
        history = []
        from held_polish import polish
        for budget in (400,'Newton',1200,'Newton'):
            if budget=='Newton':
                seed, obs = polish(control,seed,np.deg2rad(deg))
            else:
                seed, obs = control.step(seed, np.deg2rad(deg), budget, False)
            history.append(dict(budget=budget, iterations=obs['iterations'], U=obs['U'],
                                projectedGradientInf=obs['projectedGradientInf'], message=obs['message'],
                                newton=obs.get('newton')))
            done = obs['projectedGradientInf'] <= TARGET
            row = mapped_record(shell,seed,obs,c)
            row.update(branch='forward', deg=deg, residualTargetReached=done, optimizationPasses=list(history), initialCheck=initial)
            rec['records'] = [r for r in rec['records'] if r['deg'] != deg] + [row]
            write_json(path,rec)
            np.savez_compressed(npath(out,level,deg),x=seed,coeff=seed[2:].reshape(shell.basis.shape),scale=c)
            print('D150 MINIMIZATION', k, deg, history[-1], flush=True)
            if done:
                break


def audit(cache, out, level):
    import numpy as np
    from held_peak import check
    geom, c = scale_factor(cache)
    # check uses 150/height to scale source jets. Supply the exact D150
    # factor and a physically scaled coefficient field to the original audit.
    physical = SimpleNamespace(height=geom.height/c, data=geom.data, jets=geom.jets)
    rows = []
    with TemporaryDirectory() as temp:
        for deg in (45,90):
            source = npath(out,level,deg)
            x, coeff = read_state(source)
            x[2:] *= c
            p = Path(temp) / f'D150-physical-{tag(level)}-forward-{deg}.npz'
            np.savez_compressed(p,x=x,coeff=c*coeff)
            rec = check(physical,p,.05,256,96,256,knots=True,order=4)
            rec.update(scale=c,physicalThicknessMm=.6,deg=deg,normalizedState=source.name)
            rows.append(rec)
            write_json(out/f'D150-K{level[0]}-G4.json', rows)
            print('D150 G4', level[0], deg, rec['UNmm'], rec['faceMin']['strain'],
                  rec['faceMax']['strain'], rec['faceVmMax']['MPa'], flush=True)


def parse_levels(spec):
    levels = [tuple(map(int,part.split(','))) for part in spec.split(';')]
    if len(levels)<2 or any(len(a)!=4 for a in levels):
        raise ValueError('Supply at least two levels, each K,M,nr,nt')
    if any(any(u>v for u,v in zip(a,b)) for a,b in zip(levels,levels[1:])):
        raise ValueError('All meridian, angular and grid orders must be nondecreasing')
    return levels


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--source',action='append',default=[],help='RUN:ARTIFACT:SHA256; may repeat')
    p.add_argument('--levels',default='80,18,80,192;96,20,96,224',help='K,M,nr,nt tuples')
    p.add_argument('--start-at',type=int,default=0,help='Continue from completed lower levels already in --out')
    p.add_argument('--stop-after',type=int,help='Write the requested zero-based level and return')
    p.add_argument('--child',choices=['solve','audit'],help=argparse.SUPPRESS)
    p.add_argument('--index',type=int,default=0,help=argparse.SUPPRESS)
    a = p.parse_args()
    levels = parse_levels(a.levels)
    a.cache.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    if a.child == 'solve':
        return solve(a.cache,a.out,levels,a.index)
    if a.child == 'audit':
        return audit(a.cache,a.out,levels[a.index])
    load_sources(a.cache,a.out,a.source,levels)
    compare = {'relative_change_definition':'abs(finer-coarser)/abs(finer)', 'levels':[]}
    previous = None
    for i,level in enumerate(levels):
        if a.stop_after is not None and i>a.stop_after:
            break
        if i>=a.start_at:
            for mode in ('solve','audit'):
                subprocess.run([sys.executable,str(Path(__file__).resolve()),'--cache',str(a.cache),
                                '--out',str(a.out),'--levels',a.levels,'--child',mode,'--index',str(i)],check=True)
        path = json.loads((a.out/f'D150-{tag(level)}.json').read_text())
        check = json.loads((a.out/f'D150-K{level[0]}-G4.json').read_text())
        data = {}
        for row,peak in zip(path['records'],check):
            angle = row['deg']
            if angle != peak['deg']:
                raise ValueError('Equilibrium and physical G4 receipts refer to different angles')
            data[f'U{angle}_G4_Nmm'] = peak['UNmm']
            data[f'tension{angle}'] = peak['faceMax']['strain']
            data[f'compression{angle}'] = peak['faceMin']['strain']
            data[f'vm{angle}_MPa'] = peak['faceVmMax']['MPa']
            data[f'force{angle}_N'] = row['amplitudeReactionN']
            if angle==45:
                data['torque45_NmmPerRad'] = row['torqueNmmPerRad']
        deltas = {} if previous is None else {n:abs(v-previous[n])/abs(v) for n,v in data.items()}
        criteria = {n:(.01 if n.startswith(('U','torque')) else .02) for n in data if not n.startswith('force')}
        compare['levels'].append(dict(K=level[0],physicalMetrics=data,relativeChange=deltas,
            changeTargets=criteria,allComparedTargetsMet=(all(deltas[n]<=v for n,v in criteria.items())
            if deltas else None),bothResidualTargetsMet=all(row['residualTargetReached'] for row in path['records'])))
        write_json(a.out/'D150-convergence.json',compare)
        previous = data


if __name__ == '__main__':
    main()
