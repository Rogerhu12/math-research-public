"""Fit closed intrinsic modes and the actual material and curvature fields in the same three-dimensional step."""
import sys,json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_move_true_spindle_sections_and_the_entire_upper_disk_with_spatial_fields_selected_from_the_unmarked_closed_spectral_loads as field
import r939_change_real_shape_at_three_times_of_the_resealed_spindle_using_its_new_bending_rays_two_material_spectra_and_both_normal_balls as fit
import r939_compute_two_sided_unmarked_closed_spectral_shape_loads_on_the_repaired_spindles_and_check_the_vector_vertex_derivatives as eig


def from_saved(src,j,k):
    with np.load(src/f'closed-shape-world-{j}-{k}.npz') as z:
        D={q:z[q].copy() for q in z.files}
    F=fit.physical.base.prev.base.base.from_w(D['W'])
    if np.max(abs(D['G']-F['G']))>2e-9:raise ValueError("The physical parent first jets changed")
    N=D['N'];II=-np.einsum('ni,nabi->nab',N,F['acc'])
    L=np.linalg.inv(np.linalg.cholesky(F['G']))
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    if np.max(abs(K-D['K']))>3e-8 or np.max(abs(II-D['II']))>3e-8:
        raise ValueError("The physical parent curvature and outward normal must agree at every stored point")
    F.update(N=N,II=II,K=K)
    return F,D

def point_move(X,N,f,c):
    v,g,_=f.read(X,1);norm=N-((N@f.e)*c/(1+c*(g@f.e)))[:,None]*g
    return X+(c*v)[:,None]*f.e,norm/np.linalg.norm(norm,axis=1)[:,None]

def reflect_columns(X,f):
    flip=np.ones_like(X);flip[X[:,2]<0,2]=-1
    d=f.read(X*flip,1)[0][:,None]*f.e
    return d*flip

def contact_directions(frames,hard,fields,op):
    cap,cover=field.lower_cap_clearance(hard,op['S'],op['cut'],192,29)
    tree=cKDTree(cap);extra=[];origins=[]
    flip=np.array([1.,1.,-1.])
    for k,F in enumerate(frames):
        x,n,pairs=fit.pairs(F,hard,op['r'],op['actual_contact_count'])
        ns=len(x)
        for losses,ii,jj,sign,rays in pairs:
            candidates=[]
            for loss,idx,jdx,ray in zip(losses,ii,jj,rays):
                if not np.isfinite(loss):continue
                # A constant target motion changes the endpoint itself. A first-order
                # source field changes the normal of the moving ball at its origin.
                for mode,actual in ((0,jdx),(1,idx)):
                    i=int(actual%ns);C=x[i];normal=n[i]
                    if C[2]<.080:continue
                    axis=ray*(flip if actual>=ns else 1.)
                    tang=axis-normal*(axis@normal)
                    if mode==1 and np.linalg.norm(tang)<.03:continue
                    tangent=tang/max(1e-14,np.linalg.norm(tang)) if mode==1 else axis
                    e=normal if mode==1 else axis
                    radius=min(op['contact_radii'][mode],.92*(C[2]-.080),float(tree.query(C)[0])-cover-2.5*op['pad'])
                    if radius<op['min_radius']:continue
                    if any(g.mode==mode and np.linalg.norm(C-g.C)<.35*min(radius,g.r) and abs(e@g.e)>.93 for g in candidates):continue
                    new=field.Field(mode,C,e,tangent,radius,(0,1))
                    if field.upper_guard(new,cap,cover,op['pad'])<1:continue
                    candidates.append(new);origins.append((k,int(sign),int(mode),i,float(loss),radius))
                    if len(candidates)>=op['per_sign_contact_fields']:break
                if len(candidates)>=op['per_sign_contact_fields']:break
            extra.extend(candidates)
    return extra,origins

