"""Refine one angular trial-space axis of a verified source equilibrium at fixed K and material ring."""
import argparse
from copy import copy
import gc
import json
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_branch_source_levels_4f20805d as branches
import amplitude_grid_correct_4f20805d as gridmap
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
from amplitude_returned_spatial_flags_4f20805d import numeric_flags
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from q151_ritz import forms

SCHEMA='q151-one-real-state-angular-displacement-refinement-v1'
require=branches.require


def inherited(a,tmp,doc,row,origin):
    manifest,_,proof,r=branches.fetch_prior(a,a.producer,tmp)
    require(r['status']=='evaluated' and r['levels'] and r['plan_sha256']==a.plan_sha,
            'A completed source equilibrium with the specified 48-ring controls is required')
    case=r['original_inputs']
    old=r['levels'][-1]
    pair=r['adjacent_space_comparisons'][-1]
    require(old['K']==a.K and old['M']==5 and old['radial_pass'] and v2.material_gates(old),
            'Parent lacks the required source-rule stationarity and radial checks')
    checked=numeric_flags(pair,row['target_mm'] is None)
    parent_K_qualified=bool(checked['available'] and checked['to_K']==a.K and checked['six_and_relevant_2pct'] and
            (row['target_mm'] is not None or checked['phase_observables_2pct']))
    proof['numeric_spatial_flags']=checked
    require(parent_K_qualified or a.parent_scope=='single-K-diagnostic',
            'Parent lacks adjacent-K comparison; use explicit single-K diagnostic for conditional angular comparison')
    same=case['original']
    require(same['npz_sha256']==origin['npz_sha256'] and same['x_sha256']==origin['x_sha256']
            and case['h_mm']==doc['h_mm'] and case['scale']==doc['scale'] and
            case['alpha_deg']==row['degree'] and case['C_target_mm']==row['target_mm']
            and case['source_inputs']==v1.provenance(a.cache,())['input_sha256'],
            'Named physical model and actual source coefficient ancestry differ')
    for name,sha in case['operators'].items():
        require(v1.sha(Path(__file__).with_name(name))==sha,'Different antecedent operator '+name)
    member=f'states/K{a.K}_corrected.npz'
    folder,identity=spectrum.fetch_members(a,a.producer,[member],tmp)
    require(manifest['outputs'][member]['sha256']==old['checkpoint_sha256']==identity['members'][member],
            'Different parent coefficient file')
    return old,nested.checked_x(folder/member,old['x_sha256'],old['contract_sha256']),case,proof,parent_K_qualified


def transferred(old,new,row,x):
    require(old.K==new.K and old.grid.nt==new.grid.nt and old.grid.nr==new.grid.nr and
            old.grid.q[old.rings].tolist()==new.grid.q[new.rings].tolist() and
            np.array_equal(old.grid.side[old.rings],new.grid.side[new.rings]) and
            abs(old.natural_C-new.natural_C)<1e-10,'Different radial trial space, material ring or hemisphere')
    mapping=gridmap.coordinate_map(old,new)
    y=gridmap.embed(old,new,mapping,x)
    # Old ordinary harmonics are indexed by parity, m, j and Cartesian component.
    # Raw phase carriers are re-expanded using the two orthogonalizations, not copied by index.
    T=np.zeros((new.size,old.size))
    ordinary=np.arange(new.basis.size).reshape(new.basis.shape)[:old.basis.shape[0],:old.K].ravel()
    T[ordinary,np.arange(old.basis.size)]=1.
    T[:,old.basis.size:]=mapping
    require(np.allclose(T@x,y,rtol=1e-12,atol=1e-13),'Coefficient embedding disagrees with its full linear map')
    off0,rows0=old.projected_equator(np.deg2rad(row['degree']))
    off1,rows1=new.projected_equator(np.deg2rad(row['degree']))
    def rel(a,b):
        return float(np.linalg.norm(a-b)/max(1.,np.linalg.norm(a),np.linalg.norm(b)))
    row_err=[rel(a,b) for a,b in zip(rows1@T,rows0)]
    gauge_err=[rel(a,b) for a,b in zip(new.gauge@T,old.gauge)]
    source_controls=off0+rows0@x
    mapped_controls=off1+rows1@y
    native,offgrid=gridmap.verify_fields(old,new,[(0,x,y)])[0]
    audit_old,audit_new=sampler_audit(old),sampler_audit(new)
    require(max(row_err+gauge_err)<=1e-9 and max(abs(off0-off1))<1e-10
            and max(abs(source_controls-mapped_controls))<1e-9 and max(abs(new.gauge@y))<1e-8 and
            max(native['relative_l2']+offgrid['relative_l2'])<1e-9,'Transfer changed an original field or material control')
    report=dict(source_x_sha256=v1.digest(x),embedded_x_sha256=v1.digest(y),full_embedding_sha256=v1.digest(T),
         original_dofs=old.size,new_dofs=new.size,original_snapshots=list(old.angles),new_snapshots=list(new.angles),
         source_material_C_S_mm=source_controls.tolist(),transferred_material_C_S_mm=mapped_controls.tolist(),
         complete_old_gauge_row_relative=gauge_err,complete_old_control_rows_relative=row_err,
         native_all_field_nodes=native,independent_charts=offgrid,
         old_normalized_carriers_audit=audit_old,new_normalized_carriers_audit=audit_new)
    return y,T,report


