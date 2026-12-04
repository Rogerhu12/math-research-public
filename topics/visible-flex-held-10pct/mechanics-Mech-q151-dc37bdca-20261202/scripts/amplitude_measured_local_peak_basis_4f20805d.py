"""Refine measured meridian intervals while retaining the complete archived parent basis."""
from copy import copy
import numpy as np
from scipy.interpolate import BSpline

import amplitude_broad_L3_basis_4f20805d as broad
from amplitude_radial_equilibrium_4f20805d import digest

import json
import time
from scipy.linalg import cholesky, solve_triangular
from amplitude_H010_six_rigid_coordinate_gauge_4f20805d import metric_gram, gram_residual
from amplitude_outer_actual_L2_to_L3_radial_border_4f20805d import (
    columns, sweeps, radial, RemainingRule, local_material_tangent, atomic_json, E, NU
)

mer = broad.mer
require = mer.require


def signed_knots(source, registration):
    require(digest(source) == registration['positive_source_sha256'], 'Changed original source knots')
    signed = np.r_[-source[:0:-1], source]
    rows = []
    for row in registration['supports']:
        targets = np.asarray(row['target_q'])
        inds = [int(np.argmin(abs(signed - q))) for q in targets]
        edges = signed[inds]
        require(len(inds) == 5 and np.all(np.diff(edges) > 0) and
                np.array_equal(edges, row['source_q']), 'Different measured cubic support')
        rows.append(edges)
    return rows


def appended(old, request):
    edges = signed_knots(np.asarray(old._geom.data['knots']), request)
    supports = [s for band in edges for s in (band, -band[::-1])]
    # The older compact cubics have no third-derivative jumps at these new knots.
    # Full physical independence, including the extra phase directions, is checked by the natural metric.
    unique = np.setdiff1d(np.unique(np.concatenate(supports)), np.asarray(old.local_edges))
    jumps = np.zeros((len(unique), len(supports)))
    for j, support in enumerate(supports):
        for i, node in enumerate(support):
            jumps[unique == node, j] = (support[-1]-support[0])/np.prod(node-np.delete(support,i))
    singular = np.linalg.svd(jumps,compute_uv=False)
    require(len(singular)==len(supports) and singular[-1]>1e-10*singular[0],
            'Added cubic splines are not independent of the retained local spline functions')
    functions = [BSpline.basis_element(s, extrapolate=False) for s in supports]
    model = copy(old)
    model.parent = old
    model.local_functions = functions
    model.local_edges = np.unique(np.concatenate([old.local_edges, *supports])).tolist()
    model.basis = mer.augmented_basis(old.basis, old.grid, functions)
    model.size = model.basis.size + len(model.basis.extra)
    model.s = copy(old.s)
    model.s.basis, model.s.size = model.basis, model.size + 2
    model.s.xrest = np.zeros(model.s.size)
    model.s._last = model._reference = None
    model.gauge = model.pose_rows(model.registration_weights, model.grid.yr[0])
    u = model.grid.u
    er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
    rows = []
    for trig in (np.cos, np.sin):
        force = np.zeros_like(model.grid.y0[0])
        force[model.rings] = er * (2 * trig(2*u) / (len(model.rings)*len(u)))[:,None]
        rows.append(model.position_adjoint(force))
    model.observables = np.asarray(rows)
    n = old.basis.shape[1]
    model.parent_indices = np.r_[np.arange(model.basis.size).reshape(model.basis.shape)[:,:n,:].ravel(),
                                 np.arange(model.basis.size, model.size)]
    ids = model.parent_indices
    require(model.size == old.size + 33*len(functions) == request['target_dimension'] and
            all(np.array_equal(v, w[:,:,:n]) for v,w in zip(old.basis.B, model.basis.B, strict=True))
            and all(v is w for v,w in zip(old.basis.extra, model.basis.extra, strict=True))
            and np.allclose(old.gauge, model.gauge[:,ids], atol=2e-13, rtol=2e-12)
            and np.allclose(old.observables, model.observables[:,ids], atol=2e-13, rtol=2e-12),
            'Old meridian coordinates or material controls changed')
    independent = broad.audit_new_jets(model)
    independent['all_cartesian_directions'] = model.size - old.size
    info = dict(retained_physical_coordinates=old.size, new_coordinates=model.size,
                physical_parent_index_sha256=digest(ids),
                bands=[dict(actual_q=s.tolist()) for s in supports], independent_six_jet_audit=independent,
                new_knot_jump_singular_values=singular.tolist(), jump_scope="scalar cubic space before the full physical metric")
    return model, info


