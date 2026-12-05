"""Reconstruct the measured 60-degree extended field and its natural fixed-control directions."""
from pathlib import Path
import json

import numpy as np

import fold_a60_exact_field_common_material_work_4f20805d as read

original, frame, radial, require = read.original, read.frame, read.radial, read.require
step=original.section.step


def checked(a,spec):
    return original.signed(a.base,*spec)


def build(a,p,tmp):
    previous=checked(a,p['work_plan'])
    main=checked(a,previous['measured_parent_request'])
    old_section=checked(a,main['original_request'])
    parent=checked(a,old_section['actual_section_receipt'])
    require(all(radial.sha(a.base/n)==v for n,v in previous['source_sha256'].items()) and
            all(radial.sha(a.base/n)==v for n,v in main['sources'].items()) and parent['producer']['producer']==main['producer']
            and parent['state']['x_sha256']==main['original_x'],'Different measured physical parent')
    state=original.original_frame(a,old_section,parent,tmp)
    model,y,Lc,Dc,audit=frame.prepare(a,main['archived_unit_borders'],state,tmp)
    coordinates=original.signature(dict(rows=radial.digest(model.observables),gauge=radial.digest(model.gauge),
        extras=[radial.digest(v) for v in model.basis.extra],parent=state['coordinates'],
        chart=radial.digest(Dc),natural_border=audit['natural_border_sha256']))
    prior_contract=original.signature([p['work_plan'][1],main['original_x'],radial.digest(y),coordinates,state['h'],state['C']])
    require(state['h']==.008178520245601341 and state['C']==8.444160952020571 and model.size==3745
            and model.common.size==3744 and Dc.shape==(3744,3736) and audit['exact_chord_is_final_coordinate'],
            'Different original wall, amplitude or chord position')
    proof=p['actual_work']
    folder,packed=original.prior.fetch.fetch_members(a,proof['producer'],list(proof['members']),tmp)
    require(packed['receipt_sha256']==proof['manifest_sha256'] and packed['members']==proof['members'],
            'Different measured two-rule source results')
    work=json.loads((folder/'exact_field_material_work.json').read_bytes())
    with np.load(folder/'actual_field.npz',allow_pickle=False) as z:
        require(str(z['contract'])==work['contract'] and np.array_equal(z['x'],y) and
                np.array_equal(z['original'],state['x']), 'The original physical coefficient vector changed')
    old=work['levels']
    require(work['control']=={'angle_deg':60,'h_mm':state['h'],'C_mm':state['C'],'S_mm':0.} and
            old['G5']['same_physical_trial']['shared_signed_work_resolves_engineering_gate'] and
            old['G5']['same_physical_trial']['measured_feasible_step_decreased'],'Missing measured descent')
    g0={}
    for order in (3,5):
        tag='G'+str(order)
        row=old[tag]
        require(row['source']['rule']==state['rules'][order].meta and
                row['source']['completed']==(328 if order==3 else 556),'Different physical source rule')
        with np.load(folder/row['source']['member'],allow_pickle=False) as z:
            g=z['gradient'].copy()
        require(g.shape==y.shape and radial.digest(g)==row['gradient_sha256'],'Different complete source gradient')
        g0[order]=g

    # Project the measured old feasible chord against the entire 3736-dimensional
    # fixed-C,S space. The field keeps its own raw chord coefficient in all cases.
    base=np.vstack((Dc,np.zeros(Dc.shape[1])))
    lift=np.vstack((Lc,np.zeros(2)))
    H=model._reference
    raw_chord=np.r_[state['D'][:-1,-1],np.zeros(24),state['D'][-1,-1]]
    natural_action=model.hessian_action(np.zeros(model.size))
    v=raw_chord.copy()
    for _ in range(2):
        v-=base@(base.T@(H@v))
    Hv=H@v
    physical_Hv=natural_action(v)
    n2=float(v@physical_Hv)
    dense=float(v@Hv)
    cross=float(np.max(abs(base.T@Hv)))
    off,rows=model.projected_equator(np.pi/3)
    error=max(abs(n2-dense),np.finfo(float).eps*(np.sum(abs(v*physical_Hv))+np.sum(abs(v*Hv))))
    resolved=False
    info=dict(candidate_natural_norm_squared=n2,raw_dense_norm_squared=dense,
              direct_vs_dense_error_scale=error,maximum_retained_natural_overlap=cross)
    if n2>error and dense>error:
        unit=v/np.sqrt(n2)
        check=max(cross/np.sqrt(n2),abs(dense/n2-1.))
        allowed_error=max(np.max(abs(model.gauge@unit)),np.max(abs(rows@unit)))
        info.update(unit_whitening_error=float(check),unit_linear_constraint_error=float(allowed_error))
        if check<1e-5 and allowed_error<1e-8:
            base=np.column_stack((base,unit))
            lift-=np.outer(unit,unit@(H@lift))/(dense/n2)
            resolved=True
    info.update(chord_residual_resolved=resolved,allowed_directions=base.shape[1],
                original_chord_field_preserved=True,original_reference_thickness_mm=model.h,
                common_source_contract_equal=(prior_contract==work['contract']))
    require(max(np.max(abs(rows@lift-np.eye(2))),np.max(abs(model.gauge@lift)),
                np.max(abs(rows@base)),np.max(abs(model.gauge@base)))<1e-8,'The fixed constraints changed')
    control=work['control']
    require(np.max(abs(off+rows@y-[control['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@y))<1e-8,
            'The original field left its controls')
    return state,model,y,base,lift,raw_chord,coordinates,work,g0,info,audit


def search_factor(a,p,tmp,D,state,work):
    observed=checked(a,p['work_plan'])
    a0=checked(a,observed['measured_parent_request'])
    parent=checked(a,a0['original_request'])
    one=checked(a,parent['fixed_section_request'])
    spec=checked(a,[one['virtual_work_plan'],one['virtual_work_plan_sha256']])
    run,_,case,_,_=spec['metric']['source']['producer'].split('/')
    family=tmp/(run+'-'+case)
    pair=family/'rule_pair.json'
    require(radial.sha(pair)==spec['members']['rule_pair.json'],'Changed source preconditioner record')
    old=json.loads(pair.read_bytes())['centers']['G3']
    old_factor,details=original.section.original_factor(tmp,spec,D[:3720,:3712],old['observation'])
    delta=work['levels']['G5']['same_physical_trial']
    t=delta['steps'][2]
    curvature=(delta['delta_energy_J'][2]+delta['delta_energy_J'][3])*1000/t**2
    require(delta['steps'][3]==-t and np.isfinite(curvature) and curvature>0,'Unknown measured search scale')
    lower=np.zeros((D.shape[1]-1,D.shape[1]-1))
    lower[:3712,:3712]=old_factor[0]
    j=np.arange(3712,len(lower))
    lower[j,j]=np.sqrt(curvature)
    details.update(new_directions_search_scale_Nmm=curvature,source_center_x_sha256=old['x_sha256'],
        centered_at_the_relaxed_field=(old['x_sha256']==radial.digest(state['x'])),
        used_only_as_an_optimization_preconditioner=True)
    return (lower,True),curvature,details
