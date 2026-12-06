"""Resolve the connected minimum and saddle in the full M15 material space at the measured M13 wall."""
from pathlib import Path

import numpy as np

import fold_a90_M15_parent_material_from_completed_added_work_4f20805d as material
import fold_a90_M15_deformed_section_and_connected_root_trace_4f20805d as engine

previous=engine.previous
branch,center,radial,require=previous.branch,previous.center,previous.radial,previous.require


def negative_section(a,setup,source,identity,middle,old,section,report,save):
    model=setup[0]
    result,detail=section(a,setup,source,identity,'same_middle_M15',middle,middle['m']['C_mm'])
    report['interior_steps']=[detail]
    save()
    low=old['roots']['saddle']['by_rule']['G5']
    high=old['roots']['well']['by_rule']['G5']
    curvature=(high['k_N_per_mm']-low['k_N_per_mm'])/(high['C_mm']-low['C_mm'])
    for step in (1,2):
        if result is None or result['summary']['measured_reaction_sign']==-1 or curvature<=0:
            break
        C=result['m']['C_mm']
        slope=result['summary']['by_rule']['G5']['k_N_per_mm']
        next_C=float(np.clip(C-slope/curvature,max(low['C_mm'],C-.03*model.natural_C),
                             min(high['C_mm'],C+.03*model.natural_C)))
        if abs(next_C-C)<1e-7*model.natural_C:
            break
        result,detail=section(a,setup,source,identity,'shifted_middle_M15_'+str(step),result,next_C)
        report['interior_steps'].append(detail)
        save()
        if result is not None:
            curvature=(result['summary']['by_rule']['G5']['k_N_per_mm']-slope)/(next_C-C)
    report['shared_middle']=detail
    save()
    return result


def run(a,p,tmp):
    require(all(radial.sha(a.base/path)==sha for path,sha in p['operators'].items()),
            'Changed M15 reference or branch source')
    identity=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['M15_work_request'],
                                      p['measured_work_archive']['archive_sha256']])
    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    radial.save(a.out/'identity.json',dict(contract=identity,request_sha256=a.request_sha))
    setup,fields,keep,added,old,frame=material.restore(a,p,tmp)
    model,off,A,L,D,axes,rules=setup
    a.target_h_mm=old['h_mm']
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=engine.source_solver(fields,keep,added)
    section,trace=engine.methods()
    source=dict(study=identity,K=65,M=15,angle_deg=90,physical_h_mm=a.target_h_mm,
                source=a.source_kernels,grid=axes,reference=radial.digest(model._reference),
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    middle=fields['middle',5]
    require(middle['sha']==old['common_middle_G5'] and D.shape==(6084,6076),
            'Different retained central section or M15 tangent')
    report=dict(contract=identity,actual_work=p['measured_work_archive'],work_request=p['M15_work_request'],
                h_mm=a.target_h_mm,angle_deg=90,physical=6084,fixed_C_S=6076,actual_frame=frame,
                original_M13_middle=middle['sha'],branches={},accepted_pair=None)
    def save():
        radial.save(a.out/'connected_M15_pair.json',report)
    save()
    with center.at_wall(a,model,a.target_h_mm,identity):
        mid=negative_section(a,setup,source,identity,middle,old,section,report,save)
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            report['status']='M15_common_negative_section_unresolved_or_moved'
            save()
            return
        names={'minimum':'well','saddle':'saddle'}
        sources={(role,order):(fields[lookup,order],fields[lookup,order]['index'])
                 for role,lookup in {**names,'middle':'middle'}.items() for order in (3,5)}
        oldpair={'roots':{role:{'C_mm':fields[lookup,5]['m']['C_mm']} for role,lookup in names.items()}}
        roots={}
        for role in names:
            history=dict(common_M15_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,source,identity,role,mid,sources,oldpair,history,save)
            history['status']=status
            if point is not None:
                root=history['accepted_root']
                require(root['from_same_M15_middle']==mid['sha'] and root['fixed_section']==6076 and
                        root['source_state']==point['sha'],'Different connected M15 root')
                roots[role]=point
            save()
        if len(roots)==2:
            require(roots['saddle']['m']['C_mm']<roots['minimum']['m']['C_mm'],'Reversed M15 root order')
            reference=old['whole_family_reference']
            by_rule=engine.barrier_and_residuals(roots,report['branches'],old)
            for item in by_rule.values():
                energy=item['M15_saddle_minus_well_J']
                for ref in ('same_angle','whole_family'):
                    divisor=reference[ref+'_J']
                    item[ref+'_reference_J']=divisor
                    item[ref+'_ratio']=energy['energy_J']/divisor
                    item[ref+'_local_dR_dlnh']=-2.*energy['membrane_J']/divisor
            report['accepted_pair']=dict(common_M15_middle=mid['sha'],by_rule=by_rule)
            report['status']='two_measured_connected_M15_roots'
        else:
            report['status']='incomplete_M15_connected_pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
