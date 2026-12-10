"""Audit the measured physical trial, retained material sums and independent proposal epoch.

This reader checks archived numerical data only. It never evaluates contact, traverses
material tiles, constructs a natural matrix or infers the unavailable original pressure
projection from the new coordinates.
"""
import argparse
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import traceback
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-return310-saved-physical-trial-readback-v1'
OUT='actual_H080_return310_measured_trial_and_new_pressure_coordinates.json'
RESTORE='restore_H080_return310_measured_trial_and_new_pressure_coordinates.json'
PHYSICAL=["scripts/contact_H080_return310_continue_the_saved_physical_trial_in_reconstructed_pressure_coordinates_4f20805d.py","7e61503df107bb0ca35a1c4e1a35eb891900dcf7c3b1419331331912a0418ad6"]
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
require=io.require


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def doc(path):
    return json.loads(path.read_bytes())


def fingerprint(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def binding(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=io.doc(ref)
    require(q['schema']==SCHEMA and q['entry']==[HERE.relative_to(BASE).as_posix(),io.digest(HERE)]
            and q['physical_entry']==PHYSICAL and q['transport']==TRANSPORT
            and q['reader_case']==os.environ['CASE'],'Different registered pure entry or case')
    w=io.module(PHYSICAL);p=io.doc(q['physical_plan']);j=io.doc(q['physical_job'])
    f=io.module(w.FRAME);carry=io.module(w.CARRY);probe=io.module(f.OBSERVER)
    registered=io.doc(f.OBSERVATION_REQUEST)
    require(p['schema']==w.SCHEMA and p['entry']==PHYSICAL and
            p['input_observation']==f.OBSERVATION_REQUEST and p['initial_field']==carry.CURRENT==registered['current']
            and p['sources']==dict(frame=w.FRAME,carry=w.CARRY,correction=w.CORRECTION,gram=w.GRAM,
                        common=carry.COMMON,search=carry.SEARCH,scalar=carry.SCALAR,stream=carry.STREAM,
                        direction=w.TRUST,contact=w.TANGENT) and
            p['case']==w.CASE and j['script']==Path(PHYSICAL[0]).name and j['name']==w.CASE,
            'Different physical producer, original source or job')
    for r in p['sources'].values():io.signed(r)
    params=['--plan','{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1],
            '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
            '--tile-rings','4','--minutes','270','--kernel-cache-mib','0']
    received=q['continued_from']
    if received is not None:
        former=io.doc(received)
        require(former['schema']==w.SCHEMA+'/restore' and former['plan']==q['physical_plan']
                and former['entry']==PHYSICAL and former['archive_read_complete'] is True,
                'Different preceding physical readback')
        params+=['--resume','{task}/'+received[0],'--resume-sha256',received[1]]
    require(j['args']==params,'Different physical arguments or preceding receipt')
    arc=q['archive']
    run,job,source=q['expected_execution'];attempt=q['attempt']
    require([run,job,source]==[arc[k] for k in ('run_id','job_id','source_commit')]
            and arc['archive_name']=='q151-extension-%d-%d-%s'%(run,attempt,w.CASE),
            'Different registered physical archive')
    bound=dict(original_execution=dict(run_id=run,job_id=job,source_commit=source,
        attempt=attempt,case=w.CASE),original_step_conclusions=q['original_step_conclusions'],archive=arc)
    origin=dict(schema=w.SCHEMA,entry=PHYSICAL,plan=q['physical_plan'],job=q['physical_job'],
                run_id=run,source_commit=source,attempt=attempt,case=w.CASE,received=received)
    return ref,q,w,p,f,carry,probe,bound,origin


def extract(pack,home,w,carry,probe,origin):
    """Preserve only complete restart data. Never recover temporary files as committed work."""
    records=[];extras=[]
    with ZipFile(pack) as z:
        names=z.namelist()
        require(len(names)==len(set(names)),'Duplicate numerical archive member')
        for name in sorted(names):
            fi=z.getinfo(name)
            if fi.is_dir():continue
            path=io.safe(name)
            owned=path.parts[0] in (carry.ROOT,w.PROPOSALS)
            if name not in (w.ORIGIN,w.STOP,w.PROGRESS,'actual_coordinate_frame.json') and not owned:
                continue
            if path.suffix not in ('.json','.jsonl','.npz'):
                extras.append(dict(member=name,bytes=fi.file_size))
                continue
            limit=5000000 if path.suffix=='.npz' else 100000
            require(0<fi.file_size<limit,'Unexpected numerical member size: '+name)
            original=z.read(name)
            require(len(original)==fi.file_size,'Different member length')
            io.write(home/path,original)
            if owned:records.append(probe.file_ref(home/path,home))
    require(doc(home/w.ORIGIN)==origin,'Different true physical execution')
    require(len({v['member'] for v in records})==len(records),'Ambiguous restart inventory')
    return records,extras


def check_frame(home,probe,p,carry,current):
    frame=doc(home/'actual_coordinate_frame.json')
    ref=frame['references']
    require(frame['normalization']['observation']==ref['input']==p['measured_archive']
            and ref['old_current']==carry.CURRENT and ref['accepted_control_rows']==current['frame_A_W'][0]
            and ref['actual_W']!=current['frame_A_W'][1]
            and ref['old_pressure_reference_available'] is False and ref['original_H0'] is None
            and ref['original_W'] is None and frame['source_bounds_supported'] is False
            and frame['full_old_stationarity'] is None and frame['missing_old_pressure_residual'] is None
            and frame['normalization']['new_M24_natural_actions']==0
            and frame['normalization']['new_36_natural_actions']==0
            and frame['normalization']['checkpoint_count']==75
            and frame['normalization']['pressure_raw']==ref['actual_pressure']
            and frame['normalization']['M24']['actual']['W']==ref['original_W0']
            and ref['material_gram']==current['fine_direction_model']['g5t2048_gram']['raw']
            and ref['source_map']==current['fine_direction_model']['source_map']['raw']
            and frame['old_operator']==current['material_frame']['operator']
            and frame['operator_contract']==fingerprint(ref) and frame['actual_AW']<1.e-7 and
            frame['active_column_sets']==dict(original_M24=[0,3548],calculated_pressure=[3548,3584],
                                                original_12=[3584,3596],original_3=[3596,3599]),
            'Different original inputs, new 36-column registration or scope')
    m=frame['pressure_change']
    require(m['local']==ref['actual_pressure']['local'] and m['old_transform'] is None and
            max(m['left_residual_inf'],m['right_residual_inf'])+m['arithmetic_allowance']<1. and
            m['old_coordinates_reconstructed'] is False and m['same_physical_windows'] is True,
            'The saved proposal coordinate transform was not resolved')
    operator=fingerprint(dict(signed_model=frame['operator_contract'],theta_radians=float(np.deg2rad(310.)).hex(),
              W=ref['actual_W'],A=ref['accepted_control_rows'],gap='fixed',end='sync',
              penalty=256.,finger_stiffness=None))
    require(operator==frame['operator'] and operator!=frame['old_operator'],
            'Different new loaded-control identity')
    return frame


def recover_source(a,temp,home,w,p,probe,carry):
    """Check original 588 bytes directly, including the old direction and the two physical trials."""
    before=SimpleNamespace(grid_dir=a.grid_dir,out=temp)
    prior=io.doc(carry.CURRENT)
    registration=io.doc(p['input_observation'])
    direct=io.module(probe.DIRECT)
    _,x,d,forces,current,_=probe.receive_current(before,registration,direct,prior)
    point=carry.inspect_trial(before,probe,a.grid_dir/'current_13_step_source.zip',
                              x,d,forces['projected_total'])
    history=doc(home/carry.ROOT/'inherited.json')
    reference=probe.plain(point.audit)
    skip=('readback_slope_Nmm','slope_comparison_allowance')
    require({k:v for k,v in history.items() if k not in skip}==
            {k:v for k,v in reference.items() if k not in skip} and history['readback_slope_Nmm']<0
            and abs(history['readback_slope_Nmm']-point.slope)<=history['slope_comparison_allowance'],
            'Different old physical search or original-slope comparison')
    included=set()
    for name,n,h in history['unchanged_sources']:
        path=io.safe(name)
        require(name not in included and (home/carry.ROOT/'preserved'/path).read_bytes()==
                (temp/carry.ROOT/'preserved'/path).read_bytes(),'Different retained old member '+name)
        included.add(name)
    return point,history,prior,forces,current


def transfer_check(home,probe,w,carry,frame,point):
    root=home/carry.ROOT
    receipt=doc(root/'transfer.json')
    old=receipt['old_identity'];new=receipt['new_identity']
    original=home/io.safe(receipt['old_source']['member'])
    require(original.is_relative_to(root/'preserved') and
            original.read_bytes()==point.partial.read_bytes() and
            receipt['old_source']==probe.file_ref(original,home) and
            receipt['new_source']==probe.file_ref(root/'transfer_initial.npz',home) and
            new==dict(old,W=frame['references']['actual_W'],operator=frame['operator'])
            and old['A']==point.owner['A'] and old['W']==point.owner['W']
            and old['operator']==point.owner['operator'] and old['origin']==frame['actual_origin']
            and old['x']==old['endpoint']==raw(point.tx) and old['travel']==raw(point.td)
            and old['execution']==carry.COMMON[1] and old['kernel']==carry.STREAM[1]
            and old['size']==3606 and old['tiles']==2218 and receipt['initial_done']==1172 and
            receipt['permitted_differences']==['operator','W'],'Different transfer boundary')
    m0,a0=carry.read_cursor(original,old)
    m1,a1=carry.read_cursor(root/'transfer_initial.npz',new)
    require(m0['next_tile']==m1['next_tile']==1172 and m1==dict(m0,identity=carry.encode(new))
            and m1['payload']==receipt['unchanged_payload']==point.pending['uniform']['array_sha256']
            and all(raw(a0[k])==raw(a1[k]) for k in a0),'Transferred sums or field changed')
    path=root/'physical_trial'/carry.RULE/carry.PART
    current,arrays=carry.read_cursor(path,new)
    if current['next_tile']==1172:
        require(path.read_bytes()==(root/'transfer_initial.npz').read_bytes(),'Different initial payload')
    return new,current,arrays,dict(source=probe.file_ref(path,home),done=current['next_tile'],total=2218,
        remaining=2218-current['next_tile'],original_done=1172,original_payload=m0['payload'],
        current_payload=current['payload'],transfer=probe.file_ref(root/'transfer.json',home),
        original_identity=old,continued_identity=new)


def physical_record(obs,x,d,pp,frame,rule):
    require(obs['operator_identity']==frame['operator'] and obs['source_rule']==rule
            and [obs['x_sha256'],obs['d_sha256']]==[raw(x),raw(d)] and x.shape==(3606,)
            and np.array_equal(d,np.zeros(2)) and obs['finger_travel_mm']==[0.,0.]
            and pp.shape==(3599,) and np.isfinite(pp).all() and
            float(np.max(abs(pp)))==obs['projected_inf'] and math.isfinite(obs['total_potential_J']),
            'Different complete measured energy, projected force, physical coordinates or operator')


def read_transition(home,w,probe,carry,frame,point,history,current,arrays):
    path=home/carry.ROOT/'decision.json'
    if not path.exists():
        require(not (home/w.PROPOSALS/'initial.json').exists(),'Fresh epoch before completion of the old trial')
        return None
    r=doc(path)
    x,d,gs,pp=w.endpoint_arrays(SimpleNamespace(out=home),probe,r['arrays'])
    obs=r['measured']
    physical_record(obs,x,d,pp,frame,carry.RULE)
    energy=1000*obs['total_potential_J']
    work=energy-point.parent_energy
    rhs=1.e-4*point.alpha*point.slope
    feasible=bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7)
    ok=bool(feasible and work<=rhs)
    require([raw(x),raw(d)]==r['trial']==history['trial']==[raw(point.tx),raw(point.td)]
            and r['parent']==history['parent'] and r['original_direction']==history['direction']
            and r['cursor']==current['source'] and r['original_done']==1172
            and 1172<=r['entered_done']<=r['final_done']==current['done']==2218
            and raw(gs)==raw(arrays['gradient']) and r['slope_Nmm']==point.slope<0
            and r['alpha']==point.alpha and r['old_parent_energy_Nmm']==point.parent_energy
            and r['actual_trial_energy_Nmm']==energy and r['ordinary_difference_Nmm']==work and
            r['armijo_Nmm']==rhs and (work<=rhs)==(work<=1.e-4*point.alpha*history['readback_slope_Nmm'])
            and (work<=rhs)==(work<=1.e-4*point.alpha*point.readback_slope) and
            r['paired_work_Nmm'] is None and r['accepted'] is ok and
            r['old_radius']==point.owner['radius'] and r['physical_accepted_count']==13+int(ok)
            and r['retained_physical_point']==(r['trial'] if ok else r['parent'])
            and r['source_bounds_supported'] is False and r['original_stationarity'] is None
            and r['missing_historical_36_projection'] is None and
            r['actual_known_3563_inf']==w.measurements(pp)['known_original_3563_inf'],
            'Different original physical trial or ordinary signed Armijo decision')
    radius=r['old_radius']
    if ok:radius=max(1.e-8,min(radius,2*point.alpha*float(np.linalg.norm(point.delta))))
    require(math.isfinite(radius) and
            abs(r['next_search_radius']-radius)<=8*(len(point.delta)+2)*np.finfo(float).eps*abs(radius),
            'Different next search scale for the completed old direction')
    return r


def initial_seed(home,w,probe,carry,frame,prior,forces,response,decision):
    path=home/w.PROPOSALS/'initial.json'
    if not path.exists():return None
    s=doc(path)
    require(decision is not None and s['physical_prefix']==decision['physical_accepted_count']
            and s['physical_point']==decision['retained_physical_point'] and s['prior_trial']==decision['trial']
            and s['operator']==frame['operator'] and s['radius']==decision['next_search_radius']
            and s['historical_reduced_pairs_used']==0 and s['old_projected_force_used_as_new'] is False,
            'Changed fresh proposal origin')
    x,d,gs,pp=w.endpoint_arrays(SimpleNamespace(out=home),probe,s['source'])
    obs=s['observed'];physical_record(obs,x,d,pp,frame,carry.RULE)
    require(s['physical_point']==[raw(x),raw(d)] and w.measurements(pp)==s['stationarity'],
            'Different projection labels or retained point')
    if decision['accepted']:
        require(s['source']==decision['arrays'] and obs==decision['measured'],'Different accepted short trial')
    else:
        require([raw(x),raw(d)]==prior['current_x_d'] and raw(gs)==raw(forces['shell_gradient'])
                and abs(obs['total_potential_J']-response['total_potential_J'])<1.e-12,
                'Different saved parent shell source or measured physical contact')
    return s,x,d,gs,pp


def uniform(folder,identity,x,d,carry):
    path=folder/carry.PART
    if not path.is_file():return None,None
    expected=dict(identity,x=raw(x),endpoint=raw(x),travel=raw(d))
    with np.load(path,allow_pickle=False) as f:
        require(set(f.files)=={'metadata','sums','peaks','gradient'},'Different material array set')
        m=json.loads(f['metadata'].item())
        sums=f['sums'].copy();peaks=f['peaks'].copy();g=f['gradient'].copy()
    require(type(m['next_tile']) is int and 0<m['next_tile']<=2218 and
            m['identity']==carry.encode(expected) and m['payload']==[raw(sums),raw(g),raw(peaks)] and
            sums.shape==(3,) and peaks.shape==(3,2) and g.shape==(3606,) and
            all(v.dtype==np.float64 and np.isfinite(v).all() for v in (sums,peaks,g)) and
            sums[2]>0 and np.all(peaks[:,0]<=peaks[:,1]),'Different actual physical sum or tile identity')
    return m,g


def new_trial(root,home,x,d,identity,w,carry,probe,frame,common):
    folder=root/'fields'/(raw(x)+'_'+raw(d))/carry.RULE
    status,gradient=uniform(folder,identity,x,d,carry)
    if status is None:
        require(not (folder/'observed.json').exists(),'Complete force without material cursor')
        return None,None
    audit=dict(source=probe.file_ref(folder/carry.PART,home),done=status['next_tile'],total=2218,
               payload=status['payload'],point=[raw(x),raw(d)])
    file=folder/'observed.json'
    if not file.exists():return audit,None
    value=doc(file)
    require(value['rule']==carry.RULE and audit['done']==2218,'Unfinished source with observed forces')
    refs=value['arrays']
    for k in ('shell_gradient','projected_total'):
        require(io.safe(refs[k]['path']).parts[0]=='reference_arrays','Unexpected force path')
    gs=common.array(folder,refs['shell_gradient'],3606)
    pp=common.array(folder,refs['projected_total'],3599)
    require(raw(gs)==raw(gradient),'Different measured and accumulated shell gradient')
    obs=value['actual']
    physical_record(obs,x,d,pp,frame,carry.RULE)
    audit.update(observed=probe.file_ref(file,home),force_members=refs,
                 total_potential_J=obs['total_potential_J'],components=w.measurements(pp))
    return audit,(obs,gs,pp)


def read_accepted(root,s,q,probe):
    path=root/'accepted_material_field.npz'
    if not path.is_file():return None,[],None,None
    with np.load(path,allow_pickle=False) as f:
        require(set(f.files)=={'metadata','x','d','secant_s','secant_y'},'Different accepted field members')
        m=json.loads(f['metadata'].item())
        x,d,steps,ys=(f[k].copy() for k in ('x','d','secant_s','secant_y'))
    history=m['history'];n=len(history)
    require(m['plan']==q['physical_plan'][1] and m['origin']==probe.digest(root/'initial.json')
            and 0<n<=80-s['physical_prefix'] and [v['i'] for v in history]==list(
                range(s['physical_prefix'],s['physical_prefix']+n)) and
            m['payload']==[raw(v) for v in (x,d,steps,ys)] and x.shape==(3606,)
            and np.array_equal(d,np.zeros(2)) and steps.shape==ys.shape==(n,3599) and
            all(np.isfinite(v).all() for v in (x,d,steps,ys)) and
            [history[-1]['x'],history[-1]['d']]==[raw(x),raw(d)] and m['radius']>0,
            'Different new accepted point, reduced secants or history')
    return m,history,steps,ys


def proposal_info(path,identity,point,gradient,i):
    with np.load(path,allow_pickle=False) as f:
        require(set(f.files)=={'delta','metadata'},'Different proposal contents')
        m=json.loads(f['metadata'].item());delta=f['delta'].copy()
    r=m['owner']
    require(r==dict(operator=identity['operator'],x=point[0],d=point[1],projected=raw(gradient),
                    radius=r['radius'],iteration=i) and math.isfinite(r['radius']) and r['radius']>0
            and raw(delta)==m['sha256'] and delta.shape==(3599,) and np.isfinite(delta).all(),
            'Different saved proposal owner')
    return m,delta


def scaled_reduction(a,b):
    x=float(a@b)
    magnitude=float(abs(a)@abs(b))
    require(np.isfinite(x) and np.isfinite(magnitude) and len(a)==len(b)==3599,
            'Nonfinite reduced directional product')
    return x,8*(len(a)+2)*np.finfo(float).eps*magnitude+4*math.ulp(x)


def decision_record(path,point,obs,mode,delta,alpha,gradient,initial,pp):
    trial=doc(path)
    difference=1000*obs['total_potential_J']-1000*initial['total_potential_J']
    expected=1.e-4*alpha
    slope,error=scaled_reduction(delta,gradient)
    require(slope<0 and trial['mode']==mode and trial['parent']==point[0]
            and [trial['x'],trial['d']]==[obs['x_sha256'],obs['d_sha256']]
            and trial['alpha']==alpha and trial['delta']==raw(delta)
            and trial['projected']==raw(pp) and trial['residual']==obs['projected_inf']
            and trial['difference_Nmm']==difference and trial['armijo_Nmm']<0 and
            abs(trial['armijo_Nmm']-expected*slope)<=expected*error+4*math.ulp(trial['armijo_Nmm'])
            and (difference<=trial['armijo_Nmm'])==(difference<=expected*slope),
            'Ambiguous or different ordinary work and Armijo test')
    ok=bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and
            np.isfinite(pp).all() and difference<=trial['armijo_Nmm'])
    require(trial['accepted'] is ok,'Different physical decision')
    return trial


