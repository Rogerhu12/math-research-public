"""Continue a signed 48x128 registered amplitude or phase state on nested source-integrated Ritz levels."""
import argparse
import gc
import hashlib
import inspect
import json
import shutil
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
import amplitude_zero_well_tangent_4f20805d as anchors
from amplitude_grid_correct_4f20805d import archive_source

SCHEMA='q151-fixed-native-ring-branch-source-levels-v1'
OPS=('amplitude_nested_equilibria_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
     'amplitude_radial_refine_4f20805d.py','amplitude_source_section_4f20805d.py','free_shell_4f20805d.py',
     'amplitude_zero_well_tangent_4f20805d.py','q151_geometry.py','q151_ritz.py','ritz_tangent.py')


def require(test,msg):
    if not test:
        raise ValueError(msg)


def native_seed(a,spec,tmp):
    # The descriptor names actual archive, receipt, document, row and both field hashes.
    # A native parent starts the larger solve and supplies no source-equilibrium comparison.
    run,attempt,case,aid,zsha=spec['producer'].split('/')
    require(attempt=='1' and spec['kind_path'] in ('amplitude','cycle'),'Unexpected native producer schema')
    arg=SimpleNamespace(base=a.base,archive=a.archive,source=(run,case,int(aid),zsha),kind=spec['kind_path'])
    path,receipt,manifest=archive_source(arg,tmp)
    require(v1.sha(path)==spec['document_sha256'] and v1.sha(receipt)==spec['receipt_sha256'],
            'Different native path or producer receipt')
    doc=json.loads(path.read_bytes())
    expected=[48,128,17,5,576]
    require([doc[k] for k in ('nr','nt','K','M','n_coeff')]==expected and doc['frame_rank']==6
            and doc['stationarity_gate']==v1.GATE,'The original 48x128 registered K17 space is required')
    pv=doc['provenance']
    identity=[pv[k] for k in ('input_sha256','script_sha256','parameter_sha256','settings','numpy')]
    require(hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()==doc['checkpoint_signature'],
            'Original model and path signature differs')
    current=v1.provenance(a.cache,())
    require(current['input_sha256']==pv['input_sha256'] and all(pv['script_sha256'][k]==v
            for k,v in current['script_sha256'].items()) and
            hashlib.sha256(inspect.getsource(v1.PathSolver).encode()).hexdigest()==
            'de57468c38ed227ee65b177529e53046560c577f1d01ab583d7ba65bc2a9f18a','Original shell, material or controls differ')
    root=v1.choose_root(path.parent/'states',path,doc)
    entry=v1.verified_rows(path,root,doc,manifest)[spec['ordinal']]
    row=entry['row']
    require(entry['group']==spec['branch'] and entry['x_sha256']==spec['x_sha256']
            and entry['npz_sha256']==spec['npz_sha256'],'Wrong native branch or state payload')
    with np.load(entry['path'],allow_pickle=False) as data:
        x=data['x'].copy()
    origin=dict(kind='original_native_seed',producer=spec['producer'],document_sha256=v1.sha(path),
        receipt_sha256=v1.sha(receipt),ordinal=spec['ordinal'],branch=entry['group'],index=entry['idx'],
        previous_native_parent=entry['parent'],npz_sha256=entry['npz_sha256'],x_sha256=entry['x_sha256'])
    return doc,row,x,None,origin


def inputs(a,tmp):
    spec=json.loads(a.plan.read_bytes())
    require(v1.sha(a.plan)==a.plan_sha and spec['schema']=='q151-signed-48-ring-branch-anchor-v1','Changed source plan')
    seed=spec['seed']
    if seed['kind']=='accepted_source_K17':
        doc,row,x,r,proof=anchors.source(a,seed['case'],tmp)
        require(r['checkpoint_sha256']==seed['npz_sha256'] and r['corrected_x_sha256']==seed['x_sha256']
                and r['all_six_quadrature_metrics_2pct'] and v2.material_gates(r),'K17 anchor identity or gates differ')
        old=dict(K=17,M=5,coarse=r['coarse'],fine=r['fine'],x_sha256=r['corrected_x_sha256'],
                 checkpoint_sha256=r['checkpoint_sha256'],radial_pass=True)
        origin=dict(kind=seed['kind'],producer=proof,npz_sha256=r['checkpoint_sha256'],x_sha256=r['corrected_x_sha256'],
                    original_parent=r['source'],original_contract=r['contract_sha256'],ring_q=r['transfer']['original_ring_q'],
                    signed_rules=r['rules'])
    elif seed['kind']=='original_native_seed':
        doc,row,x,old,origin=native_seed(a,seed,tmp)
    else:
        raise ValueError('Unknown signed parent kind')
    physical=spec['material_control']
    actual={k:doc[k] for k in ('size','h_mm','scale','nr','nt','M')}
    actual.update(alpha_deg=row['degree'],target_C_mm=row['target_mm'],S_mm=0.)
    require(spec['required_regime'] in ('fixed_amplitude','interior_phase','unilateral_phase') and
            (row['target_mm'] is not None)==(spec['required_regime']=='fixed_amplitude'),
            'Source plan and seed describe different constraint ranks')
    origin['required_regime']=spec['required_regime']
    require(actual==physical and doc['raw_angles_deg']==list(np.arange(15.,180.,15.)),
            'The named wall, scale, phase, amplitude or carrier family differs from the original record')
    return doc,row,x,old,origin


