"""Continue the three genuine H060 K57 anchors in one compactly enriched free meridian space."""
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
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_refine_4f20805d as metrics
from fold_source_checkpoint_4f20805d import grid_identity
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=mer.require
G=radial.GATE


def fields(a,tmp,plan,old,rules):
    folder,proof=spectra.fetch_members(a,plan['locator'],['meridian_hotspots.json'],tmp)
    require(proof['members']['meridian_hotspots.json']==plan['locator_document_sha256'],'Unexpected source locator')
    loc=json.loads((folder/'meridian_hotspots.json').read_bytes())
    require(loc['blocks']==556 and loc['artifact_only_panel_bank']['sha256']==plan['locator_panel_sha256'] and
        loc['radial_rule']==rules[1].meta and loc['original_ring_q']==old.grid.q[old.rings].tolist(),
        'Location evidence differs from the proposed source space')
    group=[]
    for spec in plan['cases']:
        case=spec['name']
        signed=spec['57']
        member='states/K57_corrected.npz'
        source,proof=spectra.fetch_members(a,signed['producer'],[signed['document'],member],tmp)
        require(proof['receipt_sha256']==signed['receipt_sha256'] and proof['members']=={
                signed['document']:signed['document_sha256'],member:signed['npz_sha256']},'Incorrect K57 member')
        doc=json.loads((source/signed['document']).read_bytes())
        if case=='full90':
            base=doc['inputs']
            level=doc['level']
            h,alpha,C,mat=base['h_mm'],base['alpha'],base['source']['fixed_target_C_mm'],base['inputs']
        else:
            base=doc['original_inputs']
            level=doc['levels'][-1]
            h,alpha,C,mat=base['h_mm'],base['alpha_deg'],base['C_target_mm'],base['source_inputs']
        require(doc['complete'] and level['K']==57 and level['M']==5 and level['radial_pass'] and
                metrics.material_gates(level) and h==old.h==.6 and C==spec['target_mm'] and alpha==spec['degree']
                and mat==radial.provenance(a.cache,())['input_sha256'] and base['rules']==[r.meta for r in rules]
                and base['ring_q']==loc['original_ring_q'] and level['x_sha256']==signed['x_sha256'],
                'Saved space, controls, wall, material or G3/G5 equilibrium differ')
        g=next(r for r in loc['cases'] if r['name']==case)
        mid=next(t for t in g['G5_locations'] if t['level']=='K57' and t['measure']=='maximum_mid_abs')
        require(mid['location']['chart']=='shoulder' and mid['location']['panel']==0,'Different observed strain band')
        x=nested.checked_x(source/member,signed['x_sha256'],level['contract_sha256'])
        group.append(dict(name=case,original=level,x=x,row=dict(degree=alpha,target_mm=C),source=proof))
    return group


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


def natural_reference(q,shell,scratch,signature):
    cache=scratch/(signature+'-source-natural.npz')
    if cache.exists():
        with np.load(cache,allow_pickle=False) as f:
            require(str(f['contract'])==signature,'Different reference cache')
            return f['H'].copy(),json.loads(str(f['audit']))
    start=time.monotonic()
    H=np.zeros((shell.size,shell.size))
    x=np.zeros(shell.size)
    z=np.sin(.63*np.arange(1,shell.size+1))
    z/=np.linalg.norm(z)
    worst=0.
    blocks=0
    for block,_,_ in q.blocks():
        h=cartesian_tangent(block,x)
        direct=block.hessian_action(x)(z)
        err=np.linalg.norm(h@z-direct)/max(1.,np.linalg.norm(direct))
        require(np.isfinite(err) and err<=2e-8,'Natural source block differs from its analytic physical HVP')
        worst=max(worst,float(err))
        H+=h
        blocks+=1
    skew=float(np.linalg.norm(H-H.T)/np.linalg.norm(H))
    require(blocks==328 and skew<=1e-7,'Incomplete or asymmetric source reference metric')
    H=(H+H.T)/2
    r=dict(source_blocks=blocks,skew=skew,maximum_native_HVP_relative=worst,wall_seconds=time.monotonic()-start,
        physical_matrix_sha256=radial.digest(H),used_as_metric_only=True)
    with cache.with_suffix('.tmp').open('wb') as f:
        np.savez_compressed(f,H=H,contract=signature,audit=json.dumps(r))
    cache.with_suffix('.tmp').replace(cache)
    return H,r


