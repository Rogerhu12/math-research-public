"""Evaluate the 972 added displacement directions at both actual 30-degree K81/M9 endpoints."""
from copy import copy
from pathlib import Path
import time

import numpy as np

import fold_a30_K81_M11_endpoint_material_frame_4f20805d as own
from fold_source_blocks_4f20805d import tiles

m13,center=own.measurement,own.measurement.center
branch,radial,require=own.branch,own.radial,own.require
ROLES=('well','saddle')


def operator(a,model,rule,contract):
    q=radial.SplitQuadrature(model,rule,False)
    q.fold_output=a.out/'points'/'M9_actual_endpoints'/('G'+str(rule.meta['order']))
    q.fold_output.mkdir(parents=True,exist_ok=True)
    q.fold_source_contract=contract
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    return q


def original_H(index):
    import json
    head=json.loads(index.read_bytes())
    H=np.empty((4656,4656),dtype=np.float64)
    cursor=0
    for part in head['members']['H']:
        filename=index.parent/part['file']
        require(part['file']==part['sha256']+'.npz' and radial.sha(filename)==part['sha256'] and
                part['start']==cursor and cursor<part['stop']<=H.size,'Changed Cartesian H shard')
        with np.load(filename,allow_pickle=False) as z:
            v=z['values']
            require(v.dtype==np.float64 and v.shape==(part['stop']-cursor,) and np.isfinite(v).all(),
                    'Different physical tangent')
            H.ravel()[cursor:part['stop']]=v
        cursor=part['stop']
    require(cursor==H.size,'Incomplete original Cartesian H')
    return H


