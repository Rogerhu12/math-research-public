"""Correct the two M11 roots from one actual negative M13 fixed-amplitude field."""
import inspect
import json
from pathlib import Path

import numpy as np

import fold_a90_M13_retained_source_at_an_embedded_M11_field_4f20805d as border

data,prior=border.source,border.prior
branch,center,radial,require=prior.branch,prior.center,prior.radial,prior.require


def section(a,setup,source,contract,label,parent,C,guess=None):
    model,off,A,L,D,_,_=setup
    fields={}
    incoming=dict(parent)
    if guess is not None:
        incoming['transported_seed_x']=guess
    for order in (3,5):
        response=a.solve_section(a,setup,source,contract,label,order,'section',incoming,float(C))
        if 'm' not in response:
            return None,dict(status='unresolved_fixed_section',order=order,stage=response)
        fields[order]=response
        incoming=response
    result=fields[5]
    summary=center.section.comparison(fields)
    index=a.out/'points'/label/'G5/states/blocks/full_section/index.json'
    idx=json.loads(index.read_bytes())
    coverage=result['m']['source_block_coverage']['full_section']
    require(idx['completed']==idx['total']==556 and radial.sha(index)==coverage['index_sha256'] and
            idx['contract_sha256']==coverage['contract_sha256'],'The actual M13 fixed section is incomplete')
    raw=border.full_arrays(index,model.size)
    w,_,audit=branch.inputs.sensitivities(dict(result,arrays=raw),D,L[:,0])
    require(np.max(abs(A@w-[1.,0.]))<1e-8 and np.max(abs(model.gauge@w))<1e-8,
            'The relaxed amplitude change leaves the physical controls')
    result.update(summary=summary,w=w)
    record=dict(status='measured',G5_source=audit,measurement=summary,parent_state=parent['sha'],
        G3_solver_parent=fields[3]['m']['parent'],G5_solver_parent=result['m']['parent'],
        G5_state=result['sha'],G5_member=result['member'])
    if guess is not None:
        record['transported_initial_M13_x']=radial.digest(guess)
    return result,record


