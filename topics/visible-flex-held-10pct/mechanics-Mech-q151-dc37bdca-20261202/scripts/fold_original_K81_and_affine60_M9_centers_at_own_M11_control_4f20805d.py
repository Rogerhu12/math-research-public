"""Restore the two measured M9 fold fields at one angle in its registered M11 coordinates."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a90_M13_actual_well_and_saddle_virtual_work_4f20805d as transfer
import fold_a90_M13_retained_source_at_an_embedded_M11_field_4f20805d as arrays
import read_a90_M11_actual_thinner_neighbor_wall_and_conditional_flanks_4f20805d as records


radial,branch,center,require=transfer.radial,transfer.branch,transfer.center,transfer.require


def source_fields(a,p,tmp,old_setup,setup,keep,add,embed,old_chord_index=None):
    old,off0,A0,L0,D0,_,rules=old_setup
    model,off,A,L,D,_,_=setup
    degree,K,n_old,n_fixed,n_new,n_new_fixed,reference = p['physical_frame']
    require(old.basis.shape==(19,K,3) and model.basis.shape==(23,K,3) and (old.M,model.M)==(9,11) and D0.shape==(n_old,n_fixed) and
            D.shape==(n_new,n_new_fixed) and len(add)==n_new-n_old and
            np.array_equal(np.sort(np.r_[keep,add]),np.arange(n_new)),
            'Different physical coordinates or fixed spaces at this angle')
    for record in (p['measured_M9'],p['M9_registration']):
        center.physical.verified(a,record)
    registration=p['fold_archive']
    fields={}
    evidence={}
    reference_actions=old._reference@center.cp.reference_probes(old.size)
    with TemporaryDirectory(dir=tmp) as work:
        archive=Path(work)/'two_measured_M9_fold_sources.zip'
        records.wall.archived.archive_download(registration,archive)
        with ZipFile(archive) as z:
            require(len(z.infolist())==len(z.NameToInfo),'Duplicate source archive member')
            report_bytes=z.read('connected_fold.json')
            require(records.wall.archived.digest(report_bytes)==p['old_relation_sha256'],'Different measured coupled fold')
            report=json.loads(report_bytes)
            require(report['status']=='two_source_local_fold_candidates' and report['source_G3_G5_at_same_h_C']
                    and set(report['measured_centers'])=={'G3','G5'},'Missing actual common-control fold')
            for order,count in ((3,328),(5,556)):
                tag='G'+str(order)
                row=report['measured_centers'][tag]
                declared=p['old_centers'][tag]
                state=Path(row['state'])
                ptr=state.parent.parent/'progress.json'
                member=state.parent/'blocks/full_section/index.json'
                folder=tmp/'retained_fold_sources'
                path=transfer.extract(z,folder,state.as_posix(),declared['state'])
                progress_bytes=z.read(ptr.as_posix())
                progress_sha=records.wall.archived.digest(progress_bytes)
                require(progress_sha==declared.get('progress',progress_sha),'Different original progress record')
                progress=json.loads(progress_bytes)
                h_digest=row['full_tangent']['H_sha256']
                index=transfer.extract(z,folder,member.as_posix(),declared['index'])
                hdr=json.loads(index.read_bytes())
                x,m,e=center.cp.load_state(path,declared['state'],transfer.fold.SCHEMA,a.plan_sha)
                transfer.fold.trusted_parent(m)
                cover=m['source_block_coverage']['full_section']
                require(row['npz_sha256']==progress['checkpoint_sha256']==declared['state'] and
                        row['x_sha256']==m['x_sha256']==declared['x']==radial.digest(x) and
                        h_digest==declared.get('H',h_digest) and
                        m['h_mm']==row['h_mm']==report['local_fold_h_mm']==p['old_h_mm'] and
                        m['C_mm']==row['C_mm']==p['old_C_mm'] and
                        (m['K'],m['M'],m['angle_deg'],m['order'],m['reference_seed_h_mm'])==(K,9,degree,order,reference) and
                        m['status']=='solved' and m['mode']=='section' and m['parent']==progress['parent'] and
                        m['profile_contract']==report['contract'] and m['axes']==rules[order].meta and
                        m['source_sha256']==a.source_kernels and hdr['phase']=='full_section' and
                        hdr['completed']==hdr['total']==cover['completed_blocks']==count and
                        hdr['contract_sha256']==cover['contract_sha256'] and cover['index_sha256']==declared['index']
                        and m['latest_observation']['fixed_section_minimum_resolved'] and row['physical_rank']['fold_rank_resolved'],
                        'Different measured M9 fold, rule, parent or full material source')
                if order==5:
                    require(m['parent']['state_sha256']==fields['fold',3]['sha'],'Different G3 predecessor for G5')
                for group in hdr['members'].values():
                    for part in group:
                        name=part['file']
                        require(name==part['sha256']+'.npz' and Path(name).name==name,'Invalid material source member')
                        target=index.parent/name
                        if not target.exists():
                            transfer.extract(z,folder,(member.parent/name).as_posix(),part['sha256'])
                        else:
                            require(radial.sha(target)==part['sha256'],'Conflicting Cartesian material member')
                transfer.fold.wall(old,m['h_mm'])
                transfer.fold.wall(model,m['h_mm'])
                witness=branch.inputs.physical_witness(old,x,dict(m=m,e=e),reference_actions)
                material=arrays.full_arrays(index,n_old)
                require(radial.digest(material['H'])==h_digest,'Different physical M9 tangent')
                vec=branch.inputs.sensitivities(dict(x=x,m=m,arrays=material),D0,L0[:,0])
                del material
                for name in ('force_N','relaxed_radial_force_N','k_N_per_mm','dr_dh_N_per_mm'):
                    require(abs(vec[2]['replay'][name]-row['full_tangent']['replay'][name])<=1e-9,
                            'Original physical fold response changed')
                require(max(abs(A0@vec[0]-[1.,0.]))<1e-8 and max(abs(A0@vec[1]))<1e-8 and
                        max(abs(old.gauge@vec[0]))<1e-8 and max(abs(old.gauge@vec[1]))<1e-8,
                        'Original sensitivities left their physical control')
                y,projection=embed(old,model,x,degree)
                require(np.array_equal(y[keep],x) and not np.any(y[add]) and
                        np.max(abs(off+A@y-[m['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@y))<1e-8,
                        'The M11 transfer changes the actual M9 field')
                if old_chord_index is not None:
                    j=int(keep[old_chord_index])
                    require(x[old_chord_index]==p['original_affine_chord'] and y[j]==x[old_chord_index] and
                            not np.any(D[j]) and not np.any(L[j]) and not np.any(D0[old_chord_index]) and
                            not np.any(L0[old_chord_index]),'The retained affine chord changed')
                proof=dict(state=declared['state'],old_x=m['x_sha256'],embedded_x=radial.digest(y),
                    H=h_digest,progress=progress_sha,index=declared['index'],rule_blocks=count,
                    original_fixed_sha256=m['fixed_section_D_sha256'],restored_fixed_sha256=radial.digest(D0),
                    original_lift_sha256=m['one_mm_radial_lift_sha256'],restored_lift_sha256=radial.digest(L0[:,0]),
                    physical_witness=witness,physical_response=vec[2],embedding=projection)
                fields['fold',order]=dict(x=y,m=m,sha=declared['state'],index=index,known=None,receipt=proof,
                    member=f"{registration['run_id']}/{registration['archive_name']}/{state.as_posix()}")
                evidence[tag]=dict(proof,measured_fold=dict(row['physical_observables'],h_mm=row['h_mm'],C_mm=row['C_mm']))
    return fields,evidence
