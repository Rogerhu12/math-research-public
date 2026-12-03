"""Continue the actual stalled 40-to-45-degree phase step on its measured active zero-amplitude section."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H060_signed_L2_path_segments_4f20805d as paths
import amplitude_multithickness_source_corrector_4f20805d as corrector
import amplitude_multithickness_registered_sweeps_4f20805d as sweep
import amplitude_multithickness_source_geometry_4f20805d as geo
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_phase45_signed_active_inputs_4f20805d as inputs
import amplitude_phase45_active_shape_read_4f20805d as shape
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=inputs.require


class RecordedRule(sweep.MaterialRule):
    def evaluate(self,x,probes=()):
        r=super().evaluate(x,probes)
        self.last=(radial.digest(x),r[1])
        return r


def resume(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different active-set source')
    files=mf['outputs']
    names=[n for n in files if n=='active_contract.json' or (n.startswith('shape/') and n.endswith('/cursor.json')) or (n.startswith('reference_matrices/') and n.endswith('/index.json')) or n.endswith('/progress.json')
           or n.endswith('/G3_gradient.npz') or n.endswith('/G3_gradient.json') or n=='active45.json']
    root,_=spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((root/'active_contract.json').read_bytes())['contract']==sig,'Different signed active branch')
    more=set()
    for n in names:
        if n.endswith('/progress.json'):
            d=json.loads((root/n).read_bytes())
            more.update([d['field']['member'],d['sample_witness']['file']])
        if n.startswith('shape/') and n.endswith('/cursor.json'):
            d=json.loads((root/n).read_bytes())
            more.add(str(Path(n).parent/d['file']))
        if n.startswith('reference_matrices/') and n.endswith('/index.json'):
            d=json.loads((root/n).read_bytes())
            for entry in d['matrices'].values():
                more.update(str(Path(n).parent/item['file']) for item in entry['upper_parts'])
    if more:
        root,_=spectrum.fetch_members(a,a.resume,sorted(more),tmp)
    for n in set(names)|more:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/n,dest)


def observed(shell,solver,old,row,x,g,obs):
    _,_,_,_,_,L,D,_=old.control(row['degree'],row['target_mm'] is not None)
    r=local.assess(shell,solver,D,L,row,x,g,obs)
    good=bool(r['stationarity_pass'] and r['constraint_pose_pass'] and r['old_L1_reference_projected_inf']<=radial.GATE and
              r['min_area_ratio']>0 and r['registration_min_eigen_mm2']>0)
    return r,good


def stage(a,sig,name,shell,solver,old,q,native,seed,row,parent):
    folder=a.out/'points'/name
    folder.mkdir(parents=True,exist_ok=True)
    y=corrector.seed(shell,solver,row,seed)
    require(np.max(abs(y-seed))<=1e-8,'Changed the actual same-control branch before correction')
    node=nested.signature(dict(contract=sig,stage=name,parent=parent,start=radial.digest(y),row=row))
    rec=dict(contract=node,original=parent,actual_previous_parent=parent,history=[])
    x,rec=corrector.correct(a,folder,rec,y,row,solver,old,q,native,None)
    ident=radial.digest(x)
    file=folder/'G3_gradient.npz'
    ptr=folder/'G3_gradient.json'
    if hasattr(q,'last') and q.last[0]==ident:
        g=q.last[1]
        sweep.write_npz(file,gradient=g)
        radial.save(ptr,dict(x_sha256=ident,contract=node,gradient_sha256=radial.digest(g),file_sha256=radial.sha(file)))
    elif ptr.exists() and json.loads(ptr.read_bytes()).get('x_sha256')==ident:
        p=json.loads(ptr.read_bytes())
        require(p['contract']==node and radial.sha(file)==p['file_sha256'],'Different saved G3 gradient')
        with np.load(file,allow_pickle=False) as f:
            g=f['gradient']
        require(g.shape==x.shape and radial.digest(g)==p['gradient_sha256'],'Different G3 gradient payload')
    else:
        _,g,_=q.evaluate(x)
        sweep.write_npz(file,gradient=g)
        radial.save(ptr,dict(x_sha256=ident,contract=node,gradient_sha256=radial.digest(g),file_sha256=radial.sha(file)))
    if rec['status']=='G3_iteration_budget':
        raise TimeoutError('Actual active stage needs more iterations from its last signed field')
    return x,g,rec


def work(a,plan,tmp):
    fields,proof=inputs.inputs(a,plan,tmp)
    _,lower,model,basis=geo.hierarchy(a,plan)
    require(model.h==.6 and model.scale==1 and model.size==2985 and
            model.grid.q[model.rings].tolist()==plan['ring_q'],'Wrong original H060 geometry or controls')
    rules=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    a.current_G3_layout=nested.signature(dict(rule=rules[0].meta,layout=sweep.bank.layout(model)))
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),
        modules={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in (inputs,shape,corrector,sweep,geo,local)},
        exact_sources={k:v['field']['x_sha256'] for k,v in fields.items()},
        structural_indices=basis['appended_complement_indices'],physical_source='855 spans, G3/16 and G5/32 caps'))
    resume(a,sig,tmp)
    result=a.out/'active45.json'
    if result.exists():
        v=json.loads(result.read_bytes())
        require(v['contract']==sig,'Different active candidate')
        if v.get('complete'):
            return
    radial.save(a.out/'active_contract.json',dict(contract=sig,official_inputs=proof,rule_layout=a.current_G3_layout))
    fixed=dict(degree=45.,target_mm=0.)
    phase=dict(degree=45.,target_mm=None)
    shared=radial.SplitQuadrature(model,rules[0],not a.stream)
    restored=sweep.take_metric(a.out,a.current_G3_layout,model.size)
    if restored is None:
        model._reference,metric=local.natural_reference(shared,model,a.grid_dir,a.current_G3_layout)
        sweep.retain_metric(a.out,a.current_G3_layout,{'direct':model._reference},metric)
    else:
        matrices,metric=restored
        model._reference=matrices['direct']
        require(radial.digest(model._reference)==metric['physical_matrix_sha256'],
                'Different signed natural source matrix on continuation')
    lower._reference=model._reference[np.ix_(model.parent_indices,model.parent_indices)].copy()
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver,old=radial.PathSolver(model,opts),radial.PathSolver(lower,opts)
    q=RecordedRule(shared,model)
    native=cartesian_tangent(model,np.zeros(model.size))
    native=(native+native.T)/2
    source={}
    for name,f in fields.items():
        degree=90. if name=='zero' else (40. if name=='previous40' else 45.)
        raw=f['doc']['G5']
        r=dict(degree=degree,target_mm=0. if name=='zero' else None)
        measures={k:raw[k] for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
            'quadrature_interior_abs','min_area_ratio')}
        current,passed=observed(model,solver,old,r,f['x'],f['g'],measures)
        require(max(abs(current[k]-raw[k]) for k in ('C_mm','S_mm','projected_l2','S_constraint_reaction_N'))<1e-7 and
                passed==(name!='stalled45'),'True parent force or KKT replay changed')
        active,active_ok=observed(model,solver,old,phase,f['x'],f['g'],measures)
        source[name]=dict(field=f['field'],signed_order_actual=raw['projected_l2'],
            original_G5_replayed=current,at_target_45_phase=active,passes_target_phase=active_ok)
    xs,xf=fields['stalled45']['x'],fields['zero']['x']
    xsrecord=fields['stalled45']['field']
    coarse_node,gradient,rec=stage(a,sig,'active_fixed_zero',model,solver,old,q,native,xs,fixed,
        dict(kind='actual_failed_phase_40_to_45',**xsrecord))
    coarse,ok=observed(model,solver,old,phase,coarse_node,gradient,rec['G3'])
    stages=[dict(name='active_fixed_zero',state=rec['field'],status=rec['status'],G3_phase_ok=ok,
                 G3_fixed_ok=rec['G3_valid'],G3=coarse)]
    if rec['G3_valid'] and not ok and coarse['active_C_nonnegative'] and coarse['boundary_reaction_N']<0:
        coarse_node,gradient,rec=stage(a,sig,'released_radial_direction',model,solver,old,q,native,coarse_node,phase,
            dict(kind='active_fixed_zero_with_measured_negative_radial_reaction',**rec['field']))
        coarse,ok=observed(model,solver,old,phase,coarse_node,gradient,rec['G3'])
        stages.append(dict(name='released_radial_direction',state=rec['field'],status=rec['status'],G3_phase_ok=ok,G3=coarse))
    fields['corrected']=dict(x=coarse_node,field=rec['field'])
    del native,shared,q
    gc.collect()
    axis=nested.signature(dict(source=sig,rule=rules[1].meta,updated=radial.digest(coarse_node)))
    hi,g,shapes=shape.read(a,model,rules[1],fields,axis)
    high,fine_ok=observed(model,solver,old,phase,coarse_node,g,hi)
    dx=xs-xf
    true_chord=dict(stalled_minus_common_coeff_l2=float(np.linalg.norm(dx)),
        G5_common_gradient_dot_common_to_stalled_J=float(fields['zero']['g']@dx/1000),
        G5_stalled_gradient_dot_common_to_stalled_J=float(fields['stalled45']['g']@dx/1000),
        existing_G5_stalled_minus_common_energy_J=float(fields['stalled45']['doc']['G5']['total_J']-
            fields['zero']['doc']['G5']['total_J']))
    radial.save(result,dict(schema='q151-H060-real-L2-phase45-active-correction-v1',contract=sig,complete=True,
        genuine_history='actual signed 30 to 35 to 40 to failed 45, then active correction from the failed coefficients',
        input_G5_gradient_checks=source,field=rec['field'],source_natural_metric=metric,stages=stages,
        G3=coarse,G5=high,source_quadrature=paths.separate(coarse,high,phase),actual_field_comparisons=shapes,
        dual_rule_phase_stationarity=bool(ok and fine_ok),old_stalled_field_passed=False,common_zero_substituted=False,
        signed_chord=true_chord,fixed_section_full_spectrum_measured=False,
        continuum_branch_uniqueness_or_strict_complementarity_claimed=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=260.)
    parser.add_argument('--max-steps',type=int,default=65)
    parser.add_argument('--resume')
    parser.add_argument('--stream',action='store_true')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,'Changed signed active plan')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as workdir:
            work(a,json.loads(a.plan.read_bytes()),Path(workdir))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
