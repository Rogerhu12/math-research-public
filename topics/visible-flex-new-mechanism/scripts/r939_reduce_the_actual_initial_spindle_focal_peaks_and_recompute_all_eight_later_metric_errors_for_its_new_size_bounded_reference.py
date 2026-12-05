"""Find the measured curvature peaks of the repaired initial surface, then change its actual geometry and induced metric."""
import sys,time,json,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time import original,attach
from r939_measure_all_nine_times_of_the_same_resealed_reference_spindle_and_record_its_two_actual_open_hard_disks import saved
import r939_change_one_actual_initial_spindle_with_a_positive_radial_diffeomorphism_and_localized_normal_quadratics_continuously_in_time as geo

def separate(X,scores,limit,spacing):
    chosen=[]
    for i in np.argsort(-scores):
        if not chosen or np.linalg.norm(X[chosen]-X[i],axis=1).min()>spacing:
            chosen.append(i)
            if len(chosen)==limit:break
    return chosen

def get(z):
    return geo.base(z['W'],z['N'])

def trials(initial,F,x,u,opt,emit,out):
    cur=np.abs(F['K']).max(axis=1)
    ids=separate(F['X'],cur,opt['trial_centers'],.12)
    best=cur[ids];xc=x[ids].copy();uc=u[ids].copy();parts=[];xx=[];uu=[]
    for it,amp in enumerate((1.,.34,.11,.038)):
        a,b=np.meshgrid((np.arange(7)-2.93)*.00123*amp,(np.arange(9)-3.91)*.00731*amp,indexing='ij')
        rx=np.clip(xc[:,None]+a.ravel(),0.,1.);ru=(uc[:,None]+b.ravel())%(2*np.pi)
        rows=saved(initial.eval(rx.ravel(),ru.ravel(),True))
        f=get(rows);v=np.abs(f['K']).max(axis=1).reshape(rx.shape)
        k=v.argmax(axis=1);m=v[np.arange(len(k)),k];good=m>best
        xc=np.where(good,rx[np.arange(len(k)),k],xc);uc=np.where(good,ru[np.arange(len(k)),k],uc);best=np.maximum(best,m)
        parts.append(f);xx.append(rx.ravel());uu.append(ru.ravel())
        emit('new_peak_neighborhood',step=it,new_points=rx.size,max_curve=float(best.max()),degrees=int(len(k)))
    f=concatenate(parts)
    np.savez_compressed(out/'new-physical-curvature-neighborhoods-from-the-corrected-old-initial-spindle.npz',x=np.concatenate(xx),u=np.concatenate(uu),
                        W=geo.jets(f),N=f['N'],K=f['K'],refined_x=xc,refined_u=uc,refined_curvature=best)
    return f,np.concatenate(xx),np.concatenate(uu)

def concatenate(fs):
    return {k:np.concatenate([f[k] for f in fs]) for k in fs[0]}

def directions(F,op):
    X=F['X'];T=F['T'];N=F['N'];L=np.linalg.inv(np.linalg.cholesky(F['G']))
    ks,V=np.linalg.eigh(L@F['II']@L.transpose(0,2,1));V=L.transpose(0,2,1)@V
    score=np.abs(ks).max(axis=1)
    live=(X[:,2]>.066)&(X[:,2]<.88)&(np.linalg.norm(X,axis=1)<1.723)
    ids=np.flatnonzero(live);fields=[]
    for trial_radius,threshold,cap in zip(op['radii'],op['spacing'],op['count']):
        chosen=[]
        for i in ids[np.argsort(-score[ids])]:
            if score[i]<op['direction_floor']:break
            C=X[i]
            radius=min(trial_radius,.88*(C[2]-.058),.88*(.94-C[2]),.88*(1.735-np.linalg.norm(C)))
            if radius<.009:continue
            if any(np.linalg.norm(C-old.C)<threshold*min(radius,old.r) for old in chosen):continue
            m=np.abs(ks[i]).argmax();v=V[i,:,m]@T[i];v/=np.linalg.norm(v)
            chosen.append(geo.Field(2,C,N[i],v,radius,(0,1)))
            if len(chosen)>=cap:break
        fields+=chosen
    return fields

