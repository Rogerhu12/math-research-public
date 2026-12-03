"""Meet independent H060 L2 path segments at five new common amplitudes; keep both histories."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H060_meeting_fields_4f20805d as reading
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

active=reading.active
radial=active.radial
require=active.require


def restore(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/('extension-'+att+'-'+case)/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong two-sided continuation entry')
    names=[n for n in mf['outputs'] if n in ('identity.json','summary.json') or n.startswith(('points/','fine/','pairs/'))]
    folder,proof=active.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'identity.json').read_bytes())['contract']==sig,'Different two-sided parent history')
    for n in names:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,dest)
    radial.save(a.out/'restore.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(names)))


def run(a,p,tmp):
    require(p['source_gate']==radial.GATE and p['adjacent_fraction']==.02,'Different original engineering gates')
    physical=active.geo.load_signed(a.base,p['model_plan'],p['model_plan_sha256'])
    _,old,model,_=active.geo.hierarchy(a,physical)
    fields=reading.source(a,p,tmp,model)
    rules=[radial.RadialRule(model._geom,*spec) for spec in radial.RULES]
    sig=active.nested.signature(dict(request=a.plan_sha,driver=radial.sha(Path(__file__)),
        reader=radial.sha(Path(reading.__file__)),material_ring=model.grid.q[model.rings].tolist(),
        parents=[v['doc']['field']['x_sha256'] for v in fields.values()],
        original_shoulder=rules[0].meta['original_shoulder_knots_sha256']))
    restore(a,sig,tmp)
    shared=radial.SplitQuadrature(model,rules[0],not a.stream)
    model._reference,identity=reading.saved_metric(a,p,model,shared,tmp)
    old._reference=model._reference[np.ix_(model.parent_indices,model.parent_indices)]
    a.current_G3_layout=identity['current_layout']
    radial.save(a.out/'identity.json',dict(contract=sig,source_metric=identity,plan_sha256=a.plan_sha,
        full_coordinates=model.size,old_endpoints_reoptimized=0,source_groups=p['source_groups']))
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver,retained=radial.PathSolver(model,opts),radial.PathSolver(old,opts)
    q=active.sweep.MaterialRule(shared,model)
    zero=cartesian_tangent(model,np.zeros(model.size))
    zero=(zero+zero.T)/2
    pending={}
    summary={}
    (a.out/'pairs').mkdir(exist_ok=True)
    for spec in p['meetings']:
        degree=spec['angle']
        name='a'+str(degree)
        left,right=spec['ends']
        L,R=[fields[e['label']]['x'] for e in (left,right)]
        require(right['index']==left['index']+1 and left['degree']==right['degree']==degree and
                abs((left['C_mm']-right['C_mm'])-model.natural_C/24)<1e-8 and
                right['actual_parent']!=left['field']['x_sha256'],'Different adjacent amplitude or truly connected parent')
        endC=[left['C_mm'],right['C_mm']]
        midpoint=sum(endC)/2
        row=dict(degree=degree,target_mm=midpoint)
        node=active.nested.signature(dict(contract=sig,angle=degree,C=midpoint,parents=[left['field'],right['field']]))
        result=a.out/'pairs'/(name+'.json')
        if result.is_file():
            previous=json.loads(result.read_bytes())
            require(previous['node']==node,'Different completed seam')
            if previous.get('complete'):
                summary[name]=previous['status']
                continue
        xs=[active.corrector.seed(model,solver,row,state) for state in (L,R)]
        ys=[model.jets(x)[0] for x in (L,R,*xs)]
        preview=dict(physical_norm_definition='proper Kabsch, original A area, mm',
            native_endpoint_shapes=reading.shape(ys[0],ys[1],model.s.weights),
            native_common_control_predictor_shapes=reading.shape(ys[2],ys[3],model.s.weights),
            actual_parent_is_left=False,same_projected_start=np.array_equal(xs[0],xs[1]),
            parent_C_mm=endC,common_target_C_mm=midpoint,
            G5_endpoint_reactions_N=[v['snapshot_C_reaction_N'] for v in (left,right)],
            G5_energy_secant_N=1000*(right['snapshot_current_G5_J']-left['snapshot_current_G5_J'])/(endC[1]-endC[0]))
        rc={}
        zs={}
        for side,state,seed,ep in zip(('L','R'),(L,R),xs,(left,right),strict=True):
            if side=='R' and preview['same_projected_start']:
                rc[side],zs[side]=rc['L'],zs['L']
                continue
            folder=a.out/'points'/name/side
            folder.mkdir(parents=True,exist_ok=True)
            initial=active.nested.signature(dict(node=node,side=side,actual_parent=ep['field'],target_C_mm=midpoint))
            rec=dict(contract=initial,original=ep['field'],actual_previous_parent=ep['field'],history=[],
                     actual_new_seed_sha256=radial.digest(seed))
            zs[side],rc[side]=active.corrector.correct(a,folder,rec,seed,row,solver,retained,q,zero,None)
        report=dict(node=node,degree=degree,target_C_mm=midpoint,common_scope='same 48 material rows and same L2 M5 source',
                    parent_producers=[p['source_groups'][e['group']]['producer'] for e in (left,right)],
                    endpoints=[left['field'],right['field']],control_and_shape_before_relaxation=preview,
                    midpoint_fields={s:r['field'] for s,r in rc.items()},
                    G3={s:r['G3'] for s,r in rc.items()},G3_status={s:r['status'] for s,r in rc.items()},
                    duplicated_relaxation_skipped_if_predictors_equal=preview['same_projected_start'],
                    complete=False,original_endpoint_solves=0)
        if all(v['G3_valid'] for v in rc.values()):
            report['status']='pending_G5'
            pending[name]=dict(L=L,R=R,ZL=zs['L'],ZR=zs['R'],row=row,report=report)
        else:
            retry=any(r['status']=='G3_iteration_budget' for r in rc.values())
            report.update(complete=not retry,status='G3_numeric_budget' if retry else 'G3_unresolved',
                          history_meeting=False)
        radial.save(result,report)
        summary[name]=report['status']
        radial.save(a.out/'summary.json',dict(contract=sig,states=summary,full_path_stability_verified=False))
    del shared,q,zero
    gc.collect()
    values=reading.fine(a,model,rules[1],pending,sig)
    for name,v in values.items():
        group=pending[name]
        row=group['row']
        report=group['report']
        hi={}
        passes={}
        compare={}
        for i,side in enumerate(('L','R')):
            z=group['Z'+side]
            hi[side],passes[side]=active.observed(model,solver,retained,row,z,v['g'][i],v['obs'][i])
            compare[side]=active.paths.separate(report['G3'][side],hi[side],row)
        joint=active.paths.separate(hi['L'],hi['R'],row)
        motion=min(v['shapes'][k]['registered_RMS_mm'] for k in ('left_motion','right_motion'))
        clash=v['shapes']['meeting']['registered_RMS_mm']
        ratio=clash/motion if motion>0 else None
        def listed(comp):
            return comp['energy_force_amplitude_2pct'] and comp['membrane_and_cross_surface_peak_2pct'] and all(
                comp['each_physical_face_2pct'].values())
        energies=all(bool(passes[s] and listed(compare[s])) for s in ('L','R'))
        state_match=bool(energies and listed(joint))
        report.update(complete=True,status='evaluated',G5=hi,G5_correction_valid=passes,G3_G5=compare,
            same_control_L_and_R_G5=joint,actual_G5_shapes=v['shapes'],
            shape_RMS_discrepancy_to_smaller_actual_halfstep_motion=ratio,
            same_control_solutions_agree_in_listed_observables=state_match,
            history_meeting_at_engineering_resolution=bool(state_match and (np.array_equal(group['ZL'],group['ZR']) or
                                                        (ratio is not None and ratio<=.02))),
            unique_branch_or_basin_proven=False,fixed_section_deformed_spectrum_computed=False,
            scope='A two-sided match is local evidence at the new common control. The normalized shape discrepancy is measured against the smaller actual endpoint-to-midpoint displacement. Each sub-equilibrium retains its own physical checks.')
        radial.save(a.out/'pairs'/(name+'.json'),report)
        summary[name]=dict(status=report['status'],history_meeting=report['history_meeting_at_engineering_resolution'],
                          shape_ratio=ratio)
    radial.save(a.out/'summary.json',dict(contract=sig,states=summary,actual_original_endpoints_reoptimized=0,
        verified_global_uniqueness=False,complete_fixed_section_spectra=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--stream',action='store_true')
    parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--max-steps',type=int,default=65)
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Different signed midpoint request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
