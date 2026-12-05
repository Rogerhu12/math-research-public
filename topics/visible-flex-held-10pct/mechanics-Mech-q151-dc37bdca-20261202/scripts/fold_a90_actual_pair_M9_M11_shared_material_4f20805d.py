"""At fixed h=.00218, follow the shared negative section to both M11 roots, retaining the 24 material displacements."""
from pathlib import Path
import json
import tempfile
import time

import numpy as np

import fold_a90_nested_M11_source_sections_4f20805d as inputs

space,center,roots=inputs.space,inputs.center,inputs.roots
branch,fold,cp,radial,require=inputs.branch,inputs.fold,inputs.cp,inputs.radial,inputs.require


def section(a,setup,source,contract,label,parent,C,guess=None):
    model,off,A,L,D,_,_=setup
    law={'G3':None,'G5':None}
    incoming=dict(parent)
    if guess is not None:incoming['transported_seed_x']=guess
    for order in (3,5):
        res=a.solve_section(a,setup,source,contract,label,order,'section',incoming,float(C))
        if 'm' not in res:
            return None,dict(status='unresolved_fixed_section',order=order,stage=res)
        law['G'+str(order)]=res
        incoming=res
    state=law['G5']
    summary=center.section.comparison({3:law['G3'],5:state})
    index=a.out/'points'/label/'G5/states/blocks/full_section/index.json'
    actual=json.loads(index.read_bytes())
    coverage=state['m']['source_block_coverage']['full_section']
    require(radial.sha(index)==coverage['index_sha256'] and actual['completed']==actual['total']==556,
            'Changed true M11 G5 fixed-section derivatives')
    extra=({'physical_HVP':(model.size,),'retained_first_variation':(2,3744),'original_energies':(2,)}
           if 'physical_HVP' in actual['members'] else {})
    data=inputs.unpack(index,model.size,extra)
    w,_,proof=branch.inputs.sensitivities(dict(state,arrays=data),D,L[:,0])
    require(np.max(abs(A@w-[1.,0.]))<1e-8 and np.max(abs(model.gauge@w))<1e-8,
            'Measured M11 amplitude tangent changed constraints')
    state.update(summary=summary,w=w)
    out=dict(status='measured',G5_source=proof,measurement=summary,parent_state=parent['sha'],
        G3_solver_parent=law['G3']['m']['parent'],G5_solver_parent=state['m']['parent'],
        G5_state=state['sha'],G5_member=state['member'])
    if guess is not None:out['transported_initial_M11_x']=radial.digest(guess)
    return state,out


def trace(a,setup,source,contract,role,middle,parents,oldpair,history,save):
    model,off,A,L,D,_,_=setup
    H0=model._reference;C0=model.natural_C
    sign=-1 if role=='saddle' else 1
    inner=middle
    outer=None
    candidate=None
    current=middle
    retry=None
    end=oldpair['roots'][role]['C_mm']
    maxspan=abs(end-middle['m']['C_mm'])+.12*C0
    archive_seed=parents[role,5][0]['x']
    original_middle=parents['middle',5][0]['x']
    def norm(v):return float(np.sqrt(max(0.,v@(H0@v))))
    for i in range(1,27):
        guess=None
        if retry is not None:
            current,C=retry
            retry=None
        elif i==1:
            C=end
            # Carry the new midpoint's material correction along the *old* measured displacement;
            # every accepted equilibrium solves the new forces and retains its actual M11 predecessor.
            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)
            delta_control=np.array([C,0.])-off-A@guess
            if np.max(abs(delta_control))>1e-10:
                guess+=L@delta_control
            predicted=(C-current['m']['C_mm'])*current['w']
            if norm((guess-current['x'])-predicted)>norm(predicted):
                guess=None
        elif outer is None:
            C=current['m']['C_mm']+sign*min(.025*C0,.3*maxspan)
            if abs(C-middle['m']['C_mm'])>maxspan or not .38*C0<C<1.03*C0:
                return None,'outside_measured_neighborhood_before_opposite_sign'
        else:
            lo,hi=sorted((inner['m']['C_mm'],outer['m']['C_mm']))
            current=min((inner,outer),key=lambda s:abs(s['summary']['by_rule']['G5']['relaxed_force_N']))
            ob=current['summary']['by_rule']['G5']
            C=current['m']['C_mm']-ob['relaxed_force_N']/ob['k_N_per_mm'] if ob['k_N_per_mm'] else (lo+hi)/2
            if not lo+.04*(hi-lo)<C<hi-.04*(hi-lo):C=(lo+hi)/2
        Cprev=current['m']['C_mm']
        node=role+'-M11-'+str(i).zfill(2)
        point,detail=section(a,setup,source,contract,node,current,C,guess)
        history['steps'].append(detail)
        save()
        if point is None:return None,'new_section_unresolved'
        pred=(C-Cprev)*current['w']
        displacement=point['x']-current['x']
        pn=norm(pred)
        require(pn>0,'Repeated M11 amplitude control')
        ratio=norm(displacement-pred)/pn
        orient=float(displacement@(H0@pred))/pn**2
        detail.update(parent_C_mm=Cprev,actual_C_mm=C,predictor_norm=pn,correction_ratio=ratio,
                      oriented_increment=orient,continuation_accepted=bool(orient>0 and ratio<=1.))
        if not detail['continuation_accepted']:
            if abs(C-Cprev)<=1e-7*C0:return None,'orientation_unresolved'
            retry=current,(C+Cprev)/2
            save()
            continue
        sig=point['summary']['measured_reaction_sign']
        acc=roots.root_accuracy(point,sign)
        if sig<0:inner=point
        if sig>0:outer=point
        if acc:
            detail['local_position_and_energy_resolution']=acc
            if (acc['linearized_distance_mm']<=.001*C0 and acc['maximum_linearized_force_N']<=1e-7 and
                max(abs(ob[k]) for ob in point['summary']['by_rule'].values()
                    for k in ('force_N','relaxed_force_N'))<=a.force_target_N):
                candidate=(point,acc)
        if outer is not None:
            bracket=sorted([inner['m']['C_mm'],outer['m']['C_mm']])
            history['observed_opposite_sign_interval_mm']=bracket
            if candidate:
                measured,resolution=candidate
                cr=measured['m']['C_mm']
                if bracket[0]-resolution['linearized_distance_mm']<=cr<=bracket[1]+resolution['linearized_distance_mm']:
                    history['accepted_root']=dict(measurement=measured['summary'],accuracy=resolution,source_state=measured['sha'],
                        state=measured['member'],from_same_M11_middle=middle['sha'],fixed_section=4516,radial_sign=sign)
                    save();return measured,'measured_connected_root'
            if sig==0:return None,'position_or_force_unresolved'
        current=point
        save()
    return None,'controlled_section_budget'


