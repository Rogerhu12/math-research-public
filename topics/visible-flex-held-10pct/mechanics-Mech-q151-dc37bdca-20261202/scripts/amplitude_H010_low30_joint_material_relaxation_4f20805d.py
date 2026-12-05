"""Measure the common physical directions at the original 30-degree low well, then relax only this field."""
from copy import copy
from pathlib import Path
from types import MethodType, SimpleNamespace
import json
import shutil
import numpy as np

import amplitude_H010_low30_wide_joint_geometry_4f20805d as geometry
import amplitude_H010_measured_chord_column_4f20805d as column
import amplitude_actual_source_short_krylov_search_4f20805d as search
import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as numerical
from fold_wall_complete_material_virtual_work_4f20805d import forces

screen,joint,metric,radial,require=geometry.screen,geometry.joint,geometry.metric,geometry.radial,geometry.require
N,B=geometry.N,geometry.B
FIELDS=('total_J','membrane_J','bending_J','C_mm','torque_Nm','quadrature_mid_abs',
        'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')


def restore(a,contract,tmp):
    if not a.resume:return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
            'Different common-field continuation')
    members=[n for n in mf['outputs'] if (n in ('joint_identity.json','border.npz') or n.startswith(('point/','work/')))]
    disk,proof=screen.archived.archive.fetch_members(a,a.resume,members,tmp)
    ident=json.loads((disk/'joint_identity.json').read_bytes())
    require(ident['contract']==contract and all(proof['members'][n]==mf['outputs'][n]['sha256'] for n in members),
            'Different low well, dictionary or restart members')
    for name in members:
        dest=a.out/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(disk/name,dest)


def fill_border(a,shell,rule,H,added,contract):
    # Only the 22 nonshared radial basis functions, 11 Fourier factors, and
    # three Cartesian components need cross entries with the canonical 24.
    P=metric.probes(shell.size,B,N)
    data=dict(cross=np.zeros((726,24)),reverse=np.zeros((726,24)),actions=np.zeros((shell.size,3)))
    zero=np.zeros(shell.size)
    def step(term,s):
        chart,side,lo,hi=term
        q=metric.pieces.ChartBlock(rule,chart,side,slice(lo,hi))
        b,_,_=next(radial.SplitQuadrature(shell,q,False).blocks())
        T=metric.local_material_tangent(b,zero)
        new=screen.jets_matrix(b.basis.extra[15:])
        limited=geometry.subset(b.basis,90,112,[])
        for key,K in [('cross',T),('reverse',T.swapaxes(-1,-2))]:
            response=K@new
            for j in range(24):
                ff=response[:,:,:,j].reshape(*response.shape[:2],5,3).transpose(2,0,1,3)
                s[key][:,j]+=limited.adj(ff)
        action=b.hessian_action(zero)
        for j,v in enumerate(P.T):s['actions'][:,j]+=action(v)
    proof=column.chord.durable(a,a.out/'border.npz',dict(contract=contract,stage='missing_726x24'),
                               rule,data,step)
    skew=metric.relative(data['cross'],data['reverse'])
    C=.5*(data['cross']+data['reverse'])
    H[added,N:]=C;H[N:,added]=C.T
    error=[metric.relative(H@v,z) for v,z in zip(P.T,data['actions'].T,strict=True)]
    require(skew<=1e-7 and max(error)<=2e-8,'New physical cross or full natural probes differ')
    return dict(cross_shape=list(C.shape),cross_skew=skew,full_source_probes=error,archive=proof,
                retained_3711_square_rebuilt=False,other_thicknesses=0)