def shape_model(frames,refs,hard,meshes,fs,op,out,j,it):
    rows=[];rhs=[];n=len(fs)
    def add(D,Y,k,scale):
        a=np.zeros((len(Y),n+8));a[:,:n]=D*scale;a[:,n+k]=-1
        rows.append(a);rhs.extend(-scale*Y)
    for layout,(F,G,M) in enumerate(zip(frames,refs,meshes)):
        D,y=fit.frame_rows(F,G,hard,fs,op)
        add(D[0],y[0],0,1.);add(-D[0],-y[0],0,1.)
        add(D[1],y[1]-1/op['r'],1,1.)
        add(D[1],y[1]-1/op['r'],4+layout,1.)
        # Enforce an absolute directional ceiling on each layout's actual near-maximum branches.
        # The zero vector is feasible even on an immobile hard patch.
        ids=np.flatnonzero(y[1]>=y[1].max()-op['peak_band'])
        a=np.zeros((len(ids),n+8));a[:,:n]=D[1][ids]
        rows.append(a);rhs.extend(op['peak_gap_fraction']*(y[1].max()-y[1][ids]))

        add(D[2],y[2],2,100.)
        for order,(rayrows,resid) in enumerate(zip(np.split(D[2],2,axis=0),np.split(y[2],2))):
            if np.any(~np.isfinite(resid)):raise ValueError('A closest ordered chord is unavailable')
            add(rayrows,resid,6+order,300.)
            gap=resid.max()-resid
            near=np.flatnonzero(gap<op['contact_band'])
            c=np.zeros((len(near),n+8));c[:,:n]=200*rayrows[near]
            rows.append(c);rhs.extend(200*op['contact_gap_fraction']*gap[near])
        metric=np.abs(y[0])
        near=np.flatnonzero(metric.max()-metric<op['active_metric_band'])
        c=np.zeros((len(near),n+8));c[:,:n]=np.sign(y[0][near])[:,None]*D[0][near]
        rows.append(c);rhs.extend(.7*(metric.max()-metric[near]))
        cols=np.stack([np.einsum('rnd,nd->r',M['loads'],reflect_columns(M['X'],f)) for f in fs],axis=1)
        add(cols,M['ratios']-1,3,100.)
    boxes=[min(op['bounds'][f.mode],.83/max(1e-14,f.monotonicity_cost(1.))) for f in fs]
    bounds=[(-b,b) for b in boxes]+[(0,None)]*8
    A=np.vstack(rows);b=np.asarray(rhs);result=linprog(np.r_[np.zeros(n),op['weights'],op['per_grid_k'],op['per_grid_k'],op['signed_weight'],op['signed_weight']],A_ub=A,b_ub=b,bounds=bounds,method='highs-ds')
    np.savez_compressed(out/f'new-closed-shape-model-{j}-{it}.npz',A=A,b=b,boxes=np.array(boxes),
                        objective=np.r_[np.zeros(n),op['weights'],op['per_grid_k'],op['per_grid_k'],op['signed_weight'],op['signed_weight']],
                        success=result.success,status=result.status,message=result.message,solution=result.x if result.x is not None else np.array([]),
                        row_dual=result.ineqlin.marginals if result.success else np.array([]))
    if not result.success:raise ArithmeticError(('Spindle physical closed-spectral model',result.message))
    return result.x[:n],dict(epigraph=result.x[-8:].tolist(),maximum_violation=float((A@result.x-b).max()),rows=len(b))

def actual(frames,hard,meshes,fs,co):
    new=list(frames);H=hard;MS=[(v['X'].copy(),v['N'].copy(),v['F']) for v in meshes]
    for f,a in zip(fs,co):
        if not a:continue
        if f.monotonicity_cost(a)>=.94:raise ValueError('Actual source scalar line speed budget')
        new=[f.apply(F,a) for F in new];H=point_move(*H,f,a)
        for k,(X,N,F) in enumerate(MS):
            refl=X[:,2]<0
            if np.any(refl):X[refl,2]*=-1;N[refl,2]*=-1
            X,N=point_move(X,N,f,a)
            if np.any(refl):X[refl,2]*=-1;N[refl,2]*=-1
            MS[k]=X,N,F
    return new,H,MS

