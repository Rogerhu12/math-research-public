"""Continue the two actual M13 roots to a second positive wall in their own fixed material space."""
import inspect
from pathlib import Path

import numpy as np

import fold_a90_restore_both_measured_M13_root_sources_4f20805d as old


parent,radial,branch,require=old.parent,old.radial,old.branch,old.require


def choose_wall(fields,p):
    h=fields['middle',5]['m']['h_mm']
    cm=fields['middle',5]['m']['C_mm']
    magnitude=p['maximum_relative_thinning']*h
    evidence={}
    for role,sgn in (('minimum',1),('saddle',-1)):
        m=fields[role,5]['m']
        ob=m['latest_observation']
        gap=sgn*(m['C_mm']-cm)
        k=ob['k_N_per_mm']
        derivative=-ob['dr_dh_N_per_mm']/k
        require(h==m['h_mm'] and gap>0 and sgn*k>0 and np.isfinite(derivative),'Changed root side or response')
        if derivative:
            magnitude=min(magnitude,p['maximum_root_gap_fraction']*gap/abs(derivative))
        evidence[role]=dict(C_mm=m['C_mm'],gap_to_common_middle_mm=gap,dC_dh=-ob['dr_dh_N_per_mm']/k,
                            radial_k_N_per_mm=k,dr_dh_N_per_mm=ob['dr_dh_N_per_mm'])
    target=h-magnitude
    require(0<target<h,'The available measured roots do not give a finite thinner target')
    return target,dict(original_h_mm=h,target_h_mm=target,relative_step=(target-h)/h,by_role=evidence)


def predict(setup,role,state,h):
    model,off,A,L,D,_,_=setup
    x,m=state['x'],state['m']
    values=parent.border.full_arrays(state['index'],model.size)
    g,gb=values['force'],values['force_bend']
    w,vh,audit=branch.inputs.sensitivities(dict(state,arrays=values),D,L[:,0])
    ob=m['latest_observation']
    dh=h-m['h_mm']
    dc=0. if role=='middle' else -dh*ob['dr_dh_N_per_mm']/ob['k_N_per_mm']
    C=m['C_mm']+dc
    t=h/m['h_mm']
    g_new=t*g+(t**3-t)*gb
    U,Ub,area,_=values['totals']
    Um2=t*(U-Ub)/1000.
    Ub2=t**3*Ub/1000.
    x0=x+dc*w+dh*vh
    x0+=L@([C,0.]-off-A@x0)
    if role=='middle' and float(g_new@(x0-x))>=0:
        x0=x.copy()
    require(np.isfinite(x0).all() and np.max(abs(model.gauge@x0))<1.e-8 and
            np.max(abs(off+A@x0-[C,0.]))<1.e-8 and area>0,'Thickness predictor changed the gauge or control')
    facts=dict(old_field=m['x_sha256'],source_state_sha256=state['sha'],old_full_source=radial.sha(state['index']),
        original_response=audit,predicted_C_mm=C,delta_h_mm=dh,predicted_delta_C_mm=dc,
        predicted_x_sha256=radial.digest(x0),original_g=radial.digest(g),original_bending_g=radial.digest(gb),
        same_field_g_at_target=radial.digest(g_new),fixed_projection_inf_at_original_x=float(np.max(abs(D.T@g_new))),
        same_field_energy_J=Um2+Ub2,same_field_membrane_J=Um2,same_field_bending_J=Ub2,same_field_min_area=float(area))
    return x0,C,facts


def trace_root():
    fn=parent.prior.prior.previous.trace
    body=inspect.getsource(fn)
    changes=(
        ("archive_seed=parents[role,5][0]['x']","archive_seed=parents[role]"),
        ("original_middle=parents['middle',5][0]['x']","original_middle=middle['x']"),
        ("role+'-M11-'","role+'-M13-thinner-'"),
        ("from_same_M11_middle=middle['sha'],fixed_section=4516","from_same_M13_middle=middle['sha'],fixed_section=5296"))
    for old_text,new_text in changes:
        require(body.count(old_text)==1,'Changed connected-root branch predictor or acceptance criteria')
        body=body.replace(old_text,new_text)
    scope=dict(fn.__globals__,section=parent.section)
    exec(compile(body,inspect.getsourcefile(fn)+'::M13_changed_thickness','exec'),scope)
    return scope['trace']


