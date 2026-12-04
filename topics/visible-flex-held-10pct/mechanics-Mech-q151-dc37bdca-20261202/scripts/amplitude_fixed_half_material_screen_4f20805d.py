"""Measure fixed-amplitude stationarity of actual paths in the common material-displacement space."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np
from scipy.linalg import cholesky, cho_factor, cho_solve, solve_triangular
from amplitude_fixed_half_material_screen_inputs_4f20805d import angular, archived, common, geometry, load_group, path, radial, read_file, require, signature
import amplitude_joint_material_half_metric_4f20805d as metric
from fold_wall_complete_material_virtual_work_4f20805d import forces
from q151_ritz import E, NU

N, B = 2985, 2970


def scaled_legacy(block, h):
    view=copy(block)
    view.h=h
    view.Cm=E*h/(2*(1-NU**2))
    view.Cb=E*h**3/(24*(1-NU**2))
    return view


def restore(a,contract,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
            'Different same-field screen on resume')
    members=[n for n in mf['outputs'] if n in ('screen_source.json','prefix/G3.npz','prefix/G5.npz')]
    root,_=archived.archive.fetch_members(a,a.resume,members,tmp)
    require(json.loads((root/'screen_source.json').read_bytes())['contract']==contract,
            'The material dictionary or field inventory changed')
    for name in members:
        out=a.out/name
        out.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/name,out)


def jets_matrix(extras):
    fields=np.stack([v[1:] for v in extras],axis=-1)
    return fields.transpose(1,2,0,3,4).reshape(*fields.shape[1:3],15,len(extras))


def source_sweep(a,shell,rule,pool,contract):
    order=rule.meta['order'];lab='G'+str(order)
    keys=sorted(pool)
    n=len(keys);selected=shell.canonical_indices
    probes=metric.probes(shell.size,B,N)
    data=dict(legacy=np.zeros((n,N)),extra=np.zeros((n,39)),energies=np.zeros((n,2)),
              minarea=np.full(n,np.finfo(float).max),replay=np.zeros((39,6)))
    # H uses two unit actions shared by four walls. D has an independent direct old
    # matrix, so use the actual h=.6 coefficients on this D geometry.
    units=([(E/(2*(1-NU**2)),0.),(0.,E/(24*(1-NU**2)))] if shell.scale==1. else
           [(E*.6/(2*(1-NU**2)),E*.6**3/(24*(1-NU**2)))])
    if order==3:
        data.update(forward=np.zeros((len(units),15,24)),reverse=np.zeros((len(units),24,15)),
                    actions=np.zeros((len(units),shell.size,3)))
    reused=[lab in pool[k]['previous'] and pool[k]['previous'][lab]['current_columns'] for k in keys]
    sig=signature([contract,rule.meta,keys,reused]);spans=metric.blocks.spans(rule)
    require(len(spans)==(328 if order==3 else 556),'Unexpected physical integration coverage')
    folder=a.out/'prefix';folder.mkdir(exist_ok=True)
    file=folder/(lab+'.npz');done=0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==sig and 0<int(z['done'])<=len(spans),'Different material source prefix')
            done=int(z['done'])
            for name,v in data.items():
                require(v.shape==z[name].shape and np.isfinite(z[name]).all(),'Wrong source payload '+name)
                v[:]=z[name]
    for count,(chart,side,sl) in enumerate(spans[done:],done+1):
        tile=metric.pieces.ChartBlock(rule,chart,side,sl)
        (old,j,sign),=radial.SplitQuadrature(shell.legacy,tile,False).blocks()
        (can,jc,sg),=radial.SplitQuadrature(shell.canonical,tile,False).blocks()
        require(sign==sg and np.max(abs(old.grid.y0-can.grid.y0))/max(1.,np.max(abs(old.grid.y0)))<=1e-9 and
            np.max(abs(j-jc))/max(1.,np.max(abs(j)))<=1e-9 and
            np.max(abs(old.s.weights-can.s.weights))/max(1.,np.max(abs(old.s.weights)))<=1e-9,
            'The material surface, weights or physical face conventions differ')
        errors=common.checked_replay(old,can,selected,shell.canonical_transform,a,[lab,count])
        data['replay']=np.maximum(data['replay'],errors)
        # Conventional Cartesian node forces contract against each of the 39 actual
        # extras. The common 2,970 bulk components are taken only in the old frame.
        extra=jets_matrix(can.basis.extra)
        for idx,k in enumerate(keys):
            item=pool[k]
            view=scaled_legacy(old,item['h'])
            _,f,em,eb,area=forces(view,item['x'])
            data['energies'][idx]+=(em.sum(),eb.sum())
            data['minarea'][idx]=min(data['minarea'][idx],np.min(area/j))
            force=f.transpose(1,2,0,3).reshape(-1)
            data['extra'][idx]+=force@extra.reshape(-1,39)
            if not reused[idx]:data['legacy'][idx]+=view.basis.adj(f)
        if order==3:
            joined=copy(old);joined.basis=copy(old.basis)
            joined.basis.extra=old.basis.extra+[can.basis.extra[i] for i in selected]
            joined.size=shell.size
            A=jets_matrix(old.basis.extra);C=extra[:,:,:,selected]
            zero=np.zeros(joined.size)
            for idx,(cm,cb) in enumerate(units):
                unit=copy(joined);unit.Cm,unit.Cb=cm,cb
                T=metric.local_material_tangent(unit,zero)
                data['forward'][idx]+=A.reshape(-1,15).T@(T@C).reshape(-1,24)
                data['reverse'][idx]+=C.reshape(-1,24).T@(T@A).reshape(-1,15)
                action=unit.hessian_action(zero)
                for col,v in enumerate(probes.T): data['actions'][idx,:,col]+=action(v)
        if count%8==0 or count==len(spans) or time.monotonic()>=a.deadline:
            path.sweeps.write_npz(file,contract=sig,done=count,**data)
            if count<len(spans) and time.monotonic()>=a.deadline:
                raise TimeoutError('Stored '+lab+' block '+str(count)+' of '+str(len(spans)))
    for idx,k in enumerate(keys):
        if reused[idx]:data['legacy'][idx]=pool[k]['previous'][lab]['g']
    return data,dict(rule=rule.meta,archive_sha256=radial.sha(file),same_field_source_blocks=len(spans),
            resumed_at_block=done,legacy_vectors_reused=[k for i,k in enumerate(keys) if reused[i]],
            legacy_vectors_measured=[k for i,k in enumerate(keys) if not reused[i]],
            physical_six_jet_maximum=float(np.max(data['replay'])))


def assembled(Ho,Hc,coarse,i,selected):
    idx=B+selected
    out=np.empty((N+24,N+24))
    out[:N,:N]=Ho
    out[:B,N:]=Hc[:B,idx]
    out[N:,:B]=Hc[idx,:B]
    out[N:,N:]=Hc[np.ix_(idx,idx)]
    out[B:N,N:]=coarse['forward'][i]
    out[N:,B:N]=coarse['reverse'][i]
    checks=[metric.relative(Ho[:B,:B],Hc[:B,:B]),
            metric.relative(coarse['forward'][i],coarse['reverse'][i].T)]
    probes=metric.probes(N+24,B,N)
    errs=[metric.relative(out@v,g) for v,g in zip(probes.T,coarse['actions'][i].T,strict=True)]
    require(checks[0]<=2e-8 and checks[1]<=1e-7 and max(errs)<=2e-8,
            'The signed metric blocks and the actual material cross fail the source action')
    return (out+out.T)*.5,dict(shared_bulk_relative=checks[0],cross_skew=checks[1],HVP_relative=errs)


def complement(shell,solver,H):
    # At any angle, fixing both harmonic coefficients specifies the same linear
    # tangent. Keep its original directions and orthonormalize the 24 new ones.
    D=solver.control(0.,True)[6]
    A=np.vstack((shell.gauge,shell.observables))
    scale=np.linalg.norm(A[:,:N],axis=1)[:,None]
    Y,_,rank,_=np.linalg.lstsq(A[:,:N]/scale,-A[:,N:]/scale,rcond=None)
    require(rank==8 and D.shape==(N,N-8),'Wrong fixed-amplitude tangent')
    HD=H[:N,:N]@D
    G=D.T@HD
    Y-=D@cho_solve(cho_factor((G+G.T)*.5),HD.T@Y+D.T@H[:N,N:])
    Z=np.vstack((Y,np.eye(24)))
    S=Z.T@(H@Z);S=(S+S.T)*.5
    e=np.linalg.eigvalsh(S)
    require(e[0]>0,'The physical 24-direction natural complement is unresolved')
    Z=solve_triangular(cholesky(S,lower=True),Z.T,lower=True).T
    cross=D.T@(H[:N]@Z)
    defect=np.linalg.norm(Z.T@(H@Z)-np.eye(24),ord=np.inf)
    leak=np.linalg.norm(cross,ord=np.inf)
    held=np.max(abs(A@Z))
    old=np.linalg.norm(G-np.eye(N-8),ord=np.inf)
    require(max(old,defect+np.linalg.norm(cross.T,ord=np.inf),old+leak)<1e-5 and held<1e-8,
            'The fixed controls, gauge or full natural normalization are unresolved')
    return Z,dict(complete_allowed=N+24-8,prior_allowed=N-8,old_natural_gram_inf=float(old),
        complement_gram_inf=float(defect),old_new_gram_inf=float(leak),control_and_gauge_inf=float(held),
        unscaled_added_eigenvalues=e.tolist(),complement_sha256=radial.digest(Z))


def evaluate(shell,old_solver,Z,H,state,index,item,label):
    g=state['legacy'][index]
    gc=state['extra'][index]
    joined=np.r_[g,gc[shell.canonical_indices]]
    old=old_solver.s
    obs=radial.assess(old,old_solver,item['row'],item['x'],g)
    saved=item['d'][label]
    u=state['energies'][index]/1000
    area=float(state['minarea'][index])
    pose=old.jets(item['x'])[0]
    covariance=np.einsum('ruc,rud,ru->cd',old.registration_template,pose,old.registration_weights)
    minimum_registration=float(np.linalg.eigvalsh((covariance+covariance.T)*.5)[0])
    require(obs['constraint_pose_pass'] and minimum_registration>0 and area>0 and
            all(abs(a-saved[k])<max(2e-12,2e-8*abs(saved[k])) for a,k in zip(u,('membrane_J','bending_J'),strict=True)) and
            abs(obs['C_reaction_N']-saved['C_reaction_N'])<1e-7 and abs(obs['torque_Nm']-saved['torque_Nm'])<1e-8,
            'The true old state, source components, control or reactions did not replay')
    D=old_solver.control(item['row']['degree'],True)[6]
    old_work=D.T@g
    modes=Z.T@joined
    predicted=shell.canonical_transform.T@np.r_[g[B:],gc[shell.canonical_indices]]
    error=np.abs(predicted-gc)
    strongest=int(np.argmax(abs(modes)))
    v=Z[:,strongest]
    same_source=(label in item['previous'])
    previous_g=(item['previous'][label]['g'] if same_source else None)
    return dict(legacy_projected_inf=float(np.max(abs(old_work))),legacy_projected_l2=float(np.linalg.norm(old_work)),
        signed_original_projected_inf=saved['projected_inf'],new_24_fixed_virtual_work=modes.tolist(),
        added_projected_inf=float(np.max(abs(modes))),added_projected_l2=float(np.linalg.norm(modes)),
        full_projected_inf=float(max(np.max(abs(modes)),np.max(abs(old_work)))),
        full_projected_l2=float(np.hypot(np.linalg.norm(modes),np.linalg.norm(old_work))),
        normalized_strongest_index=strongest,strongest_direction_sha256=radial.digest(v),
        strongest_natural_squared_norm=float(v@(H@v)),legacy_gradient_sha256=radial.digest(g),
        archived_legacy_gradient_sha256=(radial.digest(previous_g) if same_source else None),
        difference_from_prior_vector_inf=(float(max(abs(g-previous_g))) if same_source else None),
        all_39_source_virtual_work=gc.tolist(),all_39_represented_work_max_difference=float(np.max(error)),
        all_39_relative_reconstruction=float(np.max(error/np.maximum(1.,np.abs(gc)))),
        min_area_ratio=area,registration_min_eigen_mm2=minimum_registration,old_C_mm=obs['C_mm'],old_S_mm=obs['S_mm'],old_C_reaction_N=obs['C_reaction_N'],
        old_S_reaction_N=float(old_solver.control(item['row']['degree'],True)[5][:,1]@g),old_torque_Nm=obs['torque_Nm'],membrane_J=float(u[0]),
        bending_J=float(u[1]),legacy_stationary=bool(obs['stationarity_pass']),
        fixed_union_stationary_at_gate=bool(max(np.max(abs(modes)),np.max(abs(old_work)))<=radial.GATE),
        extra_39_source_work_agrees_with_measured_24_representation=bool(np.max(error/np.maximum(1.,np.abs(gc)))<=1e-7))


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed screen or physical dependencies')
    shell,rules,(old_m,old_b),(can_m,can_b),structure,origin=geometry(a,p,tmp)
    pool={}
    for group in p['groups']:
        points=load_group(a,group,shell.legacy,rules,structure,tmp)
        require(not set(points)&set(pool),'Repeated source field')
        pool.update(points)
    hs=sorted(set(v['h'] for v in pool.values()))
    require(hs==([.1,.2,.4,.8] if p['size']=='H150' else [.6]) and
            all(sorted(v['row']['degree'] for v in pool.values() if v['h']==h)==[0,30,45,60,90] for h in hs),
            'Different physical roster')
    case_inputs={k:dict(x=radial.digest(v['x']),h_mm=v['h'],row=v['row'],point=v['point_sha256'],
         producer=v['producer'],six_jet_witness=v['witness'],prior_source_rule_exact=v['original_source_rule_exact']) for k,v in pool.items()}
    contract=signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),material=p['size'],
        source_rules=[r.meta for r in rules],fields=case_inputs,selected=shell.canonical_indices.tolist(),
        transformation=radial.digest(shell.canonical_transform),grid=origin['chart']))
    restore(a,contract,tmp)
    angular.write_json(a.out/'screen_source.json',dict(contract=contract,fields=case_inputs,geometry=origin,
            C_over_C0=.5,material_scale=shell.scale,solved_new_equilibria=0,new_complete_source_tangents=0))
    g3,s3=source_sweep(a,shell,rules[0],pool,contract)
    g5,s5=source_sweep(a,shell,rules[1],pool,contract)
    refs=[]
    if old_b is None:
        require(p['size']=='D150' and hs==[.6],'Direct natural reference belongs to D150/.6')
        H_m,check=assembled(old_m,.6*can_m+.6**3*can_b,g3,0,shell.canonical_indices)
        H_b=None;refs.append(check)
    else:
        H_m,check=assembled(old_m,can_m,g3,0,shell.canonical_indices)
        H_b,check_b=assembled(old_b,can_b,g3,1,shell.canonical_indices)
        refs.extend((check,check_b))
    rows={};normalization={}
    for h in hs:
        _,solver,_=path.shared.make_solvers(shell.legacy,h,old_m,old_b)
        H=H_m if H_b is None else h*H_m+h**3*H_b
        Z,normalization[str(h)]=complement(shell,solver,H)
        for i,k in enumerate(sorted(pool)):
            item=pool[k]
            if h!=item['h']:continue
            one={}
            for label,state in (('G3',g3),('G5',g5)):
                one[label]=evaluate(shell,solver,Z,H,state,i,item,label)
            # Compare the identical physical directions across independent source rules.
            a3=np.asarray(one['G3']['new_24_fixed_virtual_work'])
            a5=np.asarray(one['G5']['new_24_fixed_virtual_work'])
            clear=np.flatnonzero((a3*a5>0)&(np.minimum(abs(a3),abs(a5))-abs(a5-a3)>radial.GATE))
            one['same_direction_two_rule_excess_indices']=clear.tolist()
            one['source_rule_difference_inf']=float(np.max(abs(a3-a5)))
            one['rejects_legacy_equilibrium_in_joint_section']=bool(len(clear)>0)
            one['both_source_projections_and_material_replays_pass']=all(
                one[l]['fixed_union_stationary_at_gate'] and one[l]['extra_39_source_work_agrees_with_measured_24_representation']
                for l in ('G3','G5'))
            one['point_sha256']=item['point_sha256']
            one['field_sha256']=radial.digest(item['x'])
            rows[k]=one
        del H,solver,Z
    angular.write_json(a.out/'screen_results.json',dict(contract=contract,size=p['size'],source_rule='G3/128 and G5/128',
        original_gate=radial.GATE,points=rows,normalization=normalization,reference_actions=refs,
        G3_blocks=s3,G5_blocks=s5,natural_cross_dimensions=[15,24],
        finite_displacement_energy_test_performed=False,complete_displacement_space_convergence_assessed=False,
        corrected_equilibria=0,accepted_energy_changes_or_stability_from_this_read=False))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--resume')
    ap.add_argument('--minutes',type=float,default=267.)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(np.isfinite(a.minutes) and a.minutes>0,'Invalid numerical time budget')
    a.deadline=time.monotonic()+a.minutes*60
    p=read_file(a.base,a.plan,a.plan_sha)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:run(a,p,Path(tmp))
    except TimeoutError as exc:angular.write_json(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        angular.write_json(a.out/'incomplete.json',dict(status='failure',error=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