def epoch(home,w,q,probe,carry,frame,prior,identity,seed):
    """Audit every saved direction/trial and the exact accepted-prefix boundary."""
    root=home/w.PROPOSALS
    search=io.module(carry.SEARCH);common=io.module(carry.COMMON)
    s,x,d,gs,pp=seed;obs=s['observed']
    accepted,history,steps,ys=read_accepted(root,s,q,probe)
    rowbase=s['physical_prefix']
    current_i=rowbase+len(history)
    model=root/'proposal_metric.json'
    if model.exists():
        information=doc(model)
        require(information['entry']==frame['references'] and
                information['new_coordinate_operator']==frame['operator'] and
                information['inherited_physical_prefix']==rowbase and
                information['old_reduced_directions_and_secants_used']==0 and
                information['original_scale_stationarity'] is None and
                information['endpoint']==probe.digest(root/'initial.json'),
                'Different separated proposal origin')
    else:
        require(not history and not (root/'proposals').exists(),'Direction before numerical seed')
    decisions=[];cursors=[];proposals=[];trial_summary=[];pending=[]
    witnessed=set()
    frontier=None;radius=s['radius']
    for i in range(rowbase,current_i+1):
        point=[raw(x),raw(d)]
        proposal_path=root/'proposals'/(str(i)+'.npz')
        if not proposal_path.exists():
            require(i==current_i,'Missing accepted proposal')
            break
        m,original=proposal_info(proposal_path,identity,point,pp,i)
        saved_radius=m['owner']['radius']
        require(abs(saved_radius-radius)<=8*3601*np.finfo(float).eps*abs(radius),
                'Different resumed proposal radius')
        if i==rowbase:require(saved_radius==s['radius'],'Different initial proposal scale')
        if i==current_i and accepted is not None:
            require(saved_radius==accepted['radius'],'Different accepted scale')
        radius=saved_radius
        witnessed.add(proposal_path)
        proposals.append(dict(i=i,owner=m['owner'],source=probe.file_ref(proposal_path,home),
                              shift=m['shift'],delta=m['sha256']))
        completed=[]
        for mode in ('registered','diagonal'):
            folder=root/search.HISTORY/str(i)
            path=folder/(mode+'.npz')
            if not path.is_file():continue
            who=dict(original=prior['archive']['archive_sha256'],x=point[0],d=point[1],projected=raw(pp),
                     operator=identity['operator'],W=identity['W'],A=identity['A'],iteration=i,radius=radius)
            b=search.read_bank(path,dict(who,mode=mode))
            delta=b['delta'];h=raw(delta)
            require(set(b)=={'x','d','gradient','delta'} and raw(b['x'])==point[0] and raw(b['d'])==point[1]
                    and raw(b['gradient'])==raw(pp) and delta.shape==(3599,) and
                    (mode!='registered' or h==raw(original)),'Different reduced proposal')
            witnessed.add(path)
            where=folder/h
            for name in sorted(where.glob('trial_*.npz')):
                alpha=float.fromhex(name.stem[len('trial_'):])
                require(0<alpha<=1 and name.name=='trial_'+alpha.hex()+'.npz','Different trial length')
                trial=search.read_bank(name,dict(who,delta=h,alpha=alpha))
                tx,td=trial['trial_x'],trial['trial_d']
                require(set(trial)=={'trial_x','trial_d'} and tx.shape==(3606,) and
                        np.array_equal(td,d),'Different trial shape or fixed travel')
                witnessed.add(name)
                ref=dict(i=i,mode=mode,alpha=alpha,delta=h,parent=point,point=[raw(tx),raw(td)],
                         source=probe.file_ref(name,home))
                cursor,force=new_trial(root,home,tx,td,identity,w,carry,probe,frame,common)
                if cursor is not None:
                    cp=home/cursor['source']['member'];witnessed.add(cp)
                    ref['uniform']=[cursor['done'],cursor['total']]
                    cursors.append(dict(i=i,alpha=alpha,mode=mode,**cursor))
                trial_summary.append(ref)
                path2=where/('decision_'+alpha.hex()+'.json')
                if force is None:
                    require(not path2.exists(),'Trial decision without a complete measured force')
                    if cursor is not None:pending.append(ref)
                    continue
                other,other_gs,other_pp=force
                if not path2.exists():
                    pending.append(ref);continue
                decision=decision_record(path2,point,other,mode,delta,alpha,pp,obs,other_pp)
                witnessed.add(path2)
                decisions.append(dict(i=i,source=probe.file_ref(path2,home),decision=decision))
                measured=where/('measurement_'+alpha.hex()+'.json')
                if measured.exists():
                    r=doc(measured)
                    der,error=scaled_reduction(other_pp,delta)
                    require(not decision['accepted'] and r['alpha']==alpha and r['mode']==mode and
                            [r['parent_x'],r['parent_d']]==point and r['delta']==h and
                            [r['x'],r['d']]==ref['point'] and r['projected']==raw(other_pp) and
                            r['energy_Nmm']==1000*other['total_potential_J'] and
                            r['armijo_Nmm']==decision['armijo_Nmm']==1.e-4*alpha*r['slope_Nmm'] and
                            r['delta_Nmm']==decision['difference_Nmm'] and
                            abs(r['trial_derivative_Nmm']-der)<=error,
                            'Different registered length feedback or measured force')
                    witnessed.add(measured)
                if decision['accepted']:
                    updated=radius
                    if mode=='diagonal' or alpha<.5:
                        updated=max(1e-8,min(radius,2*alpha*float(np.linalg.norm(delta))))
                    elif alpha==1 and np.linalg.norm(delta)>=.65*radius:
                        updated=min(100.,2*radius)
                    completed.append((tx,td,other_gs,other_pp,other,alpha*delta,decision,updated))
        if i==current_i:
            require(len(completed)<=1,'Multiple terminal accepted decisions')
            if completed:frontier=completed[0][-2]
            break
        require(len(completed)==1,'Missing or duplicate accepted trial before current index')
        x,d,gs,pp,obs,new_step,truth,radius=completed[0]
        j=i-rowbase
        r=history[j]
        require(r['alpha']==truth['alpha'] and [r['x'],r['d']]==[raw(x),raw(d)]
                and r['residual']==truth['residual'] and raw(steps[j])==raw(new_step),
                'Different accepted physical update, length or secant step')
    if accepted is not None:
        require(accepted['payload'][:2]==[raw(x),raw(d)] and
                abs(accepted['radius']-radius)<=8*3601*np.finfo(float).eps*abs(radius),
                'Different current accepted coefficients or radius')
    paths=list((root/search.HISTORY).rglob('*'))+list((root/'proposals').glob('*'))
    for path in paths:
        if path.is_file() and path.suffix in ('.json','.npz'):
            require(path in witnessed,'Unowned proposal, decision or trial: '+str(path.relative_to(root)))
    for path in (root/'fields').rglob('current_source_partial.npz'):
        require(path in witnessed,'Unowned partial material source')
    return dict(physical_accepted_count=current_i,history_after_transition=history,
        current_point=[raw(x),raw(d)],actual=obs,shell_gradient_raw=raw(gs),projected_total_raw=raw(pp),
        projected_components=w.measurements(pp),old_pressure_projection_at_new_points=None,
        accepted_container=None if accepted is None else probe.file_ref(root/'accepted_material_field.npz',home),
        accepted_payload=None if accepted is None else accepted['payload'],
        radius=accepted['radius'] if accepted else s['radius'],
        terminal_decision_without_committed_update=frontier,pending=pending,
        verification_scope='Unchanged archived forces, controls, ordinary work, direction owners and secant step lengths. The shell secant differences are signed payloads, not recomputed projections.',
        old_reduced_pairs_used=0),dict(directions=proposals,trials=trial_summary,
                                     measured=decisions,material=cursors)