def enlarged(a,bank,model,Hm,Hb,ident):
    kept=model.parent_indices
    cut=model.parent.basis.shape[1]
    add=np.arange(model.basis.size).reshape(model.basis.shape)[:,cut:,:].ravel()
    require(len(kept) == model.parent.size and len(add) == 33*len(model.local_functions) and
            Hm.shape == (len(kept), len(kept)) and (Hb is None or Hb.shape == Hm.shape) and
            np.array_equal(np.sort(np.r_[kept,add]),np.arange(model.size)), 'Invalid full nested coefficient map')
    saved=sweeps.take_metric(a.out,ident,model.size)
    if saved is not None:
        return saved
    old={'direct':Hm} if Hb is None else {'membrane':Hm,'bending':Hb}
    effects={'direct':(model.Cm,model.Cb),'membrane':(E/(2*(1-NU**2)),0.),'bending':(0.,E/(24*(1-NU**2)))}
    cache=a.out/'natural_border'/ident;cache.mkdir(parents=True,exist_ok=True)
    pointer=cache/'cursor.json'
    cols={k:np.zeros((model.size,len(add))) for k in old}
    totals={k:np.zeros(model.size) for k in old}
    worst={k:0. for k in old};skews={k:0. for k in old}
    start=0;previous=None
    if pointer.is_file():
        previous=json.loads(pointer.read_bytes())
        f=cache/previous['file']
        start=previous['done']
        require(previous['identity']==ident and 0<start<=328 and radial.sha(f)==previous['sha256'] and
                previous['file']==f'border_{start}.npz','Different local-metric checkpoint')
        with np.load(f,allow_pickle=False) as z:
            for k in old:
                for key,arr in [(k,cols[k]),(k+'_total',totals[k])]:
                    require(z[key].shape==arr.shape and np.isfinite(z[key]).all(),'Invalid saved border')
                    arr[:]=z[key]
        worst,skews=previous['maximum_action_error'],previous['skew_sum']
    p=np.sin(.63*np.arange(1,model.size+1));p/=np.linalg.norm(p)
    w=np.zeros(model.size);w[add]=np.cos(.41*np.arange(1,len(add)+1));w/=np.linalg.norm(w)
    zero=np.zeros(model.size)
    q=radial.SplitQuadrature(model,RemainingRule(bank.rule,start),False) if start else bank
    done=start
    if done<328:
        for b,_,_ in q.blocks():
            done+=1
            for k in old:
                physical=copy(b);physical.Cm,physical.Cb=effects[k]
                op=physical.hessian_action(zero)
                ap,aw=op(p),op(w)
                tangent=local_material_tangent(physical,zero)
                left=columns(physical,tangent,cut,add)
                right=columns(physical,tangent.swapaxes(-1,-2),cut,add)
                lerr=np.linalg.norm(left@w[add]-aw)/max(1.,np.linalg.norm(aw))
                rerr=np.linalg.norm(right.T@p-ap[add])/max(1.,np.linalg.norm(ap[add]))
                require(max(lerr,rerr)<=2e-8,'Analytic local rectangle disagrees with source tangent actions')
                worst[k]=float(max(worst[k],lerr,rerr))
                skews[k]+=float(np.linalg.norm(left-right))
                cols[k]+=.5*(left+right);totals[k]+=ap
            if done%24==0 or done==328 or time.monotonic()>=a.deadline:
                dest=cache/f'border_{done}.npz'
                sweeps.write_npz(dest,**cols,**{k+'_total':v for k,v in totals.items()})
                rec=dict(identity=ident,done=done,file=dest.name,sha256=radial.sha(dest),
                         maximum_action_error=worst,skew_sum=skews)
                atomic_json(pointer,rec)
                if previous and previous['file']!=dest.name:(cache/previous['file']).unlink(missing_ok=True)
                previous=rec
                if done<328 and time.monotonic()>=a.deadline:raise TimeoutError('Saved radial metric component prefix')
    require(done==328,'Incomplete source metric')
    out={};errors={}
    for k,Hsmall in old.items():
        H=np.empty((model.size,model.size))
        H[np.ix_(kept,kept)]=Hsmall
        H[:,add]=cols[k];H[add,:]=cols[k].T
        nn=cols[k][add]
        H[np.ix_(add,add)]=.5*(nn+nn.T)
        check=float(np.linalg.norm(H@p-totals[k])/max(1.,np.linalg.norm(totals[k])))
        require(np.array_equal(H,H.T) and check<=2e-8 and skews[k]/max(1.,np.linalg.norm(H))<=1e-7,
                'Full local natural metric does not reproduce a complete independent physical action')
        out[k]=H;errors[k]=check
    audit=dict(source_blocks=328,restored_blocks=start,source_rule=bank.rule.meta,old_dimension=len(kept),
        exact_old_matrix_sha256={k:radial.digest(v) for k,v in old.items()},new_columns=len(add),
        component_sha256={k:radial.digest(v) for k,v in out.items()},maximum_block_action_relative=worst,
        complete_action_relative=errors,natural_reference_only=True)
    sweeps.retain_metric(a.out,ident,out,audit)
    return out,audit