def source(a,shell,rule,x,signature,label,saved=None):
    """Contract point forces with true 39 material fields; consume archived bulk forces when present."""
    full=shell.size;yhash=radial.digest(x)
    prefix=a.out/'work'/label;prefix.mkdir(parents=True,exist_ok=True)
    file=prefix/(yhash+'.npz')
    data=dict(energy=np.zeros(2),peaks=np.zeros(3),area=np.full(1,np.finfo(float).max),
              measured=np.zeros(39),witness=np.zeros(7))
    if saved is None:data['legacy']=np.zeros(N)
    wi=np.r_[0,17,111,B,B+4,B+10,B+14]
    def step(term,s):
        chart,side,lo,hi=term;tile=metric.pieces.ChartBlock(rule,chart,side,slice(lo,hi))
        b,j0,face=next(radial.SplitQuadrature(shell,tile,False).blocks())
        can,jc,face_c=next(radial.SplitQuadrature(shell.canonical,tile,False).blocks())
        require(face==face_c and metric.relative(j0,jc)<=1e-9 and metric.relative(b.s.weights,can.s.weights)<=1e-9,
                'Different physical integration domain or weight')
        reference=copy(b);reference.basis=copy(b.basis)
        reference.basis.extra=b.basis.extra[:15]
        shell.check_fields(reference,can)
        y,f,wm,wb,area=forces(b,x)
        s['energy']+=(wm.sum()/1000.,wb.sum()/1000.)
        s['area'][0]=min(s['area'][0],float(np.min(area/j0)))
        s['measured']+=np.asarray([np.vdot(f,v[1:]).real for v in can.basis.extra])
        if saved is None:s['legacy']+=reference.basis.adj(f)
        else:
            for j,i in enumerate(wi):
                if i>=B:v=reference.basis.extra[i-B][1:]
                else:
                    w=np.zeros(N);w[i]=1.;v=reference.basis.apply(w)[1:]
                s['witness'][j]+=np.vdot(f,v).real
        _,_,eps,curvature=b.forms_at(y)
        for j,form in enumerate((eps,eps-face*b.h*curvature/2,eps+face*b.h*curvature/2)):
            a0,b0,c0=form
            m=.5*(b.s.ai[0]*a0+2*b.s.ai[1]*b0+b.s.ai[2]*c0)
            d=np.sqrt(np.maximum(0.,m**2-b.s.detai*(a0*c0-b0*b0)))
            s['peaks'][j]=max(s['peaks'][j],float(np.max(abs(m)+d)))
    owner=dict(joint=signature,rule=label,x=yhash,reuse=None if saved is None else radial.digest(saved['gradient']))
    proof=column.chord.durable(a,file,owner,rule,data,step)
    old=saved['gradient'] if saved is not None else data['legacy']
    if saved is not None:
        require(old.shape==(N,) and np.allclose(saved['energy'],data['energy'],atol=2e-12,rtol=2e-8) and
                np.allclose(saved['peak'],data['peaks'],atol=1e-12,rtol=2e-8) and
                np.allclose(old[wi],data['witness'],rtol=2e-8,atol=1e-9),'Original same-x G5 physical evidence differs')
    m=data['measured'];g=np.r_[old,m[15:]]
    represented=shell.canonical_transform.T@np.r_[old[B:],m[15:]]
    delta=float(np.max(abs(represented-m)/np.maximum(1.,abs(m))))
    require(delta<=1e-7,'Different work in the original 39 material columns')
    en,pk=data['energy'],data['peaks']
    obs=dict(total_J=float(en.sum()),membrane_J=float(en[0]),bending_J=float(en[1]),
             quadrature_mid_abs=float(pk[0]),quadrature_exterior_abs=float(pk[1]),
             quadrature_interior_abs=float(pk[2]),maximum_surface_abs=float(max(pk[1:])),
             min_area_ratio=float(data['area'][0]))
    info=dict(file=str(file.relative_to(a.out)),archive=proof,gradient_sha256=radial.digest(g),
              old_force_reused=saved is not None,reported_work_39=m.tolist(),representation_error=delta)
    return obs,g,info


