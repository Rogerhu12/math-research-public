"""Refine the saved H010 K41/5-degree F7.5 equilibrium into F3.75 on the identical material ring."""
import argparse
import gc
import json
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_branch_source_levels_4f20805d as branches
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
import amplitude_source_phase_space_4f20805d as previous
from amplitude_returned_spatial_flags_4f20805d import numeric_flags
from phase_enrichment_4f20805d import phase_angles

SCHEMA='q151-saved-angular-space-next-snapshot-spacing-v1'
require=branches.require
PARENT='47060890303/1/source-H010-phase5-K41-F15-to-F7p5/15697038470/da4d67228fbdaa91d626e01cd0132052cdec7d99274a09ee99944113fc9bacd5'
PARENT_JSON='da023e8b5ed1ceb54f1ee2d54b322538d28117bc2f9a360a5d7ab8aea20057ad'
PARENT_NPZ='bb7e2f65ac2320600655d404542dcb70172cba62eff0d61e1a07f74f2d4d4fc7'
PARENT_X='864114cec56bd6a99149aaaf848f9a53d3cb082596680477932cb7bdb3f6e7ba'
PARENT_SCRIPT='828324498ff43fff03786bb08c209ff4adf492e26ca49d53c92dabc793148318'
ORIGINAL_PLAN='d4de1a302f09263de1d4b0891358d37ea15cad59d0b743a629fc8ed5c9ab4e31'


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
    require(a.producer==PARENT and a.plan_sha==ORIGINAL_PLAN and a.K==41 and a.axis=='phase_snapshots'
            and a.parent_scope=='single-K-diagnostic','Different signed angular refinement contract')
    doc,row,_,_,origin=branches.inputs(a,tmp)
    member=f'states/K{a.K}_corrected.npz'
    folder,proof=spectrum.fetch_members(a,a.producer,['angular_space.json',member],tmp)
    parent=json.loads((folder/'angular_space.json').read_bytes())
    mr=json.loads((a.base/'results'/'runs'/proof['run']/f"extension-{proof['attempt']}-{proof['case']}"/'run.json').read_bytes())
    require(v1.sha(Path(previous.__file__))==mr['script_sha256']==PARENT_SCRIPT and
            proof['members']=={'angular_space.json':PARENT_JSON,member:PARENT_NPZ} and
            parent['schema']==previous.SCHEMA and parent['complete'] and parent['status']=='evaluated' and
            parent['K']==a.K and parent['previous_snapshot_degrees']==15. and parent['new_snapshot_degrees']==7.5 and
            parent['plan_sha256']==a.plan_sha and parent['h_mm']==doc['h_mm']==.1 and
            parent['alpha_deg']==row['degree']==5. and parent['prescribed_C_mm'] is row['target_mm'] is None,
            'Full parent record, actual NPZ, material or control differs')
    level=parent['level']
    require(level['radial_pass'] and v2.material_gates(level) and level['K']==a.K and level['M']==5 and
            level['x_sha256']==PARENT_X and level['checkpoint_sha256']==PARENT_NPZ,
            'Original F7.5 field is incomplete or not stationary on both source rules')
    x=nested.checked_x(folder/member,PARENT_X,parent['contract_sha256'])
    # Recover just the ancestry document. Its fields identify the 48-ring geometry and both exact quadratures.
    prev=parent['producer']
    ancestor='/'.join(str(prev[key]) for key in ('run','attempt','case','artifact','ZIP_SHA256'))
    _,_,ancproof,spatial=branches.fetch_prior(a,ancestor,tmp)
    case=spatial['original_inputs']
    require(ancproof['members']==prev['members'] and spatial['levels'][-1]['x_sha256']==parent['source_x_sha256'] and
            case['original']['x_sha256']==origin['x_sha256'] and case['original']['npz_sha256']==origin['npz_sha256'] and
            case['source_inputs']==v1.provenance(a.cache,())['input_sha256'] and case['scale']==doc['scale'] and
            case['C_target_mm']==row['target_mm'] and case['alpha_deg']==row['degree'],
            'Actual F15 ancestor, native state, source material or controls differ')
    for name,code_sha in case['operators'].items():
        require(v1.sha(Path(__file__).with_name(name))==code_sha,'Different parent operator '+name)
    spacing,angular=3.75,5
    def shell(step):
        return v1.FreeShell(a.cache,48,128,a.K,angular,doc['h_mm'],angles=phase_angles(step),
                            scale=doc['scale'],grid_dir=a.grid_dir)
    old,new=shell(7.5),shell(spacing)
    old._geom=new._geom=v1.Q151Geometry.from_cache(a.cache)
    rules=[v1.RadialRule(new._geom,*rule) for rule in v1.RULES]
    require([q.meta for q in rules]==case['rules'] and old.grid.q[old.rings].tolist()==case['ring_q']==parent['ring_q']
            and abs(new.natural_C-case['C0_mm'])<=1e-9,'Material ring, scale or source quadratures differ')
    y,T,transfer=previous.transferred(old,new,row,x)
    parent_K_qualified=False
    sig=nested.signature(dict(source=proof,original=ancproof,source_x=PARENT_X,plan=a.plan_sha,K=a.K,
        axis=a.axis,parent_scope=a.parent_scope,M=angular,from_step=7.5,to_step=spacing,
        embedding=transfer['full_embedding_sha256'],script=v1.sha(Path(__file__)),rules=case['rules']))
    target=a.out/'angular_space.json'
    recovered=resume(a,tmp,sig)
    if recovered.get('status')=='evaluated':
        return
    result=dict(schema=SCHEMA,producer=proof,source_checkpoint_sha256=level['checkpoint_sha256'],
                source_x_sha256=level['x_sha256'],contract_sha256=sig,axis=a.axis,K=a.K,previous_M=5,M=angular,
                parent_scope=a.parent_scope,parent_adjacent_K_qualified=parent_K_qualified,
                angular_comparison_conditional_on_K=not parent_K_qualified,
                previous_snapshot_degrees=7.5,new_snapshot_degrees=spacing,plan_sha256=a.plan_sha,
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
    del old,T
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
    comparison.update(axis=a.axis,from_M=5,to_M=angular,from_spacing_deg=7.5,to_spacing_deg=spacing)
    witness={}
    for rule,label,value in zip(rules,('G3','G5'),(low,high)):
        w=dict(parent['G3_and_G5_true_phase_family'][label])
        w['source_observation_sha256']=PARENT_JSON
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
    p.add_argument('--K',default=41,type=int)
    p.add_argument('--parent-scope',choices=('adjacent-K-checked','single-K-diagnostic'),default='single-K-diagnostic')
    p.add_argument('--axis',choices=('phase_snapshots','azimuthal_M'),default='phase_snapshots')
    p.add_argument('--archive',type=Path)
    p.add_argument('--resume')
    p.add_argument('--max-steps',type=int,default=50)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    if a.K!=41 or a.max_steps<=0:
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
