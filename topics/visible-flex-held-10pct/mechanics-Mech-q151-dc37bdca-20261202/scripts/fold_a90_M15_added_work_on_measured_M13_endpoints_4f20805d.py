"""Measure the next 780 Fourier-coordinate works at each connected M13 root at h=.00218 mm."""
from copy import copy
from pathlib import Path
import time

import numpy as np

import fold_a90_M15_retained_M13_and_new_modes_4f20805d as new
import fold_a90_restore_both_measured_M13_root_sources_4f20805d as source

measured=source.parent.prior
branch,center,fold,radial,require=measured.branch,measured.center,measured.fold,source.radial,source.require
ROLES=measured.ROLES
tiles=measured.tiles
# Keep the verified shard ordering and read the original M13 matrix in its own coordinates.
original_H=new.adapters.translated(measured.original_H,[
    ('4524*4524','5304*5304'),('reshape(4524,4524)','reshape(5304,5304)')])
operator=new.adapters.translated(measured.operator,[("'M11_actual_endpoints'","'M13_actual_endpoints'")])


def endpoint_fields(raw,receipt,smaller,larger):
    model,off,A,_,_,_,_=larger
    fields={}
    for role,original_role in (('well','minimum'),('saddle','saddle')):
        for order in (3,5):
            tag='G'+str(order)
            field=raw[original_role,order]
            point=receipt['roots'][role]['by_rule'][tag]
            x=field['x']
            y,embedding=new.natural.angular.embed(smaller[0],model,x,90.)
            require(radial.digest(x)==point['x_sha256'] and field['sha']==point['state_sha256'] and
                    radial.sha(field['index'])==point['index'] and np.max(abs(off+A@y-[point['C_mm'],0.]))<1e-8 and
                    np.max(abs(model.gauge@y))<1e-8,'Projected current field changed under the M13-to-M15 embedding')
            force=measured.prior.inputs.stored_gradient(field['index'],smaller[0].size)
            observation=field['m']['latest_observation']
            require(point['k_N_per_mm']==observation['k_N_per_mm'] and point['source_observables']['energy_J']==observation['energy_J'],
                    'Wrong current tangent, energy or retained source')
            fields[role,order]=dict(y=y,index=field['index'],old_force=force,
                signed=dict(energy_J=observation['energy_J'],k_N_per_mm=observation['k_N_per_mm']),
                evidence=dict(old_state=field['sha'],old_x=point['x_sha256'],old_force=radial.digest(force),
                              full_section_index=point['index'],member=field['member'],
                              physical_witness=field['witness'],embedding=embedding))
    return fields


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed source or angular extension')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured_M13_pair']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    smaller,raw,receipt,_=source.restore(a,p,tmp,orders=(3,5),include_middle=False)
    old,_,_,L0,D0,_,_=smaller
    retained=D0.shape[1]
    require(old.h==receipt['h_mm']==.00218 and D0.shape==(5304,5296),'Different M13 source geometry')
    # The natural matrix was measured at .024; the four deformed endpoint sources are at .00218.
    fold.wall(old,.024)
    setup,keep,add,frame=new.build(a,ident,smaller)
    model,off,A,L,D,grid,rules=setup
    fold.wall(old,receipt['h_mm'])
    fold.wall(model,receipt['h_mm'])
    fields=endpoint_fields(raw,receipt,smaller,setup)
    root_contracts={f'{role}/G{order}':v['m']['profile_contract'] for (role,order),v in raw.items()}
    report=dict(contract=ident,native=frame,source_shape=[6084,6076],h_mm=receipt['h_mm'],angle_deg=90,
                original_M13_pair=p['measured_M13_pair'],original_common_M13_middle_G5=receipt['common_middle_G5'],
                original_M13_barrier_J=receipt['by_rule']['G5']['saddle_minus_well']['energy_J'],
                measurements={},source_coverage={},selected={},responses={},barrier_M15_J=None,M15_root_classification=None)
    def save():
        radial.save(a.out/'M15_endpoints_virtual_work_and_local_response.json',report)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Retained current M15 endpoint source-block cursor')
    save()
    states=[fields[role,3]['y'] for role in ROLES]
    require(all(np.array_equal(x,fields[role,5]['y']) for role,x in zip(ROLES,states)),'Different source-rule fields')
    source_identity=dict(physical=ident,old_frame=root_contracts,keep=radial.digest(keep),add=radial.digest(add),
                axes=radial.digest(D),lift=radial.digest(L[:,0]),orders=[13,15],roles=ROLES)
    # No full old gradient is re-evaluated. Only the new coordinates and seven old force witnesses are contracted.
    with center.at_wall(a,model,receipt['h_mm'],ident):
        def accumulate(acc,block,j0,side,i):
            for j,x in enumerate(states):
                jets=block.jets(x)
                v=copy(block);v.jets=lambda _:jets
                v.basis,ids=new.incremental_basis(block.basis)
                energy,small=v.energy_gradient(x)
                _,jac,_,_=v.forms_at(jets)
                acc['source_work'][j]+=small
                acc['energy'][j]+=energy
                acc['minarea'][j]=min(acc['minarea'][j],float(np.min(jac/j0)))
        for order in (3,5):
            q=operator(a,model,rules[order],source_identity)
            phase='two_endpoints_M14_M15_virtual_work'
            result,done=tiles(q,phase,states[0],(states[1],D,L),dict(source_work=np.zeros((2,787)),
                energy=np.zeros(2),minarea=np.full(2,np.inf)),guard,accumulate)
            _,ids=new.incremental_basis(model.basis)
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
                g=np.empty(model.size);g[keep]=g0;g[add]=small[:780]
                pfix=D.T@g
                path=a.out/('M15_'+role+'_'+tag+'_force.npz')
                branch.sweeps.write_npz(path,physical_g=g,fixed_g=pfix,x=f['y'])
                f.update(g=g,pfix=pfix)
                report['measurements'][tag][role]=dict(source=f['evidence'],actual_M13_energy_J=en,
                    energy_replay_error_J=en_err,retained_witness_ids=ids.tolist(),retained_witness_error=float(err),
                    new_raw_work_count=780,retained_force_values=5304,fixed_inf=float(np.max(abs(pfix))),
                    retained_fixed_inf=float(np.max(abs(pfix[:retained]))),new_fixed_inf=float(np.max(abs(pfix[retained:]))),
                    new_fixed_l2=float(np.linalg.norm(pfix[retained:])),amplitude_work_N=float(L[:,0]@g),
                    minimum_area_ratio=float(result['minarea'][j]),force_array_sha256=radial.sha(path))
            save()
        directions=[]
        for role in ROLES:
            residual=fields[role,5]['pfix'][retained:]
            selected_order=5
            if np.linalg.norm(residual)==0:
                residual=fields[role,3]['pfix'][retained:];selected_order=3
            norm=np.linalg.norm(residual)
            direction=np.zeros(model.size) if norm==0 else -(D[:,retained:]@(residual/norm))
            directions.append(direction)
            report['selected'][role]=dict(source_order=selected_order,residual_l2=float(norm),
                chosen_direction_sha256=radial.digest(direction),C_S_change=(A@direction).tolist(),
                gauge_inf=float(np.max(abs(model.gauge@direction))))
        save()
        if not any(np.any(z) for z in directions):
            report['status']='Both endpoint gradients have zero entries in all added coordinates on both rules.'
            save();return
        for order in (3,5):
            q=operator(a,model,rules[order],source_identity)
            phase='endpoint_selected_current_HVP'
            def action(acc,block,j0,side,i):
                for j,(x,trial) in enumerate(zip(states,directions)):
                    if np.any(trial):
                        acc['actions'][j]+=block.hessian_action(x)(trial)
            result,done=tiles(q,phase,states[0],(states[1],*directions),dict(actions=np.zeros((2,model.size))),guard,action)
            require(done=={3:328,5:556}[order],'Incomplete measured Hessian action')
            tag='G'+str(order)
            report['source_coverage'][tag]['selected_HVP']=q.fold_coverage[phase]
            report['responses'][tag]={}
            for j,role in enumerate(ROLES):
                if not np.any(directions[j]):
                    report['responses'][tag][role]=dict(status='no measured nonzero source work on added directions')
                    continue
                f=fields[role,order]
                H=original_H(f['index'])
                vector,local=new.relax_one_direction(D0,L0[:,0],H,f['old_force'],keep,
                    directions[j],result['actions'][j],f['g'],f['signed']['k_N_per_mm'])
                del H
                require(max(abs(model.gauge@vector))<1e-7 and abs((A@vector)[1])<1e-7,
                        'The local response left the rigid-pose or fixed orientation tangent')
                path=a.out/('M15_'+role+'_'+tag+'_local_direction.npz')
                branch.sweeps.write_npz(path,raw=directions[j],source_HVP=result['actions'][j],relaxed=vector)
                local.update(direction_data_sha256=radial.sha(path),C_S_per_unit=(A@vector).tolist())
                report['responses'][tag][role]=local
            save()
        report['status']='Measured two source gradients on the full added space and the selected local response at each M13 endpoint.'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
