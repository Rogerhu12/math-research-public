"""Select independent physical coefficients on five disjoint material disks using one immutable tensor and marked torus energies."""
from pathlib import Path
import itertools
import json
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent
from actual_integrable_bent_cylinder_torus_step import (
    apply,context_at,designs,digest,distances,points,safe_motion,sample_disks,
    support_table,unique_rows,period_record,report,SCALE)
from finite_cylindrical_world_cones import shape,spectrum
from affine_conformal_rows import Periods

MODES=[(i,i) for i in range(7)]+[(2,0),(2,5),(5,2),(3,0),(3,5),(5,3),(0,3),(4,0),(4,5),(5,4)]
LINEAR=[0,1,4,5]
OTHER=[2,3,6,7,8]


def dictionary(ticks):
    if ticks.shape!=(7,5,9):raise ArithmeticError('the actual five-disk integer library')
    result=np.zeros((5,len(MODES),9),np.int64)
    for k,(a,b) in enumerate(MODES):
        result[:,k,LINEAR]=ticks[a][:,LINEAR]
        result[:,k,OTHER]=ticks[b][:,OTHER]
    return result


def partition(patches,q):
    loc=support_table(patches,q)
    covered=np.zeros(len(q),bool)
    for idx,*_ in loc:
        if np.any(covered[idx]):raise ArithmeticError('overlapping genuine material supports')
        covered[idx]=True
    return loc,~covered


def conductivity(T):
    G=T@T.swapaxes(-1,-2)
    return np.sqrt(np.linalg.det(G))[:,None,None]*np.linalg.inv(G)


def primal(D,C):
    return np.einsum('pai,pab,pbj->ij',D,C,D,optimize=True)