def eigensystems(q,ref,count):
    out=[]
    for (X,N,F),initial in zip(q,ref):
        r=eig.band(X,F,1.,1.,1.,11)
        a,_=eig.variations(X,F,r,initial,count,0.000004) 
        out.append(dict(X=X,N=N,F=F,loads=np.array([b[3] for b in a]),ratios=np.array([b[2] for b in a]),
                        order=np.array([[b[0],b[1]] for b in a]),**r))
    return out

def save_fields(out,j,it,fs,c,op,t,left,right):
    record=dict(kind=np.array([f.mode for f in fs]),center=np.array([f.C for f in fs]),axis=np.array([f.e for f in fs]),
                tangent=np.array([f.v for f in fs]),interval=np.array([f.interval for f in fs]),radius=np.array([f.r for f in fs]),
                coeff=c,op=json.dumps(op),anchor=t,left=left,right=right)
    np.savez_compressed(out/f'signed-contact-closed-spectral-spatial-layer-{j}-{it}.npz',**record)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['closed_shape'];begin=time.perf_counter();history=[]
    def emit(kind,**kw):
        r=dict(kind=kind,seconds=time.perf_counter()-begin,**kw);history.append(r)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False));print('REGISTERED_CLOSED_SHAPE',kind,json.dumps(r,allow_nan=False),flush=True)
    ref=[]
    for k in (0,1):
        with np.load(src/f'closed-spectrum-0-{k}.npz') as Z:ref.append({s:Z[s] for s in ('upper','lower')})
    times=cfg['shared_read']['times']
    for j in op['times']:
        with np.load(src/f'closed-shape-hard-{j}.npz') as z:H=z['X'],z['N']
        F=[];D=[];M=[]
        for k in (0,1):
            a,b=from_saved(src,j,k);F.append(a);D.append(b)
            with np.load(src/f'closed-shape-mesh-{j}-{k}.npz') as z:M.append({s:z[s] for s in ('X','N','F','loads','ratios','order')})
        G=[d['reference_G'] for d in D];initial_hard=H[0].copy()
        measure=fit.measurements(F,G,H,op['r']);nsol=0
        for it in range(op['steps']):
            fs,sites=field.directions(F,G,M,H,op)
            added,contact_sites=contact_directions(F,H,fs,op)
            fs=fs+added
            if not fs:raise ValueError('No actual shape fields')
            cs,report=shape_model(F,G,H,M,fs,op,out,j,it)
            cap,cover=field.lower_cap_clearance(H,op['S'],op['cut'],192,29)
            tree=cKDTree(cap);diagnosis=[]
            for a in F:
                i=int(np.unravel_index(abs(a['K']).argmax(),a['K'].shape)[0])
                diagnosis.append(dict(position=a['X'][i].tolist(),k=float(abs(a['K'][i]).max()),distance_to_cap_sample=float(tree.query(a['X'][i])[0]),cover=cover,
                                     localized_fields_acting=int(sum(f.mode<=2 and np.linalg.norm(f.C-a['X'][i])<f.r for f in fs))))
            emit('model',index=j,iteration=it,count=len(fs),sites=sites,contact_sites=contact_sites,peak_clearance=diagnosis,**report)
            old=measure.max(axis=0);worst=max(m['ratios'].max() for m in M)
            before=np.dot(op['weights'],[old[0],max(old[1]-1/op['r'],0.),100*max(0.,*old[2:]),100*(worst-1)])
            save_fields(out,j,-(it+1),fs,cs,op,times[j],times[j-1],times[min(j+1,len(times)-1)])
            (out/f'signed-contact-closed-spectral-spatial-layer-{j}-{-it-1}.npz').rename(out/f'complete-spatial-proposal-{j}-{it}.npz')
            taken=False
            for step in op['amplitudes']:
                c=step*cs
                new,hard,points=actual(F,H,M,fs,c);s=fit.measurements(new,G,hard,op['r'])
                newm=s.max(axis=0);length=192*29;d=hard[0]-H[0]
                rigid=max(abs(d[:length]).max(),abs(d[length:]-d[-1]).max(),abs(d[-1,2]),abs(hard[1]-H[1]).max())
                eligible=rigid<3e-10 and newm[0]<=old[0]+op['metric_room'] and newm[1]<=old[1]+op['k_room'] and np.all(s[:,1]<=measure[:,1]+op['per_grid_k_room']) and np.all(newm[2:]<=np.maximum(old[2:],0)+op['ball_room'])
                # Compare each signed actual maximum at both resolutions with the start of this step.
                target=np.maximum(measure[:,2:],0.)
                required=np.where(target>op['ball_noise'],target*(1-op['minimum_ball_fraction']),op['ball_noise'])
                eligible=eligible and np.all(s[:,2:]<=required) and np.all(s[:,0]<=measure[:,0]+op['per_grid_metric_room'])
                if eligible:
                    nextM=eigensystems(points,ref,len(M[0]['ratios']));nsol+=4;largest=max(m['ratios'].max() for m in nextM)
                    after=float(np.dot(op['weights'],[newm[0],max(newm[1]-1/op['r'],0.),100*max(0.,*newm[2:]),100*(largest-1)]))
                    eligible=all(x['ratios'].max()<y['ratios'].max()-op['closed_drop'] for x,y in zip(nextM,M)) and after<before-1e-6
                else:largest=None;after=None
                emit('trial',index=j,iteration=it,amplitude=step,rigid_hard_error=float(rigid),geometry=s.tolist(),
                     actual_closed_ratio=largest,merit=[float(before),after],accepted=bool(eligible))
                if not eligible:continue
                save_fields(out,j,it,fs,c,op,times[j],times[j-1],times[min(j+1,len(times)-1)])
                F,H,M,measure=new,hard,nextM,s;taken=True
                for kk,(future,info,mesh) in enumerate(zip(F,D,M)):
                    # Retain the latest completed node and eigen solution even if a subsequent physical proposal fails.
                    np.savez_compressed(out/f'checkpoint-world-{j}-{kk}.npz',x=info['x'],u=info['u'],reference_G=info['reference_G'],
                                        W=fit.physical.base.prev.base.base.jets(future),N=future['N'],II=future['II'],K=future['K'],G=future['G'])
                    np.savez_compressed(out/f'checkpoint-mesh-{j}-{kk}.npz',**mesh)
                np.savez_compressed(out/f'checkpoint-hard-{j}.npz',X=H[0],N=H[1])
                break
            if not taken:break
        for k,(f,d,m) in enumerate(zip(F,D,M)):
            np.savez_compressed(out/f'closed-shape-world-{j}-{k}.npz',x=d['x'],u=d['u'],W=fit.physical.base.prev.base.base.jets(f),
                                N=f['N'],II=f['II'],K=f['K'],G=f['G'],reference_G=d['reference_G'])
            np.savez_compressed(out/f'closed-shape-mesh-{j}-{k}.npz',**m)
        np.savez_compressed(out/f'closed-shape-hard-{j}.npz',X=H[0],N=H[1])
        for kind in ('world','mesh','hard'):
            for tmp in out.glob(f'checkpoint-{kind}-{j}*.npz'):
                tmp.unlink()
        emit('return',index=j,mesh_ratios=[float(m['ratios'].max()) for m in M],geometry=measure.tolist(),
             true_cap_displacement=(H[0][-1]-initial_hard[-1]).tolist(),new_pencils=nsol)
    emit('complete',files=[p.name for p in sorted(out.glob('signed-contact-closed-spectral-spatial-layer-*.npz'))])
if __name__=='__main__':main()
