"""Measure the current 60-degree virtual work of all 780 added modes at the two real M9 roots."""
from copy import copy
from pathlib import Path
import time

import numpy as np

import fold_a60_M11_measured_affine_endpoint_sources_4f20805d as inputs
from fold_source_blocks_4f20805d import tiles

frame,original=inputs.frame,inputs.oldop
branch,radial,require=frame.own.branch,frame.radial,frame.require
ROLES=('well','saddle')


def operator(a,model,rule,contract):
    q=radial.SplitQuadrature(model,rule,False)
    q.fold_output=a.out/'points'/'M9_actual_60_endpoints'/('G'+str(rule.meta['order']))
    q.fold_output.mkdir(parents=True,exist_ok=True)
    q.fold_source_contract=contract
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    return q


def run(a,p,tmp):
    require(all(radial.sha(a.base/path)==value for path,value in p['operators'].items()),
            'Changed 60-degree source, frame, or endpoint reader')
    pair=frame.own.inputs.checked(a,p['pair'])['a60_affine']
    require(pair['degree']==60 and pair['physical_coefficients']==3745 and pair['fixed_C_S_dimensions']==3736
            and pair['common_middle_G5']==p['common_G5'] and pair['affine_chord_coordinate']==p['chord_coefficient']
            and pair['h_mm']==p['measured_wall_mm'],'Different accepted affine root pair')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['pair']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    oldsetup,setup,keep,add,proof,initial=frame.setup(a,p,tmp,ident,pair)
    fields=inputs.fields(a,p,tmp,pair,oldsetup,setup,keep)
    old,_,_,L0,D0,_,_=oldsetup
    model,off,A,L,D,_,rules=setup
    old_H=frame.adapt(original.original_H,[('4524*4524','3745*3745'),('reshape(4524,4524)','reshape(3745,3745)')])
    report=dict(native=proof,original_chart=initial,source_shape=[4525,4516],h_mm=pair['h_mm'],angle_deg=60,
        affine_chord_coordinate=pair['affine_chord_coordinate'],chord_coordinate_released=False,
        source_pair=p['pair'],common_M9_middle=pair['common_middle_G5'],M9_affine_barrier_J=pair['by_rule']['G5']['delta_U_J'],
        archive_sources=p['archives'],measurements={},source_coverage={},selected={},responses={},
        M11_critical_h_mm=None,M11_re_equilibrated_barrier_J=None,M11_fixed_section_inertia=None)
    def save():radial.save(a.out/'a60_M11_actual_affine_endpoints_material_response.json',report)
    def guard():
        if time.monotonic()>=a.deadline:raise TimeoutError('Retained current 60-degree M11 source-block cursor')
    save()
    states=[fields[role,3]['y'] for role in ROLES]
    require(all(np.array_equal(x,fields[role,5]['y']) for role,x in zip(ROLES,states)),'Different source-rule fields')
    source=dict(physical=ident,old_frame=proof['retained_indices_sha256'],degree=60,chord_coordinate=pair['affine_chord_coordinate'],keep=radial.digest(keep),add=radial.digest(add),
                axes=radial.digest(D),lift=radial.digest(L[:,0]),orders=[9,11],roles=ROLES)
    # No full old gradient is re-evaluated. Only the new coordinates and eight old force witnesses including the physical chord are contracted.
    with frame.own.traced.wall.sampled_wall(a,model,pair['h_mm'],ident,'M11_endpoint_work'):
        def accumulate(acc,block,j0,side,i):
            for j,x in enumerate(states):
                jets=block.jets(x)
                v=copy(block);v.jets=lambda _:jets
                v.basis,ids=frame.incremental_basis(block.basis)
                energy,small=v.energy_gradient(x)
                _,jac,_,_=v.forms_at(jets)
                acc['source_work'][j]+=small
                acc['energy'][j]+=energy
                acc['minarea'][j]=min(acc['minarea'][j],float(np.min(jac/j0)))
        for order in (3,5):
            q=operator(a,model,rules[order],source)
            phase='two_endpoints_M10_M11_virtual_work'
            result,done=tiles(q,phase,states[0],(states[1],D,L),dict(source_work=np.zeros((2,788)),
                energy=np.zeros(2),minarea=np.full(2,np.inf)),guard,accumulate)
            _,ids=frame.incremental_basis(model.basis)
            tag='G'+str(order)
            report['source_coverage'][tag]=dict(first_variation=q.fold_coverage[phase])
            report['measurements'][tag]={}
            for j,role in enumerate(ROLES):
                f=fields[role,order]
                g0=f['old_force']
                small=result['source_work'][j]
                err=np.max(abs(small[780:]-g0[ids]))
                en=f['signed']['energy_J']
                en_err=abs(result['energy'][j]/1000-en)
                require(done==(328 if order==3 else 556) and result['minarea'][j]>0 and
                        err<=2e-9*max(1.,np.max(abs(g0[ids]))) and en_err<=max(1e-18,1e-7*abs(en)),
                        'Different energy or old physical virtual-work witnesses')
                g=np.empty(4525);g[keep]=g0;g[add]=small[:780]
                pfix=D.T@g
                path=a.out/('M11_'+role+'_'+tag+'_force.npz')
                branch.sweeps.write_npz(path,physical_g=g,fixed_g=pfix,x=f['y'])
                f.update(g=g,pfix=pfix)
                report['measurements'][tag][role]=dict(source=f['evidence'],actual_M9_affine_energy_J=en,
                    energy_replay_error_J=en_err,retained_witness_ids=ids.tolist(),retained_witness_error=float(err),
                    new_raw_work_count=780,retained_force_values=3745,fixed_inf=float(np.max(abs(pfix))),
                    retained_fixed_inf=float(np.max(abs(pfix[:3736]))),new_fixed_inf=float(np.max(abs(pfix[3736:]))),
                    new_fixed_l2=float(np.linalg.norm(pfix[3736:])),amplitude_work_N=float(L[:,0]@g),
                    minimum_area_ratio=float(result['minarea'][j]),force_array_sha256=radial.sha(path))
            save()
        directions=[]
        for role in ROLES:
            residual=fields[role,5]['pfix'][3736:]
            selected_order=5
            if np.linalg.norm(residual)==0:
                residual=fields[role,3]['pfix'][3736:];selected_order=3
            norm=np.linalg.norm(residual)
            direction=np.zeros(4525) if norm==0 else -(D[:,3736:]@(residual/norm))
            directions.append(direction)
            report['selected'][role]=dict(source_order=selected_order,residual_l2=float(norm),
                chosen_direction_sha256=radial.digest(direction),C_S_change=(A@direction).tolist(),
                gauge_inf=float(np.max(abs(model.gauge@direction))))
        save()
        if not any(np.any(z) for z in directions):
            report['status']='Both endpoint gradients have zero entries in all added coordinates on both rules.'
            save();return
        for order in (3,5):
            q=operator(a,model,rules[order],source)
            phase='endpoint_selected_current_HVP'
            def action(acc,block,j0,side,i):
                for j,(x,trial) in enumerate(zip(states,directions)):
                    if np.any(trial):
                        acc['actions'][j]+=block.hessian_action(x)(trial)
            result,done=tiles(q,phase,states[0],(states[1],*directions),dict(actions=np.zeros((2,4525))),guard,action)
            tag='G'+str(order)
            report['source_coverage'][tag]['selected_HVP']=q.fold_coverage[phase]
            report['responses'][tag]={}
            for j,role in enumerate(ROLES):
                if not np.any(directions[j]):
                    report['responses'][tag][role]=dict(status='no measured nonzero source work on added directions')
                    continue
                f=fields[role,order]
                H=old_H(f['index'])
                vector,local=original.new.relax_one_direction(D0,L0[:,0],H,f['old_force'],keep,
                    directions[j],result['actions'][j],f['g'],f['signed']['k_N_per_mm'])
                del H
                require(directions[j][-1]==0. and vector[-1]==0. and max(abs(model.gauge@vector))<1e-7 and abs((A@vector)[1])<1e-7,
                        'The local response left the rigid-pose or fixed orientation tangent')
                path=a.out/('M11_'+role+'_'+tag+'_local_direction.npz')
                branch.sweeps.write_npz(path,raw=directions[j],source_HVP=result['actions'][j],relaxed=vector)
                local.update(direction_data_sha256=radial.sha(path),C_S_per_unit=(A@vector).tolist())
                report['responses'][tag][role]=local
            save()
        report['status']='Measured two source gradients on the full added space and the selected local response at each original affine M9 endpoint.'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
