"""Observe the neighboring positive walls of the measured 45-degree M11 local fold."""
import inspect
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import fold_a45_M11_coupled_center_from_two_actual_M9_fields_4f20805d as measured
import fold_a90_M11_neighbor_walls_from_measured_center_4f20805d as existing


local, center, branch, radial, require = measured.local, measured.center, measured.branch, measured.radial, measured.require
side, extract = existing.side, existing.extract


def read_archive(a, tmp, registration, report, producer):
    source = tmp/'original_45_M11_center.zip'
    dest = tmp/'actual_45_M11'
    side.reader.archived.archive_download(registration, source)
    current=report['centers']['G5']
    with ZipFile(source) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate numerical member')
        def verified(spec):
            path=extract(z,dest,spec['path'],spec['sha256'])
            require(path.stat().st_size==spec['bytes'],'Different signed document size')
            return json.loads(path.read_bytes())
        original=verified(report['report'])
        measured_seed=verified(report['original_input'])
        require(original['contract']==report['contract'] and original['angle_deg']==45 and
                original['status']=='two_source_local_fold_candidates' and original['physical_dimension']==4524 and
                original['fixed_section_dimension']==4516 and original['local_fold_h_mm']==report['local_fold_h_mm']
                and original['source_M9_fold']==producer['measured_fold'] and
                measured_seed['source_M9_fold']==producer['measured_fold'],'Changed original coupled center')
        for label,count in [('G3',328),('G5',556)]:
            original_center=original['measured_centers'][label]
            field=report['centers'][label]
            require(original_center['npz_sha256']==field['npz_sha256'] and original_center['state']==field['state'] and
                    original_center['x_sha256']==field['x_sha256'] and
                    original_center['physical_rank']['fold_rank_resolved'] and original_center['fixed_lambda_min']>0 and
                    field['source_blocks']==count and field['minimum_fixed_section_resolved'],'Different measured source state')
        proof=measured_seed['current_material_reference']
        native=proof['natural_reference']
        require(native['reference_h_mm']==.034 and native['retained']==3744 and native['added']==780 and
                native['old_sha256']==producer['old_H0_sha256'] and proof['new_size']==4524 and
                proof['new_fixed_rank']==4516 and proof['old_fixed_rank']==3736 and proof['added_rank']==780,
                'Different 45 degree physical rank or natural reference wall')
        ident=report['contract']
        index_id=branch.nested.signature(dict(run=ident,role='native_M11_plus24',h_mm=.034,
                        original=native['old_sha256'],keep=proof['retained_indices_sha256'],
                        add=radial.digest(np.arange(19*65*3,23*65*3))))
        nref=Path('reference_matrices')/index_id/'index.json'
        coord=Path('reference_matrices')/ident/'M11_physical_coordinates.json'
        for name in (nref,coord):
            data=z.read(name.as_posix())
            path=a.out/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        header=json.loads((a.out/nref).read_bytes())
        parts=header['matrices']['direct']['upper_parts']
        require(parts,'Missing completed M11 natural matrix')
        for part in parts:
            require(Path(part['file']).name==part['file'],'Invalid natural matrix member')
            extract(z,a.out,nref.parent/part['file'],part['sha256'])
        coordinates=json.loads((a.out/coord).read_bytes())
        require(coordinates['contract']==ident and coordinates['natural_sha256']==native['new_sha256'],
                'Different original M11 coordinate matrix')
        extract(z,a.out,coord.with_suffix('.npz'),coordinates['sha256'])
        member=Path(current['state'])
        state_path=extract(z,dest,member,current['npz_sha256'])
        index=extract(z,dest,member.parent/'blocks/full_section/index.json',current['source'])
        field_index=json.loads(index.read_bytes())
        require(field_index['total']==field_index['completed']==556 and field_index['phase']=='full_section' and
                set(field_index['members'])=={'H','force','force_bend','totals','strain','probe_fd'},
                'Incomplete original fine-rule tangent')
        for pieces in field_index['members'].values():
            for part in pieces:
                require(part['file']==part['sha256']+'.npz','Different physical matrix shard')
                extract(z,dest,member.parent/'blocks/full_section'/part['file'],part['sha256'])
    source.unlink()
    return state_path,index,original,proof


