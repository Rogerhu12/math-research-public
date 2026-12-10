"""Restore the measured pressure search without labelling a new column as an old column.

The 36 calculated columns are proposal coordinates only. The existing 3548 + 12 + 3
columns are retained. The unobserved original-36 residual remains unavailable.
"""
from contextlib import contextmanager, ExitStack
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

OBSERVER=['scripts/inspect_H080_return310_saved_TOTAL_and_pressure36_natural_scale_inputs_4f20805d.py',
          '0fb9eb9b42ff56fb6f29fea925f9a8009e1855e3fdf5ad879d4ed06fd3c5e847']
OBSERVATION_REQUEST=['parameters/inspect_H080_return310_saved_TOTAL_and_pressure36_natural_scale_inputs_4f20805d.json',
                     '6e0265601ca06537d47523781d8119c516beb7209ff654489354b56f0e1af313']
OBSERVATION_JOB=['parameters/inspect_H080_return310_saved_TOTAL_and_pressure36_natural_scale_inputs_4f20805d_job.json',
                 '0b473d3fb99fc67086ed9f4ef92a84b1e6741d70b08a6f6b8a59bfb0b363f1db']
require=io.require

def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def read_measured_basis(a,probe,provider,binding,old,docs):
    report_ref=binding['report']
    arc=binding['archive']
    require(report_ref[0]==probe.OUTPUT and arc['archive_name']==
            'q151-extension-%d-%d-%s'%(arc['run_id'],binding['attempt'],probe.CASE),
            'Different pressure-input execution')
    path=provider.archive_to(binding,a.grid_dir/'pressure_inputs')
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Repeated input archive paths')
        def take(ref,limit=100000):
            return provider.read_member(z,ref,limit)
        report=json.loads(take(dict(member=report_ref[0],bytes=report_ref[1],sha256=report_ref[2])))
        ex=report['execution']
        require(report['schema']==probe.SCHEMA and report['entry']==OBSERVER and
                ex['request']==OBSERVATION_REQUEST and ex['job']==OBSERVATION_JOB and
                ex['run_id']==arc['run_id'] and ex['source_commit']==arc['source_commit'] and
                ex['run_attempt']==binding['attempt'] and ex['case']==probe.CASE and
                report['current']==old['current'] and report['cache']==old['cache'] and
                not report.get('error') and report['source_bounds_supported'] is False and
                report['new_M24_natural_actions']==report['accepted_deformed_field_integrations']==0 and
                report['new_equilibrium_solves']==0,'Different actual input observation or source provenance')
        cache_ref=['results/runs/48485303681/extension-1-cache-H080-M24-36-natural/output/'+
                   old['cache']['report_member'],old['cache']['report_sha256']]
        previous=io.doc(cache_ref)
        require(previous['M24_actual']==previous['M24_expected']==report['M24']['actual'] and
                previous['M24_A_raw_identical'] and previous['M24_operator_payloads_identical'] and
                previous['entry']==probe.PROVIDER and previous['request']==probe.PROVIDER_REQUEST and
                previous['run_id']==str(old['cache']['archive']['run_id']) and
                previous['source_commit']==old['cache']['archive']['source_commit'],
                'Different retained M24 input identities')
        index=previous['natural_checkpoint_index']
        require(report['retained_M24_index']==dict(index,member='retained_M24/'+index['member']),
                'Different completed M24 inventory identity')
        rows=json.loads(take(report['retained_M24_index']))['files']
        require(len(rows)==len({r['member'] for r in rows})==75,'Incomplete M24 input inventory')
        for row in rows:
            path=io.safe(row['member'])
            require(path.parts[0]=='natural_frame' and
                    (path.suffix=='.npz' or row['member']=='natural_frame/frame.json'),
                    'Unregistered natural input member')
            body=take(dict(row,member='retained_M24/'+row['member']),5000000)
            dest=a.grid_dir/'retained_M24'/path
            if dest.exists():require(dest.read_bytes()==body,'Different retained M24 input')
            else:io.write(dest,body)
        detail=report['unsupported_pressure36']
        require(detail['member']=='unsupported_pressure36/identity.json' and
                report['original_pressure_blocks_recovered'] is False,
                'Missing separate computed pressure block identity')
        reg=json.loads(take(detail))
        signed=docs['pressure_reference']
        require(reg['source_bounds_supported'] is False and
                reg['original_reference']==old['original_reference'] and
                reg['original_raw']=={k:r['raw_sha256'] for k,r in signed['arrays'].items()} and
                reg['original_info']==signed['info'] and reg['actual_info']['common_native_metric'] and
                reg['actual_info']['original_W']==previous['M24_actual']['W'] and
                reg['actual_info']['original_H0']==previous['M24_actual']['H0'] and
                reg['actual_info']['original_A']==previous['M24_actual']['A'] and
                set(reg['arrays'])=={'top','local','small','cross'},
                'Different calculated pressure input or historical registration')
        blocks={}
        for key,item in reg['arrays'].items():
            shape=(3555,36) if key in ('top','cross') else (36,36)
            require(item is not None and item['member']=='unsupported_pressure36/'+key+'.npz',
                    'Missing measured pressure input '+key)
            with np.load(BytesIO(take(item,5000000)),allow_pickle=False) as f:
                require(set(f.files)=={'values'},'Different pressure array set')
                b=f['values'].copy()
            require(b.shape==shape and b.dtype==np.float64 and np.isfinite(b).all() and
                    raw(b)==reg['actual_raw'][key]==item['arrays']['values']['raw'] and
                    reg['raw_equal'][key]==(raw(b)==reg['original_raw'][key]),
                    'Different independent calculated pressure block '+key)
            blocks[key]=b
        record=report['actual_arrays']
        require(record['member']=='saved_same_point_arrays.npz','Different input comparison record')
        with np.load(BytesIO(take(record,5000000)),allow_pickle=False) as f:
            require(set(f.files)==set(record['arrays']),'Changed complete field observation')
            arrays={k:f[k].copy() for k in f.files}
        for k,b in arrays.items():
            s=record['arrays'][k]
            require(list(b.shape)==s['shape'] and str(b.dtype)==s['dtype'] and
                    np.isfinite(b).all() and raw(b)==s['raw'],'Different same-point array '+k)
        require(report['current_input']['archive']==io.doc(old['current'])['archive']
                and report['current_input']['pending_done']==1172 and
                report['current_input']['pending_total']==2218 and
                raw(arrays['shell_gradient']+arrays['live_contact'])==raw(arrays['live_TOTAL']),
                'Different measured contact or source field')
    return previous,blocks,arrays,dict(observation=binding,source=cache_ref,pressure=detail,
        pressure_raw=reg['actual_raw'],original_pressure_raw=reg['original_raw'],
        raw_equal=reg['raw_equal'],checkpoint_count=75,new_M24_natural_actions=0,
        new_36_natural_actions=0,original_reference_recovered=False)


