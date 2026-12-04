"""Continue only the angular shell integration of the actual 2048-angle 4149-direction pressure-region state."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def load_measured(reg,folder):
    from contact_H060_pressure36_measured_angular_next_4f20805d import load_measured as previous_field
    r,pack=archive(reg,folder)
    with pack as z:
        s=json.loads(member(z,r,'footprint_angular_summary.json'));ptr=json.loads(member(z,r,'progress.json'))
        av=raw_arrays(z,r,reg['state_file']);x,d=av['x'],av['d'];meta=json.loads(av['metadata'].item())
        check(r['script_sha256']==s['producer_sha256']==reg['producer_sha256'] and
              s['plan_sha256']==reg['producer_plan_sha256'] and
              r['outputs']['footprint_angular_summary.json']['sha256']==reg['summary_sha256'] and
              r['outputs']['progress.json']['sha256']==reg['progress_sha256'] and
              s['stage']=='2048 stationary; independent angular source residual unresolved' and
              s['last_field']['file']==s['endpoint']==ptr['file']==reg['state_file'] and
              r['outputs'][s['endpoint']]['sha256']==ptr['state_sha256']==reg['state_sha256'] and
              ptr['origin']==meta['origin']==s['parent'] and ptr['model_contract']==meta['model_contract'] and
              s['final']==ptr['observed']==meta['observed'] and meta['rule']==ptr['rule']==s['source_rule']=='g5t2048' and
              x.shape==(4155,) and raw(x)==reg['x_sha256']==meta['x_sha256'] and d.shape==(2,) and
              raw(d)==reg['d_sha256']==meta['d_sha256'] and np.array_equal(d,np.zeros(2)),
              'Wrong 2048 stationary seed, source or original lower/free actuator')
        alt=s['independent']['g5t4096']
        check(s['final']['projected_inf']<=2.e-5 and s['final']['proper_pose'] and not alt['stationary']
              and alt['observed']['projected_inf']==reg['measured_4096_inf']>2.e-5 and
              alt['observed']['x_sha256']==raw(x) and alt['observed']['d_sha256']==raw(d)
              and alt['arrays']==reg['registered_fine_arrays'],'Wrong stored higher-rule gradient')
        grads={}
        for k,n in [('shell_gradient',4155),('contact_gradient',4155),('contact_travel_gradient',2),
                    ('projected_total',4149),('g5t4096_shell_gradient',4155),('g5t4096_projected_total',4149)]:
            h=(alt['arrays'] if k.startswith('g5t4096_') else s['terminal_arrays'])[k]
            ar=raw_arrays(z,r,h['path'])['values'];grads[k]=ar
            check(ar.shape==(n,) and raw(ar)==h['raw_sha256'] and
                  r['outputs'][h['path']]['sha256']==h['npz_sha256'],'Wrong derivative '+k)
    old_x,old_d,old_s,frame,contract,base,prior=previous_field(s['parent'],folder)
    check(meta['model_contract']['previous']==prior and meta['model_contract']['source_parent_state']==s['parent']['state_sha256']
          and s['original_1024']==old_s['final'] and s['old_spectrum']==old_s['spectrum_head'] and
          np.array_equal(old_d,d),'Broken 1024 to 2048 physical parent edge')
    grads['previous_x']=old_x;grads['g2048_on_previous']=frame['g5t2048_projected_total']
    frame.update(grads)
    return x,d,s,frame,contract,base,meta['model_contract']


def run(a):
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different angular correction plan')
    req=json.loads(a.plan.read_bytes());reg=req['anchor']
    previous=BASE/req['earlier_2048_plan']
    check(digest(previous)==req['earlier_2048_plan_sha256']==reg['producer_plan_sha256'],
          'Different 2048 producer plan')
    check(digest(BASE/req['previous_angular_worker'])==req['previous_angular_sha256']==reg['producer_sha256'] and
          digest(BASE/'scripts/contact_held_exterior_local_indentation_4f20805d.py')==req['indentation_worker_sha256'],
          'Different signed angular parent reader or exterior indentation definition')
    op=BASE/req['pressure_plan']
    check(digest(op)==req['pressure_plan_sha256'],'Different pressure-source registration')
    plan=json.loads(op.read_bytes());q=plan['anchor']
    for name,want in plan['implementation'].items():
        check(digest(BASE/'scripts'/name)==want,'Different registered material or contact method '+name)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    folder=a.grid_dir/'signed-parents'
    x,d,prior,local,old_contract,base,parent_contract=load_measured(reg,folder)
    check(json.loads(previous.read_bytes())['anchor']==prior['parent'],'Wrong 1024 parent in the published 2048 run')
    native,_,_,ident=native_archive(plan['original'],folder)
    old=endpoint(q,native,ident,folder);fr=old['frame'];data=old['physics']
    check(q==base['source'] and old_contract['parent_x']==raw(old['x']) and fr['W'].shape==(4119,4113)
          and q['index']==16 and q['theta_deg']==80. and q['direction']=='increasing'
          and old['control']==q['registered_control'] and old_contract['contact']==[96,3072,256.]
          and old_contract['source']=='g5t512' and parent_contract['source']=='g5t2048' and old_contract['implementation']==plan['implementation'],
          'Different F15/K24/M28 physical parent, control or contact')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different canonical source definition')
    manifest=json.loads(mf.read_bytes())
    check(manifest['source_fields_sha256']==data['geometry'],'Different material geometry')
    for name,want in data['geometry'].items():check(digest(a.cache/name)==want,'Different source '+name)
    p=argparse.Namespace(**data['parameters'])
    check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.gtol)==(.6,'fixed','free',16,128,12,8,2.e-5),'Different basic held shell')
    p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
    theta=np.deg2rad(80.)
    until=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>until:raise TimeoutError('Signed G5 angular correction fields retained')
    rec=dict(schema='q151-h060-local-pressure-same-space-angular-source-correction-v1',stage='registered 2048 field',
             producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,parent=reg,original_2048=prior['final'],
             source_rule='g5t4096',local_metric=prior['local_metric'],old_spectrum=prior['old_spectrum'],old_spectrum_scope='The spectrum belongs to the historical 1024-angle state. The 2048 parent is a stationary numerical seed.',
             integration_changes=['angular shell quadrature 2048 to 4096'],new_displacement_columns=0)
    def flush():save(a.out/'footprint_angular_summary.json',rec)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-footprint-fine-') as td:
        before=[Path(k).stem for k in data['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from contact_footprint_source_tangent_4f20805d import FootprintStream
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_held_material_equator_4f20805d import ring_measure
        check(loaded_sources(frozen,data['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)['actual_files_match_signed'],
              'Different active Koiter or pad implementation')
        geom=Q151Geometry.from_cache(a.cache)
        orig=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir);orig._geom=geom;orig._reference=fr['H0']
        # Use the registered charts, including the two exact reference surface metrics and radii.
        foot=Footprints(old_contract['local_basis'])
        check(foot.size==36 and foot.patches==base['compact_shapes'],'Different compact material basis')
        for patch,measured in zip(foot.patches,old['signed_read']['physical_fingers']['fingers']):
            check(patch['source_peak']==measured['peak_material'],'Displaced original pressure center')
        shell=augmented_shell(orig,foot);cp=augmented_contact(Contact(orig,96,3072,10.),shell,foot)
        W0=fr['W'];B=local['local_W'];C=local['coupling'];W=np.zeros((4155,4149))
        W[:4119,:4113]=W0;W[:4119,4113:]=-W0@C;W[4119:,4113:]=B
        A=np.column_stack((fr['A'],np.zeros((6,36))))
        check(raw(A)==old_contract['A_sha256'] and raw(W0)==old_contract['old_W_sha256'],
              'Different literal old allowed frame')
        def reuse(rows):
            check(rows.shape==A.shape and np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10
                  and not np.count_nonzero(rows[:,4119:]),'Polar pose rows differ')
            return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        contract=dict(previous=parent_contract,source='g5t4096',source_parent_state=reg['state_sha256'],
                      W_sha256=raw(W),A_sha256=raw(A),producer_sha256=digest(__file__))
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        ctrl.refine_contact_switch=True
        log=[]
        def record(event):
            log.append(event);save(a.out/'material_events.json',dict(events=log))
        def rule(order,nt,cap,fraction):
            stream=FootprintStream(orig,foot,B,W0,C,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                   a.grid_dir,a.kernel_cache_mib*fraction,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,4096,32,.70);coarse=rule(5,2048,32,.30)
        def keep(z,dd,obs):
            ptr=snapshot(a.out,z,dd,reg,contract,obs['source_rule'],obs)
            rec['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush()
            return ptr
        try:
            oldobs=prior['final']
            det={k:oldobs[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            coarse.bind_signed(x,1000*oldobs['shell_J'],local['shell_gradient'],det)
            replay=ctrl.read(coarse,x,d)
            cpold=cp.value(x,theta,d,p.penalty)
            check(coarse.traversals==0 and np.allclose(replay[1],local['projected_total'],rtol=2.e-7,atol=2.e-9)
                  and np.allclose(cpold[1],local['contact_gradient'],rtol=2.e-7,atol=2.e-8)
                  and np.allclose(cpold[2],local['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8)
                  and np.isclose(replay[2]['total_potential_J'],oldobs['total_potential_J'],rtol=2.e-8,atol=2.e-11),
                  'Changed physical 2048 endpoint or pad forces')
            full=prior['independent']['g5t4096']['observed']
            fdet={k:full[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(x,1000*full['shell_J'],local['g5t4096_shell_gradient'],fdet)
            first=ctrl.read(high,x,d)
            measured=full['projected_inf']
            check(np.isclose(first[2]['projected_inf'],measured,rtol=2.e-6,atol=2.e-8) and measured>p.gtol and
                  high.traversals==0 and np.allclose(first[1],local['g5t4096_projected_total'],rtol=2.e-7,atol=2.e-9),
                  'The signed whole 4096 gradient did not replay')
            rec['first_4096_on_signed_2048']=first[2]
            rec['signed_shell_traversals_at_start']={'g5t2048':coarse.traversals,'g5t4096':high.traversals}
            z,dd,actual=x,d,first
            if a.continuation:
                from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
                check(digest(a.continuation)==a.continuation_sha256,'Different later 4096 checkpoint registration')
                reg2=json.loads(a.continuation.read_bytes())
                run,pack=branch_archive(reg2,a.grid_dir/'partial')
                with pack as zf:
                    ptr=json.loads(member(zf,run,'progress.json'))
                    values=raw_arrays(zf,run,ptr['file'])
                    meta=json.loads(values['metadata'].item());z,dd=values['x'],values['d']
                    check(ptr['file']=='states/'+ptr['state_sha256']+'.npz' and ptr['state_sha256']==reg2['endpoint_sha256']
                          and ptr['state_sha256']==run['outputs'][ptr['file']]['sha256']
                          and run['script_sha256']==digest(__file__) and meta['model_contract']==contract
                          and meta['origin']==reg and raw(z)==meta['x_sha256'] and np.array_equal(dd,d)
                          and raw(dd)==meta['d_sha256'] and meta['rule']=='g5t4096','Wrong subsequent source point')
                actual=ctrl.read(high,z,dd);rec['continuation']=reg2
            keep(z,dd,actual[2]);events=[];start=time.monotonic();current=None
            # Secant to the last two real equilibria, using their original 2048 projected forces.
            # The model and fixed pad controls are unchanged. No adjacent stationarity is inferred.
            if not a.continuation:
                chord=x-local['previous_x']
                y=local['projected_total']-local['g2048_on_previous'];den=float(y@y)
                if den>0 and np.isfinite(den):
                    t=-float(first[1]@y)/den
                    candidates=[.5*t,t] if np.isfinite(t) and abs(t)<=1. else []
                    for fraction in candidates:
                        tx=x+fraction*chord;trial=ctrl.read(high,tx,d)
                        event=dict(stage='historical_secant',fraction_of_actual_1024_to_2048=fraction,
                                   G5_4096=trial[2],actual_energy_change_Nmm=trial[0]-first[0])
                        events.append(event)
                        if ctrl.allowed(trial[2]) and trial[0]<=first[0]:
                            other=ctrl.read(coarse,tx,d);event['G5_2048']=other[2]
                            if ctrl.allowed(other[2]):
                                z,dd,current=tx,d,trial;keep(z,dd,current[2]);break
            if current is None:
                z,dd,current=relax(ctrl,high,coarse,z,dd,actual,keep,guard,events)
                # The half-step is a distinct actual field. Accept it only if both separately
                # integrated rules pass stationarity and the true fine potential descends.
                if ctrl.allowed(current[2]) and not ctrl.allowed(ctrl.read(coarse,z,dd)[2]):
                    alt_dir=a.out/'fine_only_candidate';alt_dir.mkdir(exist_ok=True)
                    alt_ptr=snapshot(alt_dir,z,dd,reg,contract,high.name,current[2])
                    rec['separate_fine_only_candidate']=dict(file='fine_only_candidate/'+alt_ptr['file'],observed=current[2],
                                                            state_sha256=alt_ptr['state_sha256'])
                    tz=x+.5*(z-x);test=ctrl.read(high,tz,d);other=ctrl.read(coarse,tz,d)
                    events.append(dict(stage='two_rule_measured_midpoint',fine=test[2],coarse=other[2],
                                       actual_energy_change_Nmm=test[0]-first[0]))
                    if ctrl.allowed(test[2]) and ctrl.allowed(other[2]) and test[0]<=first[0]:
                        z,dd,current=tz,d,test
            save(a.out/'angular_iterations.json',events)
            final=current[2];rec['final']=final;rec['relaxation_seconds']=time.monotonic()-start
            ptr=keep(z,dd,final)
            rec['endpoint']=ptr['file']
            if not ctrl.allowed(final) or final['total_potential_J']>first[2]['total_potential_J']+2.e-11:
                rec['stage']='unresolved 4096 equilibrium';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,dd,p.penalty);gs=high(z)[1];g=W.T@(gs+gc)
            check(np.isclose(max(abs(g)),final['projected_inf'],rtol=2.e-7,atol=2.e-9),'Wrong complete gradient')
            rec['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,
                        contact_travel_gradient=gd,projected_total=g))
            rec['stationary_2048_to_4096']=compare_values(oldobs,final)
            ex.iso.evaluate(z,theta,stats);rec['hand']=stats['fingers']
            rec['hand_adjacent']=difference(finger_quantities({'fingers':prior['hand']},oldobs['drive_torque_Nm']*1000,
                                   oldobs['contact_J']*1000),finger_quantities(stats,mo,ec))
            rec['independent']={}
            former=ctrl.read(coarse,z,dd)[2]
            rec['independent']['g5t2048']=dict(observed=former,stationary=ctrl.allowed(former),physics=compare_values(former,final))
            axes=[] if ctrl.allowed(former) else [(5,8192,32)]
            for order,nt,cap in axes:
                other=rule(order,nt,cap,0.)
                try:
                    _,other_g,reading=ctrl.read(other,z,dd)
                    axis=dict(observed=reading,stationary=ctrl.allowed(reading),physics=compare_values(final,reading))
                    if not axis['stationary']:
                        axis['arrays']=preserve_arrays(a.out,{other.name+'_shell_gradient':other(z)[1],other.name+'_projected_total':other_g})
                    rec['independent'][other.name]=axis
                finally:other.stream.close()
            rec['previous_radial_source_observation']=prior['previous_radial_source_observation']
            rec['current_radial_scope']='The radial read was on the historical 1024 parent. No radial claim is transferred to this field.'
            fields=[('loaded',16,{'fingers':stats['fingers']},z,dd)]
            if raw(z)==raw(x):
                rec['face_grid']=prior['face_grid'];rec['peak_coordinates']=prior['peak_coordinates']
                rec['face_adjacent']=difference({k:v['fine'] for k,v in prior['face_adjacent'].items()},
                                               {k:v['fine'] for k,v in prior['face_adjacent'].items()})
                rec['peak_locations']=prior['peak_locations'];rec['equator']=prior['equator']
                rec['face_read_source']=reg['summary_sha256']
            else:
                common=read_level(shell,fields,96,512)[0]
                rec['face_grid']=[96,512];rec['peak_coordinates']=common['extrema']
                rec['face_adjacent']=difference({k:v['fine'] for k,v in prior['face_adjacent'].items()},envelope(common))
                rec['peak_locations']=read_locations(shell,z,rec['peak_coordinates'],stats['fingers'],raw(z))
                rec['equator']=ring_measure(shell,z,theta)
                rec['face_read_source']='One common 96 by 512 read on the new field. The independent peak-grid comparison belongs to the signed previous field.'
            rec['stage']='stationary 4096 field';flush()
            from contact_held_exterior_local_indentation_4f20805d import read_indentation
            try:
                indent=read_indentation(cp,z,theta,dd,p.penalty,stats)
                save(a.out/'actual_contact_indentation.json',indent)
                rec['local_indentation_sha256']=digest(a.out/'actual_contact_indentation.json')
            except (ValueError,ArithmeticError) as e:
                rec['local_indentation_unavailable']=str(e)[:400]
            flush()
            further=rec['independent'].get('g5t8192')
            if further is not None and not further['stationary']:
                rec['stage']='4096 stationary; independent angular source residual unresolved'
                rec['current_spectrum_scope']='The historical 4149 spectrum belongs to the signed 1024 field. Neither later state inherits it. The 4096 point is only a numerical continuation seed.'
                flush()
                return 0
            start=time.monotonic();spec,cal=ctrl.spectrum(high,z,dd,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==4149,'Incomplete current higher-rule spectrum')
            save(a.out/'angular_spectrum.json',dict(spectrum=spec,calibration=cal))
            rec['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            rec['spectrum_sha256']=digest(a.out/'angular_spectrum.json');rec['spectrum_seconds']=time.monotonic()-start
            rec['stage']='complete';flush();return 0
        finally:high.stream.close();coarse.stream.close()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--tile-rings',type=int,default=4);ap.add_argument('--kernel-cache-mib',type=float,default=6500.)
    ap.add_argument('--continuation',type=Path);ap.add_argument('--continuation-sha256')
    a=ap.parse_args()
    if bool(a.continuation)!=bool(a.continuation_sha256):ap.error('Incomplete subsequent checkpoint')
    try:return run(a)
    except Exception as e:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(error=type(e).__name__,message=str(e),trace=traceback.format_exc()[-6000:]));raise


if __name__=='__main__':raise SystemExit(main())