def comparison(pair,new):
    by={}
    for tag in ('G3','G5'):
        gains={}
        for role in ('saddle','minimum'):
            old=pair['roots'][role]['source_levels'][tag]
            s=new[role]['summary']['by_rule'][tag]
            pairs={k:(old['observables'][k],s['source_observables'][k]) for k in
                   ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
            pairs.update(C_mm=(pair['roots'][role]['C_mm'],s['C_mm']),k_N_per_mm=(old['k_N_per_mm'],s['k_N_per_mm']))
            gains[role]={key:dict(M9=float(a),M11=float(b),relative_to_M11=abs(float(a-b)/b) if b else None,
                passes_2pct=bool(abs(a-b)<=.02*abs(b))) for key,(a,b) in pairs.items()}
        lower,upper=[new[r]['summary']['by_rule'][tag]['source_observables'] for r in ('minimum','saddle')]
        barrier=upper['energy_J']-lower['energy_J']
        oldbar=pair['barrier'][tag]['saddle_minus_well_J']
        gains['barrier']=dict(M9_J=oldbar,M11_J=barrier,relative_to_M11=abs((oldbar-barrier)/barrier) if barrier else None,
            passes_2pct=bool(barrier>0 and abs(oldbar-barrier)<=.02*abs(barrier)),
            M11_fraction_of_isometric_bending=barrier/pair['reference']['isometric_bending_J_at_this_wall'])
        by[tag]=gains
    return by


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed M11 source or section operator')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['pair'],p['middle_G5_checkpoint']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    pair=center.physical.verified(a,p['pair'])
    require(pair['angle_deg']==90 and pair['h_mm']==.00218 and pair['barrier']['G5']['saddle_minus_well_J']>0
            and pair['roots']['saddle']['common_starting_checkpoint']==pair['roots']['minimum']['common_starting_checkpoint'],
            'Expected the measured connected M9+24 pair')
    with tempfile.TemporaryDirectory(dir=tmp) as prev:
        oldsetup,oldreg=center.frame(a,p,Path(prev))
    setup,kept,added,evidence=space.build(a,contract,oldsetup)
    model,off,A,L,D,raw,rules=setup
    a.target_h_mm=pair['h_mm']
    fold.wall(model,a.target_h_mm)
    parents=inputs.parent_states(a,p,pair,tmp,oldsetup,setup)
    del oldsetup
    a.preferred_inner_read_target=2.e-11
    a.fast_inner_steps=0
    a.force_target_N=1.e-7
    a.solve_section=inputs.make_solver(parents)
    source=dict(study=contract,angle_deg=90,K=65,M=11,target_h_mm=a.target_h_mm,source_rules=a.source_kernels,
        original_24_phase_units=radial.digest(model.phase_units),old_indices_sha256=radial.digest(kept),
        new_indices_sha256=radial.digest(added),control_space=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    out=dict(contract=contract,original_pair=p['pair'],h_mm=a.target_h_mm,angle_deg=90,native=evidence,
             controls=dict(fixed_C_and_S=True,body_gauge_rows=6),target_material_reproduction=pair['material'],
             branches={},M9_M11_comparison=None,
             critical_h_mm=None,scope='One adjacent angular order on the measured K65 + 24 shell; same 64 material rings.')
    def save():radial.save(a.out/'nested_M11_connected_pair.json',out)
    def guard():
        if time.monotonic()>=a.deadline:raise TimeoutError('Stored the current M11 material block or fixed section')
    save()
    with center.at_wall(a,model,a.target_h_mm,contract):
        out['same_field_measurements']=inputs.first_work(a,setup,kept,parents,source,guard)
        save()
        parent=parents['middle',5][0]
        mid,record=section(a,setup,source,contract,'same_middle_M11',parent,parent['m']['C_mm'])
        out['shared_middle']=record
        save()
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            out['status']='M11_common_negative_section_unresolved_or_moved'
            save();return
        new={}
        for role in ('minimum','saddle'):
            history=dict(from_M11_checkpoint=mid['sha'],steps=[],accepted_root=None)
            out['branches'][role]=history
            point,status=trace(a,setup,source,contract,role,mid,parents,pair,history,save)
            history['status']=status
            if point is not None:new[role]=point
            save()
        if len(new)==2:
            require(new['saddle']['m']['C_mm']<new['minimum']['m']['C_mm'],
                    'Different ordering of the measured M11 minimum and saddle')
            out['M9_M11_comparison']=comparison(pair,new)
            out['status']='both_M11_roots_measured_from_one_negative_section'
        else:out['status']='incomplete_M11_connected_pair'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
