"""Follow the larger K81 space from a measured 30-degree midpoint into its two connected roots."""
from pathlib import Path

import numpy as np

import fold_a30_K81_M11_connected_material_section_4f20805d as material
import fold_a90_M13_connected_pair_from_measured_added_work_4f20805d as route

archive=material.archive
own=archive.own
branch,radial,require=own.branch,own.radial,own.require


def methods():
    section=own.adapter.translated(route.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M11_x']")])
    trace_factory=own.adapter.translated(route.branch_solver,[
        ('"role+\'-M13-\'"','"role+\'-M11-\'"'),
        ("from_same_M13_middle=middle['sha'],fixed_section=5296",
         "from_same_M11_middle=middle['sha'],fixed_section=5620")
    ],section=section)
    return section,trace_factory()


def pair_result(results,older,middle):
    by_rule={}
    for tag in ('G3','G5'):
        rows={role:node['summary']['by_rule'][tag] for role,node in results.items()}
        change={k:rows['saddle']['source_observables'][k]-rows['minimum']['source_observables'][k]
                for k in ('energy_J','membrane_J','bending_J')}
        before=older['by_rule'][tag]
        relative=abs(change['energy_J']-before['delta_U_J'])/abs(change['energy_J']) if change['energy_J'] else None
        comparisons={}
        for role,source_role in (('minimum','well'),('saddle','saddle')):
            old=before[source_role]
            comparisons[role]={}
            for key in ('C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                if key=='C_mm':
                    fine=rows[role]['C_mm']
                    original=older[source_role+'_C_mm']
                elif key=='k_N_per_mm':
                    fine=rows[role]['k_N_per_mm']
                    original=before[source_role+'_k_N_per_mm']
                else:
                    fine=rows[role]['source_observables'][key]
                    original=old[key]
                delta=abs(fine-original)
                ratio=delta/abs(fine) if fine else None
                comparisons[role][key]=dict(M9=original,M11=fine,absolute=delta,relative_to_M11=ratio,
                                             pass_2pct=ratio<=.02 if ratio is not None else delta==0)
        by_rule[tag]=dict(M11_saddle_minus_minimum=change,actual_M9_barrier_J=before['delta_U_J'],
                          relative_change_to_M11=relative,barrier_within_2pct=relative is not None and relative<=.02,
                          endpoint_responses=comparisons)
    return dict(common_M11_middle=middle['sha'],by_rule=by_rule)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Different operator or continuation')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['added_work']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    work,signed,known,old,setup,keep,add,registration,frame=archive.material_work(a,p,tmp)
    parents=archive.endpoints(a,work,signed,old,setup,tmp,registration,known,keep)
    parents.update(archive.middle(a,p,work,signed,old,setup,tmp))
    del old,known
    model,_,_,L,D,geometry,_=setup
    pair=signed['a30']['connected_pair']
    a.target_h_mm=pair['common_parent']['h_mm']
    a.preferred_inner_read_target=2.e-11
    a.fast_inner_steps=0
    a.force_target_N=1.e-7
    a.solve_section=material.source_factory(parents,keep,add)
    source=dict(study=ident,K=81,M=11,angle_deg=30,physical_h_mm=a.target_h_mm,source=a.source_kernels,
                grid=geometry,reference=radial.digest(model._reference),fixed_section=radial.digest(D),
                radial_lift=radial.digest(L[:,0]))
    section,trace=methods()
    origin=parents['middle',5]
    report=dict(contract=ident,actual_source=p['added_work'],original_pair=work['pair'],h_mm=a.target_h_mm,
                angle_deg=30,K=81,M=11,physical=5628,fixed_C_S=5620,actual_frame=frame,
                original_M9_middle=origin['sha'],branches={},accepted_pair=None,critical_h_mm=None)
    def save():
        radial.save(a.out/'a30_K81_connected_M11_pair.json',report)
    save()
    with route.center.at_wall(a,model,a.target_h_mm,ident):
        mid,detail=section(a,setup,source,ident,'same_middle_M11',origin,origin['m']['C_mm'])
        report['interior_steps']=[detail]
        save()
        lo,hi=(pair[k+'_C_mm'] for k in ('saddle','well'))
        refs=pair['by_rule']['G5']
        curvature=(refs['well_k_N_per_mm']-refs['saddle_k_N_per_mm'])/(hi-lo)
        for i in (1,2):
            if mid is None or mid['summary']['measured_reaction_sign']==-1 or curvature<=0:
                break
            at=mid['m']['C_mm']
            k=mid['summary']['by_rule']['G5']['k_N_per_mm']
            target=float(np.clip(at-k/curvature,max(lo,at-.03*model.natural_C),min(hi,at+.03*model.natural_C)))
            if abs(target-at)<1.e-7*model.natural_C:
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
        sources={(role,i):(parents[old_role,i],parents[old_role,i]['index'])
                 for role,old_role in {**names,'middle':'middle'}.items() for i in (3,5)}
        old_pair={'roots':{role:{'C_mm':parents[old_role,5]['m']['C_mm']} for role,old_role in names.items()}}
        roots={}
        for role in names:
            history=dict(common_M11_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,source,ident,role,mid,sources,old_pair,history,save)
            history['status']=status
            if point is not None:
                accepted=history['accepted_root']
                require(accepted['from_same_M11_middle']==mid['sha'] and accepted['fixed_section']==5620,
                        'Different common field or reference section')
                roots[role]=point
            save()
        if len(roots)==2:
            require(roots['saddle']['m']['C_mm']<roots['minimum']['m']['C_mm'],'Reversed actual root order')
            report['accepted_pair']=pair_result(roots,pair,mid)
            report['status']='two_measured_connected_M11_roots'
        else:
            report['status']='incomplete_M11_connected_pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
