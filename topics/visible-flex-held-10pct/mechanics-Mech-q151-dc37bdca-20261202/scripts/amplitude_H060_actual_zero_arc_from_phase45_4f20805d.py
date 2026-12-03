"""Use the two archived entire physical gradients to test the actual alpha45 field on its zero-amplitude arc."""
import argparse
import csv
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np

import amplitude_H060_phase45_actual_active_correction_4f20805d as active

radial=active.radial
require=active.require


def source(a,p,tmp):
    run,att,case,_,_=p['producer'].split('/')
    manifest=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(manifest)==p['receipt_sha256'],'Different signed 45-degree producer')
    mf=json.loads(manifest.read_bytes())
    require(mf['source_sha']==p['source_sha'] and mf['script_sha256']==p['source_script_sha256'] and
            mf['solver_step']=='success','Wrong active-set computation')
    names=set(p['source_members'])
    metric_parent=str(Path(p['H0_index']).parent)+'/'
    names.update(n for n in mf['outputs'] if n.startswith(metric_parent))
    folder,proof=active.spectrum.fetch_members(a,p['producer'],sorted(names),tmp)
    require(all(proof['members'][n]==sha for n,sha in p['source_members'].items()),'Different signed physical input')
    obj=json.loads((folder/'active45.json').read_bytes())
    doc=json.loads((folder/p['G3_progress']).read_bytes())
    key=obj['field']['x_sha256']
    require(obj['complete'] and obj['dual_rule_phase_stationarity'] and not obj['common_zero_substituted'] and
            obj['contract']==p['active_contract'] and obj['field']==doc['field']==p['field'] and doc['G3_valid'] and
            mf['outputs'][doc['field']['member']]['npy_raw_payload_sha256']['x.npy']==key,'Wrong corrected branch field')
    x=active.nested.checked_x(folder/doc['field']['member'],key,doc['contract'])
    p3=json.loads((folder/p['G3_pointer']).read_bytes())
    p5=json.loads((folder/p['G5_pointer']).read_bytes())
    require(p3['contract']==doc['contract'] and p3['x_sha256']==key and p3['file_sha256']==proof['members'][p['G3_gradient']] and
            p5['sha256']==proof['members'][p['G5_gradient']] and p5['blocks']==556 and
            obj['actual_field_comparisons']['new_G5_energy_gradients']==1 and
            obj['actual_field_comparisons']['fields']['corrected']==key,'Wrong gradient-to-field association')
    with np.load(folder/p['G3_gradient'],allow_pickle=False) as z:
        g3=z['gradient']
    with np.load(folder/p['G5_gradient'],allow_pickle=False) as z:
        g5=z['g']
        require(int(z['done'])==556 and np.allclose(z['energy'],[obj['G5']['membrane_J'],obj['G5']['bending_J']],
                rtol=1e-12,atol=1e-15),'Different same-field G5 integration')
    require(g3.shape==g5.shape==x.shape==(2985,) and radial.digest(g3)==p3['gradient_sha256']==p['G3_payload_sha256']
            and radial.digest(g5)==p['G5_payload_sha256'],'Wrong saved full-gradient bytes')
    shape=active.geo.load_signed(a.base,p['source_plan'],p['source_plan_sha256'])
    _,old,model,basis=active.geo.hierarchy(a,shape)
    require(model.grid.q[model.rings].tolist()==shape['ring_q'],'Different original measurement circle')
    active.corrector.verify_witness(SimpleNamespace(out=folder),doc,model,dict(degree=45,target_mm=0.),x)
    index=json.loads((folder/p['H0_index']).read_bytes())
    mats,audit=active.sweep.take_metric(folder,index['identity'],model.size)
    model._reference=mats['direct']
    require(radial.digest(model._reference)==obj['source_natural_metric']['physical_matrix_sha256']==
            audit['physical_matrix_sha256'] and audit['source_blocks']==328,'Changed physical natural metric')
    old._reference=model._reference[np.ix_(model.parent_indices,model.parent_indices)]
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    return x,{'G3':g3,'G5':g5},model,active.radial.PathSolver(model,opts),active.radial.PathSolver(old,opts),obj


def harmonic_extrema(F,lo,hi):
    a,b=np.deg2rad(2*np.array([lo,hi],dtype=float))
    phi=np.arctan2(F[1],F[0])
    candidates=[a,b]+[phi+j*np.pi for j in range(-5,6) if a<phi+j*np.pi<b]
    values=[float(F@np.array([np.cos(t),np.sin(t)])) for t in candidates]
    return min(values),max(values)


def dual(solver,g):
    _,A=solver.s.projected_equator(0.)
    B=A@solver.W
    v=solver.W.T@g
    # The minimum-natural-norm amplitude lift on the two canonical controls is pinv(B).
    T=np.linalg.pinv(B)
    F=T.T@v
    remainder=v-B.T@F
    p=float(np.linalg.norm(remainder))
    bmax=float(np.linalg.norm(B,ord=2))
    err=64*np.finfo(float).eps*len(v)*(np.linalg.norm(v)+np.linalg.norm(B.T@F))
    return dict(F=F,dual_l2=p+err,radial_norm_upper=bmax,g_error=float(err),
                force_roundoff=float(64*np.finfo(float).eps*len(v)*np.linalg.norm(abs(T).T@abs(v))))


