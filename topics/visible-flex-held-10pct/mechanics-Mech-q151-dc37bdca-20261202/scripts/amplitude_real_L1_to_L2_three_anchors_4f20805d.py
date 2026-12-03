"""Extend three signed H060/L1 equilibria into their nested, location-selected L2 meridian space."""
import argparse
from copy import copy
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

import amplitude_branch_source_levels_4f20805d as branches
import amplitude_local_meridian_basis_4f20805d as mer
import amplitude_L1_to_L2_meridian_basis_4f20805d as deeper
import amplitude_local_meridian_anchors_4f20805d as previous
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_refine_4f20805d as metrics
from fold_source_checkpoint_4f20805d import grid_identity
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=mer.require
G=radial.GATE


def fields(a,tmp,plan,old):
    summary='local_summary.json'
    names=[summary]
    for spec in plan['cases']:
        names.extend([spec['small_result'],spec['trace']['name'],spec['field']['member']])
    folder,proof=spectra.fetch_members(a,plan['source'],names,tmp)
    manifest=json.loads((a.base/'results/runs'/proof['run']/('extension-'+proof['attempt']+'-'+proof['case'])/'run.json').read_bytes())
    require(proof['receipt_sha256']==plan['run_receipt_sha256'] and manifest['solver_step']=='success'
            and manifest['script_sha256']==plan['source_script_sha256'] and radial.sha(folder/summary)==plan['summary_sha256']
            and radial.sha(a.base/plan['prior_receipt'])==plan['prior_receipt_sha256']
            and all(radial.sha(a.cache/path)==v for path,v in plan['material'].items()),
            'Different signed L1 computation, material cache or accepted return')
    parent=json.loads((folder/summary).read_bytes())
    require(parent['contract']==plan['source_contract'] and parent['source_plan_sha256']==plan['parent_plan_sha256']
            and old.grid.q[old.rings].tolist()==plan['original_control_ring_q'],'Different L1 frame or control ring')
    cases=[]
    for spec in plan['cases']:
        case=spec['name']
        signed=parent['states'][case]
        row=dict(degree=spec['degree'],target_mm=spec['target_mm'])
        require(radial.sha(folder/spec['small_result'])==spec['small_sha256']==signed['sha256']
                and signed['corrected']==spec['field'] and signed['original_G3_G5'] and signed['both_reference_gradient_gates']
                and not signed['adjacent_displacement'] and radial.sha(folder/spec['trace']['name'])==spec['trace']['sha256'],
                'L1 measured section does not match the phase or amplitude input')
        doc=json.loads((folder/spec['small_result']).read_bytes())
        term=doc['field']
        require(doc['two_complete_space_gradient_gates'] and doc['G3_G5']['all_required_adjacent_2pct']
                and doc['field']==spec['field'] and term['contract']==plan['source_contract']
                and doc['embedding']['new_dimension']==old.size and doc['embedding']['signed_meridian_edges']==old.local_edges
                and doc['G5']['G5_sampled_peak_locations']==spec['source_peak_locations']
                and proof['members'][term['member']]==term['npz_sha256'],'L1 coordinate or localization is not authentic')
        x=nested.checked_x(folder/term['member'],term['x_sha256'],term['contract'])
        require(x.shape==(old.size,) and doc['G5']['pose_error']<1e-8 and abs(doc['G5']['S_mm'])<1e-8 and
                (row['target_mm'] is None or abs(doc['G5']['C_mm']-row['target_mm'])<1e-8),'Invalid L1 affine section')
        cases.append(dict(name=case,original=dict(coarse=doc['G3'],fine=doc['G5'],x_sha256=term['x_sha256']),
            x=x,row=row,source=dict(producer=plan['source'],receipt=proof['receipt_sha256'],field=term,
            document=spec['small_result'],sha256=spec['small_sha256'],trace=spec['trace'])))
    return cases


def restore(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different local solver')
    root,_=spectra.fetch_members(a,a.resume,['local_progress.json'],tmp)
    previous=json.loads((root/'local_progress.json').read_bytes())
    require(previous['contract']==contract,'Different local basis, material, integration or original parents')
    names=['local_progress.json']
    for key,record in previous['cases'].items():
        require(key in ('full90','well30','zero90'),'Unknown continuation')
        if 'field' in record:
            names.append(record['field']['member'])
        if record.get('trace_file'):
            names.append(record['trace_file']['name'])
        summary=key+'_local_result.json'
        if summary in mf['outputs']:
            names.append(summary)
    if 'local_summary.json' in mf['outputs']:
        names.append('local_summary.json')
    for n in ('states/fine_read.npz','fine_bank.json'):
        if n in mf['outputs']:
            names.append(n)
    root,_=spectra.fetch_members(a,a.resume,names,tmp)
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,dest)


