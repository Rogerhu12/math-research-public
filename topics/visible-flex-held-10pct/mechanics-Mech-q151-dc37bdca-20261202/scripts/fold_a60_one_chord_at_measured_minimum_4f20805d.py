"""At the existing 60 degree minimum, test the geometric and mechanical content of its fixed raw chord."""
from pathlib import Path
import json
import time
from zipfile import ZipFile

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import fold_a60_material_chord_physical_rank_4f20805d as rank
import fold_a60_same_wall_connected_amplitude_roots_4f20805d as owner
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive_reader
from fold_source_blocks_4f20805d import tiles
from fold_theta256_saved_arrays_4f20805d import unpack

inputs,branch,fold,radial,require=owner.inputs,owner.branch,owner.fold,owner.radial,owner.require


def actual_states(a,packet,readout,registration,setup,tmp):
    model,off,A,L,D,_,rules=setup
    root=readout['qualified_root']
    actual={}
    with ZipFile(packet) as z:
        body=z.read('connected_root.json')
        require(archive_reader.digest(body)==readout['original_root_member_sha256'],'Different actual minimum table')
        doc=json.loads(body)
        require(doc['role']=='minimum' and doc['contract']==readout['source_contract']
                and doc['qualified_root']['actual_G5_checkpoint']==root['source_checkpoint'],
                'Different measured minimum or physical contract')
        for order in (3,5):
            tag='G'+str(order)
            rec=root['by_rule'][tag]
            member=Path(rec['state'])
            info=member.parent/'blocks/full_section/index.json'
            head=z.read(str(info))
            source=next(step['sources'][tag] for step in readout['steps'] if
                        step['status']=='measured' and step['sources'][tag]['state_sha256']==rec['state_sha256'])
            require(archive_reader.digest(head)==source['source_index_sha256'] and source['state']==str(member)
                    and source['completed_blocks']==(328 if order==3 else 556),
                    'Different accepted true-source block index')
            folder=tmp/info.parent
            folder.mkdir(parents=True,exist_ok=True)
            index=folder/'index.json'
            index.write_bytes(head)
            records=json.loads(head)
            for group in records['members'].values():
                for p in group:
                    require(p['file']==p['sha256']+'.npz','Invalid archived tangent shard')
                    f=folder/p['file']
                    if not f.exists():
                        f.write_bytes(z.read(str(info.parent/p['file'])))
            f=tmp/member
            f.write_bytes(z.read(str(member)))
            x,m,e=inputs.cp.load_state(f,rec['state_sha256'],fold.SCHEMA,a.plan_sha)
            fold.trusted_parent(m)
            require(m['profile_contract']==readout['source_contract'] and m['source_sha256']==a.source_kernels
                    and m['axes']==rules[order].meta and m['order']==order and m['angle_deg']==60
                    and m['x_sha256']==radial.digest(x)==rec['x_sha256'] and
                    m['h_mm']==registration['h_mm'] and m['C_mm']==root['C_mm'] and
                    source['source_index_sha256']==m['source_block_coverage']['full_section']['index_sha256'] and
                    x[-1]==readout['original_affine_chord'] and abs((off+A@x)[1])<1e-8,
                    'The saved physical field or its differentiated source differs')
            reference=model._reference@inputs.cp.reference_probes(model.size)
            witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),reference)
            actual[order]=dict(x=x,meta=m,witness=witness,index=index,source=source)
    require(np.array_equal(actual[3]['x'],actual[5]['x']),'The source fields differ')
    return actual


def scalar(value):
    return float(np.asarray(value))


def original_section(H,g,D,lift):
    Hd=H@D
    K=D.T@Hd
    factor=cho_factor((K+K.T)/2,lower=True)
    hl=H@lift
    yz=D.T@hl
    gy=D.T@g
    zl,zg=cho_solve(factor,np.column_stack((yz,gy))).T
    cc=scalar(lift@hl-yz@zl)
    rr=scalar(lift@g-yz@zg)
    require(cc>0,'Existing minimum no longer has positive relaxed radial curvature')
    def condense(hp,quadratic,work):
        # Eliminate the original fixed-C/S section, followed by its physical radial response.
        cross=D.T@hp
        dc=scalar(lift@hp-cross@zl)
        dd=scalar(quadratic-cross@cho_solve(factor,cross))
        rd=scalar(work-cross@zg)
        return dict(held_amplitude_reduced_chord_work=rd,
            held_amplitude_reduced_chord_stiffness=dd,relaxed_original_amplitude_stiffness=cc,
            amplitude_chord_coupling=dc,relaxed_original_reaction_N=rr,
            released_amplitude_reduced_chord_work=rd-dc*rr/cc,
            released_amplitude_reduced_chord_stiffness=dd-dc**2/cc)
    return condense