def design(F,fields,op):
    worst=np.abs(F['K']).max(axis=1);peak=worst.max()
    # Protect nearly active points as well as the shoulders of every proposed support.
    ids=np.unique(np.r_[np.argsort(-worst)[:op['constraints']],np.arange(0,len(worst),19)])
    L=np.linalg.inv(np.linalg.cholesky(F['G'][ids]));k,Q=np.linalg.eigh(L@F['II'][ids]@L.transpose(0,2,1))
    V=(L.transpose(0,2,1)@Q).transpose(0,2,1)
    T=V@F['T'][ids];A=np.einsum('nai,naj,nijd->nad',V,V,F['acc'][ids]);N=F['N'][ids];X=F['X'][ids]
    n=len(fields);rows=np.zeros((len(ids),2,n))
    for j,f in enumerate(fields):
        hit=np.flatnonzero(np.sum((X-f.C)**2,axis=1)<f.r**2)
        if not len(hit):continue
        _,grad,H=f.read(X[hit],2);P=T[hit];nn=N[hit];Ac=A[hit]
        ne=nn@f.e;dn=-ne[:,None]*(grad-nn*np.sum(nn*grad,axis=1)[:,None])
        dv=np.einsum('nhd,nd->nh',P,grad)
        second=np.einsum('nhd,nd->nh',Ac,grad)+np.einsum('nhi,nij,nhj->nh',P,H,P)
        rows[hit,:,j]=np.sign(k[hit])*(-np.einsum('nhd,nd->nh',Ac,dn)-ne[:,None]*second-2*k[hit]*(P@f.e)*dv)
    M=rows.reshape(-1,n);nrow=len(M)
    from scipy import sparse
    I=sparse.eye(n);mat=sparse.vstack((sparse.hstack((sparse.csr_matrix(M),sparse.csr_matrix((nrow,n)), -np.ones((nrow,1)))),
        sparse.hstack((I,-I,sparse.csr_matrix((n,1)))),sparse.hstack((-I,-I,sparse.csr_matrix((n,1)))))).tocsr()
    b=np.r_[peak-abs(k).ravel(),np.zeros(2*n)]
    lim=np.array([min(op['bound'],.82/f.monotonicity_cost(1.)) for f in fields])
    sol=linprog(np.r_[np.zeros(n),np.full(n,op['regularization']/n),1.],A_ub=mat,b_ub=b,
                bounds=[(-a,a) for a in lim]+[(0,a) for a in lim]+[(-.25,0.)],method='highs-ds')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n],float(sol.x[-1]),len(b)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['new_initial'];records=[];start=time.perf_counter()
    def emit(kind,**kw):
        rr=dict(kind=kind,seconds=time.perf_counter()-start,**kw);records.append(rr)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_NEW_INITIAL',kind,json.dumps(rr,allow_nan=False),flush=True)
    manifest=src/'all-physical-and-material-definition-members.json'
    emit('prior_definition_manifest',name=manifest.name,bytes=manifest.stat().st_size,sha256=hashlib.sha256(manifest.read_bytes()).hexdigest())
    initial=original.restore_initial(cfg,src);attach(initial,json.loads((src/cfg['shared_actual_spindle_definition']).read_text()))
    with np.load(src/'corrected-initial-bridge-full-physical-jets.npz') as z:F=get(z);x=z['x'];u=z['u']
    delta,rx,ru=trials(initial,F,x,u,op,emit,out)
    F=concatenate([F,delta]);x=np.r_[x,rx];u=np.r_[u,ru]
    with np.load(src/'corrected-initial-certified-source-potential-and-sampled-diameter-pair.npz') as z:
        A=z['A'];b=z['b'];oldD=np.linalg.norm(np.diff(z['X'],axis=0)[0])
    oldk=float(abs(F['K']).max())
    old=F;F,changed=geo.radial(F,1.,op);G0=F['G'];layers=[]
    emit('different_initial',old_peak=oldk,actual_old_pair_times_peak=float(oldD*oldk),diameter_pair=float(oldD),
         initial_radial_points=changed,new_peak=float(abs(F['K']).max()),new_radius_bound_rational=op['bound_exact'])
    def qs(f):
        n=f['N'];y=f['X']-op['test_radius']*n
        return float(np.einsum('nd,nd->n',n,y@A.T-b).min())
    for it in range(op['steps']):
        fs=directions(F,op)
        if not fs:break
        co,pred,rows=design(F,fs,op);before=float(abs(F['K']).max());ok=False
        geom=dict(centers=np.array([f.C for f in fs]),normals=np.array([f.e for f in fs]),tangents=np.array([f.v for f in fs]),radii=np.array([f.r for f in fs]))
        np.savez_compressed(out/f'proposed-initial-physical-focal-release-{it}.npz',coeff=co,**geom)
        emit('physical_model',iteration=it,directions=len(fs),rows=rows,predicted_delta=pred)
        for rate in op['rates']:
            R=geo.step(F,fs,rate*co)
            peak=float(abs(R['K']).max());margin=qs(R)
            if peak<before-op['decrease'] and margin>.15:
                layers.append((fs,rate*co));F=R;ok=True
                np.savez_compressed(out/f'accepted-initial-physical-focal-release-{it}.npz',coeff=rate*co,**geom)
            emit('different_initial_trial',iteration=it,rate=rate,peak=peak,flow=margin,accepted=ok)
            if ok:break
        if not ok:break
    np.savez_compressed(out/'new-initial-complete-curvature-working-field.npz',x=x,u=u,W=geo.jets(F),N=F['N'],G=F['G'],II=F['II'],K=F['K'])
    for k in (0,1):
        with np.load(src/f'shared-reference-{k}.npz') as z:
            q=z['x'];a=z['u'];base=get(z)
        ref,n=geo.radial(base,1.,op)
        for fs,co in layers:ref=geo.step(ref,fs,co)
        Li=np.linalg.inv(np.linalg.cholesky(ref['G']))
        np.savez_compressed(out/f'new-initial-certified-size-reference-{k}.npz',x=q,u=a,W=geo.jets(ref),N=ref['N'],G=ref['G'],K=ref['K'],II=ref['II'])
        mapping=[]
        for j in range(1,9):
            key='closed-shape-world' if j in (4,7,8) else 'shared-actual'
            with np.load(src/f'{key}-{j}-{k}.npz') as z:
                if np.max(abs(z['x']-q)) or np.max(abs(z['u']-a)):raise ArithmeticError('Different material coordinates')
                G=z['G'];mu=np.linalg.eigvalsh(Li@G@Li.transpose(0,2,1));mapping.append(float(abs(mu-1).max()))
        emit('fixed_reference',layout=k,all_noninitial_actual_material_errors=mapping,new_changed_curvature=float(abs(ref['K']).max()),radial_points=n)
    emit('complete',new_physical_steps=len(layers),old_peak=oldk,new_peak=float(abs(F['K']).max()),new_flow=qs(F),
         source_actual_points=len(F['X']),additional_physical_points=len(rx),budget_doubled=op['bound_exact'],
         radius_from_that_budget=op['test_radius'],global_tube_certified=False)
if __name__=='__main__':main()
