"""Read the same two measured 60-degree roots and their own Cartesian M9 material operators."""
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import fold_a60_M11_retained_affine_chord_and_780_modes_4f20805d as frame

physical, oldop, require, radial = frame.own, frame.original, frame.require, frame.radial


def fields(a,p,tmp,pair,oldsetup,setup,keep):
    old,_,_,L0,D0,_,rules=oldsetup
    model,off,A,_,_,_,_=setup
    reference=old._reference@physical.center.cp.reference_probes(old.size)
    out={}
    for role in ('well','saddle'):
        reg=p['archives'][role]
        path=tmp/(role+'.zip')
        oldop.prior.receiver.archive_source.archive_download(reg,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Repeated original source member')
            import json
            body=z.read('connected_root.json')
            require(len(body)==reg['root_bytes'] and oldop.prior.receiver.archive_source.digest(body)==reg['root_sha256'],
                    'Changed archive result at the selected 60-degree endpoint')
            record=json.loads(body)
            root=record['qualified_root']
            tag='minimum' if role=='well' else 'saddle'
            require(record['role']==tag and record['actual_wall_mm']==pair['h_mm']
                    and record['original_middle']==pair['common_middle_G5'] and record['physical_coefficients']==3745
                    and record['allowed_fixed_section']==3736 and record['preserved_chord_coordinate']==pair['affine_chord_coordinate']
                    and root['actual_G5_checkpoint']==pair['by_rule']['G5'][role]['state']
                    and root['fixed_section_positive'],'Changed affine wall, source path or endpoint')
            for order,count in ((3,328),(5,556)):
                label='G'+str(order)
                retained=pair['by_rule'][label][role]
                ob=root['measurement']['by_rule'][label]
                require(ob['state_sha256']==retained['state'] and ob['x_sha256']==retained['x']
                        and ob['C_mm']==retained['C_mm'] and ob['k_N_per_mm']==retained['k_N_per_mm']
                        and ob['source_blocks']==count and ob['fixed_section_dimensions']==3736
                        and all(ob['source_observables'][k]==retained[k] for k in
                                ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')),
                        'Changed measured root responses')
                dest=tmp/role
                state=oldop.extract(z,dest,ob['state'],ob['state_sha256'])
                x,m,e=physical.center.cp.load_state(state,ob['state_sha256'],oldop.fold.SCHEMA,a.plan_sha)
                oldop.fold.trusted_parent(m)
                require(m['profile_contract']==record['contract'] and m['status']=='solved' and
                        (m['K'],m['M'],m['angle_deg'],m['order'],m['mode'])==(65,9,60,order,'section')
                        and m['h_mm']==pair['h_mm'] and m['C_mm']==ob['C_mm'] and m['axes']==rules[order].meta
                        and m['source_sha256']==a.source_kernels and radial.digest(x)==ob['x_sha256']
                        and m['fixed_section_D_sha256']==radial.digest(D0) and m['one_mm_radial_lift_sha256']==radial.digest(L0[:,0])
                        and x.shape==(3745,) and x[-1]==pair['affine_chord_coordinate'],
                        'Different original physical state, quadrature or eight-row affine frame')
                if order==5:
                    require(m['parent']['state_sha256']==out[role,3]['signed']['state'] and
                            np.array_equal(out[role,3]['old_x'],x),'The two actual rules describe different root fields')
                witness=physical.center.branch.inputs.physical_witness(old,x,dict(m=m,e=e),reference)
                y,replay=frame.natural.angular.embed(old,model,x,60.)
                require(np.array_equal(y[keep],x) and y[-1]==x[-1] and
                        max(abs(A@y+off-[ob['C_mm'],0.]))<1e-8 and max(abs(model.gauge@y))<1e-8,
                        'Changed force evaluation point in the enlarged affine frame')
                coverage=m['source_block_coverage']['full_section']
                index_member=Path(ob['state']).parent/'blocks/full_section/index.json'
                index=oldop.extract(z,dest,index_member,coverage['index_sha256'])
                head=json.loads(index.read_bytes())
                require(head['total']==head['completed']==coverage['completed_blocks']==count and
                        head['contract_sha256']==coverage['contract_sha256'],'Incomplete original Cartesian tangent')
                for name in ('H','force'):
                    for part in head['members'][name]:
                        require(part['file']==part['sha256']+'.npz','Invalid original tangent shard')
                        oldop.extract(z,dest,index_member.parent/part['file'],part['sha256'])
                g=oldop.prior.inputs.stored_gradient(index,3745)
                out[role,order]=dict(y=y,old_x=x,old_force=g,index=index,signed=retained,
                    evidence=dict(old_state=ob['state_sha256'],old_x=radial.digest(x),old_force=radial.digest(g),
                        full_section_index=coverage['index_sha256'],physical_witness=witness,embedding=replay))
        path.unlink()
    return out
