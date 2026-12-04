"""Check an observed near-duplicate material column using the saved source border and physical jets."""
from copy import copy
import json
import time
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, qr, solve_triangular

import amplitude_archived_canonical_material_frame_4f20805d as native
import amplitude_joint_material_half_metric_4f20805d as metric
import amplitude_joint_material_half_space_4f20805d as union
from amplitude_radial_equilibrium_4f20805d import digest, save, sha
from amplitude_multithickness_source_geometry_4f20805d import require


def fit(old,canonical):
    """Keep all legacy fields and the 24 strongly separated material directions observed in the archive."""
    union.same_bulk(old,canonical)
    require(len(old.basis.extra)==15 and len(canonical.basis.extra)==39,'Different coordinate dictionaries')
    chosen=np.arange(15,39,dtype=int)
    R=None
    columns=old.basis.extra+canonical.basis.extra
    for first in range(0,len(old.grid.q),8):
        rows=slice(first,first+8)
        W=np.sqrt(old.registration_weights[rows])[None,:,:,None,None]
        part=(union.pack([x[:,rows] for x in columns])*W).reshape(-1,54)
        R=qr(part if R is None else np.vstack((R,part)),mode='economic')[1]
    held=np.column_stack((R[:,:15],R[:,15+chosen]))
    T,_,rank,svals=np.linalg.lstsq(held,R[:,15:],rcond=None)
    require(rank==39 and np.isfinite(T).all() and svals[-1]>0,'Strong physical registration lost rank')
    for j,c in enumerate(chosen):
        T[:,c]=0.;T[15+j,c]=1.
    return chosen,T,dict(held_legacy_extra=15,canonical_extra=39,additional_rank=24,selected_indices=chosen.tolist(),
                previous_extra_14_reconstructed_in_physical_units=True,native_least_squares_singular_range=[float(svals[-1]),float(svals[0])],
                configured_physical_six_jet_gate=1e-7,normalized_infinitesimal_remainder_included=False)


def checked_replay(old,canonical,selected,T,a,scope):
    union.same_bulk(old,canonical)
    kept=union.pack(old.basis.extra+[canonical.basis.extra[i] for i in selected])
    omit=np.setdiff1d(np.arange(39),selected)
    errors=np.zeros((39,6))
    for j in range(6):
        target=union.pack([canonical.basis.extra[i][j] for i in omit])
        computed=(kept[j].reshape(-1,kept.shape[-1])@T[:,omit]).reshape(target.shape)
        scale=np.maximum(1.,np.max(abs(target),axis=(0,1,2)))
        errors[omit,j]=np.max(abs(computed-target),axis=(0,1,2))/scale
    if not np.isfinite(errors).all() or np.max(errors)>=1e-7:
        save(a.out/'unresolved_material_reconstruction.json',dict(scope=scope,threshold=1e-7,
             per_column_six_jets=errors.tolist(),selected=selected.tolist(),corrected_fields_accepted=False))
        raise ValueError('Signed source remainder does not pass the physical six-jet reconstruction gate')
    return errors


class VerifiedJoin(union.JoinedShell):
    def uncached_sample(self,chart,q,u,side):
        old=copy(self.legacy.sample(chart,q,u,side))
        can=self.canonical.sample(chart,q,u,side)
        delta=np.max(abs(old.grid.y0-can.grid.y0),axis=(1,2,3))/np.maximum(1.,np.max(abs(old.grid.y0),axis=(1,2,3)))
        require(np.max(delta)<1e-9,'Different natural surface on physical source nodes')
        where=dict(chart=chart,side=int(side),q_first=float(q[0]),q_last=float(q[-1]),latitude_count=len(q),angles=len(u))
        values=checked_replay(old,can,self.canonical_indices,self.canonical_transform,self.replay_args,where)
        self.max_source_reconstruction=np.maximum(self.max_source_reconstruction,values)
        old.basis=copy(old.basis)
        old.basis.extra=[*old.basis.extra,*[can.basis.extra[i] for i in self.canonical_indices]]
        old.size=self.size
        return old


def build(a,old,can):
    def native_check(old,can,selected,T):
        return checked_replay(old,can,selected,T,a,'actual native material latitude slice')
    shell,rec=native.bind(union.build,register=fit,replay=native_check)(old,can)
    shell.__class__=VerifiedJoin
    shell.replay_args=a
    return shell,rec


