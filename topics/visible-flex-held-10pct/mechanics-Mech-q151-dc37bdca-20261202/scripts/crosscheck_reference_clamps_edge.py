"""Cross-check the clamped-B C1 branch at fixed local elements and in low asymmetric modes."""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile
import numpy as np
from scipy.linalg import eigh

from clamped_edge_modes import shell_for
from clamped_revolution_audit import audit
from q151_geometry import Q151Geometry
from q151_ritz import DC,D,L
from refine_reference_clamps import HERE,metrics,save,indices
from refine_reference_clamps_edge import LEVELS,LOCAL_M,solve,complete_check

RUN=46743339795
SOURCE='35377c8540204154a0bdb94b700d4e588fbd2f5c'
REPO='Rogerhu12/math-research-public'
RESULTS=HERE.parent/'results/runs'
EDGE=DC+L-.1*D


def restore(cache):
    case=RESULTS/str(RUN)/'reference-held-edge'
    receipt=json.loads((case/'run.json').read_text())
    assert receipt['source_sha']==SOURCE and int(receipt['run_id'])==RUN
    chain=json.loads((case/'C1-adjacent.json').read_text())
    if not chain['accepted']:raise ValueError('Upstream edge refinements did not meet their own thresholds')
    last=chain['levels'][-1]
    k=last['K']
    url=f'https://api.github.com/repos/{REPO}/actions/runs/{RUN}/artifacts'
    headers={'Accept':'application/vnd.github+json','User-Agent':'q151-mechanics'}
    token=os.environ.get('HELD10_GH_TOKEN')
    if token:headers['Authorization']='Bearer '+token
    with urlopen(Request(url,headers=headers),timeout=60) as response:
        rows=json.load(response)['artifacts']
    arc,=[a for a in rows if a['name']==f'q151-mechanics-reference-held-edge-{RUN}']
    assert arc['workflow_run']['head_sha']==SOURCE
    archive=cache/(str(arc['id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'),
                            '--out',str(cache),str(arc['id'])],check=True)
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==arc['digest'].removeprefix('sha256:')
    basename=f'C1-K{k}.npz'
    with ZipFile(archive) as z:
        name,=[n for n in z.namelist() if Path(n).name==basename]
        data=z.read(name)
    sha=hashlib.sha256(data).hexdigest()
    assert sha==receipt['hashes'][basename]
    path=cache/basename
    path.write_bytes(data)
    return case,chain,path,dict(run=RUN,source=SOURCE,artifact=arc['id'],archiveSha256=arc['digest'],stateSha256=sha)


def diagnostics(cache,out,level,lm,state):
    s=shell_for(cache,level,True)
    with np.load(state) as z:x=z['x']
    k=level[0]
    sym=set(indices(s.basis).tolist())
    ind=[0,1]
    for h,m in enumerate(s.basis.m):
        if m>2:continue
        for j in [*range(8),*range(k,k+6)]:
            for c in range(3):
                i=2+(h*s.basis.shape[1]+j)*3+c
                if i not in sym:ind.append(i)
    ind=np.asarray(ind)
    U,g=s.value(x)
    H=s.hessian(x,ind)
    scale=np.sqrt(np.maximum(np.abs(np.diag(H)), max(np.max(np.abs(np.diag(H)))*1e-13,1e-12)))
    vals,V=eigh(H/scale[:,None]/scale[None,:])
    direction=V[:,0]/scale
    eps=.02/max(1.,np.max(abs(direction)),abs(direction[0])/.05)
    direct=[]
    for step in (-eps,-eps/2,eps/2,eps):
        y=x.copy();y[ind]+=step*direction
        du=s.value(y)[0]-U
        direct.append(dict(step=float(step),deltaUNmm=float(du),
                           linearNmm=float(step*(g[ind]@direction)),
                           quadraticNmm=float(.5*step**2*vals[0])))
    return dict(subspace='Free phase, lobe amplitude, orthogonal symmetry classes represented by m=0,1,2 Cartesian '
                    'components in the first eight global indices and first three paired clamp-edge splines, both meridian parities.',
                checkedDofs=len(ind),allCoefficientDofs=s.size,energyNmm=U,
                directionalGradientInf=float(np.max(abs(g[ind]/scale))),rawGradientInf=float(np.max(abs(g[ind]))),
                normalization='positive diagonal sqrt(max(abs(H_ii),floor)); finite-difference Hessian of analytic gradients',
                minimum=float(vals[0]),maximum=float(vals[-1]),negative=int(np.sum(vals < -1e-5)),
                nearZero=int(np.sum(abs(vals)<=1e-5)),weakModePerturbations=direct)


