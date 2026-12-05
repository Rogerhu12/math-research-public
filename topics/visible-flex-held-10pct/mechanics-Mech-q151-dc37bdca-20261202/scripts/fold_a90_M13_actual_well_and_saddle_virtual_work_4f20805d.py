"""Read the added harmonics on both actual M11 endpoints at the same positive thickness."""
from copy import copy
from pathlib import Path
from zipfile import ZipFile
import json
import shutil
import tempfile
import time

import numpy as np

import fold_a90_M11_follow_original_measured_branch_4f20805d as prior
import fold_a90_M13_retained_M11_and_new_modes_4f20805d as new
from fold_source_blocks_4f20805d import tiles

branch, center, fold = prior.branch, prior.center, prior.previous.fold
radial, require = prior.radial, prior.require
ROLES = ('well','saddle')


def extract(archive, folder, name, digest):
    name = Path(name)
    require(not name.is_absolute() and '..' not in name.parts,'Invalid source member name')
    path=folder/name
    path.parent.mkdir(parents=True,exist_ok=True)
    with archive.open(name.as_posix()) as src, path.open('wb') as dst:
        shutil.copyfileobj(src,dst,4194304)
    require(radial.sha(path)==digest,'Different physical archive member '+name.as_posix())
    return path


def recover(a,p,proof,pair,tmp):
    originals={}
    for role in ('saddle','well'):
        reg=p['roles'][role]
        zip_path=tmp/(role+'.zip')
        prior.receiver.archive_source.archive_download(reg,zip_path)
        with ZipFile(zip_path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Repeated archive member')
            if role=='saddle':
                for ref in proof['reference_matrices']:
                    head=extract(z,a.out,ref['member'],ref['sha256'])
                    values=json.loads(head.read_bytes())['matrices']['direct']
                    require(ref['dimension']==4524 and ref['matrix_sha256']==proof['coordinate_arrays']['natural_sha256'],
                            'Different M11 native matrix')
                    for part in values['upper_parts']:
                        extract(z,a.out,str(Path(ref['member']).parent/part['file']),part['sha256'])
                for key in ('index','data'):
                    ref=proof['coordinate_arrays'][key]
                    extract(z,a.out,ref['member'],ref['sha256'])
            for order,nblocks in ((3,328),(5,556)):
                tag='G'+str(order)
                point=pair['by_rule'][tag][role]
                progress_name=reg['members'][tag]['progress']
                target=tmp/role
                ptr=extract(z,target,progress_name,reg['members'][tag]['progress_sha256'])
                pointer=json.loads(ptr.read_bytes())
                state=str(Path(progress_name).parent/pointer['checkpoint_file'])
                xs=extract(z,target,state,point['state'])
                index_name=str(Path(progress_name).parent/'states/blocks/full_section/index.json')
                index=extract(z,target,index_name,reg['members'][tag]['index_sha256'])
                head=json.loads(index.read_bytes())
                require(pointer['checkpoint_sha256']==point['state'] and pointer['x_sha256']==point['x'] and
                        pointer['status']=='solved' and pointer['C_mm']==point['C_mm'] and
                        pointer['h_mm']==pair['h_mm'] and pointer['order']==order and
                        pointer['source_block_coverage']['full_section']['index_sha256']==radial.sha(index) and
                        head['completed']==head['total']==nblocks,'Unfinished or different original section')
                for key in ('H','force'):
                    for part in head['members'][key]:
                        require(part['file']==part['sha256']+'.npz','Invalid source shard name')
                        extract(z,target,str(Path(index_name).parent/part['file']),part['sha256'])
                originals[role,order]=(xs,index,pointer,point)
        zip_path.unlink()
    return originals


def original_H(index):
    # The original source writes each Cartesian matrix as contiguous, flat float64 slices.
    head=json.loads(index.read_bytes())
    out=np.empty(4524*4524)
    cursor=0
    for item in head['members']['H']:
        require(item['start']==cursor and cursor<item['stop']<=out.size,'Invalid original Hessian layout')
        path=index.parent/item['file']
        require(radial.sha(path)==item['sha256'],'Different original M11 Hessian shard')
        with np.load(path,allow_pickle=False) as z:
            values=z['values']
            require(values.dtype==np.float64 and values.shape==(item['stop']-cursor,) and np.isfinite(values).all(),
                    'Different original Hessian values')
            out[cursor:item['stop']]=values
        cursor=item['stop']
    require(cursor==out.size,'Incomplete original Cartesian tangent')
    return out.reshape(4524,4524)


def field_inputs(a,raw,old_setup,setup,where):
    old,_,_,oldL,oldD,_,rules=old_setup
    model,off,A,_,_,_,_=setup
    result={}
    ref_actions=old._reference@center.cp.reference_probes(4524)
    for (role,order),(path,index,ptr,obs) in raw.items():
        x,m,e=center.cp.load_state(path,obs['state'],fold.SCHEMA,a.plan_sha)
        fold.trusted_parent(m)
        require(m['M']==11 and m['K']==65 and m['angle_deg']==90 and m['profile_contract']==where and
                m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels and
                m['order']==order and m['mode']=='section' and m['status']=='solved' and
                m['h_mm']==ptr['h_mm'] and m['C_mm']==obs['C_mm'] and m['x_sha256']==obs['x'] and
                m['fixed_section_D_sha256']==radial.digest(oldD) and
                m['one_mm_radial_lift_sha256']==radial.digest(oldL[:,0]) and
                m['parent']==ptr['parent'],'Original source or allowed space differs at this field')
        proof=branch.inputs.physical_witness(old,x,dict(m=m,e=e),ref_actions)
        if order==5:
            require(m['parent']['state_sha256']==raw[role,3][3]['state'] and
                    m['x_sha256']==result[role,3]['old_x'],'Different physical state between G3 and G5')
        y,embedding=new.natural.angular.embed(old,model,x,90.)
        require(np.max(abs(off+A@y-[m['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@y))<1e-8,
                'The actual source control changed in M13')
        force=prior.inputs.stored_gradient(index,4524)
        result[role,order]=dict(y=y,old_x=obs['x'],old_force=force,index=index,signed=obs,
            evidence=dict(old_state=obs['state'],old_x=obs['x'],old_force=radial.digest(force),
                          full_section_index=radial.sha(index),physical_witness=proof,embedding=embedding))
    return result


def operator(a,model,rule,contract):
    q=radial.SplitQuadrature(model,rule,False)
    q.fold_output=a.out/'points'/'M11_actual_endpoints'/('G'+str(rule.meta['order']))
    q.fold_output.mkdir(parents=True,exist_ok=True)
    q.fold_source_contract=contract
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    return q


def run(a,p,tmp):
    for path,sha in p['operators'].items():
        require(radial.sha(a.base/path)==sha,'Different registered operator '+path)
    read=lambda spec:center.physical.verified(a,spec)
    pair=read(p['pair'])['a90_M11']
    proof=read(p['old_frame'])
    m9=read(p['old_grid_plan'])
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['pair']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    require(pair['h_mm']==proof['h_mm']==.00218 and pair['degree']==90 and
            pair['physical_coefficients']==4524 and pair['fixed_C_S_dimensions']==4516 and
            proof['shared_middle']['G5_state']==pair['common_middle_G5'],'Different M11 pair')
    raw=recover(a,p,proof,pair,tmp)
    with tempfile.TemporaryDirectory(dir=tmp) as sub:
        smaller,_=center.frame(a,m9,Path(sub))
    old_setup,_,_,registration=prior.space.build(a,proof['physical_contract'],smaller)
    del smaller
    old,_,_,L0,D0,_,_=old_setup
    require(radial.digest(old._reference)==proof['coordinate_arrays']['natural_sha256'] and
            radial.digest(D0)==proof['native_source']['fixed_basis_sha256'] and
            radial.digest(L0)==proof['native_source']['lift_sha256'],'Original M11 natural frame changed')
    setup,keep,add,frame=new.build(a,ident,old_setup)
    model,off,A,L,D,grid,rules=setup
    fold.wall(old,pair['h_mm'])
    fold.wall(model,pair['h_mm'])
    fields=field_inputs(a,raw,old_setup,setup,proof['physical_contract'])
    report=dict(native=frame,source_shape=[5304,5296],h_mm=pair['h_mm'],angle_deg=90,
        original_M11_barrier_J=pair['by_rule']['G5']['delta_U_J'],old_chart=registration,
        archive_sources=p['roles'],measurements={},source_coverage={},selected={},responses={},
        critical_h_mm=None,barrier_M13_J=None,M13_root_classification=None)
    def save():radial.save(a.out/'M13_endpoints_virtual_work_and_local_response.json',report)
    def guard():
        if time.monotonic()>=a.deadline:raise TimeoutError('Retained current M13 source-block cursor')
    save()
    states=[fields[role,3]['y'] for role in ROLES]
    require(all(np.array_equal(x,fields[role,5]['y']) for role,x in zip(ROLES,states)),'Different source-rule fields')
    source=dict(physical=ident,old_frame=proof['physical_contract'],keep=radial.digest(keep),add=radial.digest(add),
                axes=radial.digest(D),lift=radial.digest(L[:,0]),orders=[11,13],roles=ROLES)
    # No full old gradient is re-evaluated. Only the new coordinates and seven old force witnesses are contracted.
    with center.at_wall(a,model,pair['h_mm'],ident):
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
            q=operator(a,model,rules[order],source)
            phase='two_endpoints_M12_M13_virtual_work'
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
                g=np.empty(5304);g[keep]=g0;g[add]=small[:780]
                pfix=D.T@g
                path=a.out/('M13_'+role+'_'+tag+'_force.npz')
                branch.sweeps.write_npz(path,physical_g=g,fixed_g=pfix,x=f['y'])
                f.update(g=g,pfix=pfix)
                report['measurements'][tag][role]=dict(source=f['evidence'],actual_M11_energy_J=en,
                    energy_replay_error_J=en_err,retained_witness_ids=ids.tolist(),retained_witness_error=float(err),
                    new_raw_work_count=780,retained_force_values=4524,fixed_inf=float(np.max(abs(pfix))),
                    retained_fixed_inf=float(np.max(abs(pfix[:4516]))),new_fixed_inf=float(np.max(abs(pfix[4516:]))),
                    new_fixed_l2=float(np.linalg.norm(pfix[4516:])),amplitude_work_N=float(L[:,0]@g),
                    minimum_area_ratio=float(result['minarea'][j]),force_array_sha256=radial.sha(path))
            save()
        directions=[]
        for role in ROLES:
            residual=fields[role,5]['pfix'][4516:]
            selected_order=5
            if np.linalg.norm(residual)==0:
                residual=fields[role,3]['pfix'][4516:];selected_order=3
            norm=np.linalg.norm(residual)
            direction=np.zeros(5304) if norm==0 else -(D[:,4516:]@(residual/norm))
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
            result,done=tiles(q,phase,states[0],(states[1],*directions),dict(actions=np.zeros((2,5304))),guard,action)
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
                path=a.out/('M13_'+role+'_'+tag+'_local_direction.npz')
                branch.sweeps.write_npz(path,raw=directions[j],source_HVP=result['actions'][j],relaxed=vector)
                local.update(direction_data_sha256=radial.sha(path),C_S_per_unit=(A@vector).tolist())
                report['responses'][tag][role]=local
            save()
        report['status']='Measured two source gradients on the full added space and the selected local response at each M11 endpoint.'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
