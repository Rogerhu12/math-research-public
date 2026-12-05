"""Recover the original 30-degree K81 frame and add the M10/M11 bulk harmonics at its native thickness."""
from copy import copy
from pathlib import Path
import inspect
import json

import numpy as np

import fold_a30_h00365_connected_root_inputs_4f20805d as original
import fold_a45_M11_own_measured_source_border_4f20805d as adapter
import fold_a90_M13_actual_well_and_saddle_virtual_work_4f20805d as measurement

space,radial,require=adapter.space,original.radial,original.require
branch,fold,cp=original.branch,original.fold,original.cp


def frames(a,p,ident,tmp):
    """Stop the registered M9 input routine before it reads a deformed middle tangent."""
    req=original.checked(a,p['native_problem'])
    src=inspect.getsource(original.recover)
    end='    fold.wall(model,a.target_h_mm)'
    require(src.count(end)==1,'Different native K81 frame constructor')
    env=dict(original.recover.__globals__)
    exec(compile(src[:src.index(end)]+'    return setup,reg\n',original.__file__+'::native_only','exec'),env)
    old,reg=env['recover'](a,req,tmp)
    require((a.K,a.angle,a.target_h_mm)==(81,30,.00365) and a.fold_plan['original_grid']==[48,128,21,5] and
            old[0].size==4656 and old[4].shape==(4656,4648) and old[0].h==reg['natural_h_mm']==.05 and
            radial.digest(old[0]._reference)==reg['reference_sha256']==p['native_H0_sha256'],
            'Different 30 degree natural model')
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    shell=adapter.translated(space.shell_at_M11,[
        ('base.size==3720','base.size==4632'),('old.size==3744','old.size==4656'),('(19,65,3)','(19,81,3)'),
        ('19*65*3,23*65*3','19*81*3,23*81*3'),('model.size==4524','model.size==5628'),
        ('len(kept)==3744','len(kept)==4656'),('len(added)==780','len(added)==972'),
        ("jets['cartesian_coordinates']==780","jets['cartesian_coordinates']==972")])
    border=adapter.translated(space.native_border,[
        ('require(old.h==model.h==.024','fold.wall(model,.05)\n    require(old.h==model.h==.05'),
        ('(3744,3744)','(4656,4656)'),('native 64-ring reference','native 48-ring reference'),
        ('retained=3744,added=780','retained=4656,added=972')])
    builder=adapter.translated(space.build,[
        ('model.projected_equator(np.pi/2)','model.projected_equator(np.deg2rad(30.))'),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(5628,5620) and L.shape==(5628,2)'),
        ('D[added,:3736]','D[added,:4648]'),('D.shape==(4524,4516) and err','D.shape==(5628,5620) and err')],
        shell_at_M11=shell,native_border=border)
    new,keep,add,native=builder(a,ident,old)
    require(len(add)==972 and np.array_equal(new[4][keep,:4648],old[4]) and not np.any(new[4][add,:4648]),
            'Lost original allowed coordinates')
    return old,new,keep,add,reg,native


def incremental(basis):
    fn=getattr(incremental,'project',None)
    if fn is None:
        fn=adapter.translated(adapter.nested.incremental_basis,[
            ('(23,65,3)','(23,81,3)'),('(4,65,3)','(4,81,3)'),('new.size=780','new.size=972'),
            ('(9,32,1),(18,64,2)','(9,40,1),(18,80,2)'),('19*65*3+i','19*81*3+i'),
            ('(m*65+k)*3+j','(m*81+k)*3+j')])
        incremental.project=fn
    return fn(basis)