def true_family_witness(model,row,rule):
    # Evaluate the actual supplied phase family. The polar material markers remain in material coordinates.
    angle=np.deg2rad(row['degree'])
    geom=model._geom
    factor=model.scale*150/geom.height
    M=B=0.
    area=np.inf
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            q,w,u,wu=rule.integration(chart,side)
            for i in range(0,len(q),16):
                sl=slice(i,i+16)
                natural=np.asarray(geom.jets(chart,q[sl],u,side=side))*factor
                phase=np.asarray(geom.jets(chart,q[sl],u,alpha=angle,side=side))*factor
                a0,b0,_,j0=forms(natural)
                an,bn,_,jac=forms(phase)
                ref=copy(model.s)
                ref.detai=1/j0**2
                ref.ai=(a0[2]*ref.detai,-a0[1]*ref.detai,a0[0]*ref.detai)
                ref.weights=j0*w[sl,None]*wu[None,:]
                e=[.5*(v-r) for v,r in zip(an,a0)]
                k=[v-r for v,r in zip(bn,b0)]
                M+=float(ref.invariant(e,model.Cm)[0].sum())/1000
                B+=float(ref.invariant(k,model.Cb)[0].sum())/1000
                area=min(area,float(np.min(jac/j0)))
    g=model.grid
    Y=np.empty_like(g.y0[0])
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            Y[ids]=np.asarray(geom.jets(chart,g.q[ids],g.u,alpha=angle,side=side))[0]*factor
    dx=Y-g.y0[0]
    w=model.registration_weights
    t=np.sum(w[...,None]*dx,axis=(0,1))
    rot=np.sum(w[...,None]*np.cross(model.registration_template,dx),axis=(0,1))
    cov=np.einsum('ruc,rud,ru->cd',model.registration_template,Y,w)
    proper=float(np.linalg.eigvalsh((cov+cov.T)/2)[0])
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.nt)))
    radius=np.sum(Y[model.rings]*er,axis=-1)
    C=float(2*np.mean(radius*np.cos(2*(g.u-angle))))
    S=float(2*np.mean(radius*np.sin(2*(g.u-angle))))
    good_C=(C>=-1e-8 if row['target_mm'] is None else abs(C-row['target_mm'])<=1e-8)
    gauge=float(max(abs(np.r_[t,rot])))
    return dict(membrane_J=M,bending_J=B,total_J=M+B,min_area_ratio=area,C_mm=C,S_mm=S,frame_inf=gauge,
        registration_min_eigen_mm2=proper,feasible_same_control=bool(good_C and abs(S)<=1e-8 and gauge<=1e-8 and
            area>0 and proper>0),source_evaluation='Analytic q151 material source jets with fixed cap markers, at the signed source quadrature nodes.')