def fetch_prior(a,which,tmp):
    run,attempt,case,_,_=which.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(path.read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)),'Prior stage uses a different continuation entry')
    root,proof=spectrum.fetch_members(a,which,['branch_levels.json'],tmp)
    data=json.loads((root/'branch_levels.json').read_bytes())
    require(data['schema']==SCHEMA and data['plan_sha256']==a.plan_sha,'Different original branch or material controls')
    return manifest,root,proof,data


def point_comparison(old,new,row):
    if old is None:
        return None
    lo,hi=old['fine'],new['fine']
    six,p=v2.compare_metrics(lo,hi)
    def compare(x,y):
        if x is None or y is None:
            return dict(available=False)
        gap=abs(x-y)
        return dict(coarse=x,fine=y,absolute_difference=gap,relative_to_abs_fine=gap/abs(y) if y else None,
                    passes_2pct=gap<=.02*abs(y) if y else None)
    quantities={k:compare(lo.get(k),hi.get(k)) for k in ('C_mm','C_over_C0','C_reaction_N','torque_Nm',
                                                          'S_constraint_reaction_N')}
    if row['target_mm']==0.:
        for k in ('C_mm','C_over_C0','torque_Nm'):
            quantities[k].update(relative_to_abs_fine=None,passes_2pct=None,
                reason='Both prescribed harmonics vanish; this exact physical observable is zero.')
    if row['target_mm'] is None and lo.get('S_constraint_reaction_N') is None and lo['C_mm']>1e-7:
        quantities['S_constraint_reaction_N']=compare(1000*lo['torque_Nm']/(2*lo['C_mm']),hi['S_constraint_reaction_N'])
    for k in (0,1):
        if lo.get('canonical_two_reactions_N') is not None and hi.get('canonical_two_reactions_N') is not None:
            quantities['canonical_reaction_'+str(k)+'_N']=compare(lo['canonical_two_reactions_N'][k],hi['canonical_two_reactions_N'][k])
    if row['target_mm'] is None:
        branch=not (lo['active_C_nonnegative'] or hi['active_C_nonnegative'])
    else:
        branch=True
    relevant='C_over_C0' if row['target_mm'] is None else 'C_reaction_N'
    return dict(from_K=old['K'],to_K=new['K'],six_metrics=six,all_six_pass=p,observables=quantities,
                same_interior_control_regime=branch,relevant_observable=relevant,
                six_and_relevant_pass=bool(old['radial_pass'] and new['radial_pass'] and p is True and
                    quantities[relevant].get('passes_2pct') is True and branch),
                phase_C_torque_S_force_all_2pct=(all(quantities[k].get('passes_2pct') is True for k in
                   ('C_over_C0','torque_Nm','S_constraint_reaction_N')) if row['target_mm'] is None else None))


def qualify(shell,solver,row,x,g,obs):
    m=v1.assess(shell,solver,row,x,g)
    fixed=row['target_mm'] is not None
    offset,J,_,_,_,lift,_,_=solver.control(row['degree'],fixed)
    F=lift.T@g
    canonical=None
    if fixed:
        canonical=solver.control(0.,True)[5].T@g
    if not fixed and m['active_C_nonnegative']:
        F=solver.control(row['degree'],True)[5].T@g
    m.update(S_constraint_reaction_N=float(F[-1]),canonical_two_reactions_N=canonical.tolist() if fixed else None,
             registration_min_eigen_mm2=float(shell.strains(x)['registration_min_eigen_mm2']))
    return dict(obs,**m)


