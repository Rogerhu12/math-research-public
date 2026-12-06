"""Measure the M12/M13 virtual work on the two connected K81/M11 roots at h=.00365."""
from copy import copy
import inspect
import json
from pathlib import Path
import tempfile
import time
from zipfile import ZipFile

import numpy as np
import fold_a30_K81_M13_native_frame_and_retained_M11_material_tangents_4f20805d as next_space
import fold_a30_K81_M11_virtual_work_at_connected_roots_4f20805d as measured

native,angular=next_space.k81,next_space.natural.angular
radial,require,branch=measured.radial,measured.require,measured.branch
storage=native.measurement
ROLES=('minimum','saddle')


def dictionaries(a,p,tmp):
    """Use the exact shell-construction prefix of the concurrent K81/M13 fold, through its 972 added columns."""
    original=inspect.getsource(next_space.frames)
    boundary='    border = adapt(natural.native_border,['
    require(original.count(boundary)==1,'Different original K81/M13 natural-matrix boundary')
    code=original.split(boundary)[0]+'    return retained, shell(old)\n'
    ns=dict(next_space.frames.__globals__)
    exec(compile(code,next_space.__file__+'::raw_endpoint_dictionary','exec'),ns)
    dest=a.out
    a.out=tmp/'retained_native'
    a.out.mkdir()
    try:
        # The retained reference is read from the measured K81/M11 archive. No M13 natural integration here.
        return ns['frames'](a,p,'',tmp)
    finally:
        a.out=dest