def old_subspace(Dold,liftold,rowshell,row,x,g):
    p=Dold.T@g[rowshell.parent_indices]
    off,J=rowshell.projected_equator(np.deg2rad(row['degree']))
    C,S=off+J@x
    if row['target_mm'] is None and C<=1e-7:
        p[0]=min(0.,p[0])
    return dict(old_K57_reference_projected_inf=float(max(abs(p))),
        old_K57_affine_lift_reactions_N=(liftold.T@g[rowshell.parent_indices]).tolist())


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
        require(oldcheck['old_K57_reference_projected_inf']<=G and
                all(v['absolute_difference']<=1e-7*max(abs(v['coarse']),1e-12) for v in cmp.values()),
                'K57 source equilibrium did not reproduce on its complete old displacement space')
        rec.update(embedding=transfer,old_K57_G3_replay=cmp,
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
        resid=max(m['projected_inf'],sub['old_K57_reference_projected_inf'])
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
                accepted=max(trial['projected_inf'],o['old_K57_reference_projected_inf'])<resid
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


def checkpoint(path,**data):
    p=path.with_suffix('.tmp')
    with p.open('wb') as f:
        np.savez_compressed(f,**data)
    p.replace(path)


def fine_read(a,rules,model,cases,xs,sig):
    from amplitude_radial_profile_4f20805d import RemainingRule
    rule=rules[1]
    fp=a.out/'states'/'fine_read.npz'
    state_sig=nested.signature(dict(source=sig,fields=[radial.digest(x) for x in xs]))
    totals=np.zeros((len(xs),2))
    peaks=np.zeros((len(xs),3))
    where=np.zeros((len(xs),3,4))
    area=np.full(len(xs),np.inf)
    gradients=np.zeros((len(xs),model.size))
    done=0
    if fp.is_file():
        with np.load(fp,allow_pickle=False) as z:
            require(str(z['contract'])==state_sig,'Different G5 fields')
            done=int(z['completed'])
            for k,v in (('totals',totals),('peaks',peaks),('where',where),('area',area),('gradients',gradients)):
                require(z[k].shape==v.shape and np.isfinite(z[k]).all(),'Corrupt G5 accumulator')
                v[:]=z[k]
    require(0<=done<=556,'Invalid G5 checkpoint coverage')
    for block,j0,sign in radial.SplitQuadrature(model,RemainingRule(rule,done),False).blocks():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget before a further independent source block')
        for i,x in enumerate(xs):
            base=copy(block)
            y=block.jets(x)
            base.jets=lambda _,jets=y:jets
            _,g=base.energy_gradient(x)
            gradients[i]+=g
            _,jac,e,k=base.forms_at(y)
            ref=base.s
            totals[i]+=[ref.invariant(e,base.Cm)[0].sum()/1000,ref.invariant(k,base.Cb)[0].sum()/1000]
            area[i]=min(area[i],float(np.min(jac/j0)))
            for im,v in enumerate((e,e-sign*base.h*k/2,e+sign*base.h*k/2)):
                aa,b,c=v
                mid=.5*(ref.ai[0]*aa+2*ref.ai[1]*b+ref.ai[2]*c)
                rad=np.sqrt(np.maximum(0.,mid**2-ref.detai*(aa*c-b*b)))
                field=abs(mid)+rad
                row,col=np.unravel_index(np.argmax(field),field.shape)
                if field[row,col]>peaks[i,im]:
                    peaks[i,im]=field[row,col]
                    where[i,im]=[int(block.grid.dq[0]<0),block.grid.side[row],block.grid.q[row],block.grid.u[col]]
        done+=1
        if done%24==0 or done==556:
            checkpoint(fp,contract=state_sig,completed=done,totals=totals,peaks=peaks,where=where,area=area,gradients=gradients)
            radial.save(a.out/'fine_bank.json',dict(completed=done,total=556,sha256=radial.sha(fp),contract=state_sig))
    require(done==556,'Incomplete G5 coverage')
    def locations(w):
        return {k:dict(chart='shoulder' if r[0] else 'cap',side=int(r[1]),source_q=float(r[2]),
                       azimuth_deg=float(np.rad2deg(r[3]))) for k,r in zip(metrics.METRICS[3:],w)}
    return [(dict(membrane_J=t[0],bending_J=t[1],total_J=t.sum(),min_area_ratio=j,G5_sampled_peak_locations=locations(w),
                  **dict(zip(metrics.METRICS[3:],v))),g) for t,v,w,j,g in zip(totals,peaks,where,area,gradients)]


def compares(lo,hi,row):
    out,_=metrics.compare_metrics(lo,hi)
    vals=dict(maximum_surface_abs=(max(lo['quadrature_exterior_abs'],lo['quadrature_interior_abs']),
                                   max(hi['quadrature_exterior_abs'],hi['quadrature_interior_abs'])))
    relevant=('C_mm','torque_Nm','S_constraint_reaction_N') if row['target_mm'] is None else ('C_reaction_N',)
    for key in relevant:
        vals[key]=lo[key],hi[key]
    for k,(a,b) in vals.items():
        r=abs(a-b)/abs(b) if b else None
        out[k]=dict(coarse=a,fine=b,absolute_difference=abs(a-b),relative_to_abs_fine=r,
                    passes_fine_2pct=None if r is None else bool(r<=.02))
    keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','maximum_surface_abs',*relevant)
    return dict(values=out,all_required_adjacent_2pct=all(bool(out[k]['passes_fine_2pct']) for k in keys))


def run(a,tmp,plan):
    old=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    old._geom=radial.Q151Geometry.from_cache(a.cache)
    model=mer.build(old,plan['positive_source_shoulder_knots'])
    rules=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    cases=fields(a,tmp,plan,old,rules)
    sig=nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),basis=radial.sha(Path(mer.__file__)),
        grid=grid_identity(old),rules=[v.meta for v in rules],edges=model.local_edges))
    restore(a,tmp,sig)
    fp=a.out/'local_progress.json'
    if fp.is_file():
        progress=json.loads(fp.read_bytes())
        require(progress['contract']==sig,'Different local parent contract')
        if progress.get('complete'):
            return
    else:
        progress=dict(schema='q151-H060-three-anchors-local-meridian-continuation-v1',contract=sig,
            source_plan_sha256=a.plan_sha,global_K=57,M=5,original_48x128_ring_q=old.grid.q[old.rings].tolist(),
            old_dimension=old.size,new_dimension=model.size,compact_cubic_functions=len(model.local_functions),
            signed_meridian_knots=model.local_edges,complete=False,cases={c['name']:dict(source=c['source']) for c in cases})
        radial.save(fp,progress)
    coarse=radial.SplitQuadrature(model,rules[0],not a.stream)
    model._reference,progress['source_natural_metric']=natural_reference(coarse,model,a.grid_dir,sig)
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
        rec['K57_to_local_G5']=compares(case['original']['fine'],high,row)
        rec['two_complete_space_gradient_gates']=all(v['stationarity_pass'] and v['constraint_pose_pass'] and
            v['min_area_ratio']>0 and v['registration_min_eigen_mm2']>0 and v['old_K57_reference_projected_inf']<=G
            for v in (rec['G3'],high))
        trace={}
        for label,s,z in (('K57',old,case['x']),('new',model,x)):
            trace[label]=[v for nt in (128,256) for v in mer.physical_trace(s,z,nt)]
        detail=a.out/(case['name']+'_equator_material_ring_traces.json')
        radial.save(detail,trace)
        rec['trace_file']=dict(name=detail.name,sha256=radial.sha(detail))
        def combined(parent,nodal):
            data=parent.copy()
            for k,key in (('mid','quadrature_mid_abs'),('exterior','quadrature_exterior_abs'),('interior','quadrature_interior_abs')):
                data[key]=max(data[key],*[v['peaks'][k]['value'] for v in nodal])
            return data
        rec['G5_plus_sampled_traces_K57_to_local']=compares(combined(case['original']['fine'],trace['K57']),
                                                           combined(high,trace['new']),row)
        rec['traces_are_a_sampled_supplement']=True
        small={k:v for k,v in rec.items() if k not in ('history','source','old_K57_G3_replay','embedded_G3')}
        small.update(source=case['source'],checked_G3_correction_steps=len(rec['history'])-1,
                     source_local_contract=sig)
        out=a.out/(case['name']+'_local_result.json')
        radial.save(out,small)
        summaries[case['name']]=dict(source_x_sha256=case['original']['x_sha256'],corrected=rec['field'],
            small_result=out.name,sha256=radial.sha(out),original_G3_G5=rec['G3_G5']['all_required_adjacent_2pct'],
            adjacent_displacement=rec['K57_to_local_G5']['all_required_adjacent_2pct'],
            adjacent_with_equator_and_ring=rec['G5_plus_sampled_traces_K57_to_local']['all_required_adjacent_2pct'],
            both_reference_gradient_gates=rec['two_complete_space_gradient_gates'])
    radial.save(a.out/'local_summary.json',dict(contract=sig,source_plan_sha256=a.plan_sha,states=summaries,
        physical_case_or_path_converged=False))
    progress.update(complete=True,status='evaluated',physical_case_or_path_convergence_verified=False,
        scope='Three signed H150/.6 sections at the single local enrichment. The G5 domain peaks, sampled equator/ring traces, and both physical faces are retained. The thin fold and other cases use different evidence.')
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
    require(radial.sha(a.plan)==a.plan_sha,'Different measured support or source parents')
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