def assess(shell,solver,oldsolver,csolver,retained,row,x,g,obs,full39):
    _,_,_,_,_,L,D,_=oldsolver.control(row['degree'],False)
    result=joint.corrector.local.assess(shell,solver,D,L,row,x,g,dict(obs))
    result['retained_3711_inf']=result.pop('old_L1_reference_projected_inf')
    result['retained_3711_control_lifts_N']=result.pop('old_L1_affine_lift_reactions_N')
    canonical=np.r_[g[retained[:2970]],full39]
    Dcan=csolver.control(row['degree'],False)[6]
    modes=Dcan.T@canonical
    if result['active_C_nonnegative']:modes[0]=min(0.,modes[0])
    result.update(canonical_3009_projected_inf=float(np.linalg.norm(modes,np.inf)),
                  canonical_3009_projected_l2=float(np.linalg.norm(modes)),
                  all_three_stationary=max(result['projected_inf'],result['retained_3711_inf'],float(np.max(abs(modes))))<=radial.GATE and
                  result['constraint_pose_pass'] and result['registration_min_eigen_mm2']>0 and result['min_area_ratio']>0)
    return result


def compare(old,new):
    return {k:dict(previous=old[k],current=new[k],absolute=abs(new[k]-old[k]),
              relative_to_current=abs(new[k]-old[k])/abs(new[k]) if new[k] else None,
              pass_2pct=bool(abs(new[k]-old[k])<=.02*abs(new[k])) if new[k] else None) for k in FIELDS}


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Registered computation source differs')
    shell,oldsolver,csolver,rules,doc,x,H,added,retained,old,audit=geometry.prepare(a,p,tmp)
    row=doc['control'];y=np.r_[x,np.zeros(24)]
    contract=geometry.signature(dict(plan=a.plan_sha,source=p['parent'],field=doc['actual_field'],
                                      nested_indices=radial.digest(retained),rules=[r.meta for r in rules],control=row))
    restore(a,contract,tmp)
    radial.save(a.out/'joint_identity.json',dict(contract=contract,actual_previous_parent=doc['actual_field'],
             old_dimension=N,dimension=shell.size,allowed_C_free_S_fixed=shell.size-7,retained_rings=shell.grid.q[shell.rings].tolist(),
             rule=[r.meta for r in rules],registered_24=list(range(15,39)),geometric_source=audit))
    cache=None
    try:
        try:
            cache=geometry.MappedSampleCache(shell,{'wide_low_well':contract},a.out/'cache.json',parent=tmp)
            cache.original=shell.uncached_sample;shell.sample_cache=cache
        except OSError as err:radial.save(a.out/'cache_fallback.json',dict(error=str(err)))
        new_border=fill_border(a,shell,rules[0],H,added,contract)
        norm=geometry.natural.extend(shell,H,oldsolver)
        solver=radial.PathSolver(shell,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
        relative=joint.corrector.sampled_jets
        target=relative(shell,y);before=relative(shell.legacy,x)
        require(max(joint.corrector.max_relative(lhs,rhs) for lhs,rhs in zip(target,before,strict=True))<1e-9,
                'Original field changed in the enlarged displacement coordinates')
        odd=geometry.wide.angles.half.half_rule(rules[1])
        tests=[('G3',rules[0]),('G5_even',rules[1]),('G5_odd',odd)]
        current={};qualified={}
        for k,q in tests[:2]:
            old_bank=old['even'] if k=='G5_even' else None
            obs,g,meta=source(a,shell,q,y,contract,k,old_bank)
            baseline=doc['source_G3' if k=='G3' else 'source_G5_128']
            require(all(abs(obs[f]-baseline[f])<=2e-12+2e-8*abs(baseline[f]) for f in
                ('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')),
                'Parent E or surface peaks differ on the same material rule')
            current[k]=(obs,g,meta)
            qualified[k]=assess(shell,solver,oldsolver,csolver,retained,row,y,g,obs,meta['reported_work_39'])
        radial.save(a.out/'initial_field.json',dict(field=doc['actual_field'],control=row,source=qualified,
            measured_columns={k:v[2] for k,v in current.items()},border=new_border,frame=norm))
        folder=a.out/'point';folder.mkdir(exist_ok=True)
        seed_obs,seed_g,_=current['G3']
        Q=column.Source(shell,rules[0],a,contract)
        def full(this,z,probes=()):
            require(not len(probes),'Expected a source-force measurement')
            obs,g,measured=source(a,shell,rules[0],z,contract,'G3')
            return obs,g,[]
        Q.evaluate=MethodType(full,Q)
        origin=dict(contract=contract,original=doc['contract'],actual_previous_parent=doc['actual_field'],history=[])
        execution,finish=search.adapter(a)
        spec=dict(original_corrector_sha256=search.numeric.ORIGINAL_SHA256,
                  adapter_sha256=radial.sha(Path(search.numeric.__file__)),only_actual_same_state_resume=True,reserve_free_GiB=.6)
        opts,algorithm=execution.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),
                                                       execution_parameter_sha256=a.plan_sha),spec)
        a.current_G3_layout=geometry.signature(rules[0].meta)
        try:
            correct=numerical.retain_last_trial(opts.correct)
            z,rec=correct(a,folder,origin,y,row,solver,oldsolver,Q,H,dict(identity=radial.digest(y),observables=seed_obs,gradient=seed_g))
        finally:finish()
        if not rec['G3_valid']:
            if rec['status']=='G3_iteration_budget':raise TimeoutError('Stored nonstationary G3 iteration')
            geometry.wide.write(a.out/'low_well_stop.json',dict(status=rec['status'],field=rec['field'],G3=rec['G3']))
            return
        outputs={};forces_at={}
        unchanged=np.array_equal(z,y)
        for k,q in tests:
            if unchanged and k in current: vals=current[k]
            else:vals=source(a,shell,q,z,contract,k,old['odd'] if unchanged and k=='G5_odd' else None)
            obs,g,meas=vals
            outputs[k]=assess(shell,solver,oldsolver,csolver,retained,row,z,g,obs,meas['reported_work_39'])
            forces_at[k]=vals
        lo,hi=forces_at['G5_even'],forces_at['G5_odd'];comb={}
        for k in ('total_J','membrane_J','bending_J'):comb[k]=.5*(lo[0][k]+hi[0][k])
        for k in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'):
            comb[k]=max(lo[0][k],hi[0][k])
        comb['min_area_ratio']=min(lo[0]['min_area_ratio'],hi[0]['min_area_ratio'])
        cg=.5*(lo[1]+hi[1]);cm=.5*(np.asarray(lo[2]['reported_work_39'])+hi[2]['reported_work_39'])
        outputs['G5_256']=assess(shell,solver,oldsolver,csolver,retained,row,z,cg,comb,cm)
        oldcanon=screen.read_file(a.base,*p['canonical_low'])
        require(oldcanon['h_mm']==.1 and oldcanon['degree']==30 and oldcanon['control']==row and oldcanon['source_stationarity_both'],
                'Different underlying canonical low-amplitude field')
        ref=doc['source_G5_256'];final=outputs['G5_256']
        traces=geometry.wide.original.local.trace_peaks(shell,z,256)
        true_peaks=geometry.wide.add_traces(final,traces)
        prior={**ref,**doc['G5_256_peaks_including_material_traces']}
        joint_doc=dict(contract=contract,parent=p['parent'],prior_field=doc['actual_field'],field=rec['field'],
            h_mm=.1,degree=30,control=row,measured=outputs,allowed_dimension=shell.size-7,
            all_sources_stationary=all(outputs[k]['all_three_stationary'] for k in ('G3','G5_even','G5_256')),
            source_force_files={k:v[2] for k,v in forces_at.items()},G3_to_G5_even=compare(outputs['G3'],outputs['G5_even']),
            G5_even_to_256=compare(outputs['G5_even'],final),
            retained_wide_to_joint_G5_256_with_same_traces=compare(prior,true_peaks),
            canonical_low_to_joint_G5_even_same_measure=compare(oldcanon['G5'],outputs['G5_even']),
            deformed_stability_spectrum_computed=False,other_amplitude_points_recomputed=0,physical_trace=traces,
            full_39_work_reconstruction=shell.max_source_reconstruction.tolist())
        geometry.wide.write(a.out/'low_well_joint_results.json',joint_doc)
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    from amplitude_archived_canonical_material_frame_4f20805d import bind
    import py_compile
    for filename in (__file__,geometry.__file__):
        py_compile.compile(filename,doraise=True)
    bind(joint.main,run=run)()