def actual_fields(a,receipt,archives,retained,model,keep,tmp,include_middle=False,all_arrays=False):
    old,off,A,L,D,grid,rules=retained
    new_off,new_A=model.projected_equator(np.deg2rad(30.))
    native.fold.wall(old,.00365)
    native.fold.wall(model,.00365)
    parents=receipt['measured_branch']
    fields={}
    for role in ROLES:
        meta=archives[role]
        source=receipt[role]
        stage=parents[role+'_steps'][-1]
        signed_G5=source['G5_state']
        require(signed_G5==stage['state'] and source['C_mm']==stage['C_mm'],'Missing measured well or saddle')
        cases=[(role,source,stage['parent'])]
        # The connected M13 trace can also use the already recorded negative predecessor.
        if include_middle and role=='saddle':
            middle=parents['saddle_material_sources']['same_middle_M11']
            cases.append(('middle',dict(C_mm=middle['G5']['C_mm'],G5_state=parents['common_M11_middle'],
                by_rule={k:dict(state='points/same_middle_M11/'+k+'/states/'+v['state']+'.npz',
                state_sha256=v['state'],x_sha256=v['x'],index=v['index']) for k,v in middle.items()}),
                parents['original_M9_middle']))
        with tempfile.TemporaryDirectory(dir=tmp) as where:
            archive=Path(where)/'original-endpoint.zip'
            storage.prior.receiver.archive_source.archive_download(meta,archive)
            with ZipFile(archive) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Repeated original source member')
                for key,root,parent in cases:
                    for order,total in ((3,328),(5,556)):
                        tag='G'+str(order)
                        s=root['by_rule'][tag]
                        member=Path(s['state'])
                        directory=tmp/'M11_source'/key
                        path=storage.extract(z,directory,member,s['state_sha256'])
                        x,m,e=native.cp.load_state(path,s['state_sha256'],native.fold.SCHEMA,a.plan_sha)
                        native.fold.trusted_parent(m)
                        pred=parent if order==3 else root['by_rule']['G3']['state_sha256']
                        require((m['K'],m['M'],m['angle_deg'],m['order'],m['mode'],m['status'])==
                            (81,11,30,order,'section','solved') and m['reference_seed_h_mm']==.05 and
                            m['h_mm']==receipt['h_mm']==.00365 and m['C_mm']==root['C_mm'] and
                            m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0]) and
                            m['source_sha256']==a.source_kernels and m['axes']==rules[order].meta and
                            m['x_sha256']==s['x_sha256']==radial.digest(x) and x.shape==(5628,) and
                            m['parent']['state_sha256']==pred and m['profile_contract']==a.original_endpoint_contract,
                            'Different source, parent, material controls or retained tangent')
                        cov=m['source_block_coverage']['full_section']
                        ix=member.parent/'blocks/full_section/index.json'
                        index=storage.extract(z,directory,ix,cov['index_sha256'])
                        hdr=json.loads(index.read_bytes())
                        require(hdr['phase']=='full_section' and cov['completed_blocks']==hdr['completed']==hdr['total']==total and
                            cov['contract_sha256']==hdr['contract_sha256'] and
                            ('index' not in s or s['index']==cov['index_sha256']),'Incomplete original source')
                        for kind in (hdr['members'] if all_arrays else ('force',)):
                            for t in hdr['members'][kind]:
                                require(t['file']==t['sha256']+'.npz','Changed source block filename')
                                target=index.parent/t['file']
                                if not target.is_file():
                                    storage.extract(z,directory,ix.parent/t['file'],t['sha256'])
                                else:
                                    require(radial.sha(target)==t['sha256'],'Changed shared source shard')
                        gradient=storage.prior.inputs.stored_gradient(index,5628)
                        obs=m['latest_observation']
                        if key!='middle':
                            require(obs['fixed_section_minimum_resolved'] and obs['k_N_per_mm']==s['k_N_per_mm'] and
                                all(obs[k]==s['source_observables'][k] for k in
                                    ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')),
                                'Different original endpoint observation')
                        witness=native.original.section.inputs.physical.recorded.evidence(old,x,off,A,e,m,grid,a.fold_plan)
                        y,proof=angular.embed(old,model,x,30.)
                        require(np.array_equal(y[keep],x) and np.max(abs(new_off+new_A@y-[root['C_mm'],0.]))<1e-8 and
                                np.max(abs(model.gauge@y))<1e-8,'The material embedding changed physical position or controls')
                        physical=dict(state=s['state_sha256'],x=s['x_sha256'],source_index=cov['index_sha256'],
                            member=member.as_posix(),order=order,blocks=total,source_contract=hdr['contract_sha256'],
                            original_gradient=radial.digest(gradient),parent=pred,material_witness=witness,embedding=proof)
                        fields[key,order]=dict(x=y,m=m,sha=s['state_sha256'],index=index,old_force=gradient,
                            member='/'.join([str(meta['run_id']),meta['archive_name'],member.as_posix()]),evidence=physical)
    return fields


def run(a,p,tmp):
    require(all(radial.sha(a.base/name)==h for name,h in p['operators'].items()),'Changed K81 material-source definition')
    old=next_space.k81.original.checked(a,p['measured_pair'])
    original=next_space.k81.original.checked(a,p['original_M13_frame'])
    require((old['degree'],old['K'],old['M'],old['h_mm'],old['physical'],old['fixed_section'])==(30,81,11,.00365,5628,5620)
        and old['physical_archive']==p['archives']['saddle'] and
        old['measured_branch']['common_M11_middle']==p['negative_middle'] and
        old['by_rule']['G5']['M11_saddle_minus_minimum']['energy_J']==p['measured_M11_barrier_J'] and
        original['old_frame_request']==p['old_frame_request'] and original['old_D']==p['old_D']
        and original['old_C_lift']==p['old_C_lift'],'Changed connected pair, geometry or retained frame')
    a.original_endpoint_contract=p['original_endpoint_contract']
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured_pair']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    retained,(model,keep,add,audit)=dictionaries(a,p,tmp)
    fields=actual_fields(a,old,p['archives'],retained,model,keep,tmp)
    require(model.basis.shape==(27,81,3) and len(add)==972 and model.size==6600 and len(keep)==5628,
            'Different K81 added displacement coordinates')
    _,ids=next_space.incremental(model.basis)
    report=dict(physical_contract=contract,degree=30,h_mm=.00365,physical=[5628,6600],fixed_section=[5620,6592],
        harmonic_orders=[11,13],original_M11_pair=p['measured_pair'],original_common_middle=p['negative_middle'],
        original_M11_barrier_J=p['measured_M11_barrier_J'],sources={},geometric_comparison=audit,
        keep_sha256=radial.digest(keep),added_sha256=radial.digest(add),natural_reference=p['original_M13_frame'],
        new_root_pair=None,new_barrier_J=None)
    dest=a.out/'a30_K81_M13_added_work_at_the_actual_M11_well_and_saddle.json'
    radial.save(dest,report)
    def guard():
        if time.monotonic()>=a.deadline:raise TimeoutError('Retained measured endpoint virtual-work cursor')
    with measured.center.at_wall(a,model,.00365,contract):
        for order in (3,5):
            tag='G'+str(order)
            root=[fields[name,order] for name in ROLES]
            states=[f['x'] for f in root]
            geometry=dict(contract=contract,old_frame=[f['m']['profile_contract'] for f in root],
                sources=[f['sha'] for f in root],keep=radial.digest(keep),add=radial.digest(add),order=order)
            q=measured.operator(a,model,retained[-1][order],geometry)
            q.fold_output=a.out/'points'/'M11_actual_endpoints'/tag
            q.fold_output.mkdir(parents=True,exist_ok=True)
            def add_work(acc,block,j0,side,i):
                for k,x in enumerate(states):
                    jets=block.jets(x)
                    view=copy(block);view.jets=lambda _:jets
                    view.basis,_=next_space.incremental(block.basis)
                    energy,g=view.energy_gradient(x)
                    _,jac,_,_=view.forms_at(jets)
                    acc['work'][k]+=g
                    acc['energy'][k]+=energy
                    acc['area'][k]=min(acc['area'][k],float(np.min(jac/j0)))
            phase='two_M11_endpoints_actual_M12_M13_work'
            data,n=measured.tiles(q,phase,states[0],(states[1],keep,add),dict(work=np.zeros((2,979)),
                            energy=np.zeros(2),area=np.full(2,np.inf)),guard,add_work)
            require(n=={3:328,5:556}[order],'Incomplete first variation')
            res={}
            for k,(role,f) in enumerate(zip(ROLES,root,strict=True)):
                small=data['work'][k]
                g0=f['old_force']
                energy=float(data['energy'][k]/1000.)
                expected=float(f['m']['latest_observation']['energy_J'])
                err=float(np.max(abs(small[972:]-g0[ids])))
                require(data['area'][k]>0 and err<=2e-9*max(1.,np.max(abs(g0[ids]))) and
                    abs(expected-energy)<=max(1e-18,1e-7*abs(expected)), 'The original seven force columns, area or energy changed')
                full=np.zeros(6600)
                full[keep]=g0;full[add]=small[:972]
                path=a.out/('M13_'+role+'_'+tag+'_actual_force.npz')
                branch.sweeps.write_npz(path,physical_g=full,x=f['x'])
                res[role]=dict(source=f['evidence'],C_mm=f['m']['C_mm'],expected_energy_J=expected,measured_energy_J=energy,
                    retained_witness_indices=ids.tolist(),retained_witness_error=err,added_work_inf=float(np.max(abs(small[:972]))),
                    added_work_l2=float(np.linalg.norm(small[:972])),minimum_area_ratio=float(data['area'][k]),
                    embedded_x=radial.digest(f['x']),complete_force=radial.digest(full),member=path.name,sha256=radial.sha(path))
            report['sources'][tag]=dict(coverage=q.fold_coverage[phase],endpoints=res)
            radial.save(dest,report)
    report['stage']='Two measured first variations at each connected M11 endpoint'
    radial.save(dest,report)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