def frame(a,p,tmp):
    tmp=Path(tmp)
    checked=lambda v:center.physical.verified(a,v)
    formal=checked(p['measured_fold'])['alpha45']
    full=checked(p['observed_original'])
    req=checked(p['actual_center_request'])
    pair=checked(p['archive_registration'])
    archive=next(v for v in pair['cases'] if v['degree']==45)
    original_id=branch.nested.signature([p['actual_center_request'][1],radial.sha(Path(measured.__file__)),req['seed_state']])
    require(formal['contract']==full['contract']==original_id and full['degree']==formal['degree']==45 and
            all(radial.sha(a.base/name)==sha for name,sha in req['operators'].items()) and
            full['archive']['archive_sha256']==archive['archive_sha256'] and
            full['centers']['G3']['npz_sha256']==full['centers']['G5']['parent'][0] and
            full['centers']['G5']['npz_sha256']==formal['center']['G5']['state']==p['parent_state_sha256'],
            'Different signed local fold or physical starting field')
    state_path,index,original,expected=read_archive(a,tmp,archive,full,req)
    old,setup,_,proof=local.native(a,req,tmp,original_id)
    del old
    model,off,A,L,D,grid,rules=setup
    require(model.size==4524 and D.shape==(4524,4516) and L.shape==(4524,2) and
            radial.digest(D)==expected['fixed_basis_sha256']==proof['fixed_basis_sha256'] and
            radial.digest(L)==expected['lift_sha256']==proof['lift_sha256'] and
            radial.digest(model._reference)==expected['natural_reference']['new_sha256'] and
            a.reference_whitening_error==proof['whitening_infinity']<1e-5,'Different restored 45 degree reference')
    f=full['centers']['G5']
    x,m,e=center.cp.load_state(state_path,f['npz_sha256'],center.fold.SCHEMA,a.plan_sha)
    center.fold.trusted_parent(m)
    require((m['K'],m['M'],m['angle_deg'],m['order'])==(65,11,45,5) and m['mode']=='section' and
            m['profile_contract']==original_id and m['source_sha256']==a.source_kernels and m['axes']==rules[5].meta
            and m['x_sha256']==f['x_sha256']==radial.digest(x) and m['h_mm']==f['h_mm'] and m['C_mm']==f['C_mm'] and
            [m['parent']['state_sha256'],m['parent']['x_sha256'],m['parent']['incoming_h_mm'],m['parent']['C_mm']]==f['parent'] and
            m['parent']['state_sha256']==full['centers']['G3']['npz_sha256'] and
            m['source_block_coverage']['full_section']['index_sha256']==f['source'] and
            radial.digest(D)==m['fixed_section_D_sha256'] and radial.digest(L[:,0])==m['one_mm_radial_lift_sha256'],
            'Different actual equilibrium, saved tangent or amplitude lift')
    center.fold.wall(model,m['h_mm'])
    witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@center.cp.reference_probes(model.size))
    state=dict(x=x,m=m,sha=f['npz_sha256'],member='/'.join([str(archive['run_id']),archive['archive_name'],f['state']]))
    w,vh,audit=local.responses(index,state,setup)
    raw=original['measured_centers']['G5']['full_tangent']
    require(audit['H_sha256']==raw['H_sha256'] and abs(audit['replay']['k_N_per_mm']-f['k_N_per_mm'])<=1e-9 and
            abs(audit['replay']['relaxed_radial_force_N']-f['relaxed_r_N'])<=1e-9 and
            abs(audit['replay']['dr_dh_N_per_mm']-f['dr_dh_N_per_mm'])<=1e-9,'Different actual source response')
    parent=dict(producer=archive,centers=full['centers'],local_source_linear_h_envelope_mm=full['local_source_linear_h_envelope_mm'])
    a.recovered_45_M11=(parent,state,(w,vh),dict(original_field=witness,reference_sha256=radial.digest(model._reference),
        original_center_full_section_sha256=f['source'],source_tangent=audit,source_H_reassembled=False))
    return setup,dict(reference_sha256=radial.digest(model._reference))


def recover_center(a,p,tmp,setup):
    result=a.recovered_45_M11
    del a.recovered_45_M11
    return result


def main():
    src=inspect.getsource(side.run)
    for old,new in [('setup, reg = center.frame(a,p,tmp)','setup, reg = frame(a,p,tmp)'),
                    ('K=65, M=9, angle_deg=90','K=65, M=11, angle_deg=45'),
                    ('branch.bound(roots.make_section_solver,adequate_section_read=center.section_read)()',
                     'local.make_solver({})')]:
        require(src.count(old)==1,'Changed positive-wall continuation')
        src=src.replace(old,new)
    env=dict(side.run.__globals__,__file__=__file__,frame=frame,recover_center=recover_center,local=local)
    exec(compile(src,__file__+'::actual_45_M11_wall','exec'),env)
    branch.bound(branch.main,__file__=__file__,run=env['run'])()


if __name__=='__main__':
    main()
