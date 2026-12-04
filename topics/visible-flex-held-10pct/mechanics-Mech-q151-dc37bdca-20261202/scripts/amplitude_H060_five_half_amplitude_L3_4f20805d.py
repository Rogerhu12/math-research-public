"""Test the five signed L2 half-amplitude fields in the nested broad L3 section and correct only failed G3 states."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import amplitude_H060_five_half_amplitude_L3_inputs_4f20805d as inputs
import amplitude_multithickness_source_corrector_4f20805d as corrector
import amplitude_multithickness_registered_sweeps_4f20805d as sweep
from fold_source_checkpoint_4f20805d import reference_probes, max_relative

local, radial, spectra, nested, require = inputs.local, inputs.radial, inputs.spectra, inputs.nested, inputs.require
MATERIAL=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
PHYSICS=(*MATERIAL,'maximum_surface_abs','C_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm')


def compare(a,b):
    output={}
    for name in PHYSICS:
        x,y=float(a[name]),float(b[name])
        delta=abs(y-x)
        output[name]=dict(coarse=x,fine=y,absolute_difference=delta,
                          relative_to_abs_fine=delta/abs(y) if y else None,
                          passes_2pct=bool(delta<=.02*abs(y)) if y else None)
    return output


def observe(old,new,case,x,raw):
    row=case['row']
    fixed=row['target_mm'] is not None
    off,A,_,_,_,lift,D,_=old.control(row['degree'],fixed)
    obs=local.assess(new.s,new,D,lift,row,x,raw['gradient'],raw['observables'])
    obs['maximum_surface_abs']=max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
    return obs


def usable(obs):
    return bool(obs['stationarity_pass'] and obs['retained_L2_reference_projected_inf']<=radial.GATE and
                obs['constraint_pose_pass'] and obs['registration_min_eigen_mm2']>0 and obs['min_area_ratio']>0)


def resume(a,sig,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    index=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}'/'run.json').read_bytes())
    require(index['script_sha256']==radial.sha(Path(__file__)),'Different continuation or sampling solver')
    names=[k for k in index['outputs'] if k.startswith(('points/','G3_embedded/','G5_final/','results/'))
           or k in ('source.json','initial_G3.json','run_summary.json')]
    require('source.json' in names,'Missing signed previous section')
    got,proof=spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((got/'source.json').read_bytes())['contract']==sig,'Different field set or physical section')
    for name in names:
        require(radial.sha(got/name)==proof['members'][name],'Corrupt signed continuation data')
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(got/name,dest)


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed source or displacement operator')
    lower,model,cases,setup=inputs.recover(a,p,tmp)
    rules=[radial.RadialRule(model._geom,*args) for args in radial.RULES]
    controls={n:dict(row=v['row'],field=v['source']['field']['x_sha256'],embedded=radial.digest(v['x']),
                     original_node=v['source']['node_contract']) for n,v in cases.items()}
    sig=nested.signature(dict(request=a.plan_sha,entry=radial.sha(Path(__file__)),parents=controls,
                         source_metric=setup['metric_sha256'],old_indices=radial.digest(model.parent_indices)))
    resume(a,sig,tmp)
    def write(file,obj):
        # The physical code returns NumPy scalar comparisons and control coordinates.
        def native(value):
            if isinstance(value,np.generic):
                return value.item()
            raise TypeError(str(type(value)))
        radial.save(file,json.loads(json.dumps(obj,default=native,allow_nan=False)))
    write(a.out/'source.json',dict(contract=sig,controls=controls,geometry=setup,rules=[r.meta for r in rules]))
    coarse=radial.SplitQuadrature(model,rules[0],not a.stream)
    lower_solver=radial.PathSolver(lower,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    target_solver=radial.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    probes=reference_probes(model.size)
    _,_,actual=coarse.evaluate(np.zeros(model.size),list(probes.T))
    error=max_relative(model._reference@probes,np.column_stack(actual))
    require(error<2e-8,'The recovered h=.6 reference does not reproduce the measured source actions')
    a.current_G3_layout=nested.signature(rules[0].meta)
    points={n:dict(x=v['x'],h=v['h']) for n,v in cases.items()}
    initial=sweep.raw_read(a.out/'G3_embedded'/a.current_G3_layout,
        nested.signature(dict(contract=sig,rule=rules[0].meta)),coarse,points,a.deadline)
    init={}
    for name,case in cases.items():
        obs=observe(lower_solver,target_solver,case,case['x'],initial[name])
        original=case['original']['G3']
        # Physical energy and strains should reproduce the retained same-x solution.
        require(all(abs(obs[k]-original[k])<=1e-13+1e-7*abs(original[k]) for k in MATERIAL) and
                abs(obs['C_mm']-original['C_mm'])<=1e-8 and abs(obs['S_mm']-original['S_mm'])<=1e-8,
                'Different physical parent on its original material section')
        _,_,_,_,_,_,D,_=lower_solver.control(case['row']['degree'],True)
        projected=D.T@initial[name]['gradient'][model.parent_indices]
        norm_old=float(np.linalg.norm(projected))
        init[name]=dict(parent=case['source'],six_jet_embedding=case['transfer'],observables=obs,passed=usable(obs),
            original_reported_G3_inf=original['projected_inf'],observed_retained_l2=norm_old,
            added_complement_dual_norm_estimate=np.sqrt(max(0.,obs['projected_l2']**2-norm_old**2)),
            complement_is_diagnostic_only=True)
    write(a.out/'initial_G3.json',dict(contract=sig,native_reference_action_relative=error,cases=init))
    stable={}
    status={}
    native0=None
    for name,case in cases.items():
        folder=a.out/'points'/name
        folder.mkdir(parents=True,exist_ok=True)
        contract=nested.signature(dict(bank=sig,name=name,point=controls[name]))
        rec=dict(contract=contract,original=case['source'],actual_previous_parent=case['source']['field'],history=[])
        pointer=folder/'progress.json'
        paused=(pointer.exists() and json.loads(pointer.read_bytes()).get('status') not in
                ('G3_assessed','G3_physical_check_failed','G3_line_search_stalled'))
        if (not init[name]['passed'] or paused) and native0 is None:
            H=corrector.cartesian_tangent(model,np.zeros(model.size))
            native0=(H+H.T)*.5
            del H
        x,record=corrector.correct(a,folder,rec,case['x'],case['row'],target_solver,lower_solver,
                            coarse,native0,initial[name])
        status[name]=dict(status=record['status'],G3_valid=record['G3_valid'],resulting_x=record['field']['x_sha256'],
                          physically_changed=radial.digest(x)!=initial[name]['identity'],iteration=record['field']['iteration'])
        if record['G3_valid']:
            stable[name]=dict(x=x,h=case['h'],rec=record)
    del coarse,native0
    fine=radial.SplitQuadrature(model,rules[1],False)
    (a.out/'results').mkdir(exist_ok=True)
    g5=a.out/'G5_final'
    g5.mkdir(exist_ok=True)
    roster_file=g5/'rosters.json'
    rosters=json.loads(roster_file.read_bytes()) if roster_file.exists() else []
    have={n:digest for group in rosters for n,digest in group.items()}
    require(all(n in stable and radial.digest(stable[n]['x'])==v for n,v in have.items()),
            'An already assessed G3 physical field changed on recovery')
    added={n:radial.digest(v['x']) for n,v in stable.items() if n not in have}
    if added:
        rosters.append(added)
        radial.save(roster_file,rosters)
    summaries={}
    for i,group in enumerate(rosters):
        group_sig=nested.signature(dict(contract=sig,rule=rules[1].meta,fields=group))
        fp=g5/f'group-{i}'/group_sig
        selected={n:stable[n] for n in group}
        measured=sweep.raw_read(fp,group_sig,fine,selected,a.deadline)
        for name,z in measured.items():
            case=cases[name];rec=stable[name]['rec']
            high=observe(lower_solver,target_solver,case,stable[name]['x'],z)
            low=rec['G3'].copy()
            low['maximum_surface_abs']=max(low['quadrature_exterior_abs'],low['quadrature_interior_abs'])
            low['retained_L2_reference_projected_inf']=low.pop('old_L1_reference_projected_inf')
            low['retained_L2_affine_lift_reactions_N']=low.pop('old_L1_affine_lift_reactions_N')
            parent=case['original']['G5'].copy()
            parent['maximum_surface_abs']=max(parent['quadrature_exterior_abs'],parent['quadrature_interior_abs'])
            candidate=compare(parent,high)
            consistency=compare(low,high)
            namefile=a.out/'results'/(name+'.json')
            write(namefile,dict(contract=sig,actual_parent=case['source'],embedding=case['transfer'],new_field=rec['field'],
                original_fixed_L2_G5=parent,corrected_L3_G3=low,actual_L3_G5=high,embedded_L3_G3=init[name],
                L2_to_L3_same_control=candidate,G3_to_G5=consistency,source_stationarity_both=usable(low) and usable(high),
                source_gradient_location=dict(folder=str(fp.relative_to(a.out)),cursor_sha256=radial.sha(fp/'cursor.json')),
                new_physical_correction_steps=rec['field']['iteration'],angular_source_256_checked=False,
                deformed_spectrum_measured=False,scope='One fixed-amplitude interior control on its actual L2 history, continued in broad L3/M5/F15.'))
            summaries[name]=dict(file=str(namefile.relative_to(a.out)),sha256=radial.sha(namefile),
               source_stationarity_both=usable(low) and usable(high),state=rec['field'],passed_L2_to_L3={
                   k:v['passes_2pct'] for k,v in candidate.items()},passed_G3_to_G5={k:v['passes_2pct'] for k,v in consistency.items()})
    write(a.out/'run_summary.json',dict(contract=sig,parent_states=len(cases),original_L2_equilibria_recomputed=0,
        complete_source_assessments=len(summaries),G3_state_status=status,observations=summaries,
        fresh_natural_matrix_assemblies=0,original_metric_HVP_relative=error))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--stream',action='store_true')
    parser.add_argument('--minutes',type=float,default=273)
    parser.add_argument('--max-steps',type=int,default=75)
    parser.add_argument('--resume')
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        p=inputs.signed(a.base,a.plan,a.plan_sha)
        require(0<a.minutes<float('inf') and a.max_steps>0,'Invalid correction budget')
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            run(a,p,Path(temp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',kind=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