def branch_solver():
    # Preserve the previous connected-root predictor, true source correction, sign bracket and position-resolution test.
    fn=prior.prior.previous.trace
    text=inspect.getsource(fn)
    before="""            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)"""
    after="""            predicted=(C-current['m']['C_mm'])*current['w']
            trial=parents[role,5][0]
            guess=archive_seed.copy()
            if norm((guess-current['x'])-predicted)>norm(predicted):
                carried=archive_seed+(current['x']-original_middle)
                known=trial['known']
                quadratic=archive_seed+known['response']['quadratic_step']*known['relaxed']
                quadratic+=L@([C,0.]-off-A@quadratic)
                guess=min((carried,quadratic),key=lambda y:norm(y-current['x']-predicted))"""
    changes=[(before,after),("role+'-M11-'","role+'-M13-'"),
             ("from_same_M11_middle=middle['sha'],fixed_section=4516",
              "from_same_M13_middle=middle['sha'],fixed_section=5296")]
    for old,new in changes:
        require(text.count(old)==1,'Changed connected-root solver interface')
        text=text.replace(old,new)
    scope=dict(fn.__globals__,section=section)
    exec(compile(text,inspect.getsourcefile(fn)+'::connected_M13_trace','exec'),scope)
    return scope['trace']


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==sha for n,sha in p['operators'].items()),'Changed M13 material source or continuation')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['work_receipt']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    request,proof,pair,saved,oldsetup,setup,keep,add,frame=data.inputs(a,p,tmp)
    parents=data.original_fields(a,p,tmp,request,proof,pair,saved,setup,oldsetup,keep)
    del oldsetup
    model,off,A,L,D,raw,rules=setup
    a.target_h_mm=pair['h_mm']
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=border.make_solver(parents,keep,add)
    source=dict(study=ident,K=65,M=13,angle_deg=90,physical_h_mm=a.target_h_mm,
                source=a.source_kernels,grid=raw,reference=radial.digest(model._reference),
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    middle=parents['middle',5]
    report=dict(contract=ident,actual_source=p['work_receipt'],measured_M11_pair=request['pair'],
        h_mm=a.target_h_mm,angle_deg=90,physical=5304,fixed_C_S=5296,actual_frame=frame,
        original_M11_middle=middle['sha'],branches={},accepted_pair=None,critical_h_mm=None)
    def save():
        radial.save(a.out/'connected_M13_pair.json',report)
    save()
    trace=branch_solver()
    with center.at_wall(a,model,a.target_h_mm,ident):
        # The negative middle and each connected trace are restored once from their own output if already accepted.
        mid,detail=section(a,setup,source,ident,'same_middle_M13',middle,middle['m']['C_mm'])
        report['interior_steps']=[detail]
        save()
        # If the force minimum moves in the larger space, take up to two new sections along its measured slope.
        # The first scale comes from the two retained roots. A subsequent scale uses these actual M13 sections.
        lo,hi=(pair['by_rule']['G5'][k] for k in ('saddle','well'))
        curvature=(hi['k_N_per_mm']-lo['k_N_per_mm'])/(hi['C_mm']-lo['C_mm'])
        for step in (1,2):
            if mid is None or mid['summary']['measured_reaction_sign']==-1 or curvature<=0:
                break
            at=mid['m']['C_mm']
            k=mid['summary']['by_rule']['G5']['k_N_per_mm']
            target=float(np.clip(at-k/curvature,max(lo['C_mm'],at-.03*model.natural_C),
                                 min(hi['C_mm'],at+.03*model.natural_C)))
            if abs(target-at)<1e-7*model.natural_C:
                break
            mid,detail=section(a,setup,source,ident,'shifted_middle_M13_'+str(step),mid,target)
            report['interior_steps'].append(detail)
            save()
            if mid is not None:
                curvature=(mid['summary']['by_rule']['G5']['k_N_per_mm']-k)/(target-at)
        report['shared_middle']=detail
        save()
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            report['status']='M13_common_negative_section_unresolved_or_moved'
            save()
            return
        names={'minimum':'well','saddle':'saddle'}
        sources={(role,order):(parents[old,order],parents[old,order]['index'])
                 for role,old in {**names,'middle':'middle'}.items() for order in (3,5)}
        oldpair={'roots':{role:{'C_mm':parents[old,5]['m']['C_mm']} for role,old in names.items()}}
        qualified={}
        for role in names:
            history=dict(common_M13_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,source,ident,role,mid,sources,oldpair,history,save)
            history['status']=status
            if point is not None:
                root=history['accepted_root']
                require(root['from_same_M13_middle']==mid['sha'] and root['fixed_section']==5296,
                        'Different M13 branch for the corrected root')
                qualified[role]=point
            save()
        if len(qualified)==2:
            require(qualified['saddle']['m']['C_mm']<qualified['minimum']['m']['C_mm'],'Reversed connected root order')
            by_rule={}
            for tag in ('G3','G5'):
                cr={name:s['summary']['by_rule'][tag] for name,s in qualified.items()}
                delta={k:cr['saddle']['source_observables'][k]-cr['minimum']['source_observables'][k]
                       for k in ('energy_J','membrane_J','bending_J')}
                before=pair['by_rule'][tag]['delta_U_J']
                relative=abs(delta['energy_J']-before)/abs(delta['energy_J']) if delta['energy_J'] else None
                comparisons={}
                for name,old in names.items():
                    actual=cr[name]
                    ob=actual['source_observables']
                    quantities={k:ob[k] for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
                    quantities.update(C_mm=actual['C_mm'],k_N_per_mm=actual['k_N_per_mm'])
                    reference=pair['by_rule'][tag][old]
                    comparisons[name]={}
                    for key,v in quantities.items():
                        diff=abs(v-reference[key])
                        rel=diff/abs(v) if v else None
                        comparisons[name][key]=dict(M11=reference[key],M13=v,absolute=diff,relative_to_M13=rel,
                            passes_2pct=(rel<=.02 if rel is not None else diff==0))
                by_rule[tag]=dict(M13_saddle_minus_well=delta,retained_M11_barrier_J=before,
                    endpoint_responses=comparisons,relative_change_to_M13=relative,
                    barrier_within_2pct=relative is not None and relative<=.02)
            report['accepted_pair']=dict(common_M13_middle=mid['sha'],by_rule=by_rule)
            report['status']='two_measured_connected_M13_roots'
        else:
            report['status']='incomplete_M13_connected_pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