def source_measure(a,setup,state,d,geometric,contract,order):
    model,_,_,L,D,_,rules=setup
    x=state['x']
    arrays=unpack(state['index'],model.size)
    H=(arrays['H']+arrays['H'].T)*.5
    g=arrays['force']
    raw_work=float(np.dot(d.astype(np.longdouble),g.astype(np.longdouble)))
    raw_hp=H@d
    raw_q=scalar(d@raw_hp)
    condense=original_section(H,g,D,L[:,0])
    measured=condense(raw_hp,raw_q,raw_work)
    old=state['meta']['latest_observation']
    require(abs(measured['relaxed_original_amplitude_stiffness']-old['k_N_per_mm'])<1e-9
            and abs(measured['relaxed_original_reaction_N']-old['relaxed_radial_force_N'])<1e-9,
            'Changed original amplitude response at this actual field')
    del arrays
    report=dict(state=state['source'],physical_witness=state['witness'],true_field=radial.digest(x),
        full_gradient_sha256=radial.digest(g),full_H_sha256=radial.digest(H),
        stored_chord_work=raw_work,stored_quadratic=raw_q,original_affine_responses=measured,
        stored_work_absolute_summands=float(np.sum(abs(d*g))),
        native_H0_rank_used_as_physical_rank=False)
    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=a.out/'points'/'measured_raw_chord'/('G'+str(order))
    q.fold_source_contract=dict(study=contract,source_index=state['source']['source_index_sha256'],
        h=model.h,actual_x=radial.digest(x),physical_direction=radial.digest(d),source=rules[order].meta)
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    distinguish=geometric['six_jet_rank_witness']
    acc=dict(work=np.zeros(2),action=np.zeros(model.size),diagonal=np.zeros(2),
        squares=np.zeros(6),maximum=np.zeros(6),area=np.zeros(1))
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('The single physical direction was saved at its actual material cursor')
    def update(s,view,j0,side,index):
        if distinguish:
            work,hp,diagonal,squares,peaks=rank.physical_actions(view,x,d)
            s['work']+=work
            s['action']+=hp
            s['diagonal']+=diagonal
        else:
            dv,_=rank.jets(view,d)
            squares=np.einsum('jru,ru->j',np.sum(dv*dv,axis=-1),view.s.weights)
            peaks=np.max(abs(dv),axis=(1,2,3))
        s['area'][0]+=np.sum(view.s.weights)
        s['squares']+=squares
        s['maximum']=np.maximum(s['maximum'],peaks)
    data,total=tiles(q,'one_released_chord',x,(d,),acc,guard,update)
    require(total==(328 if order==3 else 556) and data['area'][0]>0,'Incomplete original material rule')
    rms=np.sqrt(data['squares']/data['area'][0])
    report.update(material_area=float(data['area'][0]),six_jet_area_rms=rms.tolist(),
        six_jet_max=data['maximum'].tolist(),source=q.fold_coverage['one_released_chord'],
        current_single_direction_traversed=bool(distinguish))
    if distinguish:
        w,absw=data['work']
        diag,absdiag=data['diagonal']
        measured=condense(data['action'],diag,w)
        report.update(current_scalar_work=float(w),absolute_work_sum=float(absw),
            current_scalar_stiffness=float(diag),absolute_stiffness_sum=float(absdiag),
            stored_vs_current_work=raw_work-float(w),
            stored_vs_current_H_action_l2=float(np.linalg.norm(raw_hp-data['action'])),
            direct_original_field_responses=measured,unit_position_RMS_work=(float(w/rms[0]) if rms[0]>0 else None))
    return report


def run(a,p,tmp):
    read=lambda spec:inputs.checked(a,spec)
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Different physical chord diagnostic')
    registration=read(p['original_archive'])
    readout=read(p['actual_minimum'])
    rootplan=read(registration['producer_request'])
    wall=read(registration['original_wall_plan'])
    require(registration['producer_entry'][1]==radial.sha(Path(owner.__file__)) and
            all(radial.sha(a.base/n)==s for plan in (rootplan,wall) for n,s in plan['operators'].items()) and
            readout['archive_sha256']==registration['archive_sha256'] and readout['physical_dimension']==3745
            and readout['free_fixed_section_dimension']==3736 and readout['qualified_root'] is not None,
            'Changed accepted source or affine condition')
    identity=branch.nested.signature([a.request_sha,p['actual_minimum'],p['original_archive']])
    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    radial.save(a.out/'identity.json',dict(contract=identity,request_sha256=a.request_sha))
    a.fold_plan=read(wall['fold_plan'])
    setup,_,_,frame=inputs.initial(a,wall,tmp)
    model,off,A,L,D,_,_=setup
    require(D.shape==(3745,3736) and not np.any(D[-1]) and not np.any(L[-1]),'Different original affine chart')
    fold.wall(model,registration['h_mm'])
    packet=tmp/'original_minimum.zip'
    archive_reader.archive_download(registration,packet)
    state=actual_states(a,packet,readout,registration,setup,tmp)
    packet.unlink()
    d,rec=rank.residual_direction(model,A)
    geo=rank.geometric_rank(model,d)
    report=dict(contract=identity,h_mm=model.h,C_mm=readout['qualified_root']['C_mm'],
        original_final_coefficient=readout['original_affine_chord'],physical_columns=3745,
        original_field=radial.digest(state[5]['x']),tested_raw_last_coefficient=float(d[-1]),
        original_rank=frame['raw_chord_status'],direction=rec,geometry=geo,
        force_sources={},new_equilibria=0,new_full_Hessians=0,unrestricted_minimum_certified=False)
    output=a.out/'actual_minimum_released_chord.json'
    radial.save(output,report)
    for order in (3,5):
        report['force_sources']['G'+str(order)]=source_measure(a,setup,state[order],d,geo,identity,order)
        radial.save(output,report)
    if geo['six_jet_rank_witness']:
        g3,g5=[report['force_sources'][k] for k in ('G3','G5')]
        key='released_amplitude_reduced_chord_work'
        wk=[r['direct_original_field_responses'][key] for r in (g3,g5)]
        report['source_measured_relaxed_work_difference']=abs(wk[1]-wk[0])
        report['released_chord_stiffness_each_source']=[r['direct_original_field_responses'][
            'released_amplitude_reduced_chord_stiffness'] for r in (g3,g5)]
    radial.save(output,report)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
