"""Carry the one measured return-310 trial into a separately identified pressure-coordinate search.

No missing old column is reconstructed. The saved direction is inspected in its
original coordinate system only. The material integrator receives the saved
physical point and the unmodified sums through tile 1172.
"""
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

CURRENT=['results/runs/48451114590/extension-1-read-H080-return310-after-588-preserved-M20-frame-phase-and-geometry/output/current_H080_fixed_sync_return310_measured_field_and_three_column_proposals.json',
         'ec03a596200d6426b4cd8d39a404ba353a6088f91f387bbff63735573557724c']
SEARCH=['scripts/contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d.py',
        'ab27f4b180111cee50eedac8d433f72e7fbb514bcb7505b89fbeb3fd784884f4']
COMMON=['scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py',
        '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed']
SCALAR=['scripts/contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py',
        '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f']
STREAM=['scripts/contact_parent_stream_rule_4f20805d.py',
        '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
ROOT='measured_i13'
RULE='g5t4096'
PART='original_uniform_tiles/current_source_partial.npz'
require=io.require


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def encode(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)


def inspect_trial(a,probe,original,x,d,stored_g):
    prior=io.doc(CURRENT)
    archive=prior['archive']
    require(original.stat().st_size==archive['archive_bytes'] and
            probe.digest(original)==archive['archive_sha256'],'Different 588 material archive')
    search=io.module(SEARCH)
    status=prior['search'];direction=status['latest_direction'];proposal=status['fine_proposal_at_parent']
    accepted=prior['accepted_field'];state=accepted['state']
    old_A,old_W=prior['frame_A_W']
    parent=prior['current_x_d']
    old_operator=prior['material_frame']['operator']
    start=1000*prior['current_measured_sources'][RULE][RULE]['actual']['total_potential_J']
    require(len(accepted['history'])==direction['iteration']==13 and status['latest_parent_is_current']
            and parent==[raw(x),raw(d)]==[direction['x'],direction['d']] and stored_g.shape==(3599,)
            and raw(stored_g)==direction['projected'] and np.array_equal(d,np.zeros(2))
            and proposal['delta']==direction['delta'] and state['radius']==direction['radius']
            and status['current_parent_directions']==[direction] and direction['mode']=='registered_fine_gram',
            'Different actual current direction, accepted field or original projected force')
    own=dict(original=io.doc(prior['starting_measurement'])['archive']['archive_sha256'],
             x=raw(x),d=raw(d),projected=raw(stored_g),operator=old_operator,W=old_W,A=old_A,
             iteration=13,radius=state['radius'])
    pending,=[v for v in status['current_or_pending_material'] if v['role']=='trial']
    require(pending['rule']==RULE and pending['uniform']['source'][0]==PART and
            [pending['uniform'][k] for k in ('done','total','remaining')]==[1172,2218,1046],
            'Different retained material schedule or pending point')
    from zipfile import ZipFile
    where=a.out/ROOT/'preserved'
    members=[]
    with ZipFile(original) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate measured archive member')
        def copy(ref):
            name,n,h=ref
            path=Path(name)
            require(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name and
                    0<n<(100000 if path.suffix=='.json' else 5000000) and z.getinfo(name).file_size==n,
                    'Invalid measured member or size')
            body=z.read(name)
            require(sha256(body).hexdigest()==h,'Different measured member '+name)
            dest=where/name
            if dest.exists():require(dest.read_bytes()==body,'Changed historical input '+name)
            else:io.write(dest,body)
            members.append(ref)
            return dest
        with np.load(copy(state['source']),allow_pickle=False) as b:
            m=json.loads(b['metadata'].item())
            require(set(b.files)=={'x','d','secant_s','secant_y','metadata'} and
                    [raw(b[k]) for k in ('x','d','secant_s','secant_y')]==m['payload']==state['payload']
                    and b['secant_s'].shape==b['secant_y'].shape==(13,3599)
                    and m['history']==accepted['history'] and m['radius']==state['radius']
                    and m['payload'][:2]==parent,'Different retained physical coefficients or historical secants')
        old=search.read_bank(copy(direction['source']),dict(own,mode=direction['mode']))
        delta=old['delta']
        require(set(old)=={'delta','x','d','gradient'} and delta.shape==(3599,) and
                raw(delta)==direction['delta'] and raw(old['gradient'])==raw(stored_g)
                and [raw(old['x']),raw(old['d'])]==parent,'Different original direction inputs')
        with np.load(copy(proposal['source']),allow_pickle=False) as b:
            m=json.loads(b['metadata'].item())
            require(m['owner']==proposal['owner']=={k:own[k] for k in ('operator','x','d','projected','radius','iteration')} and
                    m['shift']==proposal['shift'] and m['sha256']==raw(b['delta'])==raw(delta),
                    'Different original fine-Gram proposal')
        full,short=status['trials']['rows']
        require(full[0]==1 and short[1:3]==[pending['x'],pending['d']] and
                0<short[0]<1 and full[1]!=short[1] and full[2]==short[2]==raw(d),
                'Different full and short trial coordinates')
        for alpha,hx,hd,ref in (full,short):
            point=search.read_bank(copy(ref),dict(own,delta=raw(delta),alpha=alpha))
            tx,td=point['trial_x'],point['trial_d']
            require(set(point)=={'trial_x','trial_d'} and tx.shape==x.shape and
                    raw(tx)==hx and raw(td)==hd and np.array_equal(td,d),'Different saved physical trial')
        reject,detail=status['measurements']['rows']
        rejected=json.loads(copy(reject[1]).read_bytes())
        measured=json.loads(copy(detail[1]).read_bytes())
        slope=measured['slope_Nmm']
        require(rejected['accepted'] is False and rejected['parent']==raw(x) and
                measured['parent_x']==raw(x) and measured['parent_d']==raw(d) and
                all(r['delta']==raw(delta) and r['mode']==direction['mode'] and r['alpha']==1 and
                    [r['x'],r['d']]==full[1:3] and r['armijo_Nmm']==1.e-4*slope for r in (rejected,measured))
                and rejected['projected']==measured['projected'] and
                rejected['difference_Nmm']==measured['delta_Nmm']==measured['energy_Nmm']-start and
                slope==direction['projected_work_Nmm']<0 and
                search.curve_step(1.,start,measured['energy_Nmm'],slope,measured['trial_derivative_Nmm'])==short[0],
                'Different original rejection, measured slope or actual length feedback')
        observed=float(delta@stored_g)
        scale=float(abs(delta)@abs(stored_g))
        allowance=8*(len(delta)+2)*np.finfo(float).eps*scale+4*max(math.ulp(slope),math.ulp(observed))
        require(observed<0 and abs(observed-slope)<=allowance,'Different saved slope and measured work')
        partial=copy(['fields/'+pending['x']+'_'+pending['d']+'/'+RULE+'/'+PART,
                      *pending['uniform']['source'][1:]])
    audit=dict(current=CURRENT,original_archive=archive,prior_count=13,unchanged_sources=members,
               direction=direction,proposal=proposal,parent=parent,trial=short[1:3],alpha=short[0],
               parent_energy_Nmm=start,archived_slope_Nmm=slope,readback_slope_Nmm=observed,
               slope_comparison_allowance=allowance,original_full_rejection=rejected,
               original_full_measurement=measured,retained_secants=13,reused_secants=0,
               physical_trial_action='consume the two saved arrays directly, never apply new W to old delta')
    probe.save(a.out/ROOT/'inherited.json',audit)
    return SimpleNamespace(tx=tx,td=td,alpha=short[0],slope=slope,readback_slope=observed,
                           delta=delta,owner=own,parent_energy=start,partial=partial,
                           pending=pending,proposal=proposal,audit=audit)


def cursor_identity(ctrl,origin,point,rule):
    stream=rule.stream
    require(rule.name==RULE and len(stream.u)==4096 and stream.size==3606 and
            (stream.rule['order'],stream.rule['nt'],stream.rule['cap_panels'])==(5,4096,32)
            and ctrl.W.shape==(3606,3599) and ctrl.A.shape==(7,3606) and not ctrl.soft
            and (ctrl.p.h,ctrl.p.end,ctrl.p.gap,ctrl.p.penalty,ctrl.p.radius,ctrl.p.gtol)==
            (.8,'sync','fixed',256.,10.,2e-5) and ctrl.theta==np.deg2rad(310.)
            and raw(ctrl.A)==point.owner['A'],'Different trial source, controls or point')
    schedule=[[chart,side,raw(q),raw(w)] for chart,side,q,w in stream.schedule]
    current=dict(kernel=STREAM[1],execution=COMMON[1],endpoint=raw(point.tx),source=stream.rule,
        x=raw(point.tx),travel=raw(point.td),operator=ctrl.operator_identity,
        W=raw(ctrl.W),A=raw(ctrl.A),angle_rad=float(ctrl.theta),h_mm=ctrl.shell.h,
        origin=origin,size=stream.size,u=raw(stream.u),tiles=len(schedule),
        schedule=sha256(json.dumps(schedule,separators=(',',':')).encode()).hexdigest())
    previous=dict(current,operator=point.owner['operator'],W=point.owner['W'])
    require(current['tiles']==2218 and current['operator']!=previous['operator'],
            'Different physical source count or no separate numerical owner')
    return previous,current


def read_cursor(path,identity):
    with np.load(path,allow_pickle=False) as f:
        require(set(f.files)=={'metadata','sums','gradient','peaks'},'Different physical accumulator arrays')
        m=json.loads(f['metadata'].item())
        arrays={k:f[k].copy() for k in ('sums','gradient','peaks')}
    require(m['identity']==encode(identity) and type(m['next_tile']) is int
            and 1172<=m['next_tile']<=2218 and m['payload']==[raw(v) for v in arrays.values()]
            and all(v.dtype==np.float64 and np.isfinite(v).all() for v in arrays.values())
            and [v.shape for v in arrays.values()]==[(3,),(3606,),(3,2)]
            and arrays['sums'][2]>0 and np.all(arrays['peaks'][:,0]<=arrays['peaks'][:,1]),
            'Different material source identity, partial arrays or cursor')
    return m,arrays


def initialize_transfer(a,probe,point,ctrl,origin,rule,folder):
    """Keep the old NPZ. The new NPZ can only change the explicit projection registration."""
    prior_identity,new_identity=cursor_identity(ctrl,origin,point,rule)
    previous,arrays=read_cursor(point.partial,prior_identity)
    require(previous['next_tile']==1172 and previous['payload']==point.pending['uniform']['array_sha256'],
            'Different retained 1172-tile payload')
    path=folder/PART
    initial=a.out/ROOT/'transfer_initial.npz'
    if not initial.exists():
        require(not path.exists(),'Missing provenance for resumed material cursor')
        body=BytesIO()
        np.savez(body,metadata=np.array(json.dumps(dict(previous,identity=encode(new_identity)),
                                                  allow_nan=False)),**arrays)
        io.write(initial,body.getvalue())
    registered,copied=read_cursor(initial,new_identity)
    require(registered==dict(previous,identity=encode(new_identity)) and
            all(raw(arrays[k])==raw(copied[k]) for k in arrays),
            'A physical material sum changed at the coordinate boundary')
    receipt=dict(old_source=probe.file_ref(point.partial,a.out),new_source=probe.file_ref(initial,a.out),
        old_identity=prior_identity,new_identity=new_identity,permitted_differences=['operator','W'],
        source_unchanged_fields=sorted(set(prior_identity)-{'operator','W'}),
        unchanged_payload=previous['payload'],initial_done=1172,total=2218,
        role='Same physical material point and scalar sums; new projected forces have their own identity')
    history=a.out/ROOT/'transfer.json'
    if history.exists():require(json.loads(history.read_bytes())==probe.plain(receipt),'Different transfer record')
    else:probe.save(history,receipt)
    if not path.exists():io.write(path,initial.read_bytes())
    m,_=read_cursor(path,new_identity)
    if m['next_tile']==1172:
        require(probe.digest(initial)==probe.digest(path),'Changed copied initial cursor')
    return path,new_identity,m['next_tile']


def complete_pending(a,probe,ctrl,make,origin,point,guard):
    """Finish only the measured old trial. Do not form a trial from the old reduced direction."""
    for ref in (SCALAR,STREAM):io.signed(ref)
    common=io.module(COMMON)
    tx,td=point.tx,point.td
    require(ctrl.ex.pose_branch(tx,True)['proper_pose'] and np.max(abs(ctrl.rows@tx))<1.e-7 and
            np.array_equal(td,np.zeros(2)),'Saved trial does not satisfy the original pose rule')
    folder=a.out/ROOT/'physical_trial'/RULE
    rule=make(5,4096,32,0.)
    try:
        path,identity,before=initialize_transfer(a,probe,point,ctrl,origin,rule,folder)
        guard()
        # No changes to radial, accumulator or StreamedShell.evaluate. The original
        # accumulator checks every identity field again before entering its loop.
        common.radial(folder,ctrl,tx,td,rule,origin)
        _,projected,obs=ctrl.read(rule,tx,td)
        gs=rule(tx)[1]
        after,arrays=read_cursor(path,identity)
        require(after['next_tile']==2218 and raw(arrays['gradient'])==raw(gs)
                and obs['operator_identity']==ctrl.operator_identity and obs['source_rule']==RULE
                and [obs['x_sha256'],obs['d_sha256']]==point.audit['trial']
                and projected.shape==(3599,) and np.isfinite(projected).all(),
                'Different completed physical trial or new allowed-coordinate gradient')
    finally:
        rule.stream.close()
    # 235b.measure explicitly returns 1000 * obs["total_potential_J"], and ab27
    # tests the ordinary difference on these values (not a paired work estimate).
    energy=1000*obs['total_potential_J']
    difference=energy-point.parent_energy
    rhs=1.e-4*point.alpha*point.slope
    require(math.isfinite(difference) and
            (difference<=rhs)==(difference<=1.e-4*point.alpha*point.readback_slope),
            'Original signed Armijo decision cannot be reproduced')
    accept=bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and
                np.isfinite(projected).all() and difference<=rhs)
    radius=point.owner['radius']
    require(0<point.alpha<.5,'Different registered short trial')
    selected=max(1e-8,min(radius,2*point.alpha*float(np.linalg.norm(point.delta)))) if accept else radius
    values=probe.array_file(folder/'measured_physical_trial.npz',a.out,
                            dict(x=tx,d=td,shell_gradient=gs,new_projected_total=projected))
    known=np.r_[projected[:3548],projected[3584:]]
    receipt=dict(parent=point.audit['parent'],trial=point.audit['trial'],measured=obs,arrays=values,
        cursor=probe.file_ref(path,a.out),original_done=1172,entered_done=before,final_done=2218,
        original_direction=point.audit['direction'],alpha=point.alpha,
        old_parent_energy_Nmm=point.parent_energy,actual_trial_energy_Nmm=energy,
        ordinary_difference_Nmm=difference,paired_work_Nmm=None,
        slope_Nmm=point.slope,armijo_Nmm=rhs,accepted=accept,old_radius=radius,
        next_search_radius=selected,actual_known_3563_inf=float(np.max(abs(known))),
        missing_historical_36_projection=None,original_stationarity=None,
        source_bounds_supported=False,physical_accepted_count=13+int(accept),
        retained_physical_point=point.audit['trial'] if accept else point.audit['parent'],
        transition='Close the saved physical trial. Do not reuse old reduced directions or secants.')
    probe.save(a.out/ROOT/'decision.json',receipt)
    return receipt,gs,projected

