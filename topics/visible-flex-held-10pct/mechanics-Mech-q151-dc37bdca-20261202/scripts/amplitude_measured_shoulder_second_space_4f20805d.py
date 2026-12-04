"""Refine two overlapping shoulder bands while retaining all measured wide-shoulder columns."""
from copy import copy
import json
import time

import numpy as np
from scipy.interpolate import BSpline

import amplitude_local_meridian_basis_4f20805d as mer
import amplitude_broad_L3_basis_4f20805d as broad
from amplitude_radial_equilibrium_4f20805d import digest
from amplitude_outer_actual_L2_to_L3_radial_border_4f20805d import (
    columns, sweeps, radial, RemainingRule, local_material_tangent, require, atomic_json, E, NU,
)


def build(old,bands,max_offset):
    source=np.unique(np.asarray(old._geom.data['knots']))
    original=np.unique(abs(np.asarray(old.local_edges)))
    available=source[(source>0)&(source<source[-1])&~np.isin(source,original)]
    chosen=[]
    functions=[]
    records=[]
    require=mer.require
    require(old.size==3711 and old.basis.shape[1]==112 and len(bands)==2,
            'Expected the measured 3711-coordinate parent')
    for targets in bands:
        targets=np.asarray(targets,dtype=float)
        require(targets.shape==(6,) and np.all(np.diff(targets)>0),'Expected six ordered targets per measured band')
        edges=[]
        for target in targets:
            candidates=available[~np.isin(available,chosen)]
            if edges:
                candidates=candidates[candidates>edges[-1]]
            require(len(candidates)>0,'No unused original source knot remains')
            edge=float(candidates[np.argmin(abs(candidates-target))])
            require(abs(edge-target)<=max_offset,'No new source knot close enough to the requested physical band')
            edges.append(edge)
            chosen.append(edge)
        edges=np.asarray(edges)
        plus=[BSpline.basis_element(edges[i:i+5],extrapolate=False) for i in range(2)]
        minus=-edges[::-1]
        functions.extend(plus)
        functions.extend(BSpline.basis_element(minus[i:i+5],extrapolate=False) for i in range(2))
        sample=np.unique(np.r_[edges,(edges[:-1]+edges[1:])/2,
                                  edges[:-1]*.731+edges[1:]*.269,
                                  edges[:-1]*.193+edges[1:]*.807])
        values=[]
        for fun in plus:
            valid=(sample>=fun.t[fun.k])&(sample<=fun.t[-1-fun.k])
            v=np.zeros(len(sample))
            v[valid]=fun(sample[valid])
            values.append(v)
        sv=np.linalg.svd(np.stack(values,axis=1),compute_uv=False)
        require(sv[-1]>1e-10*sv[0],'The two added scalar splines in this band are dependent')
        records.append(dict(target_q=targets.tolist(),actual_q=edges.tolist(),
            source_knot_indices=np.searchsorted(source,edges).tolist(),
            scalar_singular_values=sv.tolist()))
    all_edges=np.unique(np.r_[old.local_edges,chosen,-np.asarray(chosen)])
    model=copy(old)
    model.parent=old
    model.local_functions=functions
    model.local_edges=all_edges.tolist()
    model.basis=mer.augmented_basis(old.basis,old.grid,functions)
    model.size=model.basis.size+len(model.basis.extra)
    model.s=copy(old.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=model._reference=None
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    u=model.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(model.grid.y0[0])
        f[model.rings]=er*(2*trig(2*u)/(len(model.rings)*len(u)))[:,None]
        rows.append(model.position_adjoint(f))
    model.observables=np.asarray(rows)
    n=old.basis.shape[1]
    model.parent_indices=np.r_[np.arange(model.basis.size).reshape(model.basis.shape)[:,:n,:].ravel(),
                               np.arange(model.basis.size,model.size)]
    require(len(functions)==8 and model.size==3975 and len(model.parent_indices)==old.size and
            all(np.array_equal(a,b[:,:,:n]) for a,b in zip(old.basis.B,model.basis.B,strict=True)) and
            np.allclose(old.gauge,model.gauge[:,model.parent_indices],atol=2e-13,rtol=2e-12) and
            np.allclose(old.observables,model.observables[:,model.parent_indices],atol=2e-13,rtol=2e-12),
            'An original physical direction or material/body control changed')
    audit=broad.audit_new_jets(model)
    audit['all_cartesian_directions']=model.size-old.size
    audit['dynamic_direction_count_from_actual_parent']=True
    return model,dict(original_wide_coordinates=old.size,new_coordinates=model.size,
        retained_meridional_columns=n,added_meridional_columns=len(functions),
        added_physical_coordinates=model.size-old.size,
        physical_parent_index_sha256=digest(model.parent_indices),bands=records,
        original_material_ring_q=model.grid.q[model.rings].tolist(),
        independent_six_jet_audit=audit,
        distinct_new_source_knots=True,
        full_physical_natural_rank_still_required=True,
        no_extra_displacement_constraints=True)


def enlarged(a,bank,model,Hm,Hb,ident):
    kept=model.parent_indices
    cut=model.parent.basis.shape[1]
    add=np.arange(model.basis.size).reshape(model.basis.shape)[:,cut:,:].ravel()
    require(len(kept)==3711 and cut==112 and len(add)==264 and model.size==3975 and
        np.array_equal(np.sort(np.r_[kept,add]),np.arange(model.size)), 'Wrong radial embedding')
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
