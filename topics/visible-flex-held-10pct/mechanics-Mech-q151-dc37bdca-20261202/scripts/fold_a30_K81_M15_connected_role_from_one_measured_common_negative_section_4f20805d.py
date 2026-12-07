"""Trace one connected 30-degree M15 root from the archived M15 common section at h=.00365 mm."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d as common

frame, original, require, radial, branch = common.frame, common.original, common.require, common.radial, common.branch
download = original.work.storage.prior.receiver.archive_source.archive_download
extract = original.storage.extract
OBS = ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')


def common_field(a,p,common_plan,small,tmp):
    reg=p['common_archive']
    with TemporaryDirectory(dir=tmp) as folder:
        local=Path(folder)
        path=local/'common.zip'
        download(reg,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())), 'Duplicate common-source member')
            name,digest=p['common_report']
            body=z.read(name)
            require(sha256(body).hexdigest()==digest, 'Changed measured common M15 report')
            doc=json.loads(body)
            c=doc['contract']
            ident=json.loads(z.read('identity.json'))
            native=doc['actual_frame']
            point=doc['accepted_common_negative']
            require(ident==dict(contract=c,request_sha256=p['common_request'][1]) and
                    (doc['degree'],doc['h_mm'],doc['K'],doc['M'],doc['physical'],doc['fixed_C_S'])==
                    (30,.00365,81,15,7572,7564) and doc['original_negative']==common_plan['M13_negative'] and
                    doc['status']=='measured common negative M15 section' and point['G5_state']==p['M15_negative']
                    and point['force_interval_N'][1]<0, 'Different measured common M15 section')
            cache=local/'registered_frame'
            original.storage.restore_native(z,cache,native['matrix'])
            coord=Path(native['coordinate_index'])
            require(coord==Path('reference_matrices')/c/'K81_M15_physical_coordinates.json',
                    'Different shared M15 coordinate source')
            extract(z,cache,coord,native['coordinate_index_sha256'])
            extract(z,cache,coord.with_suffix('.npz'),native['coordinate_npz_sha256'])
            own=a.out
            read=branch.sweeps.take_metric
            def restored(out,signature,dim):
                value=read(out,signature,dim)
                if dim==7572:
                    require(value is not None and str(Path('reference_matrices')/signature/'index.json')==
                            native['matrix']['member'], 'Missing shared M15 native matrix')
                return value
            try:
                a.out=cache
                with patch.object(branch.sweeps,'take_metric',restored):
                    setup,keep,added,proof=frame.build(a,c,small)
            finally:
                a.out=own
            model,off,A,L,D,_,rules=setup
            require(proof['fixed_basis_sha256']==native['D_sha256']==radial.digest(D)
                    and proof['lift_sha256']==native['L_sha256']==radial.digest(L) and
                    proof['natural_reference']['new_sha256']==native['matrix_sha256'] and
                    radial.digest(keep)==doc['retained_indices'] and radial.digest(added)==doc['added_indices'],
                    'Shared M15 physical frame changed')
            original.space.k81.fold.wall(small[0],.00365)
            original.space.k81.fold.wall(model,.00365)
            results={}
            summary=doc['shared_middle']['measurement']
            require(summary['measured_reaction_sign']==-1 and summary['C_mm']==point['C_mm'] and
                    summary['measured_force_interval_N']==point['force_interval_N'], 'Changed common force interval')
            for order,n in ((3,328),(5,556)):
                tag='G'+str(order)
                row=point['by_rule'][tag]
                member=Path(row['state'])
                require(member.name==row['state_sha256']+'.npz' and member.parts[-3:-1]==(tag,'states')
                        and row['state_sha256']==summary['by_rule'][tag]['state_sha256'], 'Different common state')
                file=extract(z,local/'state',member,row['state_sha256'])
                x,m,_=original.space.k81.cp.load_state(file,row['state_sha256'],original.space.k81.fold.SCHEMA,a.plan_sha)
                original.space.k81.fold.trusted_parent(m)
                ix=member.parent/'blocks/full_section/index.json'
                payload=z.read(str(ix))
                header=json.loads(payload)
                h=m['source_block_coverage']['full_section']
                require(sha256(payload).hexdigest()==h['index_sha256']==row['index'] and
                        header['completed']==header['total']==h['completed_blocks']==n and
                        header['contract_sha256']==h['contract_sha256'] and
                        (m['K'],m['M'],m['h_mm'],m['angle_deg'],m['order'],m['status'])==(81,15,.00365,30,order,'solved') and
                        m['profile_contract']==c and m['source_sha256']==a.source_kernels and m['axes']==rules[order].meta
                        and m['fixed_section_D_sha256']==native['D_sha256'] and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0])
                        and m['x_sha256']==row['x_sha256']==radial.digest(x) and x.shape==(7572,)
                        and m['C_mm']==point['C_mm'] and m['parent']==doc['shared_middle'][tag+'_solver_parent']
                        and all(m['latest_observation'][k]==row['source_observables'][k] for k in OBS)
                        and np.max(abs(off+A@x-[point['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@x))<1e-8,
                        'Different shared M15 material field or controls')
                results[order]=dict(x=x,m=m,sha=row['state_sha256'],
                    member='/'.join([str(reg['run_id']),reg['archive_name'],str(member)]))
            middle=results[5]
            slope=doc['relaxed_amplitude_derivative']
            require(middle['sha']==point['G5_state'] and middle['m']['parent']['state_sha256']==results[3]['sha'] and
                    slope['state']==middle['sha'] and slope['x']==radial.digest(middle['x']) and
                    (slope['fixed_section'],slope['radial_lift'])==(native['D_sha256'],radial.digest(L[:,0])),
                    'Different shared M15 radial derivative')
            stored=extract(z,local/'state',slope['member'],slope['sha256'])
            with np.load(stored,allow_pickle=False) as bank:
                w=bank['w'].copy()
            require(w.shape==(7572,) and radial.digest(w)==slope['w_sha256'] and np.max(abs(A@w-[1.,0.]))<1e-8
                    and np.max(abs(model.gauge@w))<1e-8, 'Shared M15 derivative or its controls changed')
            return setup,keep,added,dict(middle,w=w,summary=summary),doc


def seed_field(a,p,doc,small,setup,keep,added,tmp):
    role=p['role']
    guider=original.checked(a,p['M13_guide'])
    point=guider[p['guide_point']]
    root=p['guide_point'] in ('accepted_minimum','accepted_saddle')
    require((role=='minimum' and p['guide_point']=='accepted_minimum') or
            (role=='saddle' and p['guide_point'] in ('accepted_saddle','latest_measured_fixed_section')),
            'Different role for the M13 predictor')
    require(guider['contract']==p['M13_contract'] and guider['common_negative']==doc['original_negative']
            and (guider['degree'],guider['h_mm'],guider['K'],guider['M'])==(30,.00365,81,13) and
            (point['G5_state'] if root else point['state'])==p['guide_G5_state'], 'Different M13 guide')
    reg=p['guide_archive']
    require(reg==guider.get('physical_archive',guider.get('archive')), 'Different M13 guide archive')
    read=frame.adapt(common.larger.material_field,[
        ("(65,15,90,.00218,'section','solved',order)","(81,13,30,.00365,'section','solved',order)"),
        ('x.shape==(6084,)','x.shape==(6600,)')])
    fields={}
    with TemporaryDirectory(dir=tmp) as f:
        local=Path(f)
        path=local/'guide.zip'
        download(reg,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())), 'Duplicate guide source member')
            state=json.loads(z.read('identity.json'))
            raw=json.loads(z.read('a30_K81_M13_actual_well_and_saddle.json'))
            require(state['contract']==raw['contract']==guider['contract'] and
                    raw['shared_middle']['G5_state']==guider['common_negative'], 'Different guide branch')
            branch_history=raw['branches'][role]
            if root:
                require(branch_history['accepted_root']['source_state']==p['guide_G5_state'], 'Different accepted M13 root')
            steps=[s for s in branch_history['steps'] if s.get('continuation_accepted') and s.get('G5_state')==p['guide_G5_state']]
            require(len(steps)==1 and steps[0]['measurement']['C_mm']==point['C_mm'], 'Different measured M13 guide section')
            step=steps[0]
            for order in (3,5):
                tag='G'+str(order)
                r=step['measurement']['by_rule'][tag]
                observed=point['by_rule'][tag]
                member=Path(r['state'])
                index=member.parent/'blocks/full_section/index.json'
                digest=sha256(z.read(str(index))).hexdigest()
                require(r['state_sha256']==observed.get('state_sha256',observed['state'])
                        and r['x_sha256']==observed.get('x_sha256',observed.get('x'))
                        and all(r['source_observables'][k]==observed['source_observables'][k] for k in OBS)
                        and r['k_N_per_mm']==observed['k_N_per_mm'] and (not root or observed['index']==digest),
                        'Changed signed M13 guide or its measured material rule')
                row=dict(r,index=digest,source_observables={k:r['source_observables'][k] for k in OBS})
                compact=dict(C_mm=point['C_mm'],by_rule={tag:row})
                old=read(a,z,tmp/'retained_guide',small,compact,order,guider['contract'],reg)
                require(old['m']['parent']==step[tag+'_solver_parent'] and old['m']['reference_seed_h_mm']==.05
                        and old['m']['parent']['state_sha256']==(step['parent_state'] if order==3 else fields[role,3]['sha']),
                        'Different M13 guide predecessor')
                y,_=original.work.angular.embed(small[0],setup[0],old['x'],30.)
                require(np.array_equal(y[keep],old['x']) and not np.any(y[added]), 'Changed embedded M13 guide')
                fields[role,order]=dict(old,x=y)
            r=raw['shared_middle']['measurement']['by_rule']['G5']
            require(r['state_sha256']==doc['original_negative'] and r['x_sha256']==doc['original_fields']['G5']['x_M13'],
                    'Different original M13 negative predecessor')
            file=extract(z,local/'state',r['state'],r['state_sha256'])
            x,_,_=original.space.k81.cp.load_state(file,r['state_sha256'],original.space.k81.fold.SCHEMA,a.plan_sha)
            y,_=original.work.angular.embed(small[0],setup[0],x,30.)
            require(radial.digest(y)==doc['original_fields']['G5']['x_M15'], 'Different embedded starting field')
    return fields,y,point['C_mm']


def run(a,p,tmp):
    require(p['role'] in ('minimum','saddle') and radial.sha(Path(common.__file__))==p['common_operator'][1]
            and p['common_operator'][0]=='scripts/'+Path(common.__file__).name,'Different common-section operator')
    parent=original.checked(a,p['common_request'])
    require(all(radial.sha(a.base/path)==sha for path,sha in parent['operators'].items()), 'Changed original common-frame source')
    reg=original.checked(a,parent['M13_physical_registration'])
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['role'],p['M15_negative']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    small=frame.original_frame(a,original.checked(a,reg['producer_request']),tmp)
    setup,keep,added,middle,actual=common_field(a,p,parent,small,tmp)
    fields,embedded,C=seed_field(a,p,actual,small,setup,keep,added,tmp)
    del small
    model,_,_,L,D,grid,_=setup
    role=p['role']
    require((C-middle['m']['C_mm'])*(1 if role=='minimum' else -1)>0, 'Guide lies on a different side of the common section')
    a.target_h_mm=.00365
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=frame.solver(fields,keep,added)
    src=dict(study=ident,K=81,M=15,angle_deg=30,physical_h_mm=a.target_h_mm,grid=grid,source=a.source_kernels,
             reference=radial.digest(model._reference),fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    section=frame.adapt(original.previous.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M15_x']"),
        ('The actual M13 fixed section is incomplete','The actual M15 fixed section is incomplete')])
    start="""            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)"""
    seed="""            predicted=(C-current['m']['C_mm'])*current['w']
            guess=choose_seed(archive_seed,current['x'],original_middle,predicted,None,C,off,A,L,norm)"""
    trace=frame.adapt(original.previous.prior.prior.previous.trace,[
        (start,seed),("role+'-M11-'","role+'-M15-'"),('Repeated M11 amplitude control','Repeated M15 amplitude control'),
        ('from_same_M11_middle=middle[\'sha\'],fixed_section=4516',
         'from_same_M15_middle=middle[\'sha\'],fixed_section=7564')],section=section,choose_seed=original.trained.engine.choose_seed)
    parents={key:(value,value['index']) for key,value in fields.items()}
    parents['middle',5]=(dict(x=embedded),None)
    history=dict(common_M15_middle=middle['sha'],steps=[],accepted_root=None)
    report=dict(contract=ident,h_mm=.00365,degree=30,K=81,M=15,physical=7572,fixed_C_S=7564,role=role,
                common_request=p['common_request'],common_archive=p['common_archive'],common_report=p['common_report'],
                M15_negative=middle['sha'],M13_guide=p['M13_guide'],guide_point=p['guide_point'],
                guide_G5_state=p['guide_G5_state'],actual_frame=actual['actual_frame'],branch=history)
    def save():
        radial.save(a.out/('a30_K81_M15_measured_connected_'+role+'.json'),report)
    save()
    with original.measured_at_wall(a,model,a.target_h_mm,ident):
        point,status=trace(a,setup,src,ident,role,middle,parents,dict(roots={role:dict(C_mm=C)}),history,save)
        report['status']=status
        if point is not None:
            acc=history['accepted_root']
            require(acc['fixed_section']==7564 and acc['from_same_M15_middle']==middle['sha'] and
                    acc['source_state']==point['sha'] and acc['radial_sign']==(1 if role=='minimum' else -1),
                    'Different accepted M15 endpoint')
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
