"""Continue the measured 90-degree M15 pair at its original thickness in the M17 material space."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a90_M17_material_frame_and_deformed_angular_border_4f20805d as extended

old,branch,radial,require=extended.old,extended.branch,extended.radial,extended.require
material=old.material
storage=material.stored
center=old.center
fold=material.work.fold


def material_field(a,z,where,setup,summary,order,contract,archive):
    tag='G'+str(order)
    row=summary['by_rule'][tag]
    model,off,A,L,D,_,rules=setup
    member=Path(row['state'])
    expected=row['state_sha256']
    require(not member.is_absolute() and '..' not in member.parts and
            member.name==expected+'.npz' and member.parts[-3:-1]==(tag,'states'),
            'Different original state path')
    path=storage.extract(z,where,member,expected)
    x,m,e=center.cp.load_state(path,expected,fold.SCHEMA,a.plan_sha)
    fold.trusted_parent(m)
    progress=json.loads(z.read(str(member.parent.parent/'progress.json')))
    require(progress['checkpoint_sha256']==expected and progress['parent']==m['parent'] and
            (m['K'],m['M'],m['angle_deg'],m['h_mm'],m['mode'],m['status'],m['order'])==
                (65,15,90,.00218,'section','solved',order)
            and m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels
            and m['profile_contract']==contract and m['C_mm']==summary['C_mm']==row['C_mm']
            and m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0])
            and x.shape==(6084,) and radial.digest(x)==row['x_sha256']==m['x_sha256']
            and np.max(abs(model.gauge@x))<1e-8 and np.max(abs(off+A@x-[m['C_mm'],0.]))<1e-8,
            'Different measured M15 field, control, material or parent')
    obs=m['latest_observation']
    require(obs['fixed_section_minimum_resolved'] and obs['k_N_per_mm']==row['k_N_per_mm'] and
            all(obs[k]==v for k,v in row['source_observables'].items()),'The measured M15 section changed')
    rel=member.parent/'blocks/full_section/index.json'
    index=storage.extract(z,where,rel,row['index'])
    header=json.loads(index.read_bytes());support=m['source_block_coverage']['full_section']
    require(header['phase']=='full_section' and header['completed']==header['total']==support['completed_blocks']=={3:328,5:556}[order]
            and header['contract_sha256']==support['contract_sha256'] and row['index']==support['index_sha256'],
            'Different material source index at the M15 field')
    for parts in header['members'].values():
        for part in parts:
            require(part['file']==part['sha256']+'.npz' and Path(part['file']).name==part['file'],'Unexpected source shard')
            dest=index.parent/part['file']
            if dest.is_file():
                require(radial.sha(dest)==part['sha256'],'Changed material shard')
            else:
                storage.extract(z,where,rel.parent/part['file'],part['sha256'])
    return dict(x=x,m=m,sha=expected,index=index,known=None,
        member='/'.join((str(archive['run_id']),archive['archive_name'],str(member))))


def measured_parents(a,p,small,setup,keep,add,reports,tmp):
    parents={}
    saved={}
    for role,doc in reports.items():
        registration=doc['physical_registration']['archive']
        measurements=[(role,doc['branches'][role]['root'])]
        if role=='minimum':measurements.append(('middle',doc['interior'][-1]))
        with TemporaryDirectory(dir=tmp) as scratch:
            full=Path(scratch)/'physical.zip'
            material.work.source.records.wall.archived.archive_download(registration,full)
            with ZipFile(full) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Duplicate material owner')
                for which,point in measurements:
                    for order in (3,5):
                        original=material_field(a,z,tmp/'M15_fields'/which,small,point,order,doc['identity']['contract'],registration)
                        x=original['x']
                        y,proof=extended.native.angular.embed(small[0],setup[0],x,90.)
                        require(np.array_equal(y[keep],x) and not np.any(y[add]) and
                                np.max(abs(setup[1]+setup[2]@y-[point['C_mm'],0.]))<1e-8 and
                                np.max(abs(setup[0].gauge@y))<1e-8,
                                'The M17 embedding changed a measured parent or its two material harmonics')
                        parents[which,order]=dict(original,x=y,embedding=proof)
                        tag='G'+str(order);row=point['by_rule'][tag]
                        saved.setdefault(which,{})[tag]=dict(x_M15=radial.digest(x),x_M17=radial.digest(y),
                            state=original['sha'],index=row['index'],C_mm=point['C_mm'],observed=row['source_observables'])
                        if order==5:
                            require(original['m']['parent']['state_sha256']==parents[which,3]['sha'],
                                    'Changed G3-to-G5 continuation within the original M15 section')
    return parents,saved


def compare_pair(roots,histories,previous,pair):
    inputs=dict(roots={'well':previous['minimum'],'saddle':previous['saddle']},
        by_rule={tag:dict(saddle_minus_well=pair['accepted_pair']['by_rule'][tag]['M15_saddle_minus_well_J'])
                 for tag in ('G3','G5')})
    compare=extended.translate(old.engine.barrier_and_residuals,[
        ('dict(M13=coarse,M15=fine','dict(M15=coarse,M17=fine'),
        ('M13_barrier_J=reference,M15_saddle_minus_well_J=amounts','M15_barrier_J=reference,M17_saddle_minus_well_J=amounts'),
        ('two_percent_of_actual_M15_barrier_J=target','two_percent_of_actual_M17_barrier_J=target'),
        ('connected M15 equilibria','connected M17 equilibria')])
    rows=compare(roots,histories,inputs)
    for tag,item in rows.items():
        # The original comparator labels the relative column with its upper level in two places.
        for endpoint in item['endpoint_comparisons'].values():
            for value in endpoint.values():value['relative_to_M17']=value.pop('relative_to_M15')
        item['relative_to_M17']=item.pop('relative_to_M15')
        energies=item['M17_saddle_minus_well_J']
        for reference in ('same_angle','whole_family'):
            scale=pair['accepted_pair']['by_rule'][tag][reference+'_reference_J']
            item[reference+'_reference_J']=scale
            item[reference+'_ratio']=energies['energy_J']/scale
            item[reference+'_local_dR_dlnh']=-2*energies['membrane_J']/scale
    return rows


def run(a,p,tmp):
    require(radial.sha(Path(extended.__file__))==p['frame_worker'][1] and
            radial.sha(Path(old.__file__))==p['M15_worker'][1], 'Different angular-space implementation')
    read=lambda pair:center.physical.verified(a,pair)
    pair=read(p['M15_pair'])
    reports={role:read(p['M15_roles'][role]) for role in ('minimum','saddle')}
    require(pair['accepted_roles']==['minimum','saddle'] and pair['accepted_pair'] is not None
            and all(p['M15_roles'][role][1]==pair['branches'][role]['sha256'] and doc['h_mm']==.00218
                    and doc['degree']==90 and doc['physical']==6084 and doc['fixed_C_S']==6076
                    and doc['actual_frame']==reports['minimum']['actual_frame']
                    and doc['branches'][role]['root']['G5_state']==doc['branches'][role]['root']['by_rule']['G5']['state_sha256']
                    and doc['branches'][role]['common_middle']==doc['interior'][-1]['G5_state']==pair['accepted_pair']['common_M15_middle']
                    and doc['interior'][-1]['force_interval_N'][1]<0 and
                    doc['interior'][-1]['by_rule']==reports['minimum']['interior'][-1]['by_rule']
                    for role,doc in reports.items()),'Different 90-degree M15 equilibria or common connected branch')
    identity=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['frame_worker'][1],p['M15_pair']])
    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    radial.save(a.out/'identity.json',dict(contract=identity,request_sha256=a.request_sha))
    result=dict(contract=identity,previous_pair=p['M15_pair'],previous_fields=p['M15_roles'],
        K=65,M=17,h_mm=.00218,degree=90,dimensions=[6084,6864,6856],branches={},accepted_pair=None)
    dest=a.out/'a90_M17_connected_equilibria_and_signed_barrier_at_00218.json'
    def save():radial.save(dest,result)
    save()
    smaller=extended.m15_frame(a,p,tmp,reports['minimum']['actual_frame'])
    fold.wall(smaller[0],.024)
    setup,keep,add,proof=extended.build(a,identity,smaller)
    result['native']=proof
    save()
    model,off,A,L,D,axes,rules=setup
    a.target_h_mm=.00218
    fold.wall(smaller[0],a.target_h_mm);fold.wall(model,a.target_h_mm)
    fields,result['embedded_M15_source_fields']=measured_parents(a,p,smaller,setup,keep,add,reports,tmp)
    del smaller
    save()
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=extended.solver(fields,keep,add)
    section,trace,make_middle=extended.methods()
    source=dict(study=identity,K=65,M=17,angle_deg=90,physical_h_mm=a.target_h_mm,source=a.source_kernels,
                grid=axes,reference=radial.digest(model._reference),fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    original={role:doc['branches'][role]['root'] for role,doc in reports.items()}
    start={'roots':{'well':original['minimum'],'saddle':original['saddle']}}
    oldpair={'roots':{role:{'C_mm':original[role]['C_mm']} for role in original}}
    sources={key:(point,point['index']) for key,point in fields.items()}
    with center.at_wall(a,model,a.target_h_mm,identity):
        middle=make_middle(a,setup,source,identity,fields['middle',5],start,section,result,save)
        if middle is None or middle['summary']['measured_reaction_sign']!=-1:
            result['status']='M17 common negative section unresolved'
            save()
            return
        roots={}
        for role in ('minimum','saddle'):
            history=dict(common_M17_middle=middle['sha'],steps=[],accepted_root=None)
            result['branches'][role]=history
            point,status=trace(a,setup,source,identity,role,middle,sources,oldpair,history,save)
            history['status']=status
            if point is not None:
                root=history['accepted_root']
                require(root['from_same_M17_middle']==middle['sha'] and root['fixed_section']==6856 and
                        root['source_state']==point['sha'],'Different M17 connected equilibrium or parent')
                roots[role]=point
            save()
        if len(roots)==2:
            require(roots['saddle']['m']['C_mm']<roots['minimum']['m']['C_mm'],'Different connected root ordering')
            result['accepted_pair']=dict(common_M17_middle=middle['sha'],by_rule=compare_pair(roots,result['branches'],original,pair))
            result['status']='two measured M17 roots'
        else:
            result['status']='incomplete M17 pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