def whiten(shell, gauge, destination, store_audit):
    H=shell._reference
    n=shell.size
    require(H.shape==(n,n) and gauge.shape==(6,n) and shell.basis.shape[0]==11 and
            shell.size==shell.basis.size+15 and shell.enrichment[:3]==[f'rigid_rotation_{i}' for i in range(3)],
            'Different free shell, rotation basis or six physical pose conditions')
    rigid=np.r_[0:3,shell.basis.size:shell.basis.size+3]
    kept=shell.parent_indices
    free=np.r_[np.setdiff1d(kept,rigid),np.setdiff1d(np.arange(n),kept)]
    require(len(free)==n-6 and np.array_equal(np.sort(np.r_[rigid,free]),np.arange(n)),
            'Invalid full-coordinate partition')
    # y_free gives all independent coefficients. y_rigid is determined by the six actual pose rows.
    t=np.linalg.solve(gauge[:,rigid],-gauge[:,free])
    require(np.max(abs(gauge[:,rigid]@t+gauge[:,free]))<1e-8,'Rank-six pose elimination failed')
    coupling=H[np.ix_(rigid,free)]+.5*(H[np.ix_(rigid,rigid)]@t)
    reduced=np.empty((n-6,n-6),order='F')
    for j in range(0,n-6,64):
        ids=np.arange(j,min(j+64,n-6))
        reduced[:,ids]=H[np.ix_(free,free[ids])]+coupling.T@t[:,ids]+t.T@coupling[:,ids]
    scales=np.sqrt(reduced.diagonal().copy())
    require(np.isfinite(scales).all() and min(scales)>0,'Unresolved actual natural energy direction')
    reduced/=scales[:,None]
    reduced/=scales[None,:]
    L=cholesky(reduced,lower=True,overwrite_a=True,check_finite=False)
    del reduced
    minimum_pivot=float(min(L.diagonal()))
    W=np.zeros((n,n-6),order='F')
    for j in range(0,n-6,64):
        ids=np.arange(j,min(j+64,n-6))
        e=np.zeros((len(ids),n-6))
        e[np.arange(len(ids)),ids]=1./scales[ids]
        W[free[ids]]=solve_triangular(L,e.T,lower=True,check_finite=False).T
    del L
    for j in range(0,n-6,64):
        W[rigid]+=t[:,j:j+64]@W[free[j:j+64]]
    checks=[]
    for step in range(4):
        # Verify the original physical matrix itself, including its six rigid rows.
        gram=np.empty((n-6,n-6),order='F')
        for j in range(0,n-6,64):
            sl=slice(j,j+64)
            gram[:,sl]=W.T@(H@W[:,sl])
        observed=gram_residual(gram)
        gauge_error=float(np.max(abs(gauge@W)))
        check=dict(double_gram_inf=observed,physical_gauge_max=gauge_error)
        if step>=2 and observed>=1.e-5:
            gram=metric_gram(H,W,extended=True)
            observed=gram_residual(gram)
            check['extended_gram_inf']=observed
        checks.append(check)
        audit=dict(physical_reference_sha256=digest(H),gauge_sha256=digest(gauge),coordinates=n-6,
                   new_physical_coordinates=n-shell.parent.size,rigid_coordinates=rigid.tolist(),
                   minimum_scaled_cholesky_diagonal=minimum_pivot,iterations=checks,
                   measured_whitening_identity_infinity_norm=observed,whitened_gauge_maximum=gauge_error,
                   discarded_displacement_directions=0,eigenvalue_floor_used=False)
        store_audit(destination,audit)
        if observed<1.e-5 and gauge_error<1.e-8:
            shell.last_whitened_min=float(1.-observed)
            shell.local_reference_audit=audit
            return W
        if step<3:
            L=cholesky(.5*(gram+gram.T),lower=True,check_finite=False)
            del gram
            for j in range(0,n,64):
                sl=slice(j,j+64)
                W[sl]=solve_triangular(L,W[sl].T,lower=True,check_finite=False).T
            del L
            # Represent every corrected column in the same original affine gauge.
            W[rigid]=0.
            for j in range(0,n-6,64):
                W[rigid]+=t[:,j:j+64]@W[free[j:j+64]]
    raise ValueError('All retained dimensions were tested; full natural metric/gauge remains unresolved')