def read_endpoints(a,p,source,original_setup,setup,tmp,registration):
    measured={}
    old,off,axes,lift,D,raw,rules=original_setup
    model,new_off,new_axes,_,_,_,_=setup
    expect=source['a30']['connected_pair']
    roots={'well':original.checked(a,p['well'])['continued_minimum'],
           'saddle':original.checked(a,p['saddle'])}
    require(roots['well']['role']=='minimum' and roots['saddle']['role']=='saddle' and
            all(all(doc[k]==v for k,v in expect['common_parent'].items()) for doc in roots.values()),
            'Changed accepted roots or common middle')
    fold.wall(old,.00365)
    fold.wall(model,.00365)
    for role,doc in roots.items():
        reg=p['archives'][role]
        require(reg['run_id']==doc['run_id'] and reg['archive_id']==doc['archive_id'] and
                reg['archive_bytes']==doc['archive_bytes'] and reg['archive_sha256']==doc['archive_sha256'],
                'Different source archive for '+role)
        path=tmp/(role+'.zip')
        measurement.prior.receiver.archive_source.archive_download(reg,path)
        with measurement.ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Repeated archive member')
            root=doc['qualified_root']
            require(root['state_sha256']==expect[role+'_state'] and root['C_mm']==expect[role+'_C_mm'],
                    'Different accepted endpoint '+role)
            for order,n in ((3,328),(5,556)):
                tag='G'+str(order)
                row=root['by_rule'][tag]
                step,=[s['by_rule'][tag] for s in doc['measured_steps'] if s['accepted'] and
                       s['by_rule'][tag]['state_sha256']==row['state_sha256']]
                directory=tmp/role
                state=measurement.extract(z,directory,row['state'],row['state_sha256'])
                index=measurement.extract(z,directory,step['H_index'],step['H_index_sha256'])
                header=json.loads(index.read_bytes())
                x,m,e=cp.load_state(state,row['state_sha256'],fold.SCHEMA,a.plan_sha)
                fold.trusted_parent(m)
                cov=m['source_block_coverage']['full_section']
                require(m['axes']==rules[order].meta and m['order']==order and m['K']==81 and m['M']==9 and
                    m['status']=='solved' and m['mode']=='section' and m['h_mm']==.00365 and
                    m['angle_deg']==30 and m['reference_seed_h_mm']==.05 and m['C_mm']==row['C_mm'] and
                    m['profile_contract']==doc['control_contract'] and m['source_sha256']==a.source_kernels and
                    m['x_sha256']==row['x_sha256']==step['x_sha256'] and row['fixed_section_positive'] and
                    header['phase']=='full_section' and header['completed']==header['total']==step['source_blocks']==n and
                    cov['index_sha256']==step['H_index_sha256'] and
                    cov['contract_sha256']==header['contract_sha256']==step['source_contract'],
                    'Different source state, material chart, or tangent')
                if order==5:
                    require(m['parent']['state_sha256']==root['by_rule']['G3']['state_sha256'] and
                            row['x_sha256']==root['by_rule']['G3']['x_sha256'],'Different G3 parent')
                for key in ('H','force'):
                    for part in header['members'][key]:
                        require(part['file']==part['sha256']+'.npz','Invalid constituent source filename')
                        measurement.extract(z,directory,str(Path(step['H_index']).parent/part['file']),part['sha256'])
                witness=original.section.inputs.physical.recorded.evidence(old,x,off,axes,e,m,raw,a.fold_plan)
                from_rows=np.vstack((e['gauge'],e['control_rows']))
                current=np.vstack((old.gauge,axes))
                require(from_rows.shape==current.shape==(8,4656),'Different allowable row count')
                oldQ,oldR=np.linalg.qr((from_rows/np.linalg.norm(from_rows,axis=1)[:,None]).T,mode='reduced')
                newQ,newR=np.linalg.qr((current/np.linalg.norm(current,axis=1)[:,None]).T,mode='reduced')
                projector_error=max(np.linalg.norm(oldQ-newQ@(newQ.T@oldQ),ord=2),
                                    np.linalg.norm(newQ-oldQ@(oldQ.T@newQ),ord=2))
                require(np.linalg.matrix_rank(oldR)==np.linalg.matrix_rank(newR)==8 and projector_error<=1e-9 and
                        np.max(abs(from_rows@D))<1e-8 and
                        np.max(abs(from_rows@lift-np.vstack((np.zeros((6,2)),np.eye(2)))))<1e-8 and
                        registration['complete_natural_whitening_inf']<1e-5,'Changed physical eight-row section')
                y,embed=space.angular.embed(old,model,x,30.)
                require(np.max(abs(new_off+new_axes@y-[m['C_mm'],0.]))<1e-8 and
                        np.max(abs(model.gauge@y))<1e-8,'Changed original field or controls in M11')
                g=measurement.prior.inputs.stored_gradient(index,4656)
                measured[role,order]=dict(y=y,old_force=g,index=index,signed=dict(
                    energy_J=row['source_observables']['energy_J'],k_N_per_mm=row['k_N_per_mm']),evidence=dict(
                    state=row['state_sha256'],x=row['x_sha256'],force=radial.digest(g),index=step['H_index_sha256'],
                    old_D=m['fixed_section_D_sha256'],D=radial.digest(D),old_radial_L=m['one_mm_radial_lift_sha256'],
                    radial_L=radial.digest(lift[:,0]),gauge_projector_error=float(projector_error),
                    observed=row['source_observables'],witness=witness,embedding=embed))
        path.unlink()
    return measured
