"""Continue the actual full90 L3 field in two measured peak bands while retaining every old physical direction."""
import argparse
import gc
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

import amplitude_L4_peak_band_basis_4f20805d as bands
import amplitude_actual_L2_L3_full90_fields_4f20805d as recovered
import amplitude_full90_L2_L3_global_surface_peaks_4f20805d as peaks
import amplitude_broad_L3_registered_rules_4f20805d as reading
import amplitude_real_L1_L2_distribution_4f20805d as received
import amplitude_real_L1_to_L2_three_anchors_4f20805d as previous
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=previous.require
G=radial.GATE


def resume(a,contract,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results/runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different previous L4 source')
    folder,_=spectra.fetch_members(a,a.resume,['L4_progress.json'],tmp)
    rec=json.loads((folder/'L4_progress.json').read_bytes())
    require(rec['contract']==contract,'Different previous source, knots or state')
    names=['L4_progress.json']
    if rec.get('field'):
        names.append(rec['field']['member'])
    if rec.get('complete'):
        names.append('full90_peak_band_L4_result.json')
    if 'states/fine_response.npz' in mf['outputs']:names.append('states/fine_response.npz')
    names.extend(name for name in ('L4_odd_to_256.json','L4_odd_to_512.json','full90_L3_L4_peak_pair.json') if name in mf['outputs'])
    folder,_=spectra.fetch_members(a,a.resume,names,tmp)
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/name,dest)


def update_field(a,rec,x,i,status):
    f=radial.digest(x)
    path=a.out/'states'/(f+'.npz')
    if not path.is_file():
        nested.write_x(path,x,rec['contract'],i)
    previous_field=rec.get('field',{}).get('member')
    rec.update(status=status,field=dict(member=str(path.relative_to(a.out)),x_sha256=f,npz_sha256=radial.sha(path),iteration=i))
    radial.save(a.out/'L4_progress.json',rec)
    if previous_field and previous_field!=rec['field']['member']:
        (a.out/previous_field).unlink(missing_ok=True)


def assess(solver,Dold,liftold,row,x,g,obs):
    r=previous.branches.qualify(solver.s,solver,row,x,g,obs)
    oldg=g[solver.s.parent_indices]
    p=Dold.T@oldg
    r.update(retained_L3_reference_projected_inf=float(np.max(abs(p))),retained_L3_reference_projected_l2=float(np.linalg.norm(p)),
             retained_L3_affine_lift_reactions_N=(liftold.T@oldg).tolist())
    return r


