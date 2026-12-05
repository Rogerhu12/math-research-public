"""Build the missing M10/11 natural and deformed blocks at the two original 45-degree fields."""
import inspect
import json
from copy import copy
from pathlib import Path
from shutil import copyfileobj
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import fold_a45_measured_local_fold_positive_neighbor_walls_4f20805d as own
import fold_a90_nested_M11_source_sections_4f20805d as nested

center, branch, radial, require = own.center, own.branch, own.radial, own.require
space, fold, cp = nested.space, nested.fold, nested.cp


def translated(fn, replacements, **scope):
    body = inspect.getsource(fn)
    for before, after in replacements:
        require(body.count(before) == 1, 'Changed registered source operation in '+fn.__name__+': '+before)
        body = body.replace(before, after)
    env = dict(fn.__globals__, **scope)
    exec(compile(body, inspect.getsourcefile(fn)+'::angle45_M11', 'exec'), env)
    return env[fn.__name__]


def native(a, plan, tmp, ident):
    # Recover the original natural frame without loading or refactoring an older deformed root.
    original = own.measured.inputs
    history = center.physical.verified(a,plan['center_request'])
    pair = original.checked(a,history['connected_minimum_plan'])
    src = inspect.getsource(original.recover)
    end = "    fold.wall(model,a.target_h_mm)"
    require(src.count(end)==1,'Changed original 48-ring material-frame constructor')
    env = dict(original.recover.__globals__)
    exec(compile(src[:src.index(end)]+'    return setup,reg\n',original.__file__+'::native_only','exec'),env)
    oldsetup, reg = env['recover'](a,pair,tmp)
    old = oldsetup[0]
    require(a.K==65 and a.angle==45 and a.fold_plan['original_grid']==[48,128,21,5] and len(old.grid.u)==128 and
            reg['natural_h_mm']==.034 and radial.digest(old._reference)==plan['old_H0_sha256'],
            'Different natural wall, material chart or M9 reference')
    fold.wall(old, .034)
    border = translated(space.native_border,[
        ('require(old.h==model.h==.024','fold.wall(model,.034)\n    require(old.h==model.h==.034'),
        ('native 64-ring reference','native 48-ring reference')])
    build = translated(space.build,[('model.projected_equator(np.pi/2)','model.projected_equator(np.pi/4)')],
                       native_border=border)
    setup, kept, added, proof = build(a,ident,oldsetup)
    return oldsetup, setup, reg, proof