def old_subspace(Dold,liftold,rowshell,row,x,g):
    p=Dold.T@g[rowshell.parent_indices]
    off,J=rowshell.projected_equator(np.deg2rad(row['degree']))
    C,S=off+J@x
    if row['target_mm'] is None and C<=1e-7:
        p[0]=min(0.,p[0])
    return dict(old_L1_reference_projected_inf=float(max(abs(p))),
        old_L1_affine_lift_reactions_N=(liftold.T@g[rowshell.parent_indices]).tolist())


def save_field(a,progress,case,x,i,contract,status):
    part=a.out/'states'/case['name']
    part.mkdir(parents=True,exist_ok=True)
    field=radial.digest(x)
    name=part/(field+'.npz')
    if not name.is_file():
        nested.write_x(name,x,contract,i)
    rec=progress['cases'][case['name']]
    prev=rec.get('field',{}).get('member')
    rec.update(status=status,field=dict(member=str(name.relative_to(a.out)),x_sha256=field,
               npz_sha256=radial.sha(name),iteration=i,contract=contract))
    radial.save(a.out/'local_progress.json',progress)
    # Keep the initial proof and latest resumable field. Old iterates are reproducible.
    if prev and prev!=rec['field']['member']:
        (a.out/prev).unlink(missing_ok=True)


def assess(shell,solver,Dold,liftold,row,x,g,obs):
    r=branches.qualify(shell,solver,row,x,g,obs)
    r.update(old_subspace(Dold,liftold,shell,row,x,g))
    return r


def local_relax(a,case,oldsolver,solver,q,progress,native_at_zero,contract):
    row=case['row']
    rec=progress['cases'][case['name']]
    fixed=row['target_mm'] is not None
    _,_,_,_,_,liftold,Dold,_=oldsolver.control(row['degree'],fixed)
    off,A,_,_,_,_,D,_=solver.control(row['degree'],fixed)
    shell=solver.s
    y,transfer=mer.embed(shell,case['x'],row['degree'])
    if 'field' in rec:
        f=rec['field']
        require(radial.sha(a.out/f['member'])==f['npz_sha256'] and f['contract']==contract,'Different local field')
        x=nested.checked_x(a.out/f['member'],f['x_sha256'],contract)
        if rec['status']=='G3_assessed':
            return x
        first=f['iteration']
    else:
        x=y
        first=0
    if 'embedding' not in rec:
        obs,g,_=q.evaluate(y)
        oldcheck=old_subspace(Dold,liftold,shell,row,y,g)
        cmp,_=metrics.compare_metrics(case['original']['coarse'],obs)
        require(oldcheck['old_L1_reference_projected_inf']<=G and
                all(v['absolute_difference']<=1e-7*max(abs(v['coarse']),1e-12) for v in cmp.values()),
                'L1 source equilibrium did not reproduce on its complete old displacement space')
        rec.update(embedding=transfer,old_L1_G3_replay=cmp,
                   embedded_G3=assess(shell,solver,Dold,liftold,row,y,g,obs),history=[])
        save_field(a,progress,case,x,first,contract,'initial')
    inv=None
    E,g=q.energy_gradient(x)
    for i in range(first,first+a.max_steps+1):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget at a signed G3 iterate')
        m=radial.assess(shell,solver,row,x,g)
        sub=old_subspace(Dold,liftold,shell,row,x,g)
        require(m['constraint_pose_pass'] and shell.strains(x)['registration_min_eigen_mm2']>0,'Invalid material control or pose')
        history=rec['history']
        if not history or history[-1]['iteration']!=i:
            history.append(dict(iteration=i,energy_J=E/1000,source_metric_projected_inf=m['projected_inf'],**sub))
        save_field(a,progress,case,x,i,contract,'correcting_G3')
        resid=max(m['projected_inf'],sub['old_L1_reference_projected_inf'])
        if resid<=G/10 or i==first+a.max_steps:
            break
        p=D.T@g
        if inv is None:
            # Local trial functions may be unresolved on the compact native quadrature.
            # Use the accurate complete source reference and only the native *change*
            # of the physical tangent as preconditioner. The physical residual is always the true source gradient.
            curr=cartesian_tangent(shell,x)
            P=shell._reference+(curr+curr.T)/2-native_at_zero
            reduced=D.T@P@D
            lam,V=eigh((reduced+reduced.T)/2)
            inv=(V/np.maximum(abs(lam),1e-4))@V.T
            rec['preconditioner_eigen_range_only']=[float(lam[0]),float(lam[-1])]
            del curr,P,reduced,lam,V
        dz=-inv@p
        if m['active_C_nonnegative'] and dz[0]<0:
            dz-=inv[:,0]*(dz[0]/inv[0,0])
        dx=D@dz
        slope=p@dz
        require(slope<0 and np.isfinite(slope),'No feasible descent from local preconditioner')
        dC=float(A[0]@dx)
        cap=min(1.,max(0.,float(off[0]+A[0]@x))/-dC) if not fixed and dC<0 else 1.
        accepted=False
        for t in cap*.5**np.arange(18):
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Time budget during local line search')
            z=x+t*dx
            Ez,gz=q.energy_gradient(z)
            if not np.isfinite(Ez):
                continue
            if Ez<E and Ez<=E+1e-4*t*slope:
                accepted=True
            elif abs(Ez-E)<=5e-12*max(1.,abs(E)):
                trial=radial.assess(shell,solver,row,z,gz)
                o=old_subspace(Dold,liftold,shell,row,z,gz)
                accepted=max(trial['projected_inf'],o['old_L1_reference_projected_inf'])<resid
            if accepted:
                break
        if not accepted:
            history[-1]['stop']='source line search exhausted'
            break
        step=t*dz
        dp=D.T@gz-p
        sy=step@dp
        if sy>1e-10*np.linalg.norm(step)*np.linalg.norm(dp):
            v=inv@dp
            inv+=(1+dp@v/sy)*np.outer(step,step)/sy-(np.outer(step,v)+np.outer(v,step))/sy
            inv=(inv+inv.T)/2
        history[-1]['accepted_step']=float(t)
        x,E,g=z,Ez,gz
    obs,g,_=q.evaluate(x)
    rec['G3']=assess(shell,solver,Dold,liftold,row,x,g,obs)
    save_field(a,progress,case,x,i,contract,'G3_assessed')
    return x