def feasible_solve(a,shell,solver,row,q,y,K,sig):
    fixed=row['target_mm'] is not None
    if fixed:
        return nested.relax(a,shell,solver,q,row,y,K,sig)
    off,A,_,_,_,_,D,_=solver.control(row['degree'],False)
    x=y.copy()
    hist=[]
    start=0
    progress=a.out/f'K{K}_progress.json'
    if progress.is_file():
        r=json.loads(progress.read_bytes())
        name=f"K{K}_step{int(r['iteration']):03d}.npz"
        state=a.out/'states'/name
        require(r['state_name']==name and v1.sha(state)==r['checkpoint_sha256'] and r['contract']==sig,
                'Invalid partial phase coefficient checkpoint')
        x=nested.checked_x(state,r['x_sha256'],sig)
        hist=r['history']
        start=r['iteration']
    E,g=q.energy_gradient(x)
    inv=None
    conditioning=None
    for i in range(start,start+a.max_steps+1):
        m=v1.assess(shell,solver,row,x,g)
        p=D.T@g
        require(m['constraint_pose_pass'] and shell.strains(x)['registration_min_eigen_mm2']>0,
                'Phase iterate left its registered material section')
        if not hist or hist[-1]['i']!=i:
            hist.append(dict(i=i,projected_inf=m['projected_inf'],free_S_tangent_inf=float(max(abs(p))),
                             total_J=E/1000,C_mm=m['C_mm']))
        kkt=p.copy()
        if m['active_C_nonnegative']:
            kkt[0]=min(0.,kkt[0])
        nested.snapshot(a,K,sig,x,i,E,kkt,hist)
        if m['projected_inf']<=v1.GATE/10 or i==start+a.max_steps:
            break
        if inv is None:
            vals,V=v1.native_tangent(shell,x,D)
            conditioning=[float(vals[0]),float(vals[-1])]
            inv=(V/np.maximum(abs(vals),1e-4))@V.T
        dz=-(inv@p)
        if m['active_C_nonnegative'] and dz[0]<0:
            dz-=inv[:,0]*(dz[0]/inv[0,0])
        dx=D@dz
        slope=float(p@dz)
        require(np.isfinite(slope) and slope<0,'Phase preconditioner supplied no feasible descent')
        dC=float(A[0]@dx)
        limit=min(1.,max(0.,m['C_mm'])/-dC) if dC<-1.e-14 else 1.
        for t in limit*.5**np.arange(18):
            z=x+t*dx
            if float(off[0]+A[0]@z)<-1e-9:
                continue
            Ez,gz=q.energy_gradient(z)
            if np.isfinite(Ez) and Ez<E and Ez<=E+1e-4*t*slope:
                break
        else:
            hist[-1]['stop']='coarse phase line search exhausted'
            break
        s=t*dz
        dp=D.T@gz-p
        sy=float(s@dp)
        if sy>1e-10*np.linalg.norm(s)*np.linalg.norm(dp):
            u=inv@dp
            inv+=(1+dp@u/sy)*np.outer(s,s)/sy-(np.outer(s,u)+np.outer(u,s))/sy
            inv=(inv+inv.T)/2
        hist[-1]['accepted_step']=float(t)
        x,E,g=z,Ez,gz
    state=a.out/'states'/f'K{K}_corrected.npz'
    nested.write_x(state,x,sig,i)
    return x,hist,state,conditioning


def copy_previous(a,which,prior,names,tmp):
    manifest,_,_,_=prior
    if not names:
        return
    require(all(n in manifest['outputs'] for n in names),'Prior stage lacks a requested numerical member')
    root,_=spectrum.fetch_members(a,which,names,tmp)
    for name in names:
        to=a.out/name
        to.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,to)


