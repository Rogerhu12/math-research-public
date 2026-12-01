"""Nested C1 local cubic refinements of the q151 polar-clamped natural-B branch."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile
import numpy as np
from scipy.linalg import eigh,eigvalsh
from q151_geometry import Q151Geometry
from ritz_tangent import reference_tangent
from refine_reference_clamps import indices,metrics,save,HERE
from clamped_revolution_audit import audit
from clamped_edge_modes import edge_knots,shell_for,transfer

LEVELS=[(40,14,52,128,12),(56,16,72,144,24),(72,16,88,144,48),(88,18,104,160,96)]
LOCAL_M=(8,10,12,14)
ARTIFACT=15536244446
ZIP='5e98733a89bf7b1b6f851437be6f8b708000f772a44c28001f7eac2d92e78c03'
FIELD='b50dafffe9f2f026ccf76984993743d00ddfc465ec4bd422be5dd1ae4c161e2b'


def original(cache):
    path=cache/f'{ARTIFACT}.zip'
    if not path.exists():
        subprocess.run([sys.executable,str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                            '--out',str(cache),str(ARTIFACT)],check=True)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=ZIP:raise RuntimeError('Archive digest differs')
    with ZipFile(path) as z:
        name,=[p for p in z.namelist() if Path(p).name=='B-clamped-K40.npz']
        coeff=z.read(name)
    if hashlib.sha256(coeff).hexdigest()!=FIELD:raise RuntimeError('C2 state digest differs')
    saved=cache/'original-C2-K40.npz'
    saved.write_bytes(coeff)
    return saved


def active(s,k,local_m):
    all_ind=indices(s.basis)
    return np.array([i for i in all_ind if i<2 or (i-2)//3%s.basis.shape[1]<k or
                     s.basis.m[(i-2)//3//s.basis.shape[1]]<=local_m])


def solve(cache,out,level,prev,local_m):
    k,m,nr,nt,ne=level
    s=shell_for(cache,level)
    ind=active(s,k,local_m)
    x=transfer(prev,s,k,edge_knots(ne))
    x[np.setdiff1d(np.arange(s.size),ind)]=0.
    initial=s.value(x,True)
    f,g=s.value(x)
    is_local=np.array([i>=2 and (i-2)//3%s.basis.shape[1]>=k for i in ind])
    initial_local_grad=float(np.max(abs(g[ind[is_local]])))
    H=reference_tangent(s,x,ind)
    lam,V=eigh(H)
    floor=max(1e-8,max(abs(lam))*1e-12)
    P=V/np.sqrt(np.maximum(lam,floor))
    hist=[]
    for budget in (2000,4000,6000):
        x,res=s.relax(x,(ind,P,lam),maxiter=budget)
        hist.append({p:res[p] for p in ['U','iterations','message','whitenedGradInf','activeGradInf']})
        if res['whitenedGradInf']<=2e-6:break
    state=out/f'C1-K{k}.npz'
    np.savez_compressed(state,x=x,coeff=x[2:].reshape(s.basis.shape),globalK=k,edgeKnotsD=edge_knots(ne))
    np.savez(cache/f'C1-whiten-K{k}.npz',P=P)
    save(out/f'solve-C1-K{k}.json',dict(globalK=k,M=m,edgeElements=ne,localAngularOrder=local_m,
         initial=initial,final=res,history=hist,initialLocalGradInf=initial_local_grad,
         dofs=len(ind),radialGlobalSpans=nr,angular=nt,solved=bool(res['whitenedGradInf']<=2e-6)))
    print('C1 SOLVE',k,res['U'],res['whitenedGradInf'],flush=True)


def complete_check(cache,out,level,last,local_m):
    k=level[0]
    with np.load(out/f'C1-K{k}.npz') as f:x=f['x']
    s=shell_for(cache,level,True)
    ind=active(s,k,local_m)
    U,g=s.value(x)
    other=np.setdiff1d(np.arange(s.size),ind)
    mirror_odd=np.setdiff1d(np.arange(s.size),indices(s.basis))
    row=dict(UNmm=U,allCoefficientGradInf=float(abs(g).max()),activeCoefficientGradInf=float(abs(g[ind]).max()),
             omittedCoefficientGradInf=float(abs(g[other]).max()),mirrorOddGradInf=float(abs(g[mirror_odd]).max()),
             phaseTorqueNmmPerRad=float(g[0]),completeCoefficientCount=s.size)
    del s
    if last:
        s=shell_for(cache,level)
        P=np.load(cache/f'C1-whiten-K{k}.npz')['P']
        H=s.hessian(x,ind)
        vals=eigvalsh(P.T@H@P)
        row['symmetricTangent']=dict(dofs=len(ind),whitenedMin=float(vals[0]),whitenedMax=float(vals[-1]),
                negative=int(np.sum(vals < -1e-5)),nearZero=int(np.sum(abs(vals)<=1e-5)))
    return row


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--k',type=int,required=True)
    a=p.parse_args()
    c,o=a.cache.resolve(),a.out.resolve()
    o.mkdir(parents=True,exist_ok=True)
    summary_file=o/'C1-adjacent.json'
    prior=json.loads(summary_file.read_text()) if summary_file.exists() else dict(
        sourceRun=46729156350,sourceArtifact=ARTIFACT,sourceStateSha256=FIELD,
        model='Exact same two fixed q151 polar patches, .05D C2 global enrichment plus local C1 cubic functions on 0<d/D-.1<.30.',
        targets=dict(energy=.01,eachSurfacePeak=.02,whitenedGradInf=2.e-6),levels=[],accepted=False)
    if prior['accepted']:return
    index=next(i for i,l in enumerate(LEVELS) if l[0]==a.k)
    level=LEVELS[index]
    local_m=LOCAL_M[index]
    prev=o/f'C1-K{LEVELS[index-1][0]}.npz' if index else original(c)
    solve(c,o,level,prev,local_m)
    state=o/f'C1-K{a.k}.npz'
    field=audit(Q151Geometry.from_cache(c),state)
    save(o/f'C1-G4-K{a.k}.json',field)
    vals=metrics(field)
    sol=json.loads((o/f'solve-C1-K{a.k}.json').read_text())
    delta={}
    accept=False
    if index:
        old=prior['levels'][-1]['nativeG4']
        delta={key:abs(value-old[key])/abs(value) for key,value in vals.items()}
        accept=sol['solved'] and all(d<=(.01 if key=='U' else .02) for key,d in delta.items())
    full=complete_check(c,o,level,accept or index==len(LEVELS)-1,local_m)
    if accept and full['symmetricTangent']['negative']:accept=False
    prior['levels'].append(dict(K=a.k,edgeElements=level[-1],localM=local_m,nativeG4=vals,
                   deltaRelativeToFiner=delta,optimizer=sol['final'],fullGrid=full,
                   solverQuadratureRelative=abs(field['UNmm']-sol['final']['U'])/field['UNmm']))
    prior['accepted']=bool(accept)
    save(summary_file,prior)
    print('C1 ADJACENT',a.k,json.dumps(prior['levels'][-1]),'accepted',accept,flush=True)


if __name__=='__main__':main()
