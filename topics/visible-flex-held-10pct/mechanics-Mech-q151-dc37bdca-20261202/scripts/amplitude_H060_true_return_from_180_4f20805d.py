"""Follow the decreasing physical azimuth history from the signed 180 degree field through 135 degrees."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
import numpy as np

import amplitude_H060_actual_phase_release_from_135_4f20805d as forward
import amplitude_H060_return_phase_material_pairs_4f20805d as measured
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

active=forward.active
radial=active.radial
require=active.require


def forward_fields(a,p,tmp):
    original=p['outward']
    run,att,case,_,_=original['producer'].split('/')
    mp=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mp)==original['manifest_sha256'],'Wrong outward source run')
    mf=json.loads(mp.read_bytes())
    req=['phase_summary.json']
    for c in original['states']:
        req.extend((c['doc'],c['field']['member'],c['G3_force']['member'],c['G5_force']['member']))
    root,proof=active.spectrum.fetch_members(a,original['producer'],req,tmp)
    require(proof['members']['phase_summary.json']==original['summary_sha256'],'Wrong outward phase table')
    ss=json.loads((root/'phase_summary.json').read_bytes())
    require(ss['independent_G5_stationarity_prefix_deg']==180 and ss['all_new_angles_pass_relative_source_gates'],'Outgoing history unqualified')
    vals={}
    for c,v in zip(original['states'],ss['states'],strict=True):
        n=c['degree']
        d=json.loads((root/c['doc']).read_bytes())
        f=c['field']
        require(v['degree']==d['degree']==n and v['field']==d['field']==f and d['L2_source_qualified'] and
           mf['outputs'][f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'] and
           proof['members'][c['doc']]==v['source_result_SHA256']==c['result_sha256'] and
           proof['members'][f['member']]==f['npz_sha256'],'Different outgoing angle or coefficients')
        x=active.nested.checked_x(root/f['member'],f['x_sha256'],d['node_contract'])
        grad={}
        for l in ('G3','G5'):
            g=c[l+'_force']
            require(d[l+'_force']==g and proof['members'][g['member']]==g['npz_sha256'],'Wrong outward gradient pointer')
            with np.load(root/g['member'],allow_pickle=False) as z:
                grad[l]=z['g'].copy()
                require(grad[l].shape==x.shape==(2985,) and radial.digest(grad[l])==g['g_payload_sha256'],'Wrong outgoing full physical gradient')
        vals[n]=dict(x=x,field=f,g=grad,G3=d['G3'],G5=d['G5'],node=d['node_contract'])
    return vals


def resume(a,sig,tmp):
    if not a.resume:return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong decreasing-history producer')
    names=[n for n in mf['outputs'] if n in ('source.json','phase_summary.json','actual_180_to_A.json') or
           n.startswith(('points/','G5/'))]
    src,proof=active.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((src/'source.json').read_bytes())['contract']==sig,'Wrong actual 180 degree field or history')
    for n in names:
        path=a.out/n;path.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src/n,path)
    radial.save(a.out/'restoration.json',dict(source_manifest=proof['receipt_sha256'],members=len(names)))


def source(a,p,tmp):
    require(p['return_degrees']==list(range(175,134,-5)) and p['starting_angle_deg']==180,'Wrong decreasing angle sequence')
    arc=active.geo.load_signed(a.base,p['signed_arc_plan'],p['signed_arc_plan_sha256'])
    arc_result=active.geo.load_signed(a.base,p['verified_arc'],p['verified_arc_sha256'])
    x0,g0,model,solver,old,doc=forward.arc.source(a,arc,tmp)
    require(arc_result['original_field']==arc['field'] and arc_result['consecutive_grid_last_deg']==135,
            'Different signed past arc at 135')
    states=forward_fields(a,p,tmp)
    at135={}
    for level in ('G3','G5'):
        at135[level],ok=active.observed(model,solver,old,dict(degree=135,target_mm=None),x0,g0[level],doc[level])
        require(ok,'Original 135 degree arc no longer passes its actual rotated control')
    states[135]=dict(x=x0,field=arc['field'],g=g0,G3=at135['G3'],G5=at135['G5'],node=doc['contract'])
    require(set(states)==set(range(135,181,5)) and states[180]['field']==p['physical_start'],'Wrong descending start')
    sig=active.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),helper=radial.sha(Path(measured.__file__)),
        body=doc['source_natural_metric']['physical_matrix_sha256'],release=radial.sha(Path(forward.__file__))))
    resume(a,sig,tmp)
    radial.save(a.out/'source.json',dict(contract=sig,plan_sha256=a.plan_sha,actual_180=states[180]['field'],
        analytical_A_not_used_as_start=True,former_outward_fields_checked=sorted(states),natural_metric_reused=True))
    rules=[radial.RadialRule(model._geom,*r) for r in radial.RULES]
    a.current_G3_layout=active.nested.signature(dict(rule=rules[0].meta,layout=active.sweep.bank.layout(model)))
    coarse=radial.SplitQuadrature(model,rules[0],not a.stream)
    q=active.RecordedRule(coarse,model)
    native=cartesian_tangent(model,np.zeros(model.size));native=(native+native.T)/2
    checked={radial.digest(v['x']):v for v in states.values()}
    initial=states[180]
    previous=initial
    stages={}
    for theta in p['return_degrees']:
        folder=a.out/'points'/f'return_a{theta}'
        folder.mkdir(parents=True,exist_ok=True)
        row=dict(degree=theta,target_mm=None)
        seed=forward.next_seed(model,solver,theta,previous['x'])
        step=active.nested.signature(dict(origin=sig,theta=theta,incoming=previous['field']['x_sha256']))
        rec=dict(contract=step,original=p['physical_start'],actual_previous_parent=previous['field'],history=[],
                 signed_outgoing_comparison=states[theta]['field'])
        same=checked.get(radial.digest(seed))
        pre=None if same is None else dict(identity=radial.digest(seed),gradient=same['g']['G3'],observables=same['G3'])
        x,r=active.corrector.correct(a,folder,rec,seed,row,solver,old,q,native,pre)
        g3=forward.record_force(a,q,x,r,folder,pre)
        known=checked.get(radial.digest(x))
        stages[theta]=dict(x=x,field=r['field'],opposite=states[theta]['x'],outward=states[theta],
            previous=previous['x'],incoming=previous['field'],rec=r,row=row,folder=folder,G3_force=g3,
            existing_fine=None if known is None else dict(g=known['g']['G5'],obs=known['G5']))
        if not r['G3_valid']:break
        previous=dict(x=x,field=r['field'])
    del coarse,q,native
    gc.collect()
    # The measured 180-degree physical shape is compared with the exact natural map on the same material surface.
    natural=np.zeros_like(initial['x'])
    groups=dict(stages)
    groups['180_vs_A']=dict(x=initial['x'],previous=states[175]['x'],opposite=natural,
                           existing_fine=dict(g=initial['g']['G5'],obs=initial['G5']))
    raw=measured.process(a,model,rules[1],sig,groups)
    radial.save(a.out/'actual_180_to_A.json',dict(physical_180=initial['field'],analytic_A_x_sha256=radial.digest(natural),
          C_S_at_180_mm=[initial['G5']['C_mm'],initial['G5']['S_mm']],G5=raw['180_vs_A']['shapes'],
          analytic_start_replacement=False))
    out=[]
    stationary=observed=True
    for theta,s in stages.items():
        r=s['rec'];f=raw[theta]
        high,good=active.observed(model,solver,old,s['row'],s['x'],f['fine']['g'],f['fine']['obs'])
        signed=active.paths.separate(r['G3'],high,s['row'])
        relative=bool(signed['energy_force_amplitude_2pct'] and signed['membrane_and_cross_surface_peak_2pct'] and
                      all(signed['each_physical_face_2pct'].values()))
        stationary=bool(stationary and r['G3_valid'] and good)
        observed=bool(observed and stationary and relative)
        gp=s['folder']/'G5_force.npz'
        active.sweep.write_npz(gp,g=f['fine']['g'])
        g5=dict(member=str(gp.relative_to(a.out)),npz_sha256=radial.sha(gp),g_payload_sha256=radial.digest(f['fine']['g']))
        outward=s['outward']['G5']
        diag={}
        for k in ('C_mm','S_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'):
            delta=float(high[k]-outward[k])
            diag[k]=dict(outward=outward[k],returning=high[k],signed_return_minus_outward=delta,
                         relative_to_abs_returning=abs(delta/high[k]) if high[k]!=0. else None)
        point=dict(degree=theta,node_contract=r['contract'],field=s['field'],incoming=s['incoming'],outward_field=s['outward']['field'],
                   signed_start=p['physical_start'],source_G3_status=r['status'],G3_force=s['G3_force'],G5_force=g5,
                   G3=r['G3'],G5=high,source_quadrature=signed,source_qualified=bool(r['G3_valid'] and good),
                   same_control_outward_differences=diag,G5_displacements=f['shapes'],fine_source_force_reused=f['original_fine_reused'],
                   complete_deformed_tangent_measured=False)
        dest=s['folder']/'return_point.json';radial.save(dest,point)
        out.append(dict(degree=theta,field=s['field'],incoming=s['incoming'],outward=s['outward']['field'],
            point=str(dest.relative_to(a.out)),sha256=radial.sha(dest),stationary_prefix=stationary,
            relative_observables_prefix=observed,C_mm=high['C_mm'],torque_Nm=high['torque_Nm'],U_J=high['total_J'],
            registered_same_angle_distance_mm=f['shapes']['versus_outgoing']['registered_RMS_mm']))
        radial.save(a.out/'phase_summary.json',dict(decreasing_true_180_history=True,states=out,
            source_stationary_through_135=bool(theta==135 and stationary),
            relative_source_observables_through_135=bool(theta==135 and observed),remaining_135_to_0_assessed=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','plan'):parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=270)
    parser.add_argument('--max-steps',type=int,default=65)
    parser.add_argument('--stream',action='store_true')
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Wrong return request')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:source(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)));raise


if __name__=='__main__':main()