def resume(a,tmp,sig):
    if not a.resume:
        return {}
    run,attempt,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(path.read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)),'Different angular continuation solver')
    names=['angular_space.json']
    root,_=spectrum.fetch_members(a,a.resume,names,tmp)
    record=json.loads((root/names[0]).read_bytes())
    require(record['contract_sha256']==sig,'Different physical parent, angular axis or controls')
    partial=f'K{a.K}_progress.json'
    if record['status'] in ('checking_G5','evaluated'):
        names.append(f'states/K{a.K}_corrected.npz')
    elif partial in manifest['outputs']:
        root,_=spectrum.fetch_members(a,a.resume,[partial],tmp)
        pointer=json.loads((root/partial).read_bytes())
        stem=f"K{a.K}_step{int(pointer['iteration']):03d}.npz"
        require(pointer['state_name']==stem and pointer['contract']==sig,'Invalid partial step')
        names.extend([partial,'states/'+stem])
    root,_=spectrum.fetch_members(a,a.resume,names,tmp)
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_bytes((root/name).read_bytes())
    if record['status'] in ('checking_G5','evaluated'):
        state=a.out/f'states/K{a.K}_corrected.npz'
        require(v1.sha(state)==record['checkpoint_sha256'],'Stored angular field differs')
        nested.checked_x(state,record['x_sha256'],sig)
    return record


