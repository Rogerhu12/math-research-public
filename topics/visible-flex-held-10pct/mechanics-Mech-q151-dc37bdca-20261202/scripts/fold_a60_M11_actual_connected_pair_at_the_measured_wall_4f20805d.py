"""Follow two roots from their common negative section in the 60-degree affine M11 space."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_a60_M11_connected_affine_material_section_4f20805d as material
import fold_a90_M13_connected_pair_from_measured_added_work_4f20805d as route

archive,changed=material.archive,material.changed
radial,branch,require=archive.radial,archive.branch,archive.require


def methods(chord):
    storage=SimpleNamespace(full_arrays=material.arrays)
    section=changed(route.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M11_x']"),
        ("    result.update(summary=summary,w=w)", """    require(result['x'][-1]==chord and fields[3]['x'][-1]==chord and w[-1]==0.,
            'The enlarged physical section moved the retained affine chord')
    result.update(summary=summary,w=w)""")],border=storage,chord=chord)
    factory=changed(route.branch_solver,[
        ('"role+\'-M13-\'"','"role+\'-M11-\'"'),
        ("from_same_M13_middle=middle['sha'],fixed_section=5296",
         "from_same_M11_middle=middle['sha'],fixed_section=4516")
    ],section=section)
    return section,factory()


def comparison(roots,pair,middle):
    by_rule={}
    for tag in ('G3','G5'):
        older=pair['by_rule'][tag]
        rows={k:v['summary']['by_rule'][tag] for k,v in roots.items()}
        delta={k:rows['saddle']['source_observables'][k]-rows['minimum']['source_observables'][k]
               for k in ('energy_J','membrane_J','bending_J')}
        ratios={}
        for role,label in (('well','minimum'),('saddle','saddle')):
            ob=rows[label]
            observed=dict(ob['source_observables'],C_mm=ob['C_mm'],k_N_per_mm=ob['k_N_per_mm'])
            targets={}
            for k in ('C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                new,old=observed[k],older[role][k]
                absolute=abs(new-old)
                rel=absolute/abs(new) if new else None
                targets[k]=dict(M9=old,M11=new,absolute=absolute,relative_to_M11=rel,
                                pass_2pct=rel<=.02 if rel is not None else absolute==0.)
            ratios[role]=targets
        d=delta['energy_J']
        rel=abs(d-older['delta_U_J'])/abs(d) if d else None
        by_rule[tag]=dict(M11_saddle_minus_minimum=delta,original_M9_barrier_J=older['delta_U_J'],
                          relative_change_to_M11=rel,barrier_within_2pct=rel<=.02 if rel is not None else None,
                          endpoint_responses=ratios)
    return dict(common_M11_middle=middle['sha'],by_rule=by_rule)


def run(a,p,tmp):
    require(all(radial.sha(a.base/name)==sha for name,sha in p['operators'].items()),'Changed source or continuation')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['added_work']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    work,pair,old,setup,keep,add,frame,saved=archive.work_and_frame(a,p,tmp)
    parents=archive.endpoint_fields(a,work,pair,old,setup,keep,saved,tmp)
    parents.update(archive.common_fields(a,p,pair,old,setup,keep,tmp))
    del old,saved
    model,off,A,L,D,geometry,rules=setup
    a.target_h_mm=pair['h_mm']
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=material.source_factory(parents,keep,add)
    source=dict(study=ident,K=65,M=11,angle_deg=60,physical_h_mm=a.target_h_mm,source=a.source_kernels,
                grid=geometry,reference=radial.digest(model._reference),fixed_section=radial.digest(D),
                radial_lift=radial.digest(L[:,0]),affine_chord=a.chord_coordinate)
    section,trace=methods(a.chord_coordinate)
    origin=parents['middle',5]
    report=dict(contract=ident,measured_work=p['added_work'],original_pair=work['pair'],h_mm=a.target_h_mm,
                angle_deg=60,K=65,M=11,physical=4525,fixed_C_S=4516,actual_frame=frame,affine_chord=a.chord_coordinate,
                original_M9_middle=origin['sha'],branches={},accepted_pair=None,critical_h_mm=None)
    def save():
        radial.save(a.out/'a60_actual_affine_connected_M11_pair.json',report)
    save()
    with archive.frame.own.traced.wall.sampled_wall(a,model,a.target_h_mm,ident,'affine_M11_roots'):
        mid,detail=section(a,setup,source,ident,'same_middle_M11',origin,origin['m']['C_mm'])
        report['interior_steps']=[detail]
        save()
        before=pair['by_rule']['G5']
        lo,hi=before['saddle']['C_mm'],before['well']['C_mm']
        curvature=(before['well']['k_N_per_mm']-before['saddle']['k_N_per_mm'])/(hi-lo)
        for i in (1,2):
            if mid is None or mid['summary']['measured_reaction_sign']==-1 or curvature<=0:
                break
            at=mid['m']['C_mm']
            k=mid['summary']['by_rule']['G5']['k_N_per_mm']
            target=float(np.clip(at-k/curvature,max(lo,at-.03*model.natural_C),min(hi,at+.03*model.natural_C)))
            if abs(target-at)<1e-7*model.natural_C:
                break
            mid,detail=section(a,setup,source,ident,'shifted_middle_M11_'+str(i),mid,target)
            report['interior_steps'].append(detail)
            save()
            if mid is not None:
                curvature=(mid['summary']['by_rule']['G5']['k_N_per_mm']-k)/(target-at)
        report['shared_middle']=detail
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            report['status']='common_negative_section_unresolved_or_moved'
            save()
            return
        names={'minimum':'well','saddle':'saddle'}
        sources={(role,i):(parents[key,i],parents[key,i]['index']) for role,key in {**names,'middle':'middle'}.items()
                 for i in (3,5)}
        oldpair={'roots':{role:{'C_mm':parents[key,5]['m']['C_mm']} for role,key in names.items()}}
        roots={}
        for role in names:
            history=dict(common_M11_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,source,ident,role,mid,sources,oldpair,history,save)
            history['status']=status
            if point is not None:
                accepted=history['accepted_root']
                require(accepted['from_same_M11_middle']==mid['sha'] and accepted['fixed_section']==4516,
                        'Different connected affine section at root')
                roots[role]=point
            save()
        if len(roots)==2:
            require(roots['saddle']['m']['C_mm']<roots['minimum']['m']['C_mm'],'Reversed nearby root order')
            report['accepted_pair']=comparison(roots,pair,mid)
            report['status']='two_measured_connected_M11_affine_roots'
        else:
            report['status']='incomplete_M11_connected_pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