def run(a,tmp):
    doc,row,x,old,origin=inputs(a,tmp)
    source_files={k:v1.sha(Path(__file__).with_name(k)) for k in OPS}
    source_files[Path(__file__).name]=v1.sha(Path(__file__))
    original=v1.FreeShell(a.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],scale=doc['scale'],
                          angles=doc['raw_angles_deg'],grid_dir=a.grid_dir)
    original._geom=v1.Q151Geometry.from_cache(a.cache)
    rules=[v1.RadialRule(original._geom,*spec) for spec in v1.RULES]
    axes=[rule.meta for rule in rules]
    ring=original.grid.q[original.rings].tolist()
    require(abs(original.natural_C-doc['C0_mm'])<=1e-9 and len(original.enrichment)==15
            and all(r['axes']['shoulder']['panels']==855 for r in axes),'Original frame or source quadrature changed')
    if origin['kind']=='accepted_source_K17':
        require(axes==origin['signed_rules'] and ring==origin['ring_q'],'Accepted original radial axes or ring differs')
    else:
        origin['native_field_transfer']=v1.transfer(original,x,row)
    case=dict(plan_sha256=a.plan_sha,original=origin,operators=source_files,ring_q=ring,
        C0_mm=doc['C0_mm'],h_mm=doc['h_mm'],scale=doc['scale'],angles=doc['raw_angles_deg'],
        alpha_deg=row['degree'],C_target_mm=row['target_mm'],M=5,
        source_inputs=v1.provenance(a.cache,())['input_sha256'],rules=axes)
    origin_sig=nested.signature(case)
    oldshell=original
    prior=fetch_prior(a,a.from_source,tmp) if a.from_source else None
    if prior:
        _,_,proof,record=prior
        require(record['origin_signature']==origin_sig and record['status']=='evaluated' and record['levels'],
                'Different physical branch or incomplete previous richer solve')
        old=record['levels'][-1]
        require(old['radial_pass'] and v2.material_gates(old) and old['K']<a.levels[0],
                'Previous richer source field failed radial gates or is not nested')
        name=f"states/K{old['K']}_corrected.npz"
        path,_=spectrum.fetch_members(a,a.from_source,[name],tmp)
        require(v1.sha(path/name)==old['checkpoint_sha256'],'Corrected richer source file differs')
        x=nested.checked_x(path/name,old['x_sha256'],old['contract_sha256'])
        oldshell=nested.nested_shell(original,old['K'])
        input_parent=dict(source=proof,checkpoint_sha256=old['checkpoint_sha256'],x_sha256=old['x_sha256'],K=old['K'])
    else:
        input_parent=dict(source=origin,checkpoint_sha256=origin['npz_sha256'],x_sha256=v1.digest(x),K=17)
    run_sig=nested.signature(dict(origin=origin_sig,source_parent=input_parent,levels=a.levels))
    ptr=a.out/'branch_levels.json'
    result=dict(schema=SCHEMA,plan_sha256=a.plan_sha,origin_signature=origin_sig,contract_sha256=run_sig,
        original_inputs=case,input_parent=input_parent,requested_levels=a.levels,status='starting',levels=[],
        adjacent_space_comparisons=[],physical_branch_or_stability_certified=False)
    recovered=None
    if a.resume:
        recovered=fetch_prior(a,a.resume,tmp)
        _,_,proof,last=recovered
        require(last['contract_sha256']==run_sig,'Previous job used different K sequence, source or controls')
        result['resumed_producer']=proof
    v1.save(ptr,result)
    for K in a.levels:
        require(K>oldshell.K,'Levels must strictly contain the preceding displacement space')
        new=nested.nested_shell(oldshell,K)
        y,transfer=nested.transfer(oldshell,new,x,row)
        require(transfer['old_x_sha256']==v1.digest(x) and max(transfer['six_jet_relative'])<=1e-9,
                'The physical seed was not preserved by exact zero extension')
        solver=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
        new._reference=None
        new.s._last=None
        stage_sig=nested.signature(dict(run=run_sig,K=K,parent=v1.digest(x),embedded=v1.digest(y)))
        status=a.out/f'branch_K{K}.json'
        state_name=f'states/K{K}_corrected.npz'
        step_name=f'K{K}_progress.json'
        previous={}
        if recovered:
            manifest=recovered[0]
            if status.name in manifest['outputs']:
                copy_previous(a,a.resume,recovered,[status.name],tmp)
                previous=json.loads(status.read_bytes())
                require(previous['contract_sha256']==stage_sig,'Previous level has different coefficients')
            if previous.get('status') in ('checking_G5','evaluated'):
                copy_previous(a,a.resume,recovered,[state_name],tmp)
                require(v1.sha(a.out/state_name)==previous['checkpoint_sha256'],'Prior corrected field differs')
                z=nested.checked_x(a.out/state_name,previous['x_sha256'],stage_sig)
            elif step_name in manifest['outputs']:
                copy_previous(a,a.resume,recovered,[step_name],tmp)
                pointer=json.loads((a.out/step_name).read_bytes())
                name=f"K{K}_step{pointer['iteration']:03d}.npz"
                require(pointer['contract']==stage_sig and name==pointer['state_name'],'Invalid partial level')
                copy_previous(a,a.resume,recovered,['states/'+name],tmp)
        result['active_K']=K
        v1.save(ptr,result)
        if previous.get('status')=='evaluated':
            level=previous['level']
            require(level['x_sha256']==v1.digest(z) and level['checkpoint_sha256']==v1.sha(a.out/state_name),
                    'Prior evaluated field differs')
        else:
            if previous.get('status')=='checking_G5':
                coarse_info,hist,conditioning=previous['coarse'],previous['history'],previous['compact_preconditioner_range']
            else:
                stage=dict(contract_sha256=stage_sig,status='solving_G3',transfer=transfer)
                v1.save(status,stage)
                quadrature=v1.SplitQuadrature(new,rules[0],not a.stream)
                z,hist,path,conditioning=feasible_solve(a,new,solver,row,quadrature,y,K,stage_sig)
                obs,g,_=quadrature.evaluate(z)
                coarse_info=qualify(new,solver,row,z,g,obs)
                del quadrature
                gc.collect()
            report=dict(contract_sha256=stage_sig,status='checking_G5',coarse=coarse_info,history=hist,
                compact_preconditioner_range=conditioning,checkpoint_sha256=v1.sha(a.out/state_name),
                x_sha256=v1.digest(z),transfer=transfer)
            v1.save(status,report)
            obs,g,_=v1.SplitQuadrature(new,rules[1],False).evaluate(z)
            fine=qualify(new,solver,row,z,g,obs)
            metrics,passed=v2.compare_metrics(coarse_info,fine)
            motion=new.basis.apply(z-y)[0]
            length2=np.sum(motion*motion,axis=-1)
            fixed=row['target_mm'] is not None
            level=dict(K=K,M=5,n_coeff=new.size,tangent_dimension=solver.control(row['degree'],fixed)[6].shape[1],
                x_sha256=v1.digest(z),parent_x_sha256=v1.digest(x),checkpoint_sha256=v1.sha(a.out/state_name),
                contract_sha256=stage_sig,exact_embedding=transfer,coarse=coarse_info,fine=fine,adjacent_2pct=metrics,
                all_six_quadrature_metrics_2pct=passed,native_nodal_max_position_change_mm=float(np.sqrt(length2.max())),
                native_area_RMS_position_change_mm=float(np.sqrt(np.sum(length2*new.weights)/new.area)),
                history=hist,compact_preconditioner_range=conditioning)
            klist=('C_mm','S_mm','C_over_C0','C_reaction_N','torque_Nm','S_constraint_reaction_N')
            level['radial_observable_absolute_difference']={k:abs(fine[k]-coarse_info[k]) if fine[k] is not None
                     and coarse_info[k] is not None else None for k in klist}
            level['radial_pass']=bool(passed is True and v2.material_gates(level) and
                   min(coarse_info['registration_min_eigen_mm2'],fine['registration_min_eigen_mm2'])>0)
            report.update(status='evaluated',level=level)
            v1.save(status,report)
        result['levels'].append(level)
        result['adjacent_space_comparisons'].append(point_comparison(old,level,row))
        if origin['required_regime']=='interior_phase' and (level['coarse']['active_C_nonnegative'] or
                level['fine']['active_C_nonnegative']):
            result.update(status='phase_reached_boundary',remaining_levels=[k for k in a.levels if k>K])
            v1.save(ptr,result)
            return
        if not level['radial_pass']:
            result.update(status='radial_unresolved',remaining_levels=[k for k in a.levels if k>K])
            v1.save(ptr,result)
            return
        old,x,oldshell=level,z,new
        v1.save(ptr,result)
        gc.collect()
    result.update(status='evaluated',complete=True,scope='Signed fixed ring and body coordinates. Source G3 relaxations and G5 first variations at each retained K; numerical stationarity does not certify branch uniqueness or the Hessian.')
    v1.save(ptr,result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--levels',nargs='+',type=int,required=True)
    p.add_argument('--from-source',help='Completed richer branch producer run/attempt/case/artifact/SHA')
    p.add_argument('--resume',help='Interrupted same request run/attempt/case/artifact/SHA')
    p.add_argument('--max-steps',type=int,default=50)
    p.add_argument('--stream',action='store_true')
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    if a.levels!=sorted(set(a.levels)) or min(a.levels)<=17 or a.max_steps<=0:
        p.error('Levels must be strictly increasing above K17, with positive iteration budget')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        run(a,Path(temp))


if __name__=='__main__':
    main()
