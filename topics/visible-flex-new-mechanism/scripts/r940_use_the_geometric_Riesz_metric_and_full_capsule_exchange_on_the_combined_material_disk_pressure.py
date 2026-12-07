"""Full material-disk pressure in a geometric Riesz metric on genuine world deformations."""
import argparse
import itertools
import json
import time
from pathlib import Path

import clarabel
import numpy as np
from scipy.sparse import csc_matrix, eye, triu
from scipy.spatial import cKDTree

from capsule_geometry import CapsuleGeometry
from whole_disk_parent import Disk, geometry, transform_mask, emit
from plateau_continuation import flattened, regenerate, one


def baseline_arrays(kernel, w, d):
    m, c, n, ii = [], [], [], []
    for start in range(0,len(w),12000):
        ids=np.arange(start,min(start+12000,len(w)))
        t=kernel.linearize(w[ids],d,stations=ids)
        m.append(t.matrices);c.append(t.scalars);n.append(t.N);ii.append(t.II)
    mats,scalars=np.concatenate(m),np.concatenate(c)
    if np.max(scalars)>=0 or np.min(np.linalg.eigvalsh(mats)[...,0])<=0:
        raise ArithmeticError("Relative trust requires a strictly feasible sampled base")
    return np.linalg.inv(np.linalg.cholesky(mats)), -scalars, np.concatenate(n), np.concatenate(ii), np.linalg.eigvalsh(mats)[...,0]


def centers(x, mask, cfg, extra_forbidden, load):
    forbidden=cKDTree(x[(mask[:,0]<.046) | extra_forbidden])
    signs=np.array(list(itertools.product([-1.,1.],repeat=3)))
    ids=np.flatnonzero((x>=-.003).all(axis=1) & (mask[:,0]>.05))[::cfg['center_stride']]
    if len(ids)==0:raise ValueError("No free first-octant physical samples")
    p=x[ids]
    distances=np.stack([forbidden.query(p*sg)[0] for sg in signs]).min(axis=0)
    pool_tree=cKDTree(p)
    selected=mask[:,0]>.046
    coarse=np.zeros_like(p)
    nearest=pool_tree.query(np.abs(x[selected]))[1]
    np.add.at(coarse,nearest,load[selected]*np.sign(x[selected]))
    chosen=[]
    for desired in cfg['physical_radii']:
        work=np.zeros(len(p))
        for i,near in enumerate(pool_tree.query_ball_point(p,desired)):
            if len(near):
                near=np.asarray(near)
                kernel=np.maximum(0.,1-np.sum((p[near]-p[i])**2,axis=1)/desired**2)**4
                work[i]=np.linalg.norm(kernel @ coarse[near])
        priority=.10+work/max(work.max(),1e-30)
        valid=(distances* .86>=min(desired,cfg['minimum_radius'])) & (distances>.07)
        if not np.any(valid):continue
        # Intrinsic pressure is dealt with by the Riesz solve. The centers cover the
        # material-bearing physical surface, including regions of opposite pressure.
        spacing=np.full(len(ids),np.inf)
        for j in range(cfg['centers_per_radius']):
            score=np.where(valid,np.minimum(desired, .86*distances)*np.minimum(spacing,1.)*(priority if j%3==1 else 1.),-1.)
            k=int(np.argmax(score))
            if score[k]<=0:break
            radius=min(desired,.86*distances[k])
            if radius<cfg['minimum_radius']:break
            candidate=p[k]
            if not any(abs(r-radius)<.025 and np.linalg.norm(c-candidate)<.055 for c,r in chosen):
                chosen.append((candidate.copy(),radius))
            delta=np.linalg.norm(p-candidate,axis=1)
            spacing=np.minimum(spacing,delta);valid &= delta>.12
    return chosen,signs


