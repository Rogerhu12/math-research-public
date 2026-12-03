"""One fixed material F5 dictionary built over canonical, fixed-marker F15 fields.

The canonical bulk coordinates are unchanged. The legacy phase extras define a
different physical dictionary; equal coordinates only transfer candidate fields.
Geometry qualification does not install a natural metric or imply equilibrium.
"""
from copy import copy
from pathlib import Path
import time
import numpy as np
from scipy.linalg import qr, svd

import single_F5_material_direction_4f20805d as single
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_canonical_material_F15_4f20805d as canonical
from free_shell_4f20805d import FreeShell

require=single.require
DEGREES=np.array([a for a in range(5,180,5) if a%15],dtype=float)
LD=np.longdouble


def seed_jets(view,seed):
    """Apply a pure old enrichment seed in the original nonzero-column order."""
    n=view.basis.size
    require(seed.shape==(view.size,) and np.count_nonzero(seed[:n])==0,
            'The old phase seed unexpectedly contains Cartesian bulk coordinates')
    displacement=np.zeros(view.grid.y0.shape,dtype=LD)
    for value,field in zip(seed[n:],view.basis.extra,strict=True):
        if value!=0:
            displacement+=np.multiply(value,field,dtype=LD)
    return np.asarray(view.grid.y0,dtype=LD)+displacement


def choose_markers(old):
    ids=[i for i,label in enumerate(old.enrichment) if
         label.startswith('rigid_rotation_') or label=='revolution_minus_natural' or label.startswith('phase_')]
    require(len(ids)==15 and len(old.basis.extra)==len(old.enrichment),
            'The retained original rigid/revolution/F15 marker columns differ')
    return np.array(ids,dtype=int)


def mix(raw,markers,P,T):
    # Coordinate transformations are applied in extended precision to limit
    # cancellation; only the new physical columns are rounded to binary64.
    flat=np.asarray(raw,dtype=LD).reshape(len(DEGREES),-1)
    basis=np.asarray(markers,dtype=LD).reshape(len(P),-1)
    residual=flat-np.asarray(P,dtype=LD).T@basis
    value=np.asarray(np.asarray(T,dtype=LD).T@residual,dtype=float)
    return value.reshape((len(DEGREES),)+raw.shape[1:])


class FixedMaterialPhaseGrid(FreeShell):
    def whitener(self,gauge=None):
        require(gauge is not None and self.whitening is not None,
                'A verified complete source natural border is required')
        self.last_whitened_min=self.whitening_min
        return self.whitening

    def reference_stiffness(self):
        require(self._reference is not None,'The canonical physical natural tensor has not been evaluated')
        return self._reference

    def sample(self,chart,q,u,side):
        old=self.parent
        view=old.sample(chart,q,u,side)
        raw=np.stack([np.asarray(single.direct_source(old,chart,q,u,side,float(a)),dtype=LD)-
                      seed_jets(view,old.phase_seed(float(a))) for a in DEGREES])
        markers=np.stack([view.basis.extra[i] for i in self.phase_marker_indices])
        columns=mix(raw,markers,self.phase_marker_projection,self.phase_transform)
        view.basis.extra=[*view.basis.extra,*columns]
        view.size=self.size
        return view

    def phase_seed(self,degree):
        a=float(degree)%180.
        hits=np.flatnonzero(abs(DEGREES-a)<1.e-10)
        old=self.parent.phase_seed(a)
        if not len(hits):
            return np.r_[old,np.zeros(len(DEGREES))]
        j=int(hits[0])
        return np.r_[old+self.phase_old_projection[:,j],self.phase_inverse[:,j]]

    def embed_old(self,x):
        require(x.shape==(self.parent.size,),'Wrong retained physical dictionary')
        return np.r_[x,np.zeros(len(DEGREES))]

    def candidate_from_legacy_single_F5(self,x,normalization):
        require(x.shape==(self.parent.size+1,) and np.isfinite(normalization) and normalization>0,
                'Wrong actual one-F5 field or its signed normalization')
        j=int(np.flatnonzero(DEGREES==5.)[0])
        weight=float(x[-1]/normalization)
        return np.r_[x[:-1]+weight*self.phase_old_projection[:,j],
                     weight*self.phase_inverse[:,j]]


