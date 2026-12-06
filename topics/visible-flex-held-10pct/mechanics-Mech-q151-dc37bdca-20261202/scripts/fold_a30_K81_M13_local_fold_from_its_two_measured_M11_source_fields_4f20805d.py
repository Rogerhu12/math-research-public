"""Continue the true 30-degree K81/M11 saddle-node into the adjacent M13 displacement space."""
from pathlib import Path

import fold_K81_and_affine60_coupled_M11_centers_from_actual_M9_fields_4f20805d as prior
import fold_a30_K81_M13_native_frame_and_retained_M11_material_tangents_4f20805d as space

branch, center, radial, require = prior.branch, prior.center, prior.radial, prior.require


def source_fields(a,p,tmp,old,setup,keep,add):
    read=space.adapt(prior.fields.source_fields,[
        ("(19,K,3) and model.basis.shape==(23,K,3) and (old.M,model.M)==(9,11)",
         "(23,K,3) and model.basis.shape==(27,K,3) and (old.M,model.M)==(11,13)"),
        ("(p['measured_M9'],p['M9_registration'])","(p['measured_M11'],p['source_registration'])"),
        ('==(K,9,degree,order,reference)','==(K,11,degree,order,reference)')])
    return read(a,p,tmp,old,setup,keep,add,space.natural.angular.embed)


def run(a,p,tmp):
    require(all(radial.sha(a.base/path)==sha for path,sha in p['operators'].items()),'Different physical center solver')
    read=lambda item:center.physical.verified(a,item)
    old_fold=read(p['measured_M11'])
    registration=read(p['source_registration'])['a30']
    require((old_fold['degree'],old_fold['K'],old_fold['M'],old_fold['reference_h_mm'])==(30,81,11,.05) and
            old_fold['status']=='two_source_local_fold_candidates' and old_fold['source_G3_G5_at_same_h_C'] and
            old_fold['local_fold_h_mm']==p['old_h_mm'] and old_fold['report_sha256']==p['old_relation_sha256'] and
            registration==p['fold_archive'] and registration['archive_sha256']==old_fold['producer']['archive_sha256'],
            'Different measured K81 fold or source archive')
    for tag in ('G3','G5'):
        end=read(p['source_tables'][tag])
        file=read(p['saved_sections'][tag])
        ix=file['full_section']
        state=file['state']
        expected=p['old_centers'][tag]
        require(end['C_mm']==p['old_C_mm'] and end['h_mm']==p['old_h_mm'] and
                end['npz_sha256']==state['checkpoint_sha256']==expected['state'] and
                end['x_sha256']==state['x_sha256']==expected['x'] and state['progress_sha256']==expected['progress'] and
                state['fixed_section_D_sha256']==p['old_D'] and state['one_mm_radial_lift_sha256']==p['old_C_lift'] and
                ix['sha256']==state['source_block_coverage']['full_section']['index_sha256']==expected['index'] and
                end['full_tangent']['H_sha256']==expected['H'],'Different original measured field or source matrix')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['old_centers']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    old,setup,keep,add,native=space.frames(a,p,contract,tmp)
    fields,evidence=source_fields(a,p,tmp,old,setup,keep,add)
    del old
    model,off,A,L,D,grid,rules=setup
    h,C=p['old_h_mm'],p['old_C_mm']
    source=dict(study=contract,K=81,M=13,angle_deg=30,native_grid=grid,source=a.source_kernels,
                original_M11_states={tag:r['state'] for tag,r in p['old_centers'].items()},
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    solve=space.solver(fields,keep,add)
    responses=branch.bound(center.responses,unpack=space.tangent.full_arrays)
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.target_h_mm=h
    initial=dict(old_source=p['fold_archive'],degree=30,natural_h_mm=.05,old_physical=5628,old_fixed=5620,
                 physical=6600,fixed=6592,original_centers={tag:v['measured_fold'] for tag,v in evidence.items()},
                 old_source_replay=evidence,native=native,initial_M13_sections={},common_control=dict(h_mm=h,C_mm=C))
    progress=a.out/'original_K81_M11_and_initial_M13_sections.json'
    radial.save(progress,initial)
    states={}
    for order in (3,5):
        tag='G'+str(order)
        old_field=fields['fold',order]
        parent=old_field if order==3 else dict(states[3],transported_seed_x=old_field['x'])
        with center.at_wall(a,model,h,contract):
            trial=solve(a,setup,source,contract,'embedded_M11_fold_in_M13',order,'section',parent,C)
            if 'm' not in trial:
                initial['initial_M13_sections'][tag]=dict(parent=parent['sha'],stage=trial)
                radial.save(progress,initial)
                return
            m=trial['m']
            require(m['parent']['state_sha256']==parent['sha'] and (m['K'],m['M'],m['angle_deg'])==(81,13,30)
                    and m['h_mm']==h and m['C_mm']==C and m['reference_seed_h_mm']==.05 and
                    m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels and
                    m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0]),
                    'Different M13 fixed section or predecessor')
            index=a.out/'points'/'embedded_M11_fold_in_M13'/tag/'states/blocks/full_section/index.json'
            vectors=responses(index,trial,setup)
        initial['initial_M13_sections'][tag]=dict(state=trial['sha'],member=trial['member'],original_trial=old_field['sha'],
            parent=parent['sha'],x=m['x_sha256'],initial_x=m['initial_x_sha256'],physical_source=m['source_block_coverage']['full_section'],
            force_N=m['latest_observation']['force_N'],k_N_per_mm=m['latest_observation']['k_N_per_mm'],vectors=vectors[2])
        states[order]=trial
        radial.save(progress,initial)
    initial['same_control_source_comparison']=center.section.comparison(states)
    radial.save(progress,initial)
    compare=space.adapt(prior.comparison,[('original_M9=before,measured_M11=after','original_M11=before,measured_M13=after'),
        ('relative_to_M11=rel','relative_to_M13=rel')])
    coupled=space.adapt(prior.coupled,[("out['adjacent_M9_M11']","out['adjacent_M11_M13']")],comparison=compare)
    return coupled(a,p,setup,source,contract,states[5],vectors,initial,solve,center.at_wall,responses)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