def features(w, old_mask, n, ii, inverse, slack, r, cfg, nodal_load):
    x=w[:,0];a=w[:,1:3]
    c=x-r*n
    xn=np.linalg.norm(x,axis=1);cn=np.linalg.norm(c,axis=1)
    singular=(abs(c[:,1])==3.16) | (xn<1e-14) | (cn<1e-14)
    candidates,signs=centers(x,old_mask,cfg,singular,nodal_load)
    if not candidates: raise ArithmeticError("No permitted world supports")
    tree=cKDTree(x)
    Xunit=x/np.maximum(xn,1e-14)[:,None]
    Cunit=c/np.maximum(cn,1e-14)[:,None]
    spine=c.copy();spine[:,1]-=np.clip(c[:,1],-3.16,3.16)
    slope=(abs(c[:,1])<3.16).astype(float)
    indices=[];columns=[];packed=[];rowptr=[0];b=[]
    for center,R in candidates:
        orbit=signs*center
        lists=[np.asarray(tree.query_ball_point(cc,R),dtype=np.int32) for cc in orbit]
        ids=np.unique(np.concatenate(lists))
        if len(ids)==0:continue
        if np.min(old_mask[ids,0])<.045 or np.any(singular[ids]):
            raise ArithmeticError("A world support crossed a protected material or nonsmooth geometry station")
        for axis in range(3):
            val=np.zeros((len(ids),3)); J=np.zeros((len(ids),3,3)); K=np.zeros((len(ids),3,3))
            for sg,cc,group in zip(signs,orbit,lists):
                j=np.searchsorted(ids,group)
                if not len(j):continue
                delta=x[group]-cc
                z=np.maximum(0.,1-np.sum(delta*delta,axis=1)/R**2)
                e=sg[axis];val[j,axis]+=e*z**4
                J[j,axis,:]+=(-8*e*z**3/R**2)[:,None]*delta
                h=(-8*z**3/R**2)[:,None,None]*np.eye(3)[None]+(48*z**2/R**4)[:,None,None]*delta[:,:,None]*delta[:,None,:]
                K[j]+=(e*n[group,axis])[:,None,None]*h
            # dG, dB use spatial derivatives directly. All potentially very large
            # tangential accelerations in normalized source charts cancel exactly.
            da=np.einsum('nij,naj->nai',J,a[ids])
            dG=da@a[ids].swapaxes(1,2)+a[ids]@da.swapaxes(1,2)
            jtn=np.einsum('nij,ni->nj',J,n[ids])
            ndjn=np.einsum('ni,ni->n',jtn,n[ids])
            dn=-jtn+ndjn[:,None]*n[ids]
            dB=ndjn[:,None,None]*ii[ids]+a[ids]@K@a[ids].swapaxes(1,2)
            aj=np.stack([dG+r*dB,dG-r*dB,dG],axis=1)
            normalized=inverse[ids]@aj@inverse[ids].swapaxes(2,3)
            dc=val-r*dn
            dp=dc.copy();dp[:,1]*=(1-slope[ids])
            ds=np.column_stack([
                2*np.sum(Xunit[ids]*val,axis=1),
                2*np.sum(Cunit[ids]*dc,axis=1),
                -np.sum(dn*spine[ids],axis=1)-np.sum(n[ids]*dp,axis=1)])
            values=np.column_stack([normalized[:,:,[0,0,1],[0,1,1]].reshape(len(ids),9),ds/slack[ids],val])
            if not np.isfinite(values).all():raise ArithmeticError('Nonfinite ambient curvature derivative')
            b.append(float(np.sum(val*nodal_load[ids])))
            indices.append(ids);packed.append(values);rowptr.append(rowptr[-1]+len(ids))
            nn=np.zeros(3);nn[axis]=1.
            columns.append([*center,*nn,R])
    if not columns:raise ArithmeticError("No physical columns available")
    emit("ASSEMBLED_PHYSICAL_RIESZ_COLUMNS",dict(count=len(columns),stored_rows=rowptr[-1]))
    data=np.concatenate(packed);idx=np.concatenate(indices);indptr=np.array(rowptr,dtype=np.int32)
    del packed,indices
    operators=[csc_matrix((np.ascontiguousarray(data[:,i]),idx,indptr),shape=(len(w),len(columns))) for i in range(15)]
    return np.asarray(columns),np.asarray(b),operators

def combine(ops,coeff):
    return np.column_stack([op@coeff for op in ops])


def full_ratio(values, trust, displacement):
    mats=values[:,:9].reshape(len(values),3,3)
    mid=(mats[:,:,0]+mats[:,:,2])*.5
    depth=-mid+np.hypot(.5*(mats[:,:,0]-mats[:,:,2]),mats[:,:,1])
    return np.column_stack([depth/trust,values[:,9:12]/trust,np.linalg.norm(values[:,12:],axis=1)/displacement])