def pages(probe,out,label,records):
    refs=[];batch=[]
    def flush():
        if not batch:return
        file=out/('return310_'+label+'_'+str(len(refs)+1).zfill(3)+'.json')
        probe.save(file,dict(schema=SCHEMA+'/'+label,members=batch))
        refs.append([file.name,probe.digest(file)])
        batch.clear()
    for r in records:
        if len(json.dumps(batch+[r],ensure_ascii=True).encode())>80000:
            require(batch,'Oversized individual semantic record')
            flush()
        batch.append(r)
    flush()
    return refs


def run(a):
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    ref,q,w,p,f,carry,probe,bound,origin=binding(a)
    pack=a.grid_dir/'actual_measured_trial.zip'
    verified=io.module(TRANSPORT).original_download(bound,pack)
    arc=bound['archive']
    require(pack.stat().st_size==arc['archive_bytes'] and io.digest(pack)==arc['archive_sha256'],
            'Different complete physical ZIP')
    with TemporaryDirectory(dir=a.grid_dir) as temporary:
        temp=Path(temporary);home=temp/'received';home.mkdir()
        records,extra=extract(pack,home,w,carry,probe,origin)
        stop=doc(home/w.STOP) if (home/w.STOP).is_file() else None
        if stop is not None:probe.save(a.out/'actual_return310_original_worker_stop.json',stop)
        point,history,prior,forces,old=recover_source(a,temp/'original',home,w,p,probe,carry)
        frame=check_frame(home,probe,p,carry,prior)
        identity,current,arrays,transfer=transfer_check(home,probe,w,carry,frame,point)
        decision=read_transition(home,w,probe,carry,frame,point,history,transfer,arrays)
        seed=initial_seed(home,w,probe,carry,frame,prior,forces,old,decision)
        evidence={};observed=None
        if seed is None:
            require(not any(v['member'].startswith(w.PROPOSALS+'/') and
                            not v['member'].endswith('/existing_shell_source.npz') for v in records),
                    'Fresh search work without initial physical seed')
        else:
            observed,evidence=epoch(home,w,q,probe,carry,frame,prior,identity,seed)
        if observed is not None:
            point_now=observed['current_point']
            count=observed['physical_accepted_count']
        elif decision is not None:
            point_now=decision['retained_physical_point']
            count=decision['physical_accepted_count']
        else:
            point_now=history['parent']
            count=13
        manifest=pages(probe,a.out,'inventory',records)
        # The publication path, unlike the runner scratch output, is deterministic.
        published='results/runs/%s/extension-%s-%s/output/'%(
            os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'],os.environ['CASE'])
        inventory=[[published+n,h] for n,h in manifest]
        reported={k:pages(probe,a.out,k,rows) for k,rows in evidence.items()}
        stored=forces['projected_total']
        previous_components=dict(all_3599_inf=float(np.max(abs(stored))),
            original_3548_inf=float(np.max(abs(stored[:3548]))),
            original_pressure_36_inf=float(np.max(abs(stored[3548:3584]))),
            original_12_inf=float(np.max(abs(stored[3584:3596]))),
            original_3_inf=float(np.max(abs(stored[3596:]))),
            only_at_original_13_step_point=prior['current_x_d'])
        require(previous_components['all_3599_inf']==old['projected_inf'],
                'Different measured original 3599-vector infinity norm')
        result=dict(schema=SCHEMA,request=ref,entry=q['entry'],physical_plan=q['physical_plan'],
            physical_job=q['physical_job'],archive=arc,actual_official_job=verified,origin=origin,worker_stop=stop,
            original_13_step_field=carry.CURRENT,original_archive=prior['archive'],old_material_members=history,
            previous_original_response=old,previous_projected_total_raw=raw(stored),
            previous_original_projected_components=previous_components,
            previous_coordinates_preserved=True,current_point=point_now,physical_accepted_count=count,
            coordinate_frame=frame,transfer=transfer,original_trial_decision=decision,
            new_search_initial=seed[0] if seed is not None else None,committed_new_search=observed,
            actual_work_pages=reported,inventory_pages=inventory,temporary_members=extra,
            unobserved_original_pressure36=None,original_stationarity_verified=None,
            source_bounds_supported=False,original_scientific_acceptance=None,strict_roundoff_bound=None,
            new_material_integrations=0,new_equilibria=0,new_contact_replays=0,
            original_thresholds=dict(stationarity=2.e-5,adjacent_relative_change=.02),
            ordinary_potential_difference=True,paired_work=None,archive_read_complete=True)
        probe.save(a.out/OUT,result)
        restore=dict(schema=w.SCHEMA+'/restore',archive_read_complete=True,entry=PHYSICAL,
            plan=q['physical_plan'],job=q['physical_job'],archive=arc,origin=probe.file_ref(home/w.ORIGIN,home),
            member_count=len(records),inventory_pages=inventory,inventory_sha256=fingerprint(records),
            current_point=point_now,physical_accepted_count=count,
            actual=[published+OUT,probe.digest(a.out/OUT)],original_pressure_reference_recovered=False)
        probe.save(a.out/RESTORE,restore)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:run(args)
    except Exception as error:
        (args.out/RESTORE).unlink(missing_ok=True)
        io.save(args.out/'H080_return310_archive_read_stop.json',
            dict(error_type=type(error).__name__,message=str(error)[:1000] if isinstance(error,(ValueError,KeyError)) else None,
                locations=[[Path(r.filename).name,r.lineno,r.name]
                          for r in traceback.extract_tb(error.__traceback__)[-12:]],
                archive_read_complete=False,new_equilibria=0,new_material_integrations=0))
        raise
