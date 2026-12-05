"""Locate off-grid errors and audit pullback invariance without a new surface call."""
import ast,hashlib,json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

PER=2*np.pi
def digest(values):
    h=hashlib.sha256()
    for a in values:
        a=np.ascontiguousarray(a,dtype=np.float64);h.update(str(a.shape).encode());h.update(a.tobytes())
    return h.hexdigest()
def gram(W):
    T=W[1:3].transpose(1,0,2)
    return T@T.transpose(0,2,1)
def curvature(W):
    T=W[1:3].transpose(1,0,2)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    acc=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
    II=-np.einsum('ni,njki->njk',N,acc)
    Li=np.linalg.inv(np.linalg.cholesky(gram(W)))
    return np.linalg.eigvalsh(Li@II@Li.transpose(0,2,1))
def scalar(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    raise TypeError(type(v).__name__)
def cell(q,a,knots,na):
    radial=np.searchsorted(knots,q,side='right')-1
    radial=np.clip(radial,0,len(knots)-2)
    angular=np.floor((a%PER)*na/PER).astype(int)%na
    return radial,angular

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();src=Path(cfg['layer_path']).read_text()
    # Execute only the already pinned pure Layer class. It has no physical imports.
    tree=ast.parse(src);cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='Layer')
    scope=dict(np=np,sparse=sparse,BSpline=BSpline,Fraction=Fraction,PER=PER)
    exec(compile(ast.Module(body=[cls],type_ignores=[]),'pinned-layer-only','exec'),scope)
    Layer=scope['Layer'];index={};collisions=0
    for path in sorted(folder.glob('actual-frame-*.npz')):
        frame=int(path.name.split('-')[2])
        with np.load(path) as a:key=str(a['input_key'].item())
        full=(frame,key)
        if full in index:collisions+=1
        index[full]=path
    with np.load(folder/'nine-frame-material-family.npz') as a:
        coeff=a['coeff'];knots=a['knots'];na=int(a['angular']);bound=float(a['entry_bound'])
    with np.load(folder/'fixed-reference-work.npz') as a:workx=a['x'];worku=a['u'];ref=str(a['reference'].item())
    book=dict(rows=[],source_calls=0,new_physical_steps=0,retained_fields=len(index),duplicate_keys=collisions,reference=ref)
    def emit(tag,v):
        book['rows'].append(dict(kind=tag,**v))
        (out/'summary.json').write_text(json.dumps(book,default=scalar,allow_nan=False)+'\n')
        print('RETAINED_MATERIAL_PEAK',tag,json.dumps(v,default=scalar,allow_nan=False),flush=True)
    maximum_pullback=0.;maximum_curvature=0.;empty_peaks=0
    for i in range(1,9):
        layers=[]
        for co in coeff[i]:
            L=Layer(knots,na,bound);L.c[:]=co;layers.append(L)
        work_paths=[];q=workx.copy();a=worku.copy()
        for stage in reversed(range(len(layers))):
            ri,ai=cell(q,a,knots,na);occupancy=np.zeros((len(knots)-1,na),dtype=int)
            np.add.at(occupancy,(ri,ai),1)
            work_paths.append(dict(stage=stage,q=q.copy(),a=a.copy(),occupancy=occupancy))
            q,a,_,_=layers[stage].jet(q,a)
        np.savez_compressed(out/f'work-cell-occupancies-{i}.npz',**{f'stage-{p["stage"]}':p['occupancy'] for p in work_paths})
        for layout in range(2):
            with np.load(folder/f'independent-{layout}-{i}.npz') as f:
                x=f['x'].ravel();u=f['u'].ravel();W=f['W'].reshape(6,-1,3);G=f['reference_G'].reshape(-1,2,2)
                savedq=f['q'];saveda=f['angle'];savedJ=f['J'];savedK=f['curvature']
            I=gram(W);Li=np.linalg.inv(np.linalg.cholesky(G));eig=np.linalg.eigvalsh(Li@I@Li.transpose(0,2,1))
            error=np.max(abs(eig-1),axis=1)
            q=x.copy();a=u.copy();J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();paths=[]
            for p in work_paths:
                ri,ai=cell(q,a,knots,na)
                paths.append(dict(stage=p['stage'],q=q.copy(),a=a.copy(),ri=ri,ai=ai,counts=p['occupancy'][ri,ai]))
                q,a,D,_=layers[p['stage']].jet(q,a);J=J@D
            replay=max(float(np.max(abs(q-savedq))),float(np.max(abs(a-saveda))),float(np.max(abs(J-savedJ))))
            if replay>2e-12:raise ArithmeticError('Saved material map no longer replays')
            key=digest((savedq,saveda));source=index[(i,key)]
            with np.load(source) as f:
                trueW=f['W']
                if not(np.array_equal(f['x'],savedq) and np.array_equal(f['u'],saveda)):
                    raise ArithmeticError('Source key does not identify the same physical material points')
            sourceG=gram(trueW)
            pull=float(np.max(abs(I-savedJ@sourceG@savedJ.transpose(0,2,1))))
            ck=float(np.max(abs(curvature(trueW)-savedK)))
            maximum_pullback=max(maximum_pullback,pull);maximum_curvature=max(maximum_curvature,ck)
            chosen=np.argsort(error)[-3:][::-1];peaks=[]
            for j in chosen:
                route=[dict(stage=p['stage'],x=float(p['q'][j]),u=float(p['a'][j]),
                    radial_interval=[float(knots[p['ri'][j]]),float(knots[p['ri'][j]+1])],
                    angular_cell=int(p['ai'][j]),number_of_work_points=int(p['counts'][j])) for p in paths]
                empty=any(p['number_of_work_points']==0 for p in route);empty_peaks+=int(empty)
                peaks.append(dict(index=int(j),x=float(x[j]),u=float(u[j]),q=float(savedq[j]),angle=float(saveda[j]),
                    eigenvalues=eig[j].tolist(),error=float(error[j]),curvature=curvature(trueW[:,j:j+1])[0].tolist(),
                    nearest_original_work_radial_distance=float(np.min(abs(workx-x[j]))),
                    final_physical_point=trueW[0,j].tolist(),map_path=route,has_empty_work_cell=empty))
            emit('frame',dict(frame=i,time=i/8,layout=layout,point_count=len(x),map_replay_error=replay,
                physical_source_file=source.name,maximum_pullback_error=pull,maximum_curvature_invariance_error=ck,peaks=peaks))
    emit('complete',dict(source_calls=0,new_physical_steps=0,retained_source_fields=len(index),
        maximum_pullback_error=maximum_pullback,maximum_curvature_invariance_error=maximum_curvature,
        peaks_with_at_least_one_empty_work_cell=empty_peaks,peaks_examined=48,
        scientific_wall_ns=time.perf_counter_ns()-start))
if __name__=='__main__':main()