def row_of(ops,site,channel,values):
    if channel<3:
        q=3*channel
        a,b,c=values[site,q:q+3]
        _,u=np.linalg.eigh([[a,b],[b,c]])
        x,y=u[:,0]
        return -(x*x*ops[q][site]+2*x*y*ops[q+1][site]+y*y*ops[q+2][site]).toarray().ravel()
    if channel<6:
        return ops[channel+6][site].toarray().ravel()
    unit=values[site,12:]/np.linalg.norm(values[site,12:])
    return sum((unit[k]*ops[12+k][site].toarray().ravel() for k in range(3)))


def riesz(ops,b,mass,eigmin,scalar_slack,x,cfg):
    area=mass/mass.sum()
    R=np.zeros((len(b),len(b)))
    for k,op in enumerate(ops):
        if k<9:
            q=k//3
            factor=(.70 if q<2 else .15)*(2 if k%3==1 else 1)
            weight=factor*area*np.minimum(1.,eigmin[:,q]/cfg['metric_buffer'])**2
        elif k<12:
            weight=area*.35*np.minimum(1.,scalar_slack[:,k-9]/cfg['scalar_buffer'])**2
        else:
            weight=area/cfg['world_length_scale']**2
        R+=(op.T@op.multiply(weight[:,None])).toarray()
    scale=1/np.sqrt(np.maximum(np.diag(R),1e-16))
    R=scale[:,None]*R*scale[None,:]+cfg['ridge']*np.eye(len(b))
    bp=b*scale
    free=-np.linalg.solve(R,bp)
    amplitude=np.linalg.norm(combine(ops,scale*free)[:,12:],axis=1).max()
    if amplitude<=1e-12:raise ArithmeticError("No unrestrained Riesz descent")
    lam=amplitude/cfg['proposal_amplitude']
    normalize=max(np.max(abs(bp)),1e-14)
    P=csc_matrix(triu(csc_matrix(lam*R/normalize)))
    q=bp/normalize
    y=free/lam
    records=[];cuts=[];rhs=[];seen=set()
    trust=cfg['relative_pencil_trust'];displacement=cfg['maximum_displacement']
    bounds=cfg['coefficient_bound']
    for iteration in range(cfg['exchange_limit']+1):
        values=combine(ops,scale*y)
        ratios=full_ratio(values,trust,displacement)
        maximum=float(ratios.max())
        record=dict(exchange=iteration,verified_full_ratio=maximum,
            directional_work=float(bp@y),cuts=len(cuts))
        records.append(record)
        if maximum<=1.00001 or iteration==cfg['exchange_limit']:break
        old=len(cuts)
        for channel in range(7):
            column=ratios[:,channel]
            violated=np.flatnonzero(column>1.+1e-7)
            if not len(violated):continue
            nkeep=min(len(violated),cfg['candidate_pool'])
            top=violated[np.argpartition(column[violated],-nkeep)[-nkeep:]]
            top=top[np.argsort(-column[top])]
            bins=set();count=0
            for site in top:
                cell=tuple(np.rint(abs(x[site])/cfg['cut_spacing']).astype(int))
                if cell in bins:continue
                row=row_of(ops,site,channel,values)*scale
                length=np.linalg.norm(row)
                if length<1e-14:continue
                limit=displacement if channel==6 else trust
                key=(channel,tuple(np.rint(row/length*1e6).astype(int)),round(limit/length,8))
                if key in seen:continue
                seen.add(key);bins.add(cell);cuts.append(row/length);rhs.append(limit/length)
                count+=1
                if count>=cfg['cuts_per_channel']:break
        if len(cuts)==old:break
        # The relative-geometry rows are hard linear cuts; all angular directions,
        # signed supports and physical pointwise amplitudes are rechecked on the full mesh.
        from scipy.sparse import vstack
        A=vstack([csc_matrix(np.stack(cuts)),eye(len(b)), -eye(len(b))],format='csc')
        limits=np.r_[rhs,np.full(2*len(b),bounds)]
        settings=clarabel.DefaultSettings()
        settings.verbose=False;settings.tol_gap_abs=1e-9;settings.tol_feas=1e-9;settings.max_iter=160
        solution=clarabel.DefaultSolver(P,q,A,limits,[clarabel.NonnegativeConeT(len(limits))],settings).solve()
        record['cone_status']=str(solution.status)
        if solution.x is None or str(solution.status) not in ('Solved','AlmostSolved'):
            raise ArithmeticError(('The new hard-cut Riesz solve failed',record))
        y=np.array(solution.x)
    coeff=scale*y
    values=combine(ops,coeff)
    ratio=float(full_ratio(values,trust,displacement).max())
    guard=min(1.,.999/max(1e-16,ratio))
    coeff*=guard
    summary=dict(cols=len(coeff),exchange=records,full_guard=guard,
        actual_linear_ratio=float(full_ratio(values*guard,trust,displacement).max()),
        full_directional_work=float(b@coeff),amplitude=float(np.linalg.norm(values[:,12:]*guard,axis=1).max()),
        riesz_regularizer=float(coeff/scale@R@(coeff/scale)),
        normalized_condition=float(np.linalg.cond(R)))
    if summary['full_directional_work']>=0:raise ArithmeticError(('No full geometric descent',summary))
    return coeff, summary, values*guard