def relax(a,rec,model,solver,parent,row,y,source,q):
    _,_,_,_,_,liftold,Dold,_=parent.control(row['degree'],True)
    _,_,_,_,_,_,D,_=solver.control(row['degree'],True)
    if rec.get('field'):
        f=rec['field']
        require(radial.sha(a.out/f['member'])==f['npz_sha256'],'Changed resumable full90 state')
        x=nested.checked_x(a.out/f['member'],f['x_sha256'],rec['contract'])
        if rec['status'] in ('G3_assessed','evaluated'):
            return x
        start=f['iteration']
    else:
        x=y
        start=0
    if 'embedded_G3' not in rec:
        obs,g,_=q.evaluate(y)
        elem=assess(solver,Dold,liftold,row,y,g,obs)
        checks,_=previous.metrics.compare_metrics(source,obs)
        require(elem['retained_L3_reference_projected_inf']<=G and all(
            v['absolute_difference']<=1e-7*max(abs(v['coarse']),1e-12) for v in checks.values()),
            'The previous L3 equilibrium did not replay in its full retained space')
        p=D.T@g
        pold=Dold.T@g[model.parent_indices]
        total=float(p@p)
        retained=float(pold@pold)
        tol=128*np.finfo(float).eps*len(p)*max(1e-24,total,retained)
        def defect(s):
            return float(s.local_reference_audit['measured_whitening_identity_infinity_norm'])
        enew,eold=defect(model),defect(parent.s)
        lower=total/(1+enew)-retained/(1-eold)-tol
        upper=total/(1-enew)-retained/(1+eold)+tol
        require(upper>=0.,'New and retained residual norms contradict both measured natural metrics')
        rec.update(embedded_G3=elem,L3_replay_before_relaxation=checks,
            residual_on_added_feasible_subspace=dict(added_dimension=D.shape[1]-Dold.shape[1],
                complete_projected_l2=np.sqrt(total),retained_projected_l2=np.sqrt(retained),
                added_orthogonal_l2_estimate=np.sqrt(max(0.,total-retained)),
                added_orthogonal_l2_interval=[np.sqrt(max(0.,lower)),np.sqrt(upper)],
                resolved_from_zero=bool(lower>0),difference_of_squared_dual_norms=total-retained,
                measured_new_and_old_whitener_defects=[enew,eold],roundoff_scale=tol,metric='Same G3 natural inner product on the complete and its embedded retained fixed-amplitude tangent.'),
            G3_B_by_x=dict(q.distances),history=[])
        update_field(a,rec,x,start,'embedded')
    inv=None
    E,g=q.energy_gradient(x)
    for i in range(start,start+a.max_steps+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('L4 G3 iteration budget')
        m=radial.assess(model,solver,row,x,g)
        p=D.T@g
        p0=Dold.T@g[model.parent_indices]
        residual=max(m['projected_inf'],float(np.max(abs(p0))))
        require(m['constraint_pose_pass'] and model.strains(x)['registration_min_eigen_mm2']>0,
                'L4 full-amplitude iterate left the signed controls or pose')
        if not rec['history'] or rec['history'][-1]['iteration']!=i:
            rec['history'].append(dict(iteration=i,total_J=E/1000,full_projected_inf=m['projected_inf'],
                                       retained_L3_projected_inf=float(np.max(abs(p0)))))
        update_field(a,rec,x,i,'correcting_G3')
        if residual<=G/10 or (i==0 and residual<=G):
            break
        if i==start+a.max_steps:
            if residual>G:
                update_field(a,rec,x,i,'G3_step_budget')
                raise TimeoutError('Saved the true L4 iterate at the G3 step budget; resume continues from it')
            break
        if inv is None:
            base=cartesian_tangent(model,np.zeros(model.size))
            curr=cartesian_tangent(model,x)
            joint=model._reference+(curr+curr.T-base-base.T)*.5
            red=D.T@joint@D
            lam,V=eigh((red+red.T)/2)
            inv=(V/np.maximum(abs(lam),1e-4))@V.T
            rec['preconditioner_eigen_range_only']=[float(lam[0]),float(lam[-1])]
            del base,curr,joint,red,lam,V
        dz=-(inv@p)
        dx=D@dz
        downhill=float(p@dz)
        require(np.isfinite(downhill) and downhill<0,'No feasible source descent')
        for t in .5**np.arange(18):
            if time.monotonic()>=a.deadline:raise TimeoutError('L4 G3 line-search budget')
            z=x+t*dx
            Ez,gz=q.energy_gradient(z)
            if not np.isfinite(Ez):continue
            if Ez<E and Ez<=E+1e-4*t*downhill:break
            if abs(Ez-E)<=5e-12*max(1.,abs(E)):
                zfull=np.max(abs(D.T@gz))
                zold=np.max(abs(Dold.T@gz[model.parent_indices]))
                if max(zfull,zold)<residual:break
        else:
            rec['history'][-1]['stop']='source line search exhausted'
            break
        step=t*dz
        dp=D.T@gz-p
        sy=float(step@dp)
        if sy>1e-10*np.linalg.norm(step)*np.linalg.norm(dp):
            b=inv@dp
            inv+=(1+dp@b/sy)*np.outer(step,step)/sy-(np.outer(step,b)+np.outer(b,step))/sy
            inv=(inv+inv.T)/2
        rec['history'][-1]['accepted_step']=float(t)
        x,E,g=z,Ez,gz
    obs,g,_=q.evaluate(x)
    rec.update(G3=assess(solver,Dold,liftold,row,x,g,obs),G3_B_by_x={**rec['G3_B_by_x'],**q.distances})
    ready=rec['G3']['stationarity_pass'] and rec['G3']['retained_L3_reference_projected_inf']<=G
    update_field(a,rec,x,i,'G3_assessed' if ready else 'G3_unresolved')
    if not ready:
        raise RuntimeError('The actual L4 G3 line search ended above the original residual gate; the true field is retained')
    return x


def relative(lo,hi):
    d=abs(hi-lo)
    return dict(coarse=lo,fine=hi,absolute_difference=d,relative_to_abs_fine=d/abs(hi) if hi else None)



def signed(a,path,checksum):
    p=a.base/path
    require(radial.sha(p)==checksum,'Different frozen source '+path)
    return json.loads(p.read_bytes())


def all_pass(comparison):
    return all(v['passes_2pct'] for v in comparison.values())


def local_peaks(model,xs,rule,bands,nt):
    u=np.arange(nt)*2*np.pi/nt
    out=[{} for _ in xs]
    q0=rule.axes['shoulder'][0]
    parts=[np.array([0.]),model.grid.q[model.rings]]
    for lo,hi in bands:
        rows=np.r_[lo,q0[(q0>lo)&(q0<hi)],hi]
        parts.extend((rows,(rows[:-1]+rows[1:])/2))
    q=np.unique(np.concatenate(parts))
    stride=max(1,2048//nt)
    for side in (1,-1):
        for i in range(0,len(q),stride):
            qs=q[i:i+stride]
            for table,(values,_) in zip(out,peaks.sample(model,xs,'shoulder',qs,u,side),strict=True):
                peaks.update(table,values,side,'shoulder',qs,u,'original_ring_q0_and_peak_band_midpoints')
    return out


def combined(*tables):
    return {k:max((r[k] for r in tables),key=lambda x:x['value']).copy() for k in peaks.METRICS}


def target_odd(a,model,x,rule,initial,N,sig):
    path=a.out/f'L4_odd_to_{N}.json'
    u=np.arange(N)*2*np.pi/N
    previous_u=np.arange(N//2)*2*np.pi/(N//2)
    require(np.array_equal(u[::2],previous_u),'The target odd-angle sweep changed retained azimuths')
    odd=u[1::2]
    if path.is_file():
        part=json.loads(path.read_bytes())
        require(part['contract']==sig and part['field']==radial.digest(x) and part['target']==N,
                'Different partial L4 target peak read')
    else:
        part=dict(contract=sig,field=radial.digest(x),target=N,done=0,peaks={},complete=False,
                  odd_angle_sha256=radial.digest(odd))
    total=0
    stride=max(1,2048//len(odd))
    for side in (1,-1):
        for chart,(allq,_) in rule.axes.items():
            for i in range(0,len(allq),stride):
                total+=1
                if total<=part['done']:continue
                if time.monotonic()>=a.deadline:
                    radial.save(path,part)
                    raise TimeoutError('L4 target peak read saved before the next material tile')
                q=allq[i:i+stride]
                values,_=peaks.sample(model,[x],chart,q,odd,side)[0]
                peaks.update(part['peaks'],values,side,chart,q,odd,f'L4_new_odd_to_{N}')
                part['done']=total
                if total%16==0:radial.save(path,part)
    require(part['done']==total and total>0,'Incomplete L4 full-surface peak sweep')
    part.update(total=total,complete=True,combined=combined(initial,part['peaks']))
    radial.save(path,part)
    return part['combined']


def peak_pair(a,model,y,z,rule,parent_doc,parent_peaks,high,sig,r):
    old128=peaks.original(parent_doc)
    old256=parent_peaks['final_whole_G5_peak']['L3']
    new128=peaks.original(dict(G5=high))
    loc128=local_peaks(model,[y,z],rule,r['local_peak_read_bands'],128)
    loc256=local_peaks(model,[y,z],rule,r['local_peak_read_bands'],256)
    old_lo=combined(old128,loc128[0])
    old_hi=combined(old256,loc256[0])
    new_lo=combined(new128,loc128[1])
    new256=target_odd(a,model,z,rule,new128,256,sig)
    new_hi=combined(new256,loc256[1])
    angular=peaks.compare(new_lo,new_hi)
    old_extra=peaks.compare(old_lo,old_hi)
    used=256
    retained_local_used=256
    if not all_pass(angular):
        new512=target_odd(a,model,z,rule,new256,512,sig)
        loc512=local_peaks(model,[y,z],rule,r['local_peak_read_bands'],512)
        new_lo,new_hi=new_hi,combined(new512,loc512[1])
        angular=peaks.compare(new_lo,new_hi)
        # The old whole-domain 128 -> 256 peak axis was already accepted.
        # Only its newly expanded local material rows are compared at 512.
        old_lo,old_hi=old_hi,combined(old256,loc512[0])
        old_extra=peaks.compare(old_lo,old_hi)
        used=512
        retained_local_used=512
    elif not all_pass(old_extra):
        # Only the old field's additional local rows failed. Its already accepted
        # whole-domain sweep and the target field's accepted angular read are reused.
        old512=local_peaks(model,[y],rule,r['local_peak_read_bands'],512)[0]
        old_lo,old_hi=old_hi,combined(old256,old512)
        old_extra=peaks.compare(old_lo,old_hi)
        retained_local_used=512
    return dict(target_x_sha256=radial.digest(z),retained_embedded_x_sha256=radial.digest(y),
        target_angular_points=used,target_angular_adjacent=angular,
        retained_accepted_global_angular_points=256,retained_local_angular_points=retained_local_used,
        retained_new_local_rows_angular_adjacent=old_extra,
        peaks={'retained_L3':old_hi,'L4':new_hi},
        displacement_adjacent=peaks.compare(old_hi,new_hi),
        target_angular_pass=all_pass(angular),
        retained_expanded_local_angular_pass=all_pass(old_extra),
        reoptimized_old_states=0,old_accepted_whole_angular_sweep_recomputed=False,
        scope='Sampled full source G5 meridians, additional rows and row midpoints in both measured peak bands, q=0 and the original material ring. The old L3 whole-domain 128/256 peak receipt is reused; only its newly expanded local rows are read again.')


def run(a,tmp,r):
    require(r['stationarity_gate']==G and r['physical_relative_gate']==.02 and
            r['source_rules']==[list(t) for t in radial.RULES] and
            radial.sha(Path(bands.__file__))==r['peak_basis_sha256'] and
            radial.sha(Path(recovered.__file__))==r['parent_loader_sha256'],
            'Changed physical model, acceptance gate or verified field loader')
    parent_plan=signed(a,r['parent_pair_plan'],r['parent_pair_plan_sha256'])
    parent_peaks=signed(a,r['parent_peaks'],r['parent_peaks_sha256'])
    old,xs,rule5,docs,proof=recovered.states(a,parent_plan,tmp)
    source=docs[1]
    require(proof['common_source_contract']==r['parent_L3_contract'] and
            radial.digest(xs[1])==r['parent_L3_x_sha256'] and old.size==r['parent_coordinates'] and
            parent_peaks['actual_sources']==proof and
            all(all_pass(v) for v in parent_peaks['whole_G5_angular_adjacent'].values()),
            'Different actual L3 source field or previously accepted angular peak axis')
    model,basis=bands.build(old,r['target_source_bands'],r['maximum_source_knot_offset'])
    require(model.size==r['new_coordinates'],'Unexpected L4 physical dimension')
    y,transfer=previous.mer.embed(model,xs[1],90.)
    row=dict(degree=90.,target_mm=old.natural_C)
    rules=[radial.RadialRule(model._geom,*t) for t in radial.RULES]
    require(rules[1].meta==rule5.meta,'The target G5 source integration changed')
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in
        (bands,recovered,peaks,reading,reading.registration,previous,previous.mer,previous.deeper)}
    structural_basis={k:basis[k] for k in ('original_L3_coordinates','new_coordinates',
        'retained_meridional_columns','added_meridional_columns','added_physical_coordinates',
        'physical_parent_index_sha256','original_material_ring_q')}
    structural_basis['bands']=[{k:b[k] for k in ('target_q','actual_q','source_knot_indices')} for b in basis['bands']]
    structural_transfer={k:transfer[k] for k in ('source_x_sha256','embedded_x_sha256',
        'old_dimension','new_dimension','parent_index_sha256')}
    # Re-evaluate all numerical jet, adjoint and natural-rank gates on every runner.
    # Their permitted roundoff is not part of the immutable restoration identity.
    sig=nested.signature(dict(request=a.request_sha,script=radial.sha(Path(__file__)),operators=operators,
        actual_parent=source['field'],source_contract=source['source_contract'],axes=[v.meta for v in rules],
        basis=structural_basis,embedding=structural_transfer))
    resume(a,sig,tmp)
    progress=a.out/'L4_progress.json'
    if progress.is_file():
        rec=json.loads(progress.read_bytes())
        require(rec['contract']==sig,'Different L4 material, controls or source checkpoint')
        if rec.get('complete'):
            require(radial.sha(a.out/'full90_peak_band_L4_result.json')==rec['result_sha256'],
                    'Changed completed L4 result')
            return
    else:
        rec=dict(schema='q151-full90-L4-peak-band-progress-v1',contract=sig,history=[],status='verified_input',
            actual_L3_source=source['field'],parent_source_contract=source['source_contract'],
            embedding=transfer,peak_band_basis=basis,complete=False)
        radial.save(progress,rec)
    ancillary={radial.digest(y):y}
    q=reading.RegisteredG3(model,rules[0],not a.stream,ancillary)
    model._reference,rec['source_natural_metric']=previous.natural_reference(q,model,a.grid_dir,sig)
    idx=model.parent_indices
    old._reference=model._reference[np.ix_(idx,idx)].copy()
    opts=SimpleNamespace(maxiter=0,stationarity=G)
    parent,solver=radial.PathSolver(old,opts),radial.PathSolver(model,opts)
    rec['whole_gauged_natural_metric']=model.local_reference_audit
    rec['retained_L3_principal_submatrix_sha256']=radial.digest(old._reference)
    radial.save(progress,rec)
    z=relax(a,rec,model,solver,parent,row,y,source['G3'],q)
    del q
    gc.collect()
    obs,g,B5=reading.fine(a,model,rules[1],z,ancillary,sig)
    _,_,_,_,_,L,D,_=parent.control(90.,True)
    high=assess(solver,D,L,row,z,g,obs)
    comp=previous.compares(source['G5'],high,row)
    order=previous.compares(rec['G3'],high,row)
    face_source={}
    for key in ('quadrature_exterior_abs','quadrature_interior_abs'):
        t=relative(rec['G3'][key],high[key])
        t['passes_2pct']=bool(t['relative_to_abs_fine'] is not None and t['relative_to_abs_fine']<=.02)
        face_source[key]=t
    own_source_ok=all(v['stationarity_pass'] and v['constraint_pose_pass'] and v['min_area_ratio']>0 and
        v['retained_L3_reference_projected_inf']<=G and v['registration_min_eigen_mm2']>0
        for v in (rec['G3'],high))
    result=dict(schema='q151-H060-full90-actual-L3-to-L4-peak-bands-v1',complete=False,status='source_assessed',
        source_contract=sig,parent_source_contract=source['source_contract'],source_parent=source['field'],
        field=rec['field'],embedding=transfer,peak_band_basis=basis,
        natural_metric=rec['whole_gauged_natural_metric'],
        added_feasible_residual=rec['residual_on_added_feasible_subspace'],
        G3=rec['G3'],G5=high,G3_G5=order,L3_L4_G5=comp,
        source_and_retained_gradient_pass=bool(own_source_ok),
        source_quantity_adjacent_pass=bool(order['all_required_adjacent_2pct']),
        separate_physical_face_source_comparison=face_source,
        material_B_registration={key:dict(G3=rec['G3_B_by_x'].get(key),G5=value) for key,value in B5.items()},
        original_control_ring_q=model.grid.q[model.rings].tolist(),
        physical_coordinates=model.size,additional_coordinates=model.size-old.size,
        accepted_G3_steps=sum('accepted_step' in v for v in rec['history']),
        actual_deformed_source_spectrum_computed=False,full_local_minimum_claimed=False,
        scope='One actual H150 h0.6 full-amplitude alpha90 state, retaining all original L3 directions. Natural-metric positivity and a descent preconditioner are not a stability test at the deformed equilibrium. Each physical quantity retains its own source and displacement comparison.')
    radial.save(a.out/'full90_peak_band_L4_result.json',result)
    if not own_source_ok:
        result.update(complete=True,status='source_gradient_unresolved',adjacent_displacement_pass=False)
    else:
        detail=peak_pair(a,model,y,z,rules[1],source,parent_peaks,high,sig,r)
        radial.save(a.out/'full90_L3_L4_peak_pair.json',detail)
        result.update(complete=True,status='evaluated',sampled_peak_pair=dict(
            file='full90_L3_L4_peak_pair.json',sha256=radial.sha(a.out/'full90_L3_L4_peak_pair.json')),
            sampled_peak_displacement=detail['displacement_adjacent'],
            target_peak_angular_pass=detail['target_angular_pass'],
            retained_new_local_peak_angular_pass=detail['retained_expanded_local_angular_pass'],
            adjacent_displacement_pass=bool(order['all_required_adjacent_2pct'] and
                comp['all_required_adjacent_2pct'] and all(v['passes_2pct'] for v in face_source.values()) and
                all_pass(detail['displacement_adjacent']) and
                detail['target_angular_pass'] and detail['retained_expanded_local_angular_pass']))
    radial.save(a.out/'full90_peak_band_L4_result.json',result)
    rec.update(complete=True,status=result['status'],result_sha256=radial.sha(a.out/'full90_peak_band_L4_result.json'))
    radial.save(progress,rec)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','request'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--minutes',type=float,default=280.)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,
            'Different actual L3 parent request or invalid time budget')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,Path(tmp),json.loads(a.request.read_bytes()))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise
    finally:
        # This independent receipt-only figure neither changes the source solve nor resumes any physical field.
        try:
            fig=json.loads(a.request.read_bytes())['independent_signed_fold_figure']
            helper=a.base/fig['script']
            require(radial.sha(helper)==fig['script_sha256'],'Different signed fold plotting helper')
            subprocess.run([sys.executable,str(helper),'--base',str(a.base),'--plan',fig['plan'],
                '--plan-sha',fig['plan_sha256'],'--out',str(a.out/fig['output_subdir'])],check=True,timeout=120)
        except Exception as e:
            radial.save(a.out/'fold_figure_failure.json',dict(status='independent_plot_failed',
                exception=type(e).__name__,reason=str(e)[:600],physical_field_or_gate_changed=False))


if __name__=='__main__':
    main()