def pressure_change(C):
    """An elementary inverse residual check for the 36 new proposal columns only."""
    require(C.shape==(36,36) and C.dtype==np.float64,'Different pressure-coordinate map')
    inv=np.linalg.solve(C,np.eye(36))
    left=float(np.linalg.norm(C@inv-np.eye(36),ord=np.inf))
    right=float(np.linalg.norm(inv@C-np.eye(36),ord=np.inf))
    absolute=max(float(np.linalg.norm(abs(C)@abs(inv),ord=np.inf)),
                 float(np.linalg.norm(abs(inv)@abs(C),ord=np.inf)))
    pad=8*38*np.finfo(float).eps*(1+absolute)
    require(np.isfinite(inv).all() and np.isfinite([left,right,pad]).all() and
            max(left,right)+pad<1.,'The new 36-column extension is not numerically resolved')
    return dict(local=raw(C),inverse=raw(inv),left_residual_inf=left,
        right_residual_inf=right,arithmetic_allowance=pad,old_transform=None,
        same_physical_windows=True,old_coordinates_reconstructed=False,
        role='Numerical nonsingularity check for the proposal, not a stationarity certificate')


def prepare_frame(a,probe,direct,prior,docs,bulk,geometry,p,guard,samples,q,
                  A3555,W0,H0,pressure,zips,peaks,record):
    # The physical assembly and the scalar stream are those in 03f665. Neither
    # the W nor the proposal metric containing the new 36 columns is passed off
    # as the original signed matrix. The additional 12 and 3 are literal.
    from contact_cycle_4f20805d import Contact,Experiment
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows,JoinedWindows
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
    A3591,twelve,last,twelve_owner,report,model,identities=peaks
    field=direct.signed(q['frame_receipt'])
    right=zips[direct.IDS[-1]]
    member='peak_field/terminal.json';expected=field['signed_members'][member]
    terminal=json.loads(direct.from_zip(right,member,expected['sha256']))
    work,_=direct.saved_blocks(right,'new_material_work',report['source'],('g','gram','source_map'))
    require(all(model[k]==prior['fine_direction_model'][k] for k in ('A','W','H0')) and
            [model['A'],model['W']]==prior['frame_A_W'] and
            terminal['operator']==prior['material_frame']['operator'] and
            terminal['endpoint_sha256']==prior['material_frame']['endpoint'] and
            twelve_owner['original_windows']==docs['pressure_reference']['owner']['patches'],
            'Different physical source, inherited operator or reference endpoint')
    for key,values in (('g5t2048_gram',work['gram']),('source_map',work['source_map']),
                       ('local',last['local']),('top',last['top'])):
        require(raw(values)==prior['fine_direction_model'][key]['raw'],'Changed three-column source '+key)
    mapping=pressure_change(pressure['local'])
    first=direct.join((A3555,W0,H0),pressure,36)
    require(raw(first[0])==raw(A3591),'Different original seven control rows')
    middle=direct.join(first,twelve,12)
    del first
    A,W,model_H=direct.join(middle,last,3)
    del middle
    require(raw(A)==prior['frame_A_W'][0] and W.shape==(3606,3599) and A.shape==(7,3606)
            and raw(W[:3555,:3548])==raw(W0) and not np.any(W[3555:,:3548])
            and raw(W[3555:3591,3548:3584])==raw(pressure['local'])
            and raw(W[:3555,3548:3584])==raw(pressure['top']) and
            not np.any(W[3591:,3548:3584]) and
            raw(W[:,3584:3596])==raw(samples['known_twelve_columns']) and
            raw(W[:,3596:])==raw(samples['known_three_columns']),
            'Different retained 3563 columns or 36 numerical proposal inputs')
    check=require
    original_windows=twelve_owner['original_windows']
    wide_windows=twelve_owner['added_windows']
    narrow_windows=report['source']['added_windows']
    check(len(original_windows)==2 and len(wide_windows)==4 and len(narrow_windows)==1 and
          original_windows+wide_windows==report['source']['original_windows'],
          'Different original order of the 36, 12 and 3 displacement coordinates')
    foot=JoinedWindows(JoinedWindows(Footprints(original_windows),PeakWindows(wide_windows)),PeakWindows(narrow_windows))
    sh=augmented_shell(bulk,foot);cp=augmented_contact(Contact(bulk,96,3072,10.),sh,foot)
    check(foot.size==51 and sh.size==3606,'Different physical extension')
    sh._reference=None
    leakage=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(leakage<1e-7,'Different normalized seven control rows')
    def whiten(rows):
        exact=A if len(rows)==7 else A[:6]
        check(rows.shape==exact.shape and max(np.linalg.norm(rows-exact,axis=1)/np.linalg.norm(exact,axis=1))<2e-10,
              'Different pose or lower synchronous yaw')
        return W if len(rows)==7 else None
    sh.whitener=whiten
    try:ex=Experiment(sh,None,p)
    finally:del sh.whitener
    ex.W=W;ex.Wrel=None;ex.constraint_rows=A
    references=dict(schema='q151-return310-generated-pressure-preconditioner-v1',
                    input=record['observation'],old_current=direct.FIRST,accepted_control_rows=raw(A),
                    original_W0=raw(W0),actual_W=raw(W),proposal_metric=raw(model_H),
                    actual_pressure=record['pressure_raw'],material_gram=raw(work['gram']),
                    source_map=raw(work['source_map']),old_pressure_reference_available=False,
                    original_H0=None,original_W=None)
    fingerprint=sha256(json.dumps(references,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    ctrl=LoadedControl(sh,ex,cp,W,p,np.deg2rad(310.),fingerprint)
    ctrl.refine_contact_switch=True
    require(ctrl.operator_identity!=terminal['operator'],'Missing separate execution identity')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            folder=a.grid_dir/'new_source'
            folder.mkdir(parents=True,exist_ok=True)
            StreamedShell.__init__(self,bulk,SimpleNamespace(geometry=geometry),None,'source',nt,None,cap,order,
                                   folder,0.,a.tile_rings,guard)
            self.foot=foot;self.size=3606;self.calibrated=set()
            def record(row):
                with (a.out/'refined_peak_tangent.jsonl').open('a',encoding='utf8') as f:
                    f.write(json.dumps(row)+'\n')
            self.record=record
    def make(order,nt,cap,share):
        return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    require(ctrl.shell._reference is None and (a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),
            'Different material traversal or implicit natural reference')
    receipt=dict(references=references,operator=ctrl.operator_identity,operator_contract=fingerprint,
                 old_operator=terminal['operator'],normalization=record,
                 original_accepted=13,original_pending_done=1172,original_pending_total=2218,
                 active_column_sets=dict(original_M24=[0,3548],calculated_pressure=[3548,3584],
                                         original_12=[3584,3596],original_3=[3596,3599]),
                 source_bounds_supported=False,missing_old_pressure_residual=None,
                 full_old_stationarity=None,actual_AW=leakage,pressure_change=mapping,
                 retained_peak_identity=identities,actual_origin=terminal['origin'])
    return SimpleNamespace(ctrl=ctrl,make=make,origin=terminal['origin'],receipt=receipt,model_H=model_H,
                           fine_gram=work['gram'],local=last['local'])


@contextmanager
def measured_frame(a,binding,guard):
    """Yield the actual physical shell, new proposal frame and signed old point inside one frozen scope."""
    require(binding is not None,'Unbound input observation')
    probe=io.module(OBSERVER);old=io.doc(OBSERVATION_REQUEST)
    require(old['entry']==OBSERVER and old['provider_request']==probe.PROVIDER_REQUEST and
            old['implementations']==dict(provider=probe.PROVIDER,direct=probe.DIRECT,control=probe.CONTROL,
                                         mathematics=probe.MATH,peaks=probe.PEAK),
            'Different measured source registration')
    for ref in old['implementations'].values():io.signed(ref)
    provider=io.module(probe.PROVIDER)
    direct=io.module(probe.DIRECT)
    request=provider.settings(probe.PROVIDER_REQUEST)
    docs,_=provider.documents(request)
    previous,blocks,samples,record=read_measured_basis(a,probe,provider,binding,old,docs)
    prior=direct.signed(direct.FIRST)
    q,x,d,measured,response,current=probe.receive_current(a,old,direct,prior)
    require(raw(x)==raw(samples['x']) and raw(d)==raw(samples['d']) and
            raw(measured['shell_gradient'])==raw(samples['shell_gradient']) and
            raw(measured['projected_total'])==raw(samples['stored_original_projected_TOTAL']),
            'Different 13-step physical field, shell source or original projected force')
    paths=direct.originals(a)
    runtime=SimpleNamespace(cache=a.cache,grid_dir=a.grid_dir/'physical_inputs',out=a.out/'frame_source')
    runtime.grid_dir.mkdir(exist_ok=True,parents=True);runtime.out.mkdir(exist_ok=True,parents=True)
    ancestor=provider.phase_parent(runtime,docs)
    with provider.frozen_bulk(runtime,docs,ancestor['root'],guard) as (bulk,kept,added,_,geometry):
        parameters=SimpleNamespace(**previous['physical'])
        require((parameters.h,parameters.end,parameters.gap,parameters.contact_radial,
            parameters.contact_angular,parameters.penalty,parameters.radius,parameters.gtol)==
            (.8,'sync','fixed',48,1536,128.,10.,2.e-5) and bulk.size==3555 and len(bulk.basis.extra)==27,
            'Different measured fixture or physical columns')
        parameters.contact_radial,parameters.contact_angular,parameters.penalty=96,3072,256.
        with ExitStack() as resources:
            zips={i:resources.enter_context(ZipFile(path)) for i,path in paths.items()}
            peaks=probe.peak_inputs(a,direct,zips,q)
            actual_rows=peaks[0]
            require(not np.any(actual_rows[:,3555:]),'Different physical pressure-row extension')
            A3555=actual_rows[:,:3555].copy()
            require(raw(A3555)==previous['M24_expected']['A'],'Different literal M24 control rows')
            W0,H0,m24=probe.retained_m24(SimpleNamespace(out=a.grid_dir),provider,docs,ancestor,kept,added,
                                         A3555,previous)
            bulk._reference=H0
            record['M24']=m24
            frame=prepare_frame(a,probe,direct,prior,docs,bulk,geometry,parameters,guard,
                                samples,q,A3555,W0,H0,blocks,zips,peaks,record)
        probe.save(a.out/'actual_coordinate_frame.json',frame.receipt)
        del H0,W0
        frame.x=x;frame.d=d;frame.saved_gs=measured['shell_gradient']
        frame.original_projected=measured['projected_total'];frame.response=response
        frame.archive=a.grid_dir/'current_13_step_source.zip'
        frame.measured_input=current
        yield frame