def edge_report(geom,field):
    peak={}
    for key,hit in field['hotspots'].items():
        dist=(EDGE-hit['q'])*150/geom.height if hit['chart']=='shoulder' else None
        peak[key]=dict(**hit,freeSideDistanceFromClampedEdgeMm=dist)
    traces=field.get('oneSidedClampTraces',{})
    summary={}
    for name in ['freeTrace','fixedTrace']:
        part=[v for key,v in traces.items() if key.endswith('/'+name)]
        if part:summary[name]=dict(minStrain=min(v['minStrain'] for v in part),
                                   maxStrain=max(v['maxStrain'] for v in part),
                                   vmMPa=max(v['vmMPa'] for v in part))
    return dict(hotspots=peak,oneSidedByFaceAndHemisphere=traces,oneSidedEnvelope=summary)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--cache',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();c,o=a.cache.resolve(),a.out.resolve();o.mkdir(parents=True,exist_ok=True)
    case,chain,st,origin=restore(c)
    last=chain['levels'][-1]
    level=next(l for l in LEVELS if l[0]==last['K'])
    k,m,nr,nt,n=level
    lm=LOCAL_M[LEVELS.index(level)]
    geom=Q151Geometry.from_cache(c)
    info=dict(source=origin,qClampEdge=EDGE,physicalMmPerModel=150/geom.height,C2={},C1={},adjacent={})
    for kk in (32,40,56,72,88,104):
        old=RESULTS/'46729156350'/'reference-held-refinement'/f'G4-K{kk}.json'
        info['C2'][str(kk)]=edge_report(geom,json.loads(old.read_text()))
    prior=None
    previous_projected=None
    for row in chain['levels']:
        kk=row['K'];old=json.loads((case/f'C1-G4-K{kk}.json').read_text())
        now=edge_report(geom,old);info['C1'][str(kk)]=now
        if prior is not None:
            delta={}
            for trace in ('freeTrace','fixedTrace'):
                v=now['oneSidedEnvelope'][trace];w=prior['oneSidedEnvelope'][trace]
                delta[trace]={p:abs(v[p]-w[p])/max(abs(v[p]),1e-20) for p in v}
            info['adjacent'][str(kk)]=dict(oneSidedEnvelopeRelativeToFiner=delta,
                        projectedGradientInf=row['optimizer']['whitenedGradInf'],previousProjectedGradientInf=previous_projected,
                        bothProjectedBelowTarget=bool(max(previous_projected,row['optimizer']['whitenedGradInf'])<=2e-6))
        prior=now
        previous_projected=row['optimizer']['whitenedGradInf']
    save(o/'clamp-edge-locations.json',info)
    restricted=diagnostics(c,o,level,lm,st)
    save(o/'low-asymmetric-tangent.json',restricted)
    # Independent refinement of the smooth global meridional basis at the
    # same local element breaks and angular orders as the accepted state.
    target=(104,m,124,max(nt,176),n)
    solve(c,o,target,st,lm)
    state=o/'C1-K104.npz'
    field=audit(geom,state)
    save(o/'fixed-local-global104-G4.json',field)
    full=complete_check(c,o,target,False,lm)
    sol=json.loads((o/'solve-C1-K104.json').read_text())
    current=metrics(field);previous=last['nativeG4']
    change={key:abs(v-previous[key])/abs(v) for key,v in current.items()}
    edges_new=edge_report(geom,field)
    v=edges_new['oneSidedEnvelope'];w=prior['oneSidedEnvelope']
    trace_delta={t:{p:abs(v[t][p]-w[t][p])/max(abs(v[t][p]),1e-20) for p in v[t]} for t in v}
    report=dict(origin=origin,priorGlobalK=k,newGlobalK=104,localElements=n,globalAngularOrder=m,localAngularOrder=lm,
                priorNativeG4=previous,newNativeG4=current,relativeToFiner=change,
                bothResidualsBelowTarget=bool(sol['solved'] and last['optimizer']['whitenedGradInf']<=2e-6),
                symmetryChecksAtIndependentK104=full,clampEdges=edges_new,oneSidedRelativeToPrior=trace_delta,
                priorEdgeFamilyLowAsymmetricTangent=restricted,
                metricsWithinTargets=all(v<=(.01 if key=='U' else .02) for key,v in change.items()))
    save(o/'fixed-local-global-crosscheck.json',report)
    print('FIXED LOCAL',change,'R2',sol['final']['equatorR2'],'tangent',restricted['minimum'],flush=True)


if __name__=='__main__':main()