def run(a,p,tmp):
    for path,sha in p['operators'].items():
        require(radial.sha(a.base/path)==sha,'Different physical operator '+path)
    signed=own.original.checked(a,p['pair'])
    pair=signed['a30']['connected_pair']
    require(pair['common_parent']['degree']==30 and pair['common_parent']['h_mm']==.00365 and
            pair['common_parent']['fixed_section_dimension']==4648 and pair['by_rule']['G5']['delta_U_J']>0,
            'Different connected pair')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['pair']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    old,setup,keep,add,reg,frame=own.frames(a,p,ident,tmp)
    model,off,A,L,D,grid,rules=setup
    oldmodel,_,_,L0,D0,_,_=old
    fields=own.read_endpoints(a,p,signed,old,setup,tmp,reg)
    report=dict(h_mm=.00365,angle_deg=30,original_physical=4656,original_fixed=4648,
        physical=5628,fixed=5620,native_K=81,native_grid=[48,128],new_harmonics=[10,11],source=frame,
        old_reference=reg['reference_sha256'],original_M9_barrier_J=pair['by_rule']['G5']['delta_U_J'],
        roots=p['archives'],measurements={},source_coverage={},selected={},responses={},
        M11_root_classification=None,critical_h_mm=None,barrier_M11_J=None)
    def save():
        radial.save(a.out/'a30_M11_endpoint_source_work_and_selected_response.json',report)
    def guard():
        if time.monotonic()>=a.deadline: raise TimeoutError('Current M11 endpoint source cursor retained')
    save()
    states=[fields[role,3]['y'] for role in ROLES]
    require(all(np.array_equal(x,fields[role,5]['y']) for role,x in zip(ROLES,states)),'Changed physical field between source rules')
    source=dict(contract=ident,old_native=reg['reference_sha256'],keep=radial.digest(keep),add=radial.digest(add),
        source_operators=a.source_kernels,axes=radial.digest(D),radial_lift=radial.digest(L[:,0]),roles=ROLES)
    # No full old gradient is re-evaluated. Only the new coordinates and seven old force witnesses are contracted.
    with center.at_wall(a,model,.00365,ident):
        def accumulate(acc,block,j0,side,i):
            for j,x in enumerate(states):
                jets=block.jets(x)
                v=copy(block);v.jets=lambda _:jets
                v.basis,ids=own.incremental(block.basis)
                energy,small=v.energy_gradient(x)
                _,jac,_,_=v.forms_at(jets)
                acc['source_work'][j]+=small
                acc['energy'][j]+=energy
                acc['minarea'][j]=min(acc['minarea'][j],float(np.min(jac/j0)))
        for order in (3,5):
            q=operator(a,model,rules[order],source)
            phase='two_endpoints_M10_M11_virtual_work'
            result,done=tiles(q,phase,states[0],(states[1],D,L),dict(source_work=np.zeros((2,979)),
                energy=np.zeros(2),minarea=np.full(2,np.inf)),guard,accumulate)
            _,ids=own.incremental(model.basis)
            tag='G'+str(order)
            report['source_coverage'][tag]=dict(first_variation=q.fold_coverage[phase])
            report['measurements'][tag]={}
            for j,role in enumerate(ROLES):
                f=fields[role,order]
                g0=f['old_force']
                small=result['source_work'][j]
                err=np.max(abs(small[972:]-g0[ids]))
                en=f['signed']['energy_J']
                en_err=abs(result['energy'][j]/1000-en)
                require(done==(328 if order==3 else 556) and result['minarea'][j]>0 and
                        err<=2e-9*max(1.,np.max(abs(g0[ids]))) and en_err<=max(1e-18,1e-7*abs(en)),
                        'Different energy or old physical virtual-work witnesses')
                g=np.empty(5628);g[keep]=g0;g[add]=small[:972]
                pfix=D.T@g
                path=a.out/('M11_'+role+'_'+tag+'_force.npz')
                branch.sweeps.write_npz(path,physical_g=g,fixed_g=pfix,x=f['y'])
                f.update(g=g,pfix=pfix)
                report['measurements'][tag][role]=dict(source=f['evidence'],actual_M9_energy_J=en,
                    energy_replay_error_J=en_err,retained_witness_ids=ids.tolist(),retained_witness_error=float(err),
                    new_raw_work_count=972,retained_force_values=4656,fixed_inf=float(np.max(abs(pfix))),
                    retained_fixed_inf=float(np.max(abs(pfix[:4648]))),new_fixed_inf=float(np.max(abs(pfix[4648:]))),
                    new_fixed_l2=float(np.linalg.norm(pfix[4648:])),amplitude_work_N=float(L[:,0]@g),
                    minimum_area_ratio=float(result['minarea'][j]),force_array_sha256=radial.sha(path))
            save()
        directions=[]
        for role in ROLES:
            residual=fields[role,5]['pfix'][4648:]
            selected_order=5
            if np.linalg.norm(residual)==0:
                residual=fields[role,3]['pfix'][4648:];selected_order=3
            norm=np.linalg.norm(residual)
            direction=np.zeros(5628) if norm==0 else -(D[:,4648:]@(residual/norm))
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
            result,done=tiles(q,phase,states[0],(states[1],*directions),dict(actions=np.zeros((2,5628))),guard,action)
            tag='G'+str(order)
            report['source_coverage'][tag]['selected_HVP']=q.fold_coverage[phase]
            report['responses'][tag]={}
            for j,role in enumerate(ROLES):
                if not np.any(directions[j]):
                    report['responses'][tag][role]=dict(status='no measured nonzero source work on added directions')
                    continue
                f=fields[role,order]
                H=original_H(f['index'])
                vector,local=m13.new.relax_one_direction(D0,L0[:,0],H,f['old_force'],keep,
                    directions[j],result['actions'][j],f['g'],f['signed']['k_N_per_mm'])
                del H
                require(max(abs(model.gauge@vector))<1e-7 and abs((A@vector)[1])<1e-7,
                        'The local response left the rigid-pose or fixed orientation tangent')
                path=a.out/('M11_'+role+'_'+tag+'_local_direction.npz')
                branch.sweeps.write_npz(path,raw=directions[j],source_HVP=result['actions'][j],relaxed=vector)
                local.update(direction_data_sha256=radial.sha(path),C_S_per_unit=(A@vector).tolist())
                report['responses'][tag][role]=local
            save()
        report['status']='Measured the additional M10/M11 forces on each original M9 endpoint and the local response along the selected direction.'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