def build(old,saved=None):
    require(isinstance(old,canonical.CanonicalF15Shell) and hasattr(old,'legacy_parent') and
            old.size==2985 and old.M==5 and tuple(old.angles)==tuple(np.arange(15.,180.,15.)),
            'Only the independently identified canonical 48-ring L2/F15 material dictionary is supported')
    ids=choose_markers(old)
    g=old.grid
    n=len(DEGREES)
    raw=np.empty((n,)+g.y0.shape,dtype=LD)
    interpolated=np.stack([seed_jets(old,old.phase_seed(float(a))) for a in DEGREES])
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            rows=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            for first in range(0,len(rows),8):
                rr=rows[first:first+8]
                for j,degree in enumerate(DEGREES):
                    exact=single.direct_source(old,chart,g.q[rr],g.u,side,float(degree))
                    raw[j][:,rr]=np.asarray(exact,dtype=LD)-interpolated[j][:,rr]
    del interpolated
    markers=np.stack([old.basis.extra[i] for i in ids])
    G=np.zeros((len(ids),len(ids)))
    cross=np.zeros((len(ids),n))
    for first in range(0,len(g.q),8):
        sl=slice(first,first+8)
        w=np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
        B=(markers[:,:,sl]*w).reshape(len(ids),-1).T
        D=(raw[:,:,sl]*w).reshape(n,-1).T
        G+=B.T@B
        cross+=B.T@D
    old_values=np.linalg.eigvalsh((G+G.T)*.5)
    require(np.isfinite(old_values).all() and min(old_values)>1.e-11*max(1.,max(old_values)),
            'The fifteen retained geometry marker directions were not resolved')
    if saved is None:
        P=np.linalg.solve(G,cross)
        # One correction of the actual residual, using the complete old Gram.
        residual_cross=np.zeros_like(cross)
        for first in range(0,len(g.q),8):
            sl=slice(first,first+8)
            w=np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
            B=(markers[:,:,sl]*w).reshape(len(ids),-1).T
            D=(raw[:,:,sl]*w).reshape(n,-1).T
            residual=np.asarray(np.asarray(D,dtype=LD)-np.asarray(B,dtype=LD)@np.asarray(P,dtype=LD),dtype=float)
            residual_cross+=B.T@residual
        P+=np.linalg.solve(G,residual_cross)
        R=None
        for first in range(0,len(g.q),8):
            sl=slice(first,first+8)
            columns=mix(raw[:,:,sl],markers[:,:,sl],P,np.eye(n))
            w=np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
            rows=(columns*w).reshape(n,-1).T
            R=qr(rows if R is None else np.vstack((R,rows)),mode='economic',check_finite=True)[1]
        _,singular,Vt=svd(R,full_matrices=False,check_finite=True)
        floor=1.e-11*max(1.,float(singular[0]))
        rank=int(np.count_nonzero(singular>floor))
        if rank!=n:
            return None,dict(identified=False,representation_rank=rank,required_columns=n,
                singular_values=singular.tolist(),representation_floor=floor,
                no_column_dropped=True,canonical_physical_columns_retained=True,legacy_physical_columns_retained=False),None
        T=Vt.T/singular[None,:]
        inverse=singular[:,None]*Vt
    else:
        require(np.array_equal(saved['degrees'],DEGREES) and np.array_equal(saved['marker_indices'],ids),
                'Different signed phase grid or retained marker columns')
        P=np.asarray(saved['marker_projection'],dtype=float).copy()
        T=np.asarray(saved['transform'],dtype=float).copy()
        inverse=np.asarray(saved['inverse'],dtype=float).copy()
        singular=np.asarray(saved['singular_values'],dtype=float).copy()
        require(P.shape==(len(ids),n) and T.shape==inverse.shape==(n,n) and singular.shape==(n,) and
                all(np.isfinite(v).all() for v in (P,T,inverse,singular)),
                'Incomplete saved physical phase coordinate chart')
        floor=1.e-11*max(1.,float(singular[0]))
        rank=int(np.count_nonzero(singular>floor))
        require(rank==n,'A saved deficient phase chart cannot be promoted')
    inverse_error=float(max(np.max(abs(T@inverse-np.eye(n))),np.max(abs(inverse@T-np.eye(n)))))
    require(inverse_error<=1.e-8,'The complete 24-dimensional phase coordinate map is not invertible')
    additional=np.empty(raw.shape,dtype=float)
    for first in range(0,len(g.q),8):
        sl=slice(first,first+8)
        additional[:,:,sl]=mix(raw[:,:,sl],markers[:,:,sl],P,T)
    del raw,markers
    new=copy(old)
    new.__class__=FixedMaterialPhaseGrid
    new.parent=old
    new.parent_indices=np.arange(old.size)
    new.phase_marker_indices=ids
    new.phase_marker_projection=P
    new.phase_transform=T
    new.phase_inverse=inverse
    new.phase_old_projection=np.zeros((old.size,n))
    new.phase_old_projection[old.basis.size+ids,:]=P
    new.basis=copy(old.basis)
    new.basis.extra=[*old.basis.extra,*additional]
    new.enrichment=[*old.enrichment,*[f'fixed_material_F5_grid_coordinate_{i}' for i in range(n)]]
    new.size=old.size+n
    new.s=copy(old.s)
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=new._reference=None
    new.whitening=None
    new.gauge=new.pose_rows(new.registration_weights,g.yr[0])
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.nt)))
    controls=[]
    for trig in (np.cos,np.sin):
        force=np.zeros_like(g.y0[0])
        force[new.rings]=er*(2*trig(2*g.u)/(g.nt*len(new.rings)))[:,None]
        controls.append(new.position_adjoint(force))
    new.observables=np.asarray(controls)
    retained_row_error=float(max(np.max(abs(new.gauge[:,:old.size]-old.gauge)),
                                 np.max(abs(new.observables[:,:old.size]-old.observables))))
    require(all(a is b for a,b in zip(old.basis.extra,new.basis.extra[:len(old.basis.extra)],strict=True)) and
            retained_row_error<=1.e-9,'A retained physical column or linear constraint changed')
    # Preserve the accepted linear controls literally after checking the fresh
    # physical row construction; this avoids re-normalizing a saved body gauge.
    new.gauge[:,:old.size]=old.gauge
    new.observables[:,:old.size]=old.observables
    weighted_gram=np.zeros((n,n))
    for first in range(0,len(g.q),8):
        sl=slice(first,first+8)
        w=np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
        A=(additional[:,:,sl]*w).reshape(n,-1).T
        weighted_gram+=A.T@A
    chart=dict(degrees=DEGREES.copy(),marker_indices=ids.copy(),marker_projection=P.copy(),
               transform=T.copy(),inverse=inverse.copy(),singular_values=singular.copy())
    proof=dict(identified=True,old_dimension=old.size,new_dimension=new.size,added_columns=n,
        representation_rank=rank,representation_floor=floor,singular_values=singular.tolist(),
        retained_marker_Gram_eigen_range=[float(old_values[0]),float(old_values[-1])],
        normalized_native_Gram_max_error=float(np.max(abs(weighted_gram-np.eye(n)))),
        inverse_max_error=inverse_error,retained_physical_row_replay_error=retained_row_error,
        full_chart_restored=saved is not None,
        chart_sha256={k:radial.digest(v) for k,v in chart.items()},
        physical_basis_independent_of_thickness=True,canonical_physical_columns_retained=True,
        legacy_physical_columns_retained=False,complete_natural_Schur_identified=False,
        canonical_F15_labels_are_direct_material_F=True)
    return new,proof,chart