def bounds(u,lo,hi):
    mn,mx=harmonic_extrema(u['F'],lo,hi)
    # In whitened coordinates a unit radial vector is T@e/||T@e||;
    # the fixed-C,S gradient is orthogonal to it. 1/||T@e|| <= ||B||_2.
    lower=mn-u['force_roundoff']
    neg=min(0.,lower)*u['radial_norm_upper']
    return dict(minimum_N=mn,maximum_N=mx,min_force_minus_roundoff_N=lower,
                active_projected_l2_upper=float(np.hypot(u['dual_l2'],neg)))


def run(a,p,tmp):
    require(p['degrees']==list(range(45,141,5)) and p['G']==radial.GATE,'Different arc or engineering residual gate')
    x,grads,model,solver,old,doc=source(a,p,tmp)
    off,J=model.projected_equator(0.)
    harmonic=off+J@x
    max_control=float(np.linalg.norm(harmonic))
    pose=float(max(abs(model.gauge@x)))
    require(max(max_control,pose)<=1e-8,'Different active amplitude or body registration')
    refs={}
    for rule,g in grads.items():
        refs[rule]=dict(full=dual(solver,g),retained=dual(old,g[model.parent_indices]))
    intervals=[]
    for lo,hi in zip(p['degrees'][:-1],p['degrees'][1:]):
        parts={n:{k:bounds(u,lo,hi) for k,u in vv.items()} for n,vv in refs.items()}
        allparts=[v for vv in parts.values() for v in vv.values()]
        intervals.append(dict(degrees=[lo,hi],by_source_and_space=parts,
            entire_interval_first_order_sufficient=bool(all(v['active_projected_l2_upper']<=p['G'] for v in allparts)),
            positive_radial_margin_both_rules_and_metrics=bool(all(v['min_force_minus_roundoff_N']>p['strict_margin_reference_N']
                for v in allparts))))
    rows=[]
    for degree in p['degrees']:
        phase=dict(degree=degree,target_mm=None)
        # Exact PathSolver coordinates measure both infinity gates at each requested five-degree angle.
        _,_,_,_,_,L,D,_=old.control(degree,False)
        for rule,g in grads.items():
            raw=radial.assess(model,solver,phase,x,g)
            kept=active.local.old_subspace(D,L,model,phase,x,g)
            fixed=bool(raw['active_C_nonnegative'] and raw['constraint_pose_pass'])
            for key,u in refs[rule].items():
                actual=raw['projected_inf'] if key=='full' else kept['old_L1_reference_projected_inf']
                bound=bounds(u,degree,degree)['active_projected_l2_upper']
                require(actual<=bound+1e-9,'Closed-form bound contradicts the real solver basis at '+str(degree))
            F=refs[rule]['full']['F']
            t=np.deg2rad(2.*degree)
            c,s=np.cos(t),np.sin(t)
            fC=float(F@[c,s])
            fS=float(F@[-s,c])
            require(abs(fC-raw['boundary_reaction_N'])<=1e-8,'Radial force rotation or normalization changed')
            if degree==45:
                for k in ('projected_inf','boundary_reaction_N','C_mm','S_mm'):
                    require(abs(raw[k]-doc[rule][k])<=1e-8,'Actual 45-degree field or frame did not replay')
                require(abs(kept['old_L1_reference_projected_inf']-doc[rule]['old_L1_reference_projected_inf'])<=1e-8,
                        'Retained 45-degree residual did not replay')
            vals=doc[rule]
            rows.append(dict(degree=degree,rule=rule,x_sha256=radial.digest(x),C_mm=raw['C_mm'],S_mm=raw['S_mm'],
                torque_Nm=raw['torque_Nm'],radial_reaction_N=fC,S_reaction_N=fS,full_inf=raw['projected_inf'],
                retained_inf=kept['old_L1_reference_projected_inf'],KKT=bool(fixed and raw['stationarity_pass'] and
                kept['old_L1_reference_projected_inf']<=p['G']),U_J=vals['total_J'],Um_J=vals['membrane_J'],
                Ub_J=vals['bending_J'],mid_abs=vals['quadrature_mid_abs'],out_abs=vals['quadrature_exterior_abs'],
                in_abs=vals['quadrature_interior_abs']))
    angles=[r for r in p['degrees'] if all(z['KKT'] for z in rows if z['degree']==r)]
    consecutive=45
    for d in p['degrees'][1:]:
        if d not in angles:
            break
        consecutive=d
    table=a.out/'actual_same_field_phase.csv'
    with table.open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    radial.save(a.out/'actual_zero_arc.json',dict(schema='q151-true-phase45-same-field-rotating-control-v1',
        producer=p['producer'],source_receipt_sha256=p['receipt_sha256'],original_field=doc['field'],
        original_source_contract=doc['contract'],input_M5_L2_definition_sha256=p['source_plan_sha256'],
        original_control_max_abs_all_angles_mm=max_control,body_frame_residual=pose,table_sha256=radial.sha(table),
        exact_grid_first_order_pass_deg=angles,consecutive_grid_last_deg=consecutive,source_rules=['G3','G5'],
        continuous_intervals=intervals,dual_by_rule={r:{k:{**u,'F':u['F'].tolist()} for k,u in z.items()}
        for r,z in refs.items()},new_equilibria=0,new_source_integrations=0,new_natural_or_deformed_matrices=0,
        signed_full_derivative_reuse=True,strict_complementarity_distinguished_from_engineering_KKT=True,
        fixed_section_or_phase_spectrum_verified=False,unique_minimum_or_return_branch_claimed=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha,'Wrong actual arc plan')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
        run(a,json.loads(a.plan.read_bytes()),Path(tmp))


if __name__=='__main__':
    main()