def focal(Y):
    T=Y[:,1:3];G=T@T.swapaxes(-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(G))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    h=(Y[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    return float(np.abs(np.linalg.eigvalsh(L@h@L.swapaxes(-1,-2))).max(initial=0))


def profile(T,G):
    e=spectrum(T,G)[0]
    return float(e.max(initial=0.)),float((e**2).sum())


def trial_periods(B,t,grid,table,delta):
    q=points(grid);T=B.jets(t,q)[:,1:3];P=Periods(T.reshape(*grid,2,3));n=len(q)
    D=P.D.reshape(n,2,2);C=conductivity(T)
    U=primal(D,C)/n
    if np.max(abs(U-P.H))>4e-7:raise ArithmeticError(('trial energy convention',U,P.H))
    local=np.zeros((5,len(MODES),2,2))
    for j,(idx,jet) in enumerate(designs(B.patches,t,table)):
        for k,c in enumerate(delta[j]):
            gc=conductivity(T[idx]+jet[:,1:3]@c)
            local[j,k]=primal(D[idx],gc-C[idx])/n
    return U,local


def amplitude_bounds(lib):
    w=(3/64)*np.array([.21,.21,.5*.21**2,.5*.21**2,.21,.21,.105,.105/2,.105])
    return np.einsum('pkc,c->pk',abs(lib/SCALE),w)


def working(B,lib):
    m=len(MODES);delta=lib/SCALE-B.c[:,None,:]
    q=unique_rows(np.vstack((points((53,57),.348),B.qh,sample_disks(B.patches,24))))
    loc,outside=partition(B.patches,q);metric=B.oldref.at(q)
    gp=unique_rows(np.vstack((points((43,49),.489),sample_disks(B.patches,32),
        [[.5185383254716981,.8408983050847457],[.34108163265306124,.152859649122807]])))
    gloc,goutside=partition(B.patches,gp)
    times=np.unique(np.r_[B.ts[::11],B.ts[[0,1,2,3,140,144,164,191,192,193,194,195,291,-1]],(np.arange(41)+.527)/41])
    pmax=np.zeros((5,m));rss=pmax.copy();pk=pmax.copy();ext=np.zeros(3)
    hgrid=(31,37);hl,_=partition(B.patches,points(hgrid));hs=[];cor=[]
    for t in times:
        W=B.jets(t,q);Y=B.jets(t,gp)
        va,ve=profile(W[outside,1:3],metric[outside]);ext[0]=max(ext[0],va);ext[1]+=ve;ext[2]=max(ext[2],focal(Y[goutside]))
        gd=designs(B.patches,t,gloc)
        for j,(idx,jets) in enumerate(designs(B.patches,t,loc)):
            a,dy=gd[j]
            for k,c in enumerate(delta[j]):
                v,e=profile(W[idx,1:3]+jets[:,1:3]@c,metric[idx])
                pmax[j,k]=max(pmax[j,k],v);rss[j,k]+=e
                pk[j,k]=max(pk[j,k],focal(Y[a]+dy@c))
        h,d=trial_periods(B,t,hgrid,hl,delta)
        hs.append(h);cor.append(d)
    return dict(peak=pmax,rss=rss,k=pk,ext=ext,time=times,H=np.array(hs),cor=np.array(cor),sites=[len(q),len(gp)],den=len(times)*len(q))


def product_candidates(B,lib,w):
    m=len(MODES);ix=np.arange(5);base=np.full(5,5)
    p,k,rss=w['peak'],w['k'],w['rss'];e=w['ext']
    budget=amplitude_bounds(lib);D=float(arb(B.proof['initial_physical_diameter']).upper())
    ids=[];val=[];material_count=0
    for first in range(m):
        # Enumerate the other four states in contiguous batches.
        a=np.indices((m,m,m,m),dtype=np.int16).reshape(4,-1).T
        c=np.column_stack((np.full(len(a),first,dtype=np.int16),a))
        peak=np.maximum(e[0],p[ix,c].max(1));rms=np.sqrt((e[1]+rss[ix,c].sum(1))/w['den'])
        cap=D+2*budget[ix,c].max(1)
        cur=np.maximum(e[2],k[ix,c].max(1))*cap/10
        sel=(peak<=max(e[0],p[ix,base].max())+3e-7)&(cur<=1.0005)&np.any(c!=c[:,:1],axis=1)
        material_count+=int(sel.sum())
        if not sel.any():continue
        z=c[sel];pv=peak[sel];ev=rms[sel];kv=cur[sel]
        # Keep representatives across the entire feasible peak range before solving the coupled period equations.
        keep=np.unique(np.r_[np.lexsort((ev,pv))[:3000],np.lexsort((pv,ev))[:1000],np.lexsort((pv,kv))[:500]])
        ids.extend(z[keep]);val.extend(np.column_stack((pv,ev,kv))[keep])
    ids=np.array(ids,dtype=np.int16).reshape(-1,5);val=np.array(val).reshape(-1,3)
    ids=np.vstack((base,ids));oldpeak=max(e[0],p[ix,base].max())
    val=np.vstack(([oldpeak,np.sqrt((e[1]+rss[ix,base].sum())/w['den']),max(e[2],k[ix,base].max())*(D+2*budget[ix,base].max())/10],val))
    cls=np.stack((np.cos(np.arange(12)*np.pi/12),np.sin(np.arange(12)*np.pi/12)),axis=1)
    ref=B.oldref.period((31,37));re=np.log(np.einsum('ki,ij,kj->k',cls,ref,cls))
    scores=[]
    for off in range(0,len(ids),2048):
        chunk=ids[off:off+2048];high=np.full((len(chunk),12),-np.inf);low=-high
        err=np.zeros(len(chunk));width=err.copy()
        for U,J in zip(w['H'],w['cor']):
            A=U+J[ix,chunk].sum(axis=1)
            determinants=np.linalg.det(A)
            if np.min(determinants)<=0:raise ArithmeticError('singular trial matrix')
            logdet=np.log(determinants)
            # For genuine continuum integrals H is between A/det(A) and A.
            # Here these matrices order screening candidates. Finalists get fresh solves.
            est=np.log(np.einsum('ki,pij,kj->pk',cls,A,cls))-.5*logdet[:,None]
            high=np.maximum(high,est);low=np.minimum(low,est)
            err=np.maximum(err,abs(est-re).max(axis=1));width=np.maximum(width,abs(logdet))
        scores.extend(np.column_stack((err,(high-low).max(1),width)))
    scores=np.asarray(scores);met=np.column_stack((val,scores))
    bucket=[]
    for scalar in [met[:,0],met[:,1],met[:,3],met[:,4],met[:,0]+.24*met[:,3]+.25*met[:,4],met[:,0]+.85*met[:,1]]:
        for j in np.lexsort((met[:,0],scalar)):
            if j and tuple(ids[j]) not in bucket:bucket.append(tuple(ids[j]));break
    return np.array([tuple(base),*bucket],int),dict(products=m**5,working_curvature_and_metric=material_count,
        trial_period_candidates=len(ids),sites=w['sites'],working_times=len(w['time']),
        chosen=[dict(states=list(map(int,z)),screen=met[np.flatnonzero((ids==z).all(1))[0]].tolist()) for z in [base,*bucket]])


def main():
    ctx.prec=180
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B=PhysicalParent(p)
    previous=json.loads((p/'previously_unchecked_true_cylindrical_geometry_at_every_eligible_metric_peak_gain.json').read_text())
    f=np.load(p/'compact_bent_cylinder_world_and_its_one_per_gain_time_independent_material_tensor.npz')
    if B.index!=5 or previous['physical_selection']!=5 or str(f['parent'])!=digest(B.K):raise ArithmeticError('requires the accepted actual sixteenth disk step')
    raw=f['coefficients'];lib=dictionary(raw)
    if not np.array_equal(lib[:,5],raw[5]):raise ArithmeticError('sixteenth step changed on reassembly')
    w=working(B,lib)
    configs,screen=product_candidates(B,lib,w);idx=np.arange(5)
    ticks=lib[idx,configs];delta=ticks/SCALE-B.c[None];marks=[safe_motion(B.proof,z,B.patches) for z in ticks]
    np.savez_compressed(out/'actual_local_state_libraries_and_disjoint_global_trial_form_screens.npz',states=lib,patch_modes=MODES,
        choices=configs,ticks=ticks,work_peak=w['peak'],work_k=w['k'],work_rss=w['rss'],work_tensor_times=w['time'],
        full_primal_reference=w['H'],per_patch_trial_forms=w['cor'],denominator=SCALE,source_digest=digest(B.K))
    print('independent integer gain products on the accepted physical torus',screen,flush=True)
    q=unique_rows(np.vstack((f['held_material'],points((53,61),.631),sample_disks(B.patches,37))))
    loc,_=partition(B.patches,q);metric=B.oldref.at(q)
    uniform=points((47,59),.413);ul,_=partition(B.patches,uniform);ug=B.oldref.at(uniform)
    mass=np.sqrt(np.linalg.det(ug));mass/=mass.sum()
    times=np.unique(np.r_[f['held_time'],B.ts,(np.arange(57)+.371)/57]);wt=np.diff(np.r_[0,.5*(times[1:]+times[:-1]),1])
    peaks=np.zeros((len(configs),2));rms=np.zeros(len(configs))
    for t,weight in zip(times,wt):
        W=B.jets(t,q);U=B.jets(t,uniform);local=designs(B.patches,t,loc);other=designs(B.patches,t,ul)
        for i,c in enumerate(delta):
            ev=spectrum(apply(W,local,c)[:,1:3],metric)[0]
            peaks[i]=np.maximum(peaks[i],ev.max(0))
            se=spectrum(apply(U,other,c)[:,1:3],ug)[0]
            rms[i]+=weight*(mass@np.sum(se*se,axis=1))
    rms=np.sqrt(rms)
    grid=(49,55);hq=points(grid);hl,_=partition(B.patches,hq);href=B.oldref.period(grid)
    ht=np.unique(np.r_[f['period_time'],(np.arange(33)+.737)/33]);H=[[] for _ in configs];areas=[[] for _ in configs];bad={}
    for t in ht:
        W=B.jets(t,hq);hloc=designs(B.patches,t,hl)
        for i,c in enumerate(delta):
            if i in bad:continue
            try:
                T=apply(W,hloc,c)[:,1:3]
                P=Periods(T.reshape(*grid,2,3));H[i].append(P.H);areas[i].append(float(P.density.mean()))
            except (ArithmeticError,np.linalg.LinAlgError) as ex:
                if not i:raise
                bad[i]=[float(t),str(ex)]
    costs=[]
    for i in range(len(configs)):
        if i in bad:costs.append(None);continue
        a=np.array(areas[i]);h=np.stack(H[i])
        costs.append([float(distances(h,href).max()),*period_record(h,ht,B.ts),float(np.log(a.max()/a.min()))])
    eligible=[i for i in range(1,len(configs)) if peaks[i].max()<peaks[0].max()-1e-8 and costs[i] is not None and
        costs[i][1]<=costs[0][1]+1e-9 and costs[i][0]<=costs[0][0]+1e-9 and
        min(map(arb,marks[i]['signed']))>arb(3)/10 and arb(marks[i]['image'])>0]
    print('independent full fixed tensor and genuinely solved marked periods',peaks,rms,costs,eligible,flush=True)
    gt=np.unique(np.r_[f['period_time'],B.ts,(np.arange(67)+.673)/67,(np.arange(51)+.379)/51])
    if eligible:
        near=np.vstack([z.center+z.ell*np.stack((np.cos(np.arange(29)*2*np.pi/29),np.sin(np.arange(29)*2*np.pi/29)),axis=1)*r
            for z in B.patches for r in (.02,.17,.35,.53,.75,.87,.97)])%1
        geo=unique_rows(np.vstack((points((39,45),.537),points((49,57),.713),sample_disks(B.patches,34),B.g['q'][::3],near,
            sample_disks(B.patches,41))))
        gl,_=partition(B.patches,geo)
    else:geo=np.empty((0,2))
    geom={i:np.zeros(4) for i in [0,*eligible]};holes={};worst={i:np.zeros((4,3)) for i in geom}
    if eligible:
        for t in gt:
            Y=B.jets(t,geo);gd=designs(B.patches,t,gl)
            for i in geom:
                if i in holes:continue
                r=float(arb(marks[i]['initial_diameter']).upper())/10
                try:z=shape(apply(Y,gd,delta[i]),B.g['fun'],r)[0]
                except (ArithmeticError,np.linalg.LinAlgError) as ex:
                    if not i:raise
                    holes[i]=[float(t),str(ex)];continue
                if not np.isfinite(z).all():raise ArithmeticError('nonfinite full material geometry')
                for k in range(4):
                    pt=int(z[:,k].argmax())
                    if z[pt,k]>geom[i][k]:
                        geom[i][k]=z[pt,k];worst[i][k]=[float(t),*geo[pt]]
                if i and geom[i].max()>=1:holes[i]=[float(t),float(geom[i].max())]
    success=[i for i in eligible if i not in holes and geom[i].max()<1]
    pick=min(success,key=lambda i:(peaks[i].max(),costs[i][1],rms[i])) if success else 0
    Hstore=np.full((len(configs),len(ht),2,2),np.nan);Astore=np.full((len(configs),len(ht)),np.nan)
    for j,h in enumerate(H):
        if len(h):Hstore[j,:len(h)]=h;Astore[j,:len(h)]=areas[j]
    np.savez_compressed(out/'actual_world_coefficients_and_complete_fixed_metric_prices_after_independent_disjoint_gain_selection.npz',
        selected=ticks[pick],ticks=ticks,selection=pick,denominator=SCALE,base_target=B.oldref.sha,raw_parent=digest(B.K),
        reference_times=times,material_sites=q,period_times=ht,period_matrices=Hstore,area=Astore)
    record=dict(original_parent_run=48468981660,source=B.bound,reference_sha=B.oldref.sha,screen=screen,
        chosen_states=configs.tolist(),selected_index=pick,changed=bool(pick),selected_states=list(map(int,configs[pick])),
        actual_fixed_spectrum=peaks.tolist(),rms=rms.tolist(),magnitudes=marks,harmonic_and_area=costs,
        eligible=eligible,qualified=success,geometry={str(i):v.tolist() for i,v in geom.items()} if eligible else {},
        worst={str(i):v.tolist() for i,v in worst.items()} if eligible else {},failures=holes,
        sampled=[len(times),len(q),len(ht),len(gt) if eligible else 0,len(geo)])
    report(out,'actual_physical_mixed_disk_gains_with_one_fixed_product_tensor_and_fresh_harmonic_and_geometry_checks.json',record)
    print('selected globally installed mixed disk coefficients and complete independent prices',record,flush=True)

if __name__=='__main__':main()