def relative_jets(actual,expected):
    return np.max(abs(actual-expected),axis=(1,2,3))/np.maximum(1.,np.max(abs(expected),axis=(1,2,3)))


def direct_raw_canonical(old,chart,q,u,side,natural):
    """Independent analytic raw dictionary; no normalized carrier replay."""
    rows=[]
    for i in range(3):
        raw=np.cross(np.eye(3)[i],natural)
        raw[0]=np.cross(np.eye(3)[i],natural[0]-old.centroid)
        rows.append(np.asarray(raw,dtype=LD))
    rows.append(np.asarray(canonical.material(old,chart,q,u,side,reference='revolution'),dtype=LD)-natural)
    for degree in canonical.ANGLES:
        rows.append(np.asarray(canonical.material(old,chart,q,u,side,degree),dtype=LD)-natural)
    return np.stack(rows)


def raw_canonical_weights(old,normalized):
    """Solve the original upper triangular GS map in extended precision."""
    n=len(canonical.LABELS)
    C=np.zeros((n,n),dtype=LD)
    for i,label in enumerate(canonical.LABELS):
        C[i,:i+1]=old.enrichment_coeff[label]
    rhs=np.asarray(normalized,dtype=LD)
    answer=np.empty_like(rhs)
    for i in range(n-1,-1,-1):
        answer[i]=(rhs[i]-C[i+1:,i]@answer[i+1:])/C[i,i]
    return answer