fine_read=previous.fine_read
compares=previous.compares
natural_reference=previous.natural_reference


def run(a,tmp,plan):
    original=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    original._geom=radial.Q151Geometry.from_cache(a.cache)
    old=mer.build(original,plan['parent_knots'])
    model,basis_audit=deeper.build(old,np.asarray(plan['target_extra_positive_q']))
    rules=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    cases=fields(a,tmp,plan,old)
    sig=nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),basis=radial.sha(Path(mer.__file__)),
        primary_helper=radial.sha(Path(previous.__file__)),basis_helper=radial.sha(Path(deeper.__file__)),
        grid=grid_identity(old),rules=[v.meta for v in rules],edges=model.local_edges,refined_basis=basis_audit))
    restore(a,tmp,sig)
    fp=a.out/'local_progress.json'
    if fp.is_file():
        progress=json.loads(fp.read_bytes())
        require(progress['contract']==sig,'Different local parent contract')
        if progress.get('complete'):
            return
    else:
        progress=dict(schema='q151-H060-three-real-local-parents-to-L2-v1',contract=sig,
            source_plan_sha256=a.plan_sha,global_K=57,M=5,original_48x128_ring_q=old.grid.q[old.rings].tolist(),
            old_dimension=old.size,new_dimension=model.size,compact_cubic_functions=len(model.local_functions),
            signed_meridian_knots=model.local_edges,hierarchical_basis=basis_audit,complete=False,cases={c['name']:dict(source=c['source']) for c in cases})
        radial.save(fp,progress)
    coarse=radial.SplitQuadrature(model,rules[0],not a.stream)
    model._reference,progress['source_natural_metric']=natural_reference(coarse,model,a.grid_dir,sig)
    # Parent directions are literal columns. Its physical natural G3 metric
    # is the principal submatrix of the already computed L2 full-domain matrix.
    idx=model.parent_indices
    old._reference=model._reference[np.ix_(idx,idx)].copy()
    progress['L1_reference_from_actual_L2_principal_submatrix']=dict(parent_dimension=old.size,
        parent_metric_sha256=radial.digest(old._reference),full_metric_sha256=progress['source_natural_metric']['physical_matrix_sha256'])
    opts=SimpleNamespace(maxiter=0,stationarity=G)
    oldsolver=radial.PathSolver(old,opts)
    solver=radial.PathSolver(model,opts)
    progress['reference_conditioning']=model.local_reference_audit
    native_at_zero=cartesian_tangent(model,np.zeros(model.size))
    native_at_zero=(native_at_zero+native_at_zero.T)/2
    xs=[]
    for case in cases:
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget before a further source equilibrium')
        xs.append(local_relax(a,case,oldsolver,solver,coarse,progress,native_at_zero,sig))
    del coarse,native_at_zero
    gc.collect()
    obs=fine_read(a,rules,model,cases,xs,sig)
    summaries={}
    for case,x,(new,g) in zip(cases,xs,obs):
        row=case['row']
        rec=progress['cases'][case['name']]
        _,_,_,_,_,L,D,_=oldsolver.control(row['degree'],row['target_mm'] is not None)
        high=assess(model,solver,D,L,row,x,g,new)
        rec['G5']=high
        rec['G3_G5']=compares(rec['G3'],high,row)
        rec['L1_to_L2_G5']=compares(case['original']['fine'],high,row)
        rec['two_complete_space_gradient_gates']=all(v['stationarity_pass'] and v['constraint_pose_pass'] and
            v['min_area_ratio']>0 and v['registration_min_eigen_mm2']>0 and v['old_L1_reference_projected_inf']<=G
            for v in (rec['G3'],high))
        trace={}
        for label,s,z in (('L1',old,case['x']),('new',model,x)):
            trace[label]=[v for nt in (128,256) for v in mer.physical_trace(s,z,nt)]
        detail=a.out/(case['name']+'_equator_material_ring_traces.json')
        radial.save(detail,trace)
        rec['trace_file']=dict(name=detail.name,sha256=radial.sha(detail))
        def combined(parent,nodal):
            data=parent.copy()
            for k,key in (('mid','quadrature_mid_abs'),('exterior','quadrature_exterior_abs'),('interior','quadrature_interior_abs')):
                data[key]=max(data[key],*[v['peaks'][k]['value'] for v in nodal])
            return data
        rec['G5_plus_sampled_traces_L1_to_L2']=compares(combined(case['original']['fine'],trace['L1']),
                                                           combined(high,trace['new']),row)
        rec['traces_are_a_sampled_supplement']=True
        small={k:v for k,v in rec.items() if k not in ('history','source','old_L1_G3_replay','embedded_G3')}
        small.update(source=case['source'],checked_G3_correction_steps=len(rec['history'])-1,
                     source_local_contract=sig)
        out=a.out/(case['name']+'_local_result.json')
        radial.save(out,small)
        summaries[case['name']]=dict(source_x_sha256=case['original']['x_sha256'],corrected=rec['field'],
            small_result=out.name,sha256=radial.sha(out),original_G3_G5=rec['G3_G5']['all_required_adjacent_2pct'],
            adjacent_displacement=rec['L1_to_L2_G5']['all_required_adjacent_2pct'],
            adjacent_with_equator_and_ring=rec['G5_plus_sampled_traces_L1_to_L2']['all_required_adjacent_2pct'],
            both_reference_gradient_gates=rec['two_complete_space_gradient_gates'])
    radial.save(a.out/'local_summary.json',dict(contract=sig,source_plan_sha256=a.plan_sha,states=summaries,
        physical_case_or_path_converged=False))
    progress.update(complete=True,status='evaluated',physical_case_or_path_convergence_verified=False,
        scope='Three signed H150/.6 L1 equilibria continued to the explicit nested L2 meridian space. The G5 domain peaks, sampled equator/ring traces, and both physical faces are retained. The thin fold and other cases use different evidence.')
    radial.save(fp,progress)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--minutes',type=float,default=255.)
    p.add_argument('--max-steps',type=int,default=55)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    require(a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Invalid local step budget')
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha,'Different L1 parents, selected physical peaks or Boehm refinement')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60.
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as d:
            run(a,Path(d),json.loads(a.plan.read_bytes()))
    except TimeoutError as e:
        radial.save(a.out/'time_budget.json',dict(reason=str(e),global_solution_complete=False))
    except Exception as e:
        radial.save(a.out/'local_failure.json',dict(exception=type(e).__name__,message=str(e)))
        raise


if __name__=='__main__':
    main()
