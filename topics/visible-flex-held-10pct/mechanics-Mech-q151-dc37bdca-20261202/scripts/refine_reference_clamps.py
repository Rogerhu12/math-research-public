"""Continue the two-patch natural-revolution equilibrium from the archived K32 state."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import numpy as np
from scipy.linalg import eigh, eigvalsh
from q151_ritz import Grid, Ritz
from ritz_reduced import ReducedGrid
from ritz_tangent import reference_tangent

HERE = Path(__file__).resolve().parent
ARTIFACT = 15531097247
ARCHIVE_SHA = '15608bce7f6a5485b8dce069ee94193df1b9cb8fc6eedaa1e638f7a28de2d687'
STATE_SHA = '68b36be0646f12c84d9012e2e7b3b648dd6af229c2fc7366f219ba95dff00887'
LEVELS = [(40,14,52,128),(56,16,72,144),(72,16,88,144),(88,18,104,160),(104,18,124,176)]


def save(path, payload):
    part = path.with_suffix('.partial')
    part.write_text(json.dumps(payload, indent=2)+'\n')
    part.replace(path)


def initial(cache):
    archive = cache/f'{ARTIFACT}.zip'
    if not archive.exists():
        subprocess.run([sys.executable, str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                        '--out', str(cache), str(ARTIFACT)], check=True)
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA:
        raise RuntimeError('B clamped archive digest differs')
    with ZipFile(archive) as z:
        member, = [name for name in z.namelist() if '/k32/' in '/'+name and name.endswith('-a0.npz')]
        state = z.read(member)
    if hashlib.sha256(state).hexdigest() != STATE_SHA:
        raise RuntimeError('B clamped K32 state digest differs')
    path = cache/'reference-held-K32.npz'
    path.write_bytes(state)
    return path


def indices(basis):
    chosen = [1]  # angle 0 is fixed by the two axial reflection planes
    for h,m in enumerate(basis.m):
        sine = h > 0 and h%2 == 0
        for j in range(basis.shape[1]):
            for c in range(3):
                keep = (m%2 == 0 and not sine and j%2 == 1) if c == 2 else (
                    m%2 == 1 and sine == (c == 1) and j%2 == 0)
                if keep:
                    chosen.append(2+(h*basis.shape[1]+j)*3+c)
    return np.asarray(chosen)


def stage(cache, dest, prev, level):
    k,m,nr,nt = level
    grid = ReducedGrid.from_cache(cache,nr,nt,.05,2,quadrant=True)
    shell = Ritz(grid,k,m,'both','revolution',cache)
    ind = indices(shell.basis)
    with np.load(prev) as old:
        x = np.zeros(shell.size)
        x[1] = old['x'][1]
        coeff = x[2:].reshape(shell.basis.shape)
        old_coeff = old['coeff']
        coeff[:old_coeff.shape[0],:old_coeff.shape[1]] = old_coeff
    excluded = np.setdiff1d(np.arange(shell.size),ind)
    old_odd = float(np.max(np.abs(x[excluded])))
    x[excluded] = 0.
    start = shell.value(x,True)
    # Material tangent is only a preconditioner; all optimized gradients,
    # final Hessians and reintegrations use the nonlinear shell.
    H = reference_tangent(shell,x,ind)
    lam,V = eigh(H)
    floor = max(1e-8, np.max(np.abs(lam))*1e-12)
    P = V/np.sqrt(np.maximum(lam,floor))
    wh = (ind,P,lam)
    history = []
    for budget in (2000,4000,6000):
        x,obs = shell.relax(x,wh,maxiter=budget)
        history.append({key:obs[key] for key in ('U','iterations','whitenedGradInf','activeGradInf','message')})
        if obs['whitenedGradInf'] < 2e-6:break
    path = dest/f'B-clamped-K{k}.npz'
    np.savez_compressed(path,x=x,coeff=x[2:].reshape(shell.basis.shape))
    row = dict(K=k,M=m,radialSpans=nr,angles=nt,dofs=len(ind),initial=start,final=obs,
               suppressedAsymmetricCoefficientMax=old_odd,history=history,
               solved=bool(obs['whitenedGradInf']<2e-6))
    save(dest/f'solve-K{k}.json',row)
    print('SOLVE',k,obs['U'],obs['whitenedGradInf'],obs['equatorR2'],flush=True)
    # Store the whitening map in cache only, to verify tangent eigenvalues
    # at the final accepted level without changing the optimized state.
    np.savez(cache/f'B-preconditioner-K{k}.npz',P=P,ind=ind)


def full_residual(cache,dest,level,final=False):
    k,m,nr,nt = level
    with np.load(dest/f'B-clamped-K{k}.npz') as data:x=data['x']
    full=Ritz(Grid(cache,nr,nt,.05),k,m,'both','revolution',cache)
    U,grad=full.value(x)
    ind=indices(full.basis)
    omit=np.setdiff1d(np.arange(full.size),ind)
    out=dict(UNmm=U,allCoefficientGradInf=float(np.abs(grad).max()),
             excludedCoefficientGradInf=float(np.abs(grad[omit]).max()),
             symmetricCoefficientGradInf=float(np.abs(grad[ind]).max()),
             phaseTorqueNmmPerRadian=float(grad[0]),fullCoefficientCount=full.size)
    del full
    if final:
        grid=ReducedGrid.from_cache(cache,nr,nt,.05,2,quadrant=True)
        shell=Ritz(grid,k,m,'both','revolution',cache)
        with np.load(cache/f'B-preconditioner-K{k}.npz') as saved:P=saved['P']
        H = shell.hessian(x,ind)
        norm = eigvalsh(P.T@H@P)
        out['symmetricTangent'] = dict(dofs=len(ind),whitenedMin=float(norm[0]),
                  whitenedMax=float(norm[-1]),negative=int(np.sum(norm< -1e-5)),
                  nearZero=int(np.sum(np.abs(norm)<=1e-5)))
    save(dest/f'full-residual-K{k}.json',out)
    print('FULL CHECK',k,out,flush=True)


def metrics(a):
    return dict(U=a['UNmm'], strainMin=a['hotspots']['minStrain']['value'],
                strainMax=a['hotspots']['maxStrain']['value'], vmMPa=a['hotspots']['vmMPa']['value'])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--step',choices=['solve','audit','full','last'])
    p.add_argument('--k',type=int)
    p.add_argument('--state',type=Path)
    args=p.parse_args()
    c,o=args.cache,args.out
    c.mkdir(parents=True,exist_ok=True)
    o.mkdir(parents=True,exist_ok=True)
    if args.step=='audit':
        from clamped_revolution_audit import audit
        from q151_geometry import Q151Geometry
        result=audit(Q151Geometry.from_cache(c),args.state)
        save(o/f'G4-K{args.k}.json',result)
        print('NATIVE G4',args.k,metrics(result),flush=True)
        return
    if args.step:
        level=next(l for l in LEVELS if l[0]==args.k)
        if args.step=='solve':stage(c,o,args.state,level)
        else:full_residual(c,o,level,args.step=='last')
        return
    def invoke(kind,k,state):
        subprocess.run([sys.executable,str(Path(__file__).resolve()),'--cache',str(c),'--out',str(o),
                        '--step',kind,'--k',str(k),'--state',str(state)],check=True)
    prev=initial(c)
    invoke('audit',32,prev)
    prior=metrics(json.loads((o/'G4-K32.json').read_text()))
    summary=dict(sourceRun=46726262173,sourceArtifact=ARTIFACT,sourceK32Sha256=STATE_SHA,
                 maxRelativeToFiner={'U':.01,'strainMin':.02,'strainMax':.02,'vmMPa':.02},
                 levels=[dict(K=32,nativeG4=prior)],accepted=False)
    for level in LEVELS:
        k=level[0]
        invoke('solve',k,prev)
        curr=o/f'B-clamped-K{k}.npz'
        invoke('audit',k,curr)
        a=metrics(json.loads((o/f'G4-K{k}.json').read_text()))
        solve=json.loads((o/f'solve-K{k}.json').read_text())
        delta={key:abs(value-prior[key])/max(abs(value),1.e-30) for key,value in a.items()}
        meets=(k>=56 and solve['solved'] and all(value<=summary['maxRelativeToFiner'][key]
                  for key,value in delta.items()))
        invoke('last' if meets or k==LEVELS[-1][0] else 'full',k,curr)
        full=json.loads((o/f'full-residual-K{k}.json').read_text())
        summary['levels'].append(dict(K=k,nativeG4=a,changeRelativeToFiner=delta,
                    solverQuadratureRelative=abs(solve['final']['U']-a['U'])/a['U'],
                    projectedGradInf=solve['final']['whitenedGradInf'],fullGrid=full,meetsTargets=meets))
        summary['accepted']=meets
        save(o/'adjacent-reference-held.json',summary)
        print('ADJACENT K',k,delta,'target',meets,flush=True)
        if meets:break
        prev,prior=curr,a


if __name__=='__main__':main()