def independent_columns(model,chart,q,u,side):
    """Combine raw analytic fields after first composing the coefficient maps.

    This does not invert the output columns to recover tiny raw differences.
    It checks each normalized column in the coordinates used by equilibrium.
    """
    old=model.parent
    natural=np.asarray(canonical.material(old,chart,q,u,side),dtype=LD)
    raw_new=np.stack([np.asarray(canonical.material(old,chart,q,u,side,float(a)),dtype=LD)-natural
                      for a in DEGREES])
    raw_old=direct_raw_canonical(old,chart,q,u,side,natural)
    seeds=np.stack([old.phase_seed(float(a))[old.basis.size:] for a in DEGREES],axis=1)
    normalized=(np.asarray(seeds,dtype=LD)+np.asarray(model.phase_marker_projection,dtype=LD))@np.asarray(model.phase_transform,dtype=LD)
    weights=raw_canonical_weights(old,normalized)
    shape=raw_new.shape[1:]
    answer=(np.asarray(model.phase_transform,dtype=LD).T@raw_new.reshape(len(DEGREES),-1)
            -weights.T@raw_old.reshape(len(canonical.LABELS),-1))
    return np.asarray(answer.reshape((len(DEGREES),)+shape),dtype=float),raw_old,natural


def normalized_column_comparison(model,chart,q,u,side,view=None):
    view=model.sample(chart,q,u,side) if view is None else view
    expected,raw_old,natural=independent_columns(model,chart,q,u,side)
    actual=np.stack(view.basis.extra[len(model.parent.basis.extra):])
    difference=np.asarray(actual,dtype=LD)-expected
    absolute=np.max(abs(difference),axis=(2,3,4))
    scale=np.maximum(1.,np.max(abs(expected),axis=(2,3,4)))
    err2=np.sum(difference*difference,axis=(2,3,4))
    ref2=np.sum(np.asarray(expected,dtype=LD)**2,axis=(2,3,4))
    old_error=np.zeros((len(canonical.ANGLES),6))
    for j,degree in enumerate(canonical.ANGLES):
        expected_seed=natural+raw_old[4+j]
        old_seed=np.r_[model.parent.phase_seed(float(degree)),np.zeros(len(DEGREES))]
        old_error[j]=relative_jets(seed_jets(view,old_seed),expected_seed)
    return dict(relative=np.asarray(absolute/scale,dtype=float),
                absolute=np.asarray(absolute,dtype=float),error2=np.asarray(err2,dtype=float),
                reference2=np.asarray(ref2,dtype=float),canonical_old_label_relative=old_error)