def free_annulus_registered(archive, ids, faces, mask, eig, slack, world):
    """Conservatively discard an entire PL triangle if any vertex fails a given open test."""
    full_count=len(world)
    all_keys=list(archive.files)
    match=[k for k in all_keys if k.lower() in ('u','harmonic','harmonics','harmonic_map','harmonic_coordinates','harmonic_solution','harmonic_xy','complex_harmonic')]
    if not match:
        return dict(available_keys=all_keys)
    field=np.asarray(archive[match[0]])
    if np.iscomplexobj(field) and field.size==len(ids):
        z=field.reshape(-1)
    elif field.shape==(len(ids),2):
        z=field[:,0]+1j*field[:,1]
    else:
        return dict(available_keys=all_keys,selected_shape=list(field.shape))
    index=np.full(full_count,-1,np.int32);index[ids]=np.arange(len(ids),dtype=np.int32)
    tri=index[faces];tri=tri[(tri>=0).all(axis=1)]
    p=z[tri];rs=abs(p)
    radius_lo=np.maximum(0.,rs.min(axis=1)-abs(p-np.roll(p,1,axis=1)).max(axis=1))
    radius_hi=rs.max(axis=1)
    # The physical and output triangles are complete affine triangles. Any radius
    # between their exact minimum and maximum is met. Use the P1 map only.
    e=p[:,1:]-p[:,:1];se=np.roll(p,-1,axis=1)-p
    sigma=np.clip(-np.real(p*np.conj(se))/np.maximum(1e-300,abs(se)**2),0.,1.)
    distances=abs(p+sigma*se)
    sides=np.imag(np.conj(se)*(-p))
    origin_inside=(sides.min(axis=1)>=0)|(sides.max(axis=1)<=0)
    true_lo=np.where(origin_inside,0.,distances.min(axis=1));true_hi=rs.max(axis=1)
    physical=world[ids[tri]];v1=physical[:,1]-physical[:,0];v2=physical[:,2]-physical[:,0]
    detg=np.linalg.norm(np.cross(v1,v2),axis=1)
    deth=abs(np.imag(np.conj(e[:,0])*e[:,1]))
    if np.any(deth<=0) or np.any(detg<=0):
        return dict(degenerate_PL_triangles=int(np.sum((deth<=0)|(detg<=0))))
    g11=np.einsum('ni,ni->n',v1,v1);g22=np.einsum('ni,ni->n',v2,v2)
    g12=np.einsum('ni,ni->n',v1,v2)
    hyperbolic=(g11*abs(e[:,1])**2+g22*abs(e[:,0])**2-2*g12*np.real(np.conj(e[:,0])*e[:,1]))/(2*detg*deth)
    ell=np.arccosh(np.maximum(1.,hyperbolic))
    lr=np.log(detg/deth)
    peak=(-1.,0.,0.,0.)
    for rad in np.linspace(.0001,np.cos(np.pi/256)-.00001,513):
        hit=(true_lo<rad)&(rad<true_hi)
        if np.any(hit):
            low=float(np.min(lr[hit]-ell[hit]));high=float(np.max(lr[hit]+ell[hit]))
            price=(high-low)/2
            if price>peak[0]:peak=(price,float(rad),low,high)
    info=dict(necessary_full_spectral_log_lower=peak[0],sampled_radius=peak[1],lower_log_metric=peak[2],upper_log_metric=peak[3],
              maximum_conformal_distortion_log=float(ell.max()),energy_from_all_affine_spectra=float(.5*deth@hyperbolic),
              circle_registered_target_is_polygon=True)
    result={}
    for margin in (0.,.00002,.0002,.002):
        forbidden=(mask[ids,0]<.045) | (eig[ids].min(axis=1)<=margin) | (slack[ids].min(axis=1)<=margin)
        bad=forbidden[tri].any(axis=1)
        lows=np.r_[0.,radius_lo[bad],np.cos(np.pi/256)]
        highs=np.r_[0.,radius_hi[bad],1.]
        order=np.argsort(lows);lows=lows[order];ends=np.maximum.accumulate(highs[order])
        widths=lows[1:]-ends[:-1]
        j=int(np.argmax(widths))
        result[str(margin)]=dict(candidate_radii=[float(ends[j]),float(lows[j+1])],
              open_width=float(max(0.,widths[j])),excluded_triangles=int(bad.sum()))
    return dict(windows=result,full_affine_metric=info,polygonal_only=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('config');parser.add_argument('retained');parser.add_argument('output')
    args=parser.parse_args()
    cfg=json.loads(Path(args.config).read_text())
    retained,out=Path(args.retained),Path(args.output)
    out.mkdir(exist_ok=True,parents=True)
    prior=json.loads(one(retained,'continuation-summary.json').read_text())
    with np.load(one(retained,cfg['parent_member']),allow_pickle=False) as d:
        shape=d['world_normal'].shape[:2];raw_transform=d['source_chart_transform']
        mask0=np.concatenate([d['soft_mask_six_global_rows'].reshape(-1,6),d['soft_mask_pole_six'].reshape(2,6)])
        mask0=transform_mask(mask0,raw_transform)
        trace=np.exp(2j*np.pi*np.ravel(d['material_s'])/float(d['period']))
    mask=flattened(mask0)
    with np.load(one(retained,'current-exact-field-and-all-physical-two-jets.npz'),allow_pickle=False) as state:
        w=state['physical_six_normalized'].copy();faces=state['F'].astype(np.int64)
        normals=state['normal'];diameter=float(state['diameter']);boundary=state['material_boundary']
    if tuple(shape)!=(2113,256):raise ValueError(('Different original material layout',shape))
    kernel=CapsuleGeometry(w,normals,rank_floor=cfg['rank_floor'],support_floor=cfg['support_floor'])
    r=.1*diameter+.001
    initial=prior['final']
    current=initial
    disks=[];load=np.zeros((len(w),3));mass=np.zeros(len(w))
    for k in range(2):
        with np.load(one(retained,f'current-whole-disk-{k}-load.npz')) as d:
            ids=d['material_ids'];disks.append(Disk(ids,faces,boundary,trace,len(w)))
            load[ids]+=d['load'];mass[ids]+=d['mass']
    ref=[rep['reference_area'] for rep in current]
    def objective(reps):
        return sum(a['objective'] for a in reps)
    def solve_global(x,keep):
        reps=[];nd=np.zeros_like(load);am=np.zeros_like(mass)
        for k,disk in enumerate(disks):
            rep,data=disk.evaluate(x,ref[k],cfg['degree'],cfg['moment_weight'],keep)
            reps.append(rep)
            if keep:
                nd[disk.ids]+=data['load'];am[disk.ids]+=data['mass']
                np.savez_compressed(out/f'current-whole-disk-{k}-load.npz',
                                    material_ids=disk.ids,boundary_global=boundary,**data)
        return reps,nd,am
    g0,_,_=geometry(kernel,w,diameter,faces,1.)
    if g0['maximum_violation']>2e-9 or g0['nonpositive_mesh_faces']:
        raise ArithmeticError(('The recovered four-step world is infeasible',g0))
    summary=dict(initial=initial,initial_geometry=g0,accepted=[],parent_loads_replayed=False,
                 physical_curvature_is_continuous_proof=False,completion=False)
    (out/'riesz-summary.json').write_text(json.dumps(summary,sort_keys=True))
    start=time.perf_counter()
    for it in range(cfg['maximum_steps']):
        inverse,scalar_slack,n,ii,eigmin=baseline_arrays(kernel,w,diameter)
        if it==0:
            windows=[]
            for k,disk in enumerate(disks):
                with np.load(one(retained,f'current-whole-disk-{k}-load.npz')) as saved:
                    windows.append(free_annulus_registered(saved,disk.ids,faces,mask0,eigmin,scalar_slack,w[:,0]))
            summary['free_concentric_PL_annuli']=windows
            emit('REGISTERED_FREE_CONCENTRIC_ANNULI',windows)
        candidate,b,ops=features(w,mask0,n,ii,inverse,scalar_slack,r,cfg,load)
        coeff,model,linear=riesz(ops,b,mass,eigmin,scalar_slack,w[:,0],cfg)
        del ops
        model['world_radius_min']=float(candidate[:,6].min());model['world_radius_max']=float(candidate[:,6].max())
        params=np.column_stack([candidate,coeff])
        dw=regenerate(w,mask,params)
        model['guarded_hard_maximum']=float(abs(dw[mask0[:,0]<.045]).max(initial=0))
        exact_slope=float(np.sum(load*dw[:,0]))
        model['actual_nodal_work']=exact_slope
        if abs(exact_slope-model['full_directional_work'])>1e-9*max(abs(exact_slope),1e-10):
            raise ArithmeticError(('World JVP and nodal work differ',model))
        rng=np.random.default_rng(681908+it)
        ids=np.unique(np.r_[rng.choice(len(w),1000,replace=False),np.argsort(abs(linear).max(axis=1))[-256:]])
        geo=kernel.linearize(w[ids],diameter,stations=ids)
        matrices,scalars=geo.jvp(dw[ids],0.,choices=geo.directional_choices(dw[ids],0.))
        normalized=inverse[ids]@matrices@inverse[ids].swapaxes(2,3)
        check=np.column_stack([normalized[:,:,[0,0,1],[0,1,1]].reshape(len(ids),9),scalars/scalar_slack[ids],dw[ids,0]])
        model['independent_capsule_jvp_error']=float(np.max(abs(check-linear[ids])/(1+abs(linear[ids]))))
        if model['independent_capsule_jvp_error']>5e-4:
            raise ArithmeticError(('Spatial curvature law and physical six-jet derivative disagree',model))
        np.savez_compressed(out/f'new-Riesz-geometry-direction-{it}.npz',parameters=params,
                            physical_six_direction=dw,physical_base_points=w[:,0])
        emit('WHOLE_DISK_GEOMETRIC_RIESZ_MODEL',dict(iteration=it,**model))
        if it==0:
            eps=cfg['fd_step']
            fd=(objective(solve_global(w[:,0]+eps*dw[:,0],False)[0])-objective(solve_global(w[:,0]-eps*dw[:,0],False)[0]))/(2*eps)
            model['new_whole_objective_fd']=fd
            if abs(fd-exact_slope)>cfg['fd_absolute']+cfg['fd_relative']*abs(exact_slope):
                raise ArithmeticError(('New global directional finite difference failed',fd,exact_slope))
        trials=[]
        old_value=objective(current)
        for j in range(cfg['backtracks']):
            step=2.**(-j);world=w+step*dw
            geom,_,newn=geometry(kernel,world,diameter,faces,1.)
            item=dict(factor=step,geometry=geom)
            if (min(geom['psd_minima'])>5e-12 and max(geom['scalar_maxima']) < -5e-12
                    and geom['nonpositive_mesh_faces']==0):
                trial,_,_=solve_global(world[:,0],False)
                item['objective']=objective(trial)
                if item['objective'] < old_value+.05*step*exact_slope:
                    w=world;current,load,mass=solve_global(w[:,0],True)
                    item['disks']=current;trials.append(item)
                    summary['accepted'].append(dict(model=model,trials=trials))
                    np.savez_compressed(out/'current-exact-field-and-all-physical-two-jets.npz',
                       V=w[:,0],F=faces,physical_six_normalized=w,source_chart_transform=raw_transform,
                       normal=newn,material_boundary=boundary,diameter=diameter)
                    emit('ACCEPTED_GLOBAL_RIESZ_SPHERE',dict(iteration=it,**item))
                    break
            trials.append(item)
        else:
            summary['stop']='No nonlinear geometry-feasible descent at the tried scales'
            summary['last_trials']=trials;break
        summary['final']=current
        (out/'riesz-summary.json').write_text(json.dumps(summary,sort_keys=True))
        if (old_value-objective(current))/old_value < cfg['minimum_relative_step_gain']:
            summary['stop']='Accepted gain too small for another iteration at these controls'
            break
    summary['final']=current;summary['elapsed_seconds']=time.perf_counter()-start
    (out/'riesz-summary.json').write_text(json.dumps(summary,sort_keys=True))
    emit('FINAL_COMPLETE_DISK_RIESZ',dict(accepted=len(summary['accepted']),initial=objective(initial),
         final=objective(current),seconds=summary['elapsed_seconds'],stop=summary.get('stop')))


if __name__=='__main__':
    main()