def compare(old_h,h,prior,roots,reference):
    base=reference['whole_family_J']
    ratio=h/old_h
    data={}
    for tag in ('G3','G5'):
        upper=roots['minimum']['measurement']['by_rule'][tag]
        lower=roots['saddle']['measurement']['by_rule'][tag]
        require(lower['C_mm']<upper['C_mm'] and lower['k_N_per_mm']<0<upper['k_N_per_mm'] and
                lower['fixed_section_positive'] and upper['fixed_section_positive'],'Different source inertia or root ordering')
        delta={k:lower['source_observables'][k]-upper['source_observables'][k] for k in ('energy_J','membrane_J','bending_J')}
        old_delta=prior['by_rule'][tag]['M13_saddle_minus_well']
        points=[]
        for thickness,den,components in ((old_h,base,old_delta),(h,base*ratio**3,delta)):
            u,um,ub=(components[k] for k in ('energy_J','membrane_J','bending_J'))
            points.append(dict(h_mm=thickness,saddle_minus_well_J=u,delta_Um_J=um,delta_Ub_J=ub,
                delta_Um_over_delta_Ub=um/ub if ub else None,energy_sum_residual_J=u-(um+ub),
                original_family_bending_peak_J=den,R=u/den,dR_dlnh=-2*um/den))
        first,second=points
        data[tag]=dict(original=first,thinner=second,change_in_R=second['R']-first['R'],
                       measured_dR_over_dlnh=(second['R']-first['R'])/np.log(ratio),
                       change_in_delta_U_J=delta['energy_J']-old_delta['energy_J'],
                       mean_log_slope_delta_U=(float(np.log(delta['energy_J']/old_delta['energy_J'])/np.log(ratio))
                                               if min(delta['energy_J'],old_delta['energy_J'])>0 else None))
    return data


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed M13 geometry, sources or continuation')
    identity=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured_M13_pair']])
    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    radial.save(a.out/'identity.json',dict(contract=identity,request_sha256=a.request_sha))
    setup,fields,receipt,prior=old.restore(a,p,tmp)
    model,off,A,L,D,raw,rules=setup
    h,selection=choose_wall(fields,p)
    old_h=receipt['h_mm']
    prepared={}
    guesses={}
    ends={'roots':{}}
    for role in ('middle','minimum','saddle'):
        x,C,proof=predict(setup,role,fields[role,5],h)
        prepared[role]=proof
        guesses[role]=x
        ends['roots'][role]=dict(C_mm=C)
    a.target_h_mm=h
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    # The known-chart branch is empty at the new h. Every new deformed tangent therefore uses the actual new wall.
    a.solve_section=parent.border.make_solver({},np.empty(0,dtype=int),np.empty(0,dtype=int))
    source=dict(study=identity,K=65,M=13,angle_deg=90,physical_h_mm=h,source=a.source_kernels,
                grid=raw,reference=radial.digest(model._reference),fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    report=dict(contract=identity,old_pair=p['measured_M13_pair'],target=selection,original_source=prepared,
                physical=5304,fixed_C_S=5296,thickness_derivative_initial_guesses=True,source=source,
                original_middle=fields['middle',5]['sha'],branches={},measured_thickness_pair=None)
    def save():
        radial.save(a.out/'M13_two_thicknesses_connected_barrier.json',report)
    save()
    with parent.center.at_wall(a,model,h,identity):
        mid,details=parent.section(a,setup,source,identity,'same_middle_M13_thinner',fields['middle',5],
                                   ends['roots']['middle']['C_mm'],guesses['middle'])
        report['middle']=details
        save()
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            report['status']='thinner_common_negative_section_unresolved'
            save()
            return
        trace=trace_root()
        roots={}
        for role in ('minimum','saddle'):
            history=dict(original_root=fields[role,5]['sha'],original_common_middle=fields['middle',5]['sha'],
                         common_M13_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,source,identity,role,mid,guesses,ends,history,save)
            history['status']=status
            if point is not None:
                root=history['accepted_root']
                require(root['source_state']==point['sha'] and root['from_same_M13_middle']==mid['sha'] and
                        root['fixed_section']==5296,'Different thinner root parent or allowed space')
                delta=guesses[role]-fields[role,5]['x']
                actual=point['x']-fields[role,5]['x']
                H0=model._reference
                size=float(delta@(H0@delta))
                error=actual-delta
                history['thickness_predictor_check']=dict(source_field=fields[role,5]['m']['x_sha256'],
                    actual_field=point['m']['x_sha256'],predicted_C_mm=ends['roots'][role]['C_mm'],
                    actual_C_mm=point['m']['C_mm'],squared_natural_predictor=size,
                    oriented_increment=float(actual@(H0@delta))/size if size>0 else None,
                    relative_correction=float(np.sqrt(max(0.,error@(H0@error))/size)) if size>0 else None)
                roots[role]=root
            save()
        if len(roots)==2:
            report['measured_thickness_pair']=compare(old_h,h,prior,roots,receipt['whole_family_reference'])
            report['status']='two_connected_M13_barriers_at_measured_positive_walls'
        else:
            report['status']='thinner_M13_roots_incomplete'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