def get_border(a,spec,tmp):
    run,att,case,_,_=spec['producer'].split('/')
    manifest=a.base/f'results/runs/{run}/extension-{att}-{case}/run.json'
    require(sha(manifest)==spec['manifest_sha256'],'Wrong measured numerical stop')
    mf=json.loads(manifest.read_bytes())
    require(mf['source_sha']==spec['source_sha'] and mf['script_sha256']==spec['entry_sha256']
            and mf['solver_step']=='failure' and mf['case']==case and str(mf['run_id'])==run,
            'Incorrect archived cross source')
    files=spec['members']
    src,proof=native.archive.fetch_members(a,spec['producer'],list(files),tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and
            all(proof['members'][k]==v for k,v in files.items()),'Wrong archive or measured cross member')
    ident=json.loads((src/'joint_identity.json').read_bytes())
    error=json.loads((src/'incomplete.json').read_bytes())
    ptr=json.loads((src/spec['cursor']).read_bytes())
    require(error['reason']=='Natural complement is unresolved in the registered physical directions' and
            ident['contract']==spec['joint_contract'] and ident['registration']['selected_indices']==list(range(14,39))
            and ptr['contract']==spec['cross_contract'] and ptr['done']==328 and ptr['file']=='block_328.npz',
            'Different observed stop or unfinished border')
    data=src/Path(spec['cursor']).parent/ptr['file']
    require(sha(data)==ptr['sha256'],'Wrong border NPZ')
    with np.load(data,allow_pickle=False) as z:
        arrays={k:z[k].copy() for k in ('forward','reverse','actions','replay')}
    require([x.shape for x in arrays.values()]==[(15,25),(25,15),(3010,3),(39,6)]
            and all(np.isfinite(x).all() for x in arrays.values()),'Incomplete physical source cross arrays')
    return ident,arrays,proof


def baseline(shell,ident,arrays,rule):
    I=ident['inputs']
    old,can=shell.legacy,shell.canonical
    Ho,Hc=old._reference,can._reference
    b,n=old.basis.size,old.size
    selected=np.arange(14,39,dtype=int)
    require((b,n,can.size,shell.size)==(2970,2985,3009,3009)
            and digest(Ho)==I['old_H'] and digest(Hc)==I['canonical_H']
            and rule.meta==I['source_rules'][0] and np.array_equal(shell.canonical_indices,selected[1:])
            and [digest(f) for f in old.basis.extra+[can.basis.extra[j] for j in selected]]==I['native_columns'],
            'Archived directions, metric or original G3 layout differ')
    cols=b+selected
    mat=np.empty((3010,3010))
    mat[:n,:n]=Ho
    mat[:b,n:]=Hc[:b,cols];mat[n:,:b]=Hc[cols,:b]
    mat[n:,n:]=Hc[np.ix_(cols,cols)]
    mat[b:n,n:]=arrays['forward'];mat[n:,b:n]=arrays['reverse']
    oldP=metric.probes(3010,b,n)
    errors=[metric.relative(mat@p,g) for p,g in zip(oldP.T,arrays['actions'].T,strict=True)]
    skew=metric.relative(arrays['forward'],arrays['reverse'].T)
    require(skew<=1e-7 and max(errors)<=2e-8 and np.max(arrays['replay'])<1e-7 and
            metric.relative(Ho[:b,:b],Hc[:b,:b])<=2e-8,'Original full 25-column source actions failed replay')
    mat=(mat+mat.T)*.5
    idx=np.r_[np.arange(n),np.arange(n+1,3010)]
    H=mat[np.ix_(idx,idx)]
    old_replacements=np.zeros(shell.size)
    old_replacements[b:]=shell.canonical_transform[:,14]
    P=oldP[idx]+old_replacements[:,None]*oldP[n]
    newerrors=[metric.relative(H@p,g[idx]) for p,g in zip(P.T,arrays['actions'].T,strict=True)]
    require(max(newerrors)<=2e-8,'Physical three-action transfer failed after reconstructing measured column 14')
    return H,mat,dict(full_25_original_HVP=errors,retained_24_physical_HVP=newerrors,
                  measured_25_column_cross_skew=skew,archive_39_six_jet_error=float(np.max(arrays['replay'])),
                  original_matrix_sha256=digest(mat),actual_restriction_sha256=digest(H),new_cross_integrations=0)