def run(a,tmp):
    doc,row,_,_,origin=branches.inputs(a,tmp)
    level,x,case,proof,parent_K_qualified=inherited(a,tmp,doc,row,origin)
    base=v1.FreeShell(a.cache,48,128,17,5,doc['h_mm'],angles=doc['raw_angles_deg'],
                      scale=doc['scale'],grid_dir=a.grid_dir)
    base._geom=v1.Q151Geometry.from_cache(a.cache)
    old=nested.nested_shell(base,a.K)
    angular=7 if a.axis=='azimuthal_M' else 5
    spacing=7.5 if a.axis=='phase_snapshots' else 15.
    new=v1.FreeShell(a.cache,48,128,a.K,angular,doc['h_mm'],angles=phase_angles(spacing),
                     scale=doc['scale'],grid_dir=a.grid_dir)
    new._geom=old._geom
    rules=[v1.RadialRule(new._geom,*rule) for rule in v1.RULES]
    require([r.meta for r in rules]==case['rules'] and old.grid.q[old.rings].tolist()==case['ring_q']
            and abs(new.natural_C-case['C0_mm'])<=1e-9,'Original native material ring or source rules differ')
    y,T,transfer=transferred(old,new,row,x)
    sig=nested.signature(dict(source=proof,source_x=level['x_sha256'],plan=a.plan_sha,K=a.K,
                  axis=a.axis,parent_scope=a.parent_scope,M=angular,spacing=spacing,embedding=transfer['full_embedding_sha256'],
                  script=v1.sha(Path(__file__)),numeric_flags_sha256=v1.sha(Path(__file__).with_name('amplitude_returned_spatial_flags_4f20805d.py')),rules=case['rules']))
    target=a.out/'angular_space.json'
    recovered=resume(a,tmp,sig)
    if recovered.get('status')=='evaluated':
        return
    result=dict(schema=SCHEMA,producer=proof,source_checkpoint_sha256=level['checkpoint_sha256'],
                source_x_sha256=level['x_sha256'],contract_sha256=sig,axis=a.axis,K=a.K,previous_M=5,M=angular,
                parent_scope=a.parent_scope,parent_adjacent_K_qualified=parent_K_qualified,
                angular_comparison_conditional_on_K=not parent_K_qualified,
                previous_snapshot_degrees=15.,new_snapshot_degrees=spacing,plan_sha256=a.plan_sha,
                h_mm=doc['h_mm'],alpha_deg=row['degree'],prescribed_C_mm=row['target_mm'],ring_q=case['ring_q'],
                exact_transfer=transfer,status='verifying_embedded_field',old_level=level)
    solve=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    state=a.out/f'states/K{a.K}_corrected.npz'
    if recovered.get('status')=='checking_G5':
        result=recovered
        z=nested.checked_x(state,recovered['x_sha256'],sig)
        low=result['coarse']
    else:
        v1.save(target,result)
        quadrature=v1.SplitQuadrature(new,rules[0],not a.stream)
        obs,g,_=quadrature.evaluate(y)
        oldsolve=v1.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
        old_result=branches.qualify(old,oldsolve,row,x,T.T@g,obs)
        embedded=branches.qualify(new,solve,row,y,g,obs)
        metrics,_=v2.compare_metrics(level['coarse'],old_result)
        result.update(embedded_G3=embedded,embedded_G3_on_original_space=old_result,
                      before_relaxation_G3_energy_strain_comparison=metrics)
        v1.save(target,result)
        require(old_result['constraint_pose_pass'] and old_result['projected_inf']<=v1.GATE and
                all(r['absolute_difference']<=1e-7*max(abs(r['coarse']),1e-12) for r in metrics.values()),
                'Source energy, embedded field or original fixed-space gradient differs')
        del oldsolve
        gc.collect()
        z,hist,state,conditioning=branches.feasible_solve(a,new,solve,row,quadrature,y,a.K,sig)
        obs,g,_=quadrature.evaluate(z)
        low=branches.qualify(new,solve,row,z,g,obs)
        del quadrature
        result.update(status='checking_G5',coarse=low,history=hist,compact_preconditioner_range=conditioning,
                      x_sha256=v1.digest(z),checkpoint_sha256=v1.sha(state))
        v1.save(target,result)
    del old,base,T
    gc.collect()
    obs,g,_=v1.SplitQuadrature(new,rules[1],False).evaluate(z)
    high=branches.qualify(new,solve,row,z,g,obs)
    metrics,pass_six=v2.compare_metrics(low,high)
    newlevel=dict(K=a.K,M=angular,coarse=low,fine=high,adjacent_2pct=metrics,n_coeff=new.size,
              tangent_dimension=solve.control(row['degree'],row['target_mm'] is not None)[6].shape[1],
              x_sha256=v1.digest(z),checkpoint_sha256=v1.sha(state),all_six_quadrature_metrics_2pct=pass_six)
    newlevel['radial_pass']=bool(pass_six is True and v2.material_gates(newlevel) and
                                 min(low['registration_min_eigen_mm2'],high['registration_min_eigen_mm2'])>0)
    comparison=branches.point_comparison(level,newlevel,row)
    comparison['numeric_flags']=numeric_flags(comparison,row['target_mm'] is None)
    comparison.update(axis=a.axis,from_M=5,to_M=angular,from_spacing_deg=15.,to_spacing_deg=spacing)
    witness={}
    for rule,label,value in zip(rules,('G3','G5'),(low,high)):
        w=true_family_witness(new,row,rule)
        w['corrected_minus_prescribed_J']=value['total_J']-w['total_J']
        w['corrected_over_prescribed']=value['total_J']/w['total_J'] if w['total_J'] else None
        witness[label]=w
    margin=min(w['corrected_minus_prescribed_J'] for w in witness.values())
    error=abs(high['total_J']-low['total_J'])+abs(witness['G5']['total_J']-witness['G3']['total_J'])
    result.update(status='evaluated',complete=True,level=newlevel,adjacent_angular_comparison=comparison,
        G3_and_G5_true_phase_family=witness,lower_prescribed_witness_on_both_rules=bool(
            all(w['feasible_same_control'] for w in witness.values()) and margin>error),
        observed_energy_difference_uncertainty_J=error,global_minimum_verified=False,
        scope='One signed physical section and one angular displacement axis. The direct F_alpha witness is independent of its representation in the Ritz space. A triggered state is not a complete load path.')
    v1.save(target,result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--producer',required=True,help='Actual branch source run/attempt/case/artifact/SHA')
    p.add_argument('--K',required=True,type=int)
    p.add_argument('--parent-scope',choices=('adjacent-K-checked','single-K-diagnostic'),default='adjacent-K-checked')
    p.add_argument('--axis',choices=('phase_snapshots','azimuthal_M'),default='phase_snapshots')
    p.add_argument('--archive',type=Path)
    p.add_argument('--resume')
    p.add_argument('--max-steps',type=int,default=50)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    if a.K<=17 or a.max_steps<=0:
        p.error('A returned spatially checked higher K and a positive iteration budget are required')
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as work:
        run(a,Path(work))


if __name__=='__main__':
    main()
