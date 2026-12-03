"""Relax only the true H060 full90 L2 equilibrium in a nested broad-shoulder trial space."""
import argparse
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

import amplitude_broad_L3_basis_4f20805d as broad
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
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different previous L3 source')
    folder,_=spectra.fetch_members(a,a.resume,['L3_progress.json'],tmp)
    rec=json.loads((folder/'L3_progress.json').read_bytes())
    require(rec['contract']==contract,'Different previous source, knots or state')
    names=['L3_progress.json']
    if rec.get('field'):
        names.append(rec['field']['member'])
    if rec.get('complete'):
        names.append('full90_broad_L3_result.json')
    if 'states/fine_response.npz' in mf['outputs']:names.append('states/fine_response.npz')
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
    radial.save(a.out/'L3_progress.json',rec)
    if previous_field and previous_field!=rec['field']['member']:
        (a.out/previous_field).unlink(missing_ok=True)


def assess(solver,Dold,liftold,row,x,g,obs):
    r=previous.branches.qualify(solver.s,solver,row,x,g,obs)
    oldg=g[solver.s.parent_indices]
    p=Dold.T@oldg
    r.update(old_L2_reference_projected_inf=float(np.max(abs(p))),old_L2_reference_projected_l2=float(np.linalg.norm(p)),
             old_L2_affine_lift_reactions_N=(liftold.T@oldg).tolist())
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
        require(elem['old_L2_reference_projected_inf']<=G and all(
            v['absolute_difference']<=1e-7*max(abs(v['coarse']),1e-12) for v in checks.values()),
            'The previous L2 equilibrium did not replay in its full retained space')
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
        rec.update(embedded_G3=elem,L2_replay_before_relaxation=checks,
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
        if time.monotonic()>=a.deadline:raise TimeoutError('L3 G3 iteration budget')
        m=radial.assess(model,solver,row,x,g)
        p=D.T@g
        p0=Dold.T@g[model.parent_indices]
        residual=max(m['projected_inf'],float(np.max(abs(p0))))
        require(m['constraint_pose_pass'] and model.strains(x)['registration_min_eigen_mm2']>0,
                'L3 full-amplitude iterate left the signed controls or pose')
        if not rec['history'] or rec['history'][-1]['iteration']!=i:
            rec['history'].append(dict(iteration=i,total_J=E/1000,full_projected_inf=m['projected_inf'],
                                       old_L2_projected_inf=float(np.max(abs(p0)))))
        update_field(a,rec,x,i,'correcting_G3')
        if residual<=G/10 or (i==0 and residual<=G) or i==start+a.max_steps:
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
            if time.monotonic()>=a.deadline:raise TimeoutError('L3 G3 line-search budget')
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
    update_field(a,rec,x,i,'G3_assessed')
    return x


def relative(lo,hi):
    d=abs(hi-lo)
    return dict(coarse=lo,fine=hi,absolute_difference=d,relative_to_abs_fine=d/abs(hi) if hi else None)


def run(a,tmp,r):
    pp=a.base/r['L1_L2_diagnostic_plan']
    require(radial.sha(pp)==r['L1_L2_diagnostic_plan_sha256'] and
            radial.sha(a.base/r['L1_L2_distribution_receipt'])==r['L1_L2_distribution_receipt_sha256'],
            'Different actual support measurements')
    old,allcases,oldbasis,proof=received.fields(a,json.loads(pp.read_bytes()),tmp)
    cases={c['name']:c for c in allcases}
    source=cases['full90']
    zero=cases['zero90']
    model,basis=broad.build(old,np.asarray(r['target_source_q']))
    parent_path=a.base/r['full_L2_result_path']
    require(radial.sha(parent_path)==r['full_L2_result_sha256'],'Different original L2 full90 receipt')
    parent_doc=json.loads(parent_path.read_bytes())
    require(parent_doc['field']==source['source_L2'] and
            parent_doc['G3_G5']['all_required_adjacent_2pct'] and parent_doc['G3']['stationarity_pass'],
            'Original L2 result is not the signed G3 parent')
    row=dict(degree=90.,target_mm=old.natural_C)
    y,transfer=previous.mer.embed(model,source['x2'],90.)
    require(radial.digest(source['x2'])==r['full_L2_x_sha256'] and zero['parent_x']==r['zero_L1_x_sha256'] and
            zero['new_x']==r['zero_L2_x_sha256'],'Different signed actual full or read-only zero fields')
    def embed(z):
        v=np.zeros(model.size)
        v[model.parent_indices]=z
        return v
    a1,a2=embed(zero['x1']),embed(zero['x2'])
    ancillary={radial.digest(z):z for z in (y,a1,a2)}
    original_sha={'full_L2':source['new_x'],'zero_L1':zero['parent_x'],'zero_L2':zero['new_x']}
    names={'full_L2':radial.digest(y),'zero_L1':radial.digest(a1),'zero_L2':radial.digest(a2)}
    off,rows=model.projected_equator(np.pi/2)
    for label,z in [('full_L2',y),('zero_L1',a1),('zero_L2',a2)]:
        want=row['target_mm'] if label=='full_L2' else 0.
        require(max(abs(off+rows@z-[want,0.]))<1.e-8 and max(abs(model.gauge@z))<1.e-8,
                'Transferred field violates its own signed material control')
    rules=[radial.RadialRule(model._geom,*t) for t in radial.RULES]
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in
               (broad,reading,reading.registration,received,previous,previous.mer,previous.deeper)}
    sig=nested.signature(dict(request=a.request_sha,script=radial.sha(Path(__file__)),operators=operators,
                              actual_parent=source['source_L2'],axes=[t.meta for t in rules],basis=basis,
                              original_physical_fields=original_sha,embedded=names))
    resume(a,sig,tmp)
    progress=a.out/'L3_progress.json'
    if progress.is_file():
        rec=json.loads(progress.read_bytes())
        require(rec['contract']==sig,'Different L3 local checkpoint')
        if rec.get('complete'):
            require(radial.sha(a.out/'full90_broad_L3_result.json')==rec['result_sha256'],'Changed completed L3 result')
            return
    else:
        rec=dict(schema='q151-full90-broad-shoulder-progress-v1',contract=sig,history=[],status='verified_input',
            full_L2_source=source['source_L2'],B_only_old_sources={'L1':zero['source_L1'],'L2':zero['source_L2']},
            embedding=transfer,broad_basis=basis,all_new_jet_audit=broad.audit_new_jets(model),complete=False)
        radial.save(progress,rec)
    q=reading.RegisteredG3(model,rules[0],not a.stream,ancillary)
    model._reference,rec['source_natural_metric']=previous.natural_reference(q,model,a.grid_dir,sig)
    idx=model.parent_indices
    old._reference=model._reference[np.ix_(idx,idx)].copy()
    opts=SimpleNamespace(maxiter=0,stationarity=G)
    parent,solver=radial.PathSolver(old,opts),radial.PathSolver(model,opts)
    rec['whole_gauged_natural_metric']=model.local_reference_audit
    radial.save(progress,rec)
    z=relax(a,rec,model,solver,parent,row,y,parent_doc['G3'],q)
    del q
    gc.collect()
    obs,g,B5=reading.fine(a,model,rules[1],z,ancillary,sig)
    _,_,_,_,_,L,D,_=parent.control(90.,True)
    high=assess(solver,D,L,row,z,g,obs)
    comp=previous.compares(source['new_record'],high,row)
    order=previous.compares(rec['G3'],high,row)
    own_source_ok=all(t['stationarity_pass'] and t['constraint_pose_pass'] and t['min_area_ratio']>0
                      and t['old_L2_reference_projected_inf']<=G and t['registration_min_eigen_mm2']>0 for t in (rec['G3'],high))
    traces=[v for n in (128,256) for v in previous.mer.physical_trace(model,z,n)]
    def traced(parent,hit):
        v=parent.copy()
        for metric,key in [('mid','quadrature_mid_abs'),('exterior','quadrature_exterior_abs'),('interior','quadrature_interior_abs')]:
            v[key]=max(v[key],*[t['peaks'][metric]['value'] for t in hit])
        return v
    oldtrace=json.loads((a.base/r['full_L2_trace_path']).read_bytes())
    require(radial.sha(a.base/r['full_L2_trace_path'])==r['full_L2_trace_sha256'],'Different prior L2 equator or original ring traces')
    trcomp=previous.compares(traced(source['new_record'],oldtrace['new']),traced(high,traces),row)
    names['full_L3']=radial.digest(z)
    out_B={name:dict(original_x_sha256=original_sha.get(name,radial.digest(z)),embedded_x_sha256=key,
        G3=rec['G3_B_by_x'][key],G5=B5[key],G3_G5=relative(rec['G3_B_by_x'][key]['B_registered_rms_mm'],
                                            B5[key]['B_registered_rms_mm'])) for name,key in names.items()}
    Bpairs={k:relative(out_B[lo]['G5']['B_registered_rms_mm'],out_B[hi]['G5']['B_registered_rms_mm'])
            for k,lo,hi in [('zero_L1_to_L2','zero_L1','zero_L2'),('full_L2_to_L3','full_L2','full_L3')]}
    result=dict(schema='q151-H060-full90-L2-to-broad-L3-source-v1',complete=True,source_contract=sig,
        status='evaluated',source_parent=source['source_L2'],field=rec['field'],embedding=transfer,
        new_normalized_natural_metric=rec['whole_gauged_natural_metric'],new_trial_directions=rec['residual_on_added_feasible_subspace'],
        G3=rec['G3'],G5=high,G3_G5=order,L2_L3_G5=comp,L2_L3_G5_plus_q0_and_ring=trcomp,real_q0_and_ring_traces=traces,
        material_B_registration=out_B,material_B_neighbor_comparisons=Bpairs,
        whole_source_and_retained_gradient_pass=bool(own_source_ok),
        adjacent_displacement_required_pass=bool(own_source_ok and order['all_required_adjacent_2pct'] and comp['all_required_adjacent_2pct']),
        source_ring_q=model.grid.q[model.rings].tolist(),source_K=57,base_M=5,physical_size=model.size,
        adjacent_with_traces_pass=bool(own_source_ok and order['all_required_adjacent_2pct'] and
                                       trcomp['all_required_adjacent_2pct']),
        requested_equilibrium_cases=1,accepted_G3_correction_steps=sum('accepted_step' in t for t in rec['history']),
        zero_fields_read_only=True,
        scope='Only the actual full-amplitude 90-degree H150/.6 L2 state is relaxed. The two signed zero equilibria are read on the existing source traversals for their proper-Kabsch distance to B.')
    radial.save(a.out/'full90_broad_L3_result.json',result)
    rec.update(complete=True,status='evaluated',result_sha256=radial.sha(a.out/'full90_broad_L3_result.json'))
    radial.save(progress,rec)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','request'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--minutes',type=float,default=255.)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,
            'Different actual L2 parent or invalid budget')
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


if __name__=='__main__':
    main()