def read_fields(a,p,tmp,oldsetup,setup,actual,oldreg):
    reg = actual['producer']
    require(reg['archive_sha256']==p['old_zip_sha256'] and actual['angle_deg']==45 and
            actual['status']=='two_source_local_fold_candidates' and set(actual['centers'])=={'G3','G5'},
            'Different original 45-degree fold or archive')
    archive = tmp/'original_45_center.zip'
    own.measured.archive_reader.archive_download(reg,archive)
    old, _, _, _, _, _, rules = oldsetup
    model, off, A, _, _, _, _ = setup
    full = {}
    with ZipFile(archive) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate source member in original archive')
        def document(name):
            blob=z.read(name)
            item=actual['source_files'][name]
            require(len(blob)==item['bytes'] and own.measured.archive_reader.digest(blob)==item['sha256'],
                    'Different registered source document '+name)
            return json.loads(blob)
        doc = document('connected_fold.json')
        old_frame = document('material_registration.json')
        require(doc['contract']==actual['contract'] and old_frame['reference_sha256']==oldreg['reference_sha256']
                and oldreg['reference_sha256']==p['old_H0_sha256'], 'Different original natural or fold identity')
        for order,count in ((3,328),(5,556)):
            key='G'+str(order)
            cur=actual['centers'][key]
            state=Path(cur['state'])
            require(not state.is_absolute() and '..' not in state.parts and state.name==cur['npz_sha256']+'.npz'
                    and cur['npz_sha256']==p['original_centers'][key] and cur['physical_rank']['fold_rank_resolved']
                    and cur['minimum_fixed_section_resolved'] and cur['source_blocks']==count,
                    'Different original field or fixed section')
            progress=document((state.parents[1]/'progress.json').as_posix())
            require(progress['checkpoint_sha256']==cur['npz_sha256'] and progress['angle_deg']==45 and
                    doc['measured_centers'][key]['state']==cur['state'] and
                    doc['measured_centers'][key]['full_tangent']==cur['full_tangent'],
                    'Different original progress or material tangent')
            member=state.parent/'blocks/full_section/index.json'
            hdr=document(member.as_posix())
            require(hdr['phase']=='full_section' and hdr['completed']==hdr['total']==count and
                    actual['source_files'][member.as_posix()]['sha256']==cur['source'],
                    'Incomplete original source accumulator')
            require(all(v['file']==v['sha256']+'.npz' and Path(v['file']).name==v['file']
                        for parts in hdr['members'].values() for v in parts),'Invalid matrix shard name')
            for name,digest in [(state,cur['npz_sha256']),(member,cur['source'])]+[
                    (member.parent/part['file'],part['sha256'])
                    for parts in hdr['members'].values() for part in parts]:
                dest=tmp/name
                if not dest.exists():
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(name.as_posix()) as inp, dest.open('wb') as out:
                        copyfileobj(inp,out)
                require(radial.sha(dest)==digest,'Different archived state, matrix or source shard')
            x,m,e=cp.load_state(tmp/state,cur['npz_sha256'],fold.SCHEMA,a.plan_sha)
            fold.trusted_parent(m)
            coverage=m['source_block_coverage']['full_section']
            require(m['profile_contract']==actual['contract'] and m['source_sha256']==a.source_kernels and
                    m['axes']==rules[order].meta and m['angle_deg']==45 and m['K']==65 and m['M']==9 and
                    m['order']==order and m['reference_seed_h_mm']==.034 and m['x_sha256']==cur['x_sha256']==radial.digest(x)
                    and m['h_mm']==cur['h_mm'] and m['C_mm']==cur['C_mm'] and coverage['index_sha256']==cur['source']
                    and coverage['contract_sha256']==hdr['contract_sha256'],'Changed original state, controls or integration')
            if order==5:
                require(m['parent']['state_sha256']==full['source',3][0]['sha'],'Different G3 parent for the G5 center')
            replay=translated(own.coordinates.record_frame,[("state['axes']==rules[5].meta","state['axes']==rules[state['order']].meta")])
            save_whitening=a.reference_whitening_error
            a.reference_whitening_error=oldreg['complete_natural_whitening_inf']
            try:
                frame_proof=replay(a,oldsetup,m,cur,x,e,reg,actual,old_frame,cur['full_tangent'])
            finally:
                a.reference_whitening_error=save_whitening
            fold.wall(old,m['h_mm'])
            fold.wall(model,m['h_mm'])
            witness=branch.inputs.physical_witness(old,x,dict(m=m,e=e),old._reference@cp.reference_probes(old.size))
            y, transfer=space.angular.embed(old,model,x,45.)
            require(np.max(abs(off+A@y-[m['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@y))<1e-8,
                    'Embedding changed fixed controls or body pose')
            pointer=dict(x=y,m=m,sha=cur['npz_sha256'],member=str(reg['run_id'])+'/'+reg['archive_name']+'/'+cur['state'],
                         receipt=dict(original_x=m['x_sha256'],embedded_x=radial.digest(y),H=cur['full_tangent']['H_sha256'],
                                      index=cur['source'],source_blocks=count,original_state=cur['npz_sha256'],transfer=transfer,
                                      original_frame=frame_proof,witness=witness))
            full['source',order]=pointer,tmp/member
    archive.unlink()
    return full


def source_border():
    # The original totals, 3744 forces and 3744-square tangent are copied from this rule and field.
    # Only seven old columns are contracted again as witnesses. Full two-sided actions use the original basis.
    f=nested.cross.conditional_section
    return translated(f,[
        ('len(old)!=2160 or len(new)!=780 or dim!=2940','len(old)!=3744 or len(new)!=780 or dim!=4524'),
        ('rectangle(view,t,11)','rectangle(view,t,19)'),
        ('rectangle(view,t.swapaxes(-1,-2),11)','rectangle(view,t.swapaxes(-1,-2),19)'),
        ('retained_first_variation=np.zeros((2,len(old)))','retained_first_variation=np.zeros((2,7))'),
        ('energy,f=view.energy_gradient(field)',
         'partial=copy(view)\n            partial.basis, indices=incremental_basis(view.basis)\n'
         '            require(np.array_equal(indices,old_witness_ids()),"Different retained work witnesses")\n'
         '            energy,f=partial.energy_gradient(field)'),
        ('bend=copy(view);bend.Cm=0.','bend=copy(partial);bend.Cm=0.'),
        ("+=f[new]","+=f[:780]"),("+=gb[new]","+=gb[:780]"),
        ("+=f[old]","+=f[780:]"),("+=gb[old]","+=gb[780:]"),
        ("result['retained_first_variation'][i]-data[k]","result['retained_first_variation'][i]-data[k][witness_ids]"),
        ("err_g=[","witness_ids=old_witness_ids()\n        err_g=["),
        ("proof.update(original_source=", "proof.update(retained_force_witness_indices=witness_ids.tolist(),original_source=")
    ],require=require,incremental_basis=nested.incremental_basis,
      old_witness_ids=lambda: np.array([3705+i for i in (0,14,15,38)]+[
          (m*65+k)*3+j for m,k,j in ((0,0,0),(9,32,1),(18,64,2))]))


def make_solver(parents):
    bound_source=source_border()
    bank={(r,record['m']['h_mm'],radial.digest(record['x'])):(record,index)
          for (_,r),(record,index) in parents.items()}
    def measure(q,x,D,lift,guard):
        matching=[v for (r,h,d),v in bank.items()
                  if h==q.shell.h and v[0]['m']['axes']==q.rule.meta and d==radial.digest(x)]
        if not matching:
            return fold.full_section(q,x,D,lift,guard)
        require(len(matching)==1,'Ambiguous original deformed border')
        parent,index=matching[0]
        data=nested.unpack(index,3744)
        require(radial.digest(data['H'])==parent['receipt']['H'],'Different original Cartesian Hessian')
        q.original_source=dict(m=parent['m'],arrays=data,receipt=parent['receipt'])
        q.angular_embedding=radial.digest(x)
        try:
            result=bound_source(q,x,D,lift,guard)
            index=q.fold_output/'states/blocks/full_section/index.json'
            g=nested.stored_gradient(index,len(x))
            kept=q.shell.angular_parent_indices
            added=np.setdiff1d(np.arange(len(x)),kept)
            projected=D.T@g
            require(np.array_equal(g[kept],data['force']) and len(added)==780,'Different original 3744 virtual works')
            proof=result[0]['signed_parent_border']
            radial.save(q.fold_output/'original_field_added_virtual_work.json',dict(
                original_state=parent['sha'],embedded_field=q.angular_embedding,source_rule=q.rule.meta,
                physical_old_count=3744,physical_new_count=780,old_force_sha256=radial.digest(data['force']),
                new_force_sha256=radial.digest(g[added]),full_force_sha256=radial.digest(g),
                fixed_original_inf=float(np.max(abs(projected[:3736]))),
                fixed_added_inf=float(np.max(abs(projected[3736:]))),fixed_l2=float(np.linalg.norm(projected)),
                original_energy_J=parent['m']['latest_observation']['energy_J'],border=proof))
            return result
        finally:
            del q.original_source
    factory=branch.bound(center.roots.make_section_solver,adequate_section_read=center.section_read)
    old=factory()
    # make_section_solver supplies the original physical corrector with its measured force/position criterion.
    body=inspect.getsource(center.section.solve)
    env=dict(old.__globals__,fold=SimpleNamespace(**dict(vars(fold),full_section=measure)))
    for before,after in [('K=65,M=9,angle_deg=90','K=65,M=11,angle_deg=45'),
                         ('reference_seed_h_mm=.024','reference_seed_h_mm=.034'),
                         ('M9/F15 plus 24 true F5 displacements','M11/F15 retaining the 24 measured F5 displacements')]:
        require(body.count(before)==1,'Changed original section identity')
        body=body.replace(before,after)
    exec(compile(body,center.section.__file__+'::angle45_M11_solve','exec'),env)
    return env['solve']


def responses(index,state,setup):
    def unpack(path,n):
        members=json.loads(path.read_bytes())['members']
        extra=({'physical_HVP':(n,), 'retained_first_variation':(2,7), 'original_energies':(2,)}
               if 'physical_HVP' in members else {})
        return nested.unpack(path,n,extra)
    return branch.bound(center.responses,unpack=unpack)(index,state,setup)
