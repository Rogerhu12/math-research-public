"""Add two resolved C2 cubic functions per measured peak band and shoulder to the actual L3 space."""
from copy import copy
import numpy as np
from scipy.interpolate import BSpline
import amplitude_local_meridian_basis_4f20805d as mer
import amplitude_broad_L3_basis_4f20805d as broad
from amplitude_radial_equilibrium_4f20805d import digest


def build(old,bands,max_offset):
    source=np.unique(np.asarray(old._geom.data['knots']))
    original=np.unique(abs(np.asarray(old.local_edges)))
    available=source[(source>0)&(source<source[-1])&~np.isin(source,original)]
    chosen=[]
    functions=[]
    records=[]
    require=mer.require
    require(old.size==3447 and old.basis.shape[1]==104 and len(bands)==2,
            'The actual original L3 displacement space is required')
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
    require(len(functions)==8 and model.size==3711 and len(model.parent_indices)==old.size and
            all(np.array_equal(a,b[:,:,:n]) for a,b in zip(old.basis.B,model.basis.B,strict=True)) and
            np.allclose(old.gauge,model.gauge[:,model.parent_indices],atol=2e-13,rtol=2e-12) and
            np.allclose(old.observables,model.observables[:,model.parent_indices],atol=2e-13,rtol=2e-12),
            'An original physical direction or material/body control changed')
    audit=broad.audit_new_jets(model)
    audit['all_cartesian_directions']=model.size-old.size
    audit['dynamic_direction_count_from_actual_parent']=True
    return model,dict(original_L3_coordinates=old.size,new_coordinates=model.size,
        retained_meridional_columns=n,added_meridional_columns=len(functions),
        added_physical_coordinates=model.size-old.size,
        physical_parent_index_sha256=digest(model.parent_indices),bands=records,
        original_material_ring_q=model.grid.q[model.rings].tolist(),
        independent_six_jet_audit=audit,
        distinct_new_source_knots=True,
        full_physical_natural_rank_still_required=True,
        no_extra_displacement_constraints=True)