def audit(model,x,one_F5=None):
    """Geometry, independent normalized columns, and actual candidate field differences."""
    old=model.parent
    mapped=model.embed_old(x)
    labels=np.arange(0.,181.,5.)
    raw=np.zeros((len(labels),6))
    retained=np.zeros(6)
    independent=np.zeros((len(DEGREES),6))
    native_error=np.zeros(len(DEGREES))
    native_scale=np.zeros_like(native_error)
    pilot_error=np.zeros(6)
    pilot_mapped=None
    if one_F5 is not None:
        previous,point=one_F5
        require(previous.parent.size==old.size and point.shape==(old.size+1,),
                'Different signed one-F5 predecessor')
        pilot_mapped=model.candidate_from_legacy_single_F5(point,previous.fixed_F5_norm)
    for chart,side,q,u,tag in single.probe_sets(old):
        parent_view=old.sample(chart,q,u,side)
        view=model.sample(chart,q,u,side)
        retained=np.maximum(retained,relative_jets(view.jets(mapped),parent_view.jets(x)))
        for j,degree in enumerate(labels):
            expected=canonical.material(old,chart,q,u,side,float(degree))
            raw[j]=np.maximum(raw[j],relative_jets(seed_jets(view,model.phase_seed(float(degree))),expected))
        cmp=normalized_column_comparison(model,chart,q,u,side,view)
        independent=np.maximum(independent,cmp['relative'])
        if one_F5 is not None:
            previous,point=one_F5
            pilot_error=np.maximum(pilot_error,relative_jets(view.jets(pilot_mapped),
                previous.sample(chart,q,u,side).jets(point)))
        if tag=='aligned':
            qidx=np.array([int(np.argmin(abs(old.grid.q-qi)+1.e6*(old.grid.side!=side)+
                1.e6*((old.grid.dq<0)!=(chart=='shoulder')))) for qi in q])
            iu=np.array([1,7,29,53,79,101,121])
            native_view=model.sample(chart,q,old.grid.u[iu],side)
            for j in range(len(DEGREES)):
                expected=model.basis.extra[len(old.basis.extra)+j][:,qidx][:,:,iu]
                actual=native_view.basis.extra[len(old.basis.extra)+j]
                native_error[j]+=float(np.sum((actual-expected)**2))
                native_scale[j]+=float(np.sum(expected**2))
    native=np.sqrt(native_error/np.maximum(native_scale,1.e-30))
    controls=[]
    for degree in labels:
        field=model.phase_seed(float(degree))
        offset,A=model.projected_equator(np.deg2rad(degree))
        C,S=offset+A@field
        controls.append(dict(degree=float(degree),C_mm=float(C),S_mm=float(S),
                             gauge_inf=float(np.max(abs(model.gauge@field)))))
    maximum_constraints=max(max(abs(v['S_mm']),v['gauge_inf']) for v in controls)
    passed=bool(np.max(raw)<=canonical.SAMPLER_GATE and np.max(retained)<=1.e-9
                and np.max(native)<=canonical.SAMPLER_GATE and
                np.max(independent)<=canonical.SAMPLER_GATE and
                maximum_constraints<=1.e-8 and min(v['C_mm'] for v in controls)>0)
    return mapped,pilot_mapped,dict(passed=passed,geometry_gate=canonical.SAMPLER_GATE,
        canonical_parent_x_sha256=radial.digest(x),embedded_canonical_x_sha256=radial.digest(mapped),
        degree_labels=labels.tolist(),raw_material_by_degree_and_jet=raw.tolist(),
        retained_canonical_six_jet_relative=retained.tolist(),
        normalized_new_native_replay_relative=native.tolist(),
        independent_normalized_new_column_by_jet_relative=independent.tolist(),raw_controls=controls,
        exact_material_F15_labels_included_in_pass=True,
        legacy_F15_replaced_by_independent_canonical_dictionary=True,
        reflection_reused_instead_of_actual_return=False,
        actual_one_F5_candidate_six_jet_change=pilot_error.tolist() if one_F5 is not None else None,
        actual_one_F5_candidate_x_sha256=radial.digest(pilot_mapped) if pilot_mapped is not None else None,
        actual_one_F5_candidate_is_exact_physical_embedding=False,
        same_fixed_dictionary_for_all_angles=True,source_energy_integrals_recomputed=0,
        physical_natural_metric_installed=False,equilibrium_assessed=False)


