"""Measure phase-dependent lower Cauchy data and the invariant direction of the actual upper shell poses."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as initial
import r939_develop_a_nonrotational_negative_curvature_collar_from_the_actual_initial_metric_and_the_phase_shifted_lower_spindle_rim as gc


def read_initial(source,x,u,base,tag,out):
    xx,uu=np.meshgrid(x,u,indexing='ij');records=[];X=xx.ravel();U=uu.ravel()
    for j in range(0,len(X),512):
        F=source.eval(X[j:j+512],U[j:j+512],True)
        T,H=F['T'],F['acc']
        records.append(np.stack((F['X'],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1])))
    W=np.concatenate(records,axis=1)
    np.savez_compressed(out/f'actual-fixed-reference-cauchy-{tag}.npz',x=x,u=u,W=W)
    fields=gc.tensor(W)
    return {k:v.reshape((len(x),len(u))+v.shape[1:]) for k,v in fields.items()}


def shell(d,pole,limit):
    W=d['base_W'];X=W[0];T=W[1:3].transpose(1,0,2)
    G=d['reference_G'];L=np.linalg.inv(np.linalg.cholesky(G));U=L@T
    D=X-pole;radius=np.linalg.norm(D,axis=1)
    alpha=np.einsum('nij,nj->ni',U,D/np.maximum(radius,1e-15)[:,None])
    a2=np.sum(alpha*alpha,axis=1)
    v=np.column_stack((-alpha[:,1],alpha[:,0]))/np.sqrt(np.maximum(a2,1e-28))[:,None]
    fixed=np.sum(np.einsum('ni,nij->nj',v,U)**2,axis=1)
    true=np.linalg.eigvalsh(U@U.transpose(0,2,1))
    old=np.max(abs(true-1),axis=1)
    floor=np.maximum(abs(fixed-1),a2-1)
    stationary=a2<1e-26;floor[stationary]=old[stationary]
    high=X[:,2]>limit
    inner=high&(radius<1.098);locked=float(old[inner].max()) if inner.any() else 0.
    score=np.maximum(np.where(high,floor,0.),np.where(inner,old,0.))
    idx=int(score.argmax())
    if np.max(score-old)>3e-9:raise ValueError('Shell lower bound exceeds current field')
    return dict(peak=float(score[idx]),whole_gram=float(old.max()),high_floor=float(floor[high].max()),
                inner_unchanged_peak=locked,active=[float(d['x'][idx]),float(d['u'][idx])],radius=float(radius[idx]),
                height=float(X[idx,2]),current_at_active=float(old[idx]),tangent_length2=float(fixed[idx]),grad_radius2=float(a2[idx]),
                inner_points=int(inner.sum()),high_points=int(high.sum()))


def recorded(W,x):
    v=gc.tensor(W);distinct,count=np.unique(x,return_counts=True)
    output=[]
    for pos,size in zip(distinct,count):
        if size<22:continue
        mask=x==pos;K=v['K'][mask];a=v['b'][mask,1,1]
        output.append((float(pos),int(size),float(K.min()),float(K.max()),float(a.min()),float(a.max())))
    return output


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());source_folder=Path(sys.argv[2]);out=Path(sys.argv[3])
    op=cfg['cauchy_read'];t0=time.perf_counter();rows=[]
    def emit(kind,**data):
        rows.append(dict(kind=kind,**data));(out/'summary.tmp').write_text(json.dumps(dict(rows=rows),allow_nan=False))
        (out/'summary.tmp').replace(out/'summary.json')
        print('SPINDLE_CAUCHY_SHELL',kind,json.dumps(data,allow_nan=False),flush=True)
    for i in range(1,5):
        pole=np.array(op['poles'][i-1])
        for k in [-1,0,1,2]:
            with np.load(source_folder/f'posed-original-material-{i}-{k}.npz') as d:result=shell(d,pole,op['full_translation_height'])
            emit('shell',frame=i,layout=k,**result)
    with np.load(source_folder/'actual-fixed-initial-full-work-six-jet.npz') as d:
        summary=recorded(d['W'],d['x'])
        np.savez_compressed(out/'previously-measured-reference-curvature-rings.npz',table=np.array(summary))
        emit('old',rings=len(summary),full_original_points=len(d['x']),first=summary[:5],last=summary[-4:])
    source=initial.restore_initial(cfg,source_folder)
    runs={};paths={}
    for n,refine in op['grids']:
        u=np.arange(n)*2*np.pi/n
        # Resolve the true mouth first. The rest of the annulus is inspected for both signs.
        first=np.geomspace(.00024,.035,19*refine)
        x=np.unique(np.r_[0.,first,np.linspace(.035,.19,17*refine),np.linspace(.19,1.,19*refine)])
        grid=read_initial(source,x,u,None,str(n),out)
        K=grid['K'];A=grid['b'][...,1,1]
        neg=(K.max(axis=1)<-op['negative_margin'])&(np.minimum(abs(A).min(axis=1),1)>op['nonchar_margin'])&(A.min(axis=1)*A.max(axis=1)>0)
        end=int(np.flatnonzero(~neg)[0]) if (~neg).any() else len(x)
        emit('window',angles=n,points=len(x)*n,lower_negative_stations=end,lower_extent=float(x[end-1]) if end else 0.,
             at_mouth=[float(K[0].min()),float(K[0].max()),float(A[0].min()),float(A[0].max())],
             next_station=None if end==len(x) else [float(x[end]),float(K[end].min()),float(K[end].max()),float(A[end].min()),float(A[end].max())],
             whole_positive_rings=int((K.min(axis=1)>0).sum()),whole_negative_rings=int((K.max(axis=1)<0).sum()))
        np.savez_compressed(out/f'complete-cauchy-fields-{n}.npz',x=x,u=u,K=K,second=grid['b'],Gamma=grid['Gamma'],I=grid['g'])
        if end<2:continue
        for j in op['phase_numerators']:
            shift=j*n//64
            if n*j%64:raise ValueError('Phase not registered on the angular mesh')
            stop=min(end,1+np.searchsorted(x,op['maximum_march_extent']))
            try:
                hist,arr,bound,why=gc.develop({k:v[:stop] for k,v in grid.items()},x[:stop],shift,op['r'])
            except FloatingPointError as exc:
                emit('characteristic',angles=n,shift=j,reason=str(exc));continue
            np.savez_compressed(out/f'developed-lower-cauchy-{n}-{j}.npz',x=x[:len(hist)],u=u,world=arr)
            emit('march',angles=n,shift=j,points=len(hist)*n,reason=why,boundary=bound,first=hist[0],last=hist[-1],
                 largest_curvature=max(z['formal_curvature'] for z in hist),largest_spectrum=max(z['spectrum'] for z in hist))
            paths[n,j]=(x[:len(hist)],arr)
    if len(op['grids'])==2:
        n1,n2=[v[0] for v in op['grids']]
        if n2==2*n1:
            for j in op['phase_numerators']:
                if (n1,j) not in paths or (n2,j) not in paths:continue
                x1,a=paths[n1,j];x2,b=paths[n2,j];mask=x1<=x2[-1]
                if not mask.any():continue
                idx=np.where(mask)[0][-1];q=x1[idx]
                right=np.clip(np.searchsorted(x2,q,side='right'),1,len(x2)-1);left=right-1
                ratio=(q-x2[left])/(x2[right]-x2[left]);exact=(1-ratio)*b[left,::2]+ratio*b[right,::2]
                d=np.max(abs(a[idx]-exact),axis=0)
                emit('comparison',shift=j,x=float(q),position=float(d[:3].max()),radial_tangent=float(d[3:6].max()),
                     angular_frame=float(d[6:9].max()),normal=float(d[9:12].max()),second=float(d[12:].max()))
    files=[]
    for f in sorted(out.glob('*.npz')):
        with f.open('rb') as stream:files.append(dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest()))
    emit('complete',seconds=time.perf_counter()-t0,files=files)


if __name__=='__main__':
    main()