def physical_replay(a,shell,rules,folder,identity):
    """Sample each actual G3/G5 latitude, preserving a per-rule cursor and all 39-by-six maxima."""
    result={}
    for rule in rules:
        order=rule.meta['order']
        sig=metric.nested.signature([identity,rule.meta,digest(shell.canonical_transform)])
        file=folder/f'G{order}.npz'
        first=0
        errors=np.zeros((39,6))
        if file.exists():
            with np.load(file,allow_pickle=False) as z:
                require(str(z['contract'])==sig and z['max_errors'].shape==(39,6),'Wrong saved source six-jet replay')
                first=int(z['done']);errors=z['max_errors'].copy()
        labels=metric.blocks.spans(rule)
        require(len(labels)==(328 if order==3 else 556) and 0<=first<=len(labels) and np.isfinite(errors).all(),
                'Wrong source replay coverage')
        shell.max_source_reconstruction=np.zeros_like(errors)
        for i,(chart,side,sl) in enumerate(labels[first:],first+1):
            q,_,u,_=rule.integration(chart,side)
            # Invoke the actual sampler, including the old and canonical dictionaries.
            # Only geometry is evaluated. No measure, force, energy or tangent is accumulated.
            cache=getattr(shell,'sample_cache',None)
            initial=cache.stats['original_sample_calls'] if cache is not None else None
            shell.sample(chart,q[sl],u,side)
            if cache is not None and cache.stats['original_sample_calls']==initial:
                shell.uncached_sample(chart,q[sl],u,side)
            errors=np.maximum(errors,shell.max_source_reconstruction)
            if i%8==0 or i==len(labels) or time.monotonic()>=a.deadline:
                metric.sweeps.write_npz(file,contract=sig,done=i,max_errors=errors)
                if i<len(labels) and time.monotonic()>=a.deadline:
                    raise TimeoutError('Saved separate material coordinate replay prefix')
        require(np.max(errors)<1e-7,'39 original physical coordinate fields are not reproduced on this source rule')
        result['G'+str(order)]=dict(blocks=len(labels),resumed_from=first,maximum_by_column_and_jet=errors.tolist(),
            maximum=float(np.max(errors)),source_replay_archive_sha256=sha(file))
    return result


def normalize(a,shell,solver,H,oldmat,report):
    W=solver.W
    n=shell.legacy.size
    oldH=shell.legacy._reference
    K=shell.gauge
    scale=np.linalg.norm(K[:,:n],axis=1)
    Y,_,rank,_=np.linalg.lstsq(K[:,:n]/scale[:,None],-K[:,n:]/scale[:,None],rcond=None)
    require(rank==6 and np.max(abs(K[:,:n]-shell.legacy.gauge))<1e-8,'Changed old gauge')
    G=W.T@(oldH@W)
    factor=cho_factor((G+G.T)*.5)
    # Diagnostic replay in the original 25 physical columns before assessing the 24-column representation.
    old_extra_gauge=shell.canonical.gauge[:,shell.legacy.basis.size+np.arange(14,39)]
    Y25=np.linalg.lstsq(K[:,:n]/scale[:,None],-old_extra_gauge/scale[:,None],rcond=None)[0]
    Y25-=W@cho_solve(factor,W.T@(oldH@Y25+oldmat[:n,n:]))
    Z25=np.vstack((Y25,np.eye(25)))
    S25=Z25.T@(oldmat@Z25)
    report['reconstructed_25_column_natural_eigenvalues']=np.linalg.eigvalsh((S25+S25.T)*.5).tolist()
    Y-=W@cho_solve(factor,W.T@(oldH@Y+H[:n,n:]))
    Z=np.vstack((Y,np.eye(24)))
    Gz=Z.T@(H@Z); Gz=(Gz+Gz.T)*.5
    eigen=np.linalg.eigvalsh(Gz)
    report['physical_complement_eigenvalues']=eigen.tolist()
    save(a.out/'retained_material_reference_replay.json',report)
    require(eigen[0]>0,'Reconstructed physical 24-direction complement remains unresolved')
    Z=solve_triangular(cholesky(Gz,lower=True),Z.T,lower=True).T
    Wnew=np.column_stack((np.vstack((W,np.zeros((24,W.shape[1])))),Z))
    prod=Wnew.T@(H@Wnew)
    error=float(np.linalg.norm(prod-np.eye(prod.shape[0]),ord=np.inf))
    errors=[error]
    for _ in range(2):
        if error<1e-5: break
        # Numerical reorthogonalization in the same full column space (no eigenvalue clipping).
        L=cholesky((prod+prod.T)*.5,lower=True)
        Wnew=solve_triangular(L,Wnew.T,lower=True).T
        prod=Wnew.T@(H@Wnew)
        error=float(np.linalg.norm(prod-np.eye(prod.shape[0]),ord=np.inf))
        errors.append(error)
    gauge=float(np.max(abs(K@Wnew)))
    report['full_whitening_replay_errors']=errors
    report.update(full_whitening_infinity_error=error,rigid_gauge_inf=gauge,full_corrected_dimension=shell.size,
                  allowed_after_six_gauges=Wnew.shape[1],eigenvalues_clipped=False)
    save(a.out/'retained_material_reference_replay.json',report)
    require(Wnew.shape==(3009,3003) and error<1e-5 and gauge<1e-8,'Full physical normalization or gauge remains unresolved')
    shell._reference=H;shell.whitening=Wnew;shell.whitening_min=max(0.,1.-error)
    return report