def source_column_audit(a,model,rules,contract,tile_rows=16):
    """Check every actual G3/G5 material latitude and angular main/half node.

    This is geometry sampling only. It is independent of energy quadrature and
    does not set a stationarity flag or alter a saved physical tensor.
    """
    require(tile_rows>0,'Positive source geometry tile size required')
    dest=a.out/'source_column_audit_progress.json'
    identity=dict(contract=contract,source_code_sha256=radial.sha(Path(__file__)),
                  rules=[rule.meta for rule in rules],tile_rows=tile_rows,
                  phase_coordinate_sha256=dict(transform=radial.digest(model.phase_transform),
                      inverse=radial.digest(model.phase_inverse),
                      marker_projection=radial.digest(model.phase_marker_projection),
                      old_projection=radial.digest(model.phase_old_projection),
                      marker_indices=radial.digest(model.phase_marker_indices)),
                  canonical_extra_sha256=[radial.digest(v) for v in model.parent.basis.extra])
    import hashlib,json
    signature=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    groups={}
    array_file=None
    generation=0
    array_keys=('relative_max','absolute_max','error_squared','reference_squared',
                'canonical_label_relative','normalized_column_L2_relative')
    expected_groups={f'G{r.meta["order"]}/{chart}/{side}/angular_half{half}':len(r.axes[chart][0])
                     for r in rules for chart in ('shoulder','cap') for side in (1,-1) for half in (0,1)}
    if dest.exists():
        prior=json.loads(dest.read_bytes())
        name=prior['array_archive']
        require(Path(name).name==name and name.startswith('source_column_audit_arrays_') and name.endswith('.npz'),
                'Invalid source accumulator filename')
        array_file=a.out/name
        generation=prior['array_generation']
        require(prior['identity_sha256']==signature and radial.sha(array_file)==prior['array_archive_sha256'],
                'Different saved source geometry audit or numeric accumulator')
        groups=prior['groups']
        with np.load(array_file,allow_pickle=False) as z:
            for name,state in groups.items():
                for key,archive_key in state.pop('array_keys').items():
                    value=z[archive_key].copy()
                    require(radial.digest(value)==prior['array_payload_sha256'][archive_key],
                            'Changed normalized-column accumulator')
                    state[key]=value.tolist()
    def save(complete=False):
        nonlocal array_file,generation
        arrays={}
        compact={}
        for index,(name,state) in enumerate(groups.items()):
            record={k:v for k,v in state.items() if k not in array_keys}
            record['array_keys']={}
            for key in array_keys:
                if key in state:
                    label=f'g{index}_{key}'
                    arrays[label]=np.asarray(state[key],dtype=float)
                    record['array_keys'][key]=label
            record['largest_normalized_relative']=float(np.max(state['relative_max']))
            record['largest_canonical_label_relative']=float(np.max(state['canonical_label_relative']))
            compact[name]=record
        next_generation=generation+1
        new_array=a.out/f'source_column_audit_arrays_{next_generation:06d}.npz'
        tmp=new_array.with_suffix('.tmp')
        with tmp.open('wb') as stream:np.savez(stream,**arrays)
        tmp.replace(new_array)
        record=dict(identity=identity,identity_sha256=signature,groups=compact,
            expected_group_rows=expected_groups,all_source_nodes_complete=complete,
            source_energy_integrals_recomputed=0,array_archive=new_array.name,array_generation=next_generation,
            array_archive_sha256=radial.sha(new_array),
            array_payload_sha256={k:radial.digest(v) for k,v in arrays.items()},
            all_normalized_columns_pass=bool(complete and all(v['passed'] for v in groups.values())),
            geometry_gate=canonical.SAMPLER_GATE,
            accumulator_storage='Numeric arrays remain in the Actions artifact; this small receipt contains their hashes.')
        encoded=(json.dumps(record,indent=2,allow_nan=False)+'\n').encode()
        require(len(encoded)<100000,'Geometry receipt exceeded the small-text limit')
        temp_json=dest.with_suffix('.tmp')
        temp_json.write_bytes(encoded)
        temp_json.replace(dest)
        array_file,generation=new_array,next_generation
        # Only after the new pointer is committed may the preceding immutable
        # accumulator be removed; an interrupted save leaves a recoverable old pair.
        for stale in a.out.glob('source_column_audit_arrays_*.npz'):
            if stale!=new_array:stale.unlink()
    for ri,rule in enumerate(rules):
        for chart in ('shoulder','cap'):
            q,_=rule.axes[chart]
            for side in (1,-1):
                for half in (0,1):
                    name=f'G{rule.meta["order"]}/{chart}/{side}/angular_half{half}'
                    u=rule.u+half*np.pi/len(rule.u)
                    state=groups.get(name,dict(completed_rows=0,relative_max=np.zeros((len(DEGREES),6)).tolist(),
                        absolute_max=np.zeros((len(DEGREES),6)).tolist(),
                        error_squared=np.zeros((len(DEGREES),6)).tolist(),
                        reference_squared=np.zeros((len(DEGREES),6)).tolist(),
                        canonical_label_relative=np.zeros((len(canonical.ANGLES),6)).tolist(),
                        passed=False,q_sha256=radial.digest(q),u_sha256=radial.digest(u)))
                    groups[name]=state
                    if 'first_failed_latitude_range' in state:
                        save()
                        return False
                    for first in range(state['completed_rows'],len(q),tile_rows):
                        if time.monotonic()>=a.deadline:
                            save()
                            raise TimeoutError('Saved actual source geometry audit prefix')
                        rows=q[first:first+tile_rows]
                        cmp=normalized_column_comparison(model,chart,rows,u,side)
                        for key,field in [('relative_max','relative'),('absolute_max','absolute'),
                                          ('canonical_label_relative','canonical_old_label_relative')]:
                            state[key]=np.maximum(np.asarray(state[key]),cmp[field]).tolist()
                        for key,field in [('error_squared','error2'),('reference_squared','reference2')]:
                            state[key]=(np.asarray(state[key])+cmp[field]).tolist()
                        state['completed_rows']=first+len(rows)
                        state['normalized_column_L2_relative']=np.sqrt(np.asarray(state['error_squared'])/
                            np.maximum(np.asarray(state['reference_squared']),1.e-30)).tolist()
                        worst=max(float(np.max(state['relative_max'])),
                                  float(np.max(state['canonical_label_relative'])))
                        state['passed']=bool(worst<=canonical.SAMPLER_GATE)
                        if not state['passed']:
                            state['first_failed_latitude_range']=[float(rows[0]),float(rows[-1])]
                            save()
                            return False
                        if first//tile_rows%8==0 or state['completed_rows']==len(q):save()
    complete=bool(set(groups)==set(expected_groups) and all(
        state['completed_rows']==expected_groups[name] for name,state in groups.items()))
    passed=bool(complete and all(state['passed'] for state in groups.values()))
    save(complete=complete)
    return passed
