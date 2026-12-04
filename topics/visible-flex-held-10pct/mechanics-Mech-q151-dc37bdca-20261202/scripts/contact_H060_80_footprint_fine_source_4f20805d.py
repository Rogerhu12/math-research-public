"""Continue only the angular shell integration of the signed 4149-direction 80-degree pressure-region state."""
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


def restore_parent(reg,folder):
    run,pack=archive(reg,folder)
    with pack as z:
        s=json.loads(member(z,run,'footprint_summary.json'))
        sp=json.loads(member(z,run,'local_loaded_spectrum.json'))['spectrum']
        rr=json.loads(member(z,run,'local_reference.json'))
        ptr=json.loads(member(z,run,'progress.json'))
        a=raw_arrays(z,run,reg['state_file']);x,d=a['x'],a['d'];md=json.loads(a['metadata'].item())
        check(run['script_sha256']==s['producer_sha256']==rr['producer_sha256']==reg['producer_sha256'] and
              run['outputs']['footprint_summary.json']['sha256']==reg['summary_sha256'] and
              run['outputs']['progress.json']['sha256']==reg['progress_sha256'] and
              run['outputs']['local_reference.json']['sha256']==reg['local_reference_sha256'] and
              run['outputs']['local_loaded_spectrum.json']['sha256']==s['spectrum_sha256']==reg['spectrum_sha256'] and
              run['outputs']['local_loaded_spectrum.json']['bytes']==reg['spectrum_bytes'],'Unexpected actual source registration')
        check(s['stage']=='complete' and s['plan_sha256']==reg['parent_plan_sha256'] and
              rr['source']==s['source']==ptr['origin']==md['origin'] and rr['common_native_metric'] and
              s['natural_reference']['joint_native_metric_resolved'] and
              md['model_contract']==ptr['model_contract'] and md['observed']==ptr['observed']==s['final'] and
              md['rule']==ptr['rule']=='g5t512' and s['endpoint']==ptr['file']==reg['state_file'] and
              ptr['state_sha256']==reg['state_sha256']==run['outputs'][reg['state_file']]['sha256'] and
              raw(x)==md['x_sha256']==reg['x_sha256'] and raw(d)==md['d_sha256']==reg['d_sha256']
              and x.shape==(4155,) and d.shape==(2,) and np.array_equal(d,np.zeros(2)),
              'Different 36-direction material state, native metric or zero finger travel')
        eig=np.asarray(sp['sorted_eigenvalues'])
        check(s['spectrum_head']==reg['spectrum'] and all(sp[k]==v for k,v in reg['spectrum'].items()) and
              len(eig)==sp['dimension']==4149 and np.all(np.diff(eig)>=0) and eig[0]==sp['active_side_lowest'],
              'Different measured terminal spectrum')
        def restore(info,shape):
            ar=raw_arrays(z,run,info['path'])['values']
            check(tuple(info['shape'])==ar.shape==shape and raw(ar)==info['raw_sha256'] and
                  run['outputs'][info['path']]['sha256']==info['npz_sha256'],'Different original footprint array')
            return ar
        frame={k:restore(rr['arrays'][k],v) for k,v in [('local_W',(36,36)),('coupling',(4113,36)),('source_local_H0',(36,36))]}
        for k,v in [('shell_gradient',(4155,)),('contact_gradient',(4155,)),('contact_travel_gradient',(2,)),('projected_total',(4149,))]:
            frame[k]=restore(s['state_arrays'][k],v)
        check(raw(frame['local_W'])==md['model_contract']['local_W_sha256'] and
              raw(frame['coupling'])==md['model_contract']['local_coupling_sha256'],
              'Native-orthogonalized local basis differs')
    return x,d,s,frame,md['model_contract']


def run(a):
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different angular correction plan')
    req=json.loads(a.plan.read_bytes());reg=req['anchor']
    op=BASE/reg['parent_plan']
    check(digest(op)==reg['parent_plan_sha256'],'Different pressure-source registration')
    plan=json.loads(op.read_bytes());q=plan['anchor']
    for name,want in plan['implementation'].items():
        check(digest(BASE/'scripts'/name)==want,'Different registered material or contact method '+name)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    folder=a.grid_dir/'signed-parents'
    x,d,prior,local,old_contract=restore_parent(reg,folder)
    native,_,_,ident=native_archive(plan['original'],folder)
    old=endpoint(q,native,ident,folder);fr=old['frame'];data=old['physics']
    check(q==prior['source'] and old_contract['parent_x']==raw(old['x']) and fr['W'].shape==(4119,4113)
          and q['index']==16 and q['theta_deg']==80. and q['direction']=='increasing'
          and old['control']==q['registered_control'] and old_contract['contact']==[96,3072,256.]
          and old_contract['source']=='g5t512' and old_contract['implementation']==plan['implementation'],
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
    rec=dict(schema='q151-h060-local-pressure-same-space-angular-source-correction-v1',stage='registered 512 field',
             producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,parent=reg,original_512=prior['final'],
             source_rule='g5t1024',local_metric=prior['natural_reference'],old_spectrum=prior['spectrum_head'],
             integration_changes=['angular shell quadrature 512 to 1024'],new_displacement_columns=0)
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
        check(foot.size==36 and foot.patches==prior['compact_shapes'],'Different compact material basis')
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
        contract=dict(previous=old_contract,source='g5t1024',source_parent_state=reg['state_sha256'],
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
        high=rule(5,1024,32,.70);coarse=rule(5,512,32,.30)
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
                  'Changed physical 512 endpoint or pad forces')
            first=ctrl.read(high,x,d)
            measured=prior['source_axes']['g5t1024']['projected_inf']
            check(np.isclose(first[2]['projected_inf'],measured,rtol=2.e-6,atol=2.e-8) and measured>p.gtol,
                  'Did not reproduce the registered angular residual')
            rec['first_1024_on_signed_512']=first[2];rec['replayed_parent_512_no_shell_traversals']=coarse.traversals
            z,dd,actual=x,d,first
            if a.continuation:
                from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
                check(digest(a.continuation)==a.continuation_sha256,'Different later 1024 checkpoint registration')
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
                          and raw(dd)==meta['d_sha256'] and meta['rule']=='g5t1024','Wrong subsequent source point')
                actual=ctrl.read(high,z,dd);rec['continuation']=reg2
            keep(z,dd,actual[2]);events=[];start=time.monotonic()
            # Mature 512 curvatures supply directions; all objectives, gradients and accepted line-search points use 1024.
            z,dd,current=relax(ctrl,high,coarse,z,dd,actual,keep,guard,events)
            save(a.out/'angular_iterations.json',events)
            final=current[2];rec['final']=final;rec['relaxation_seconds']=time.monotonic()-start
            ptr=keep(z,dd,final)
            rec['endpoint']=ptr['file']
            if not ctrl.allowed(final) or final['total_potential_J']>first[2]['total_potential_J']+2.e-11:
                rec['stage']='unresolved 1024 equilibrium';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,dd,p.penalty);gs=high(z)[1];g=W.T@(gs+gc)
            check(np.isclose(max(abs(g)),final['projected_inf'],rtol=2.e-7,atol=2.e-9),'Wrong complete gradient')
            rec['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,
                        contact_travel_gradient=gd,projected_total=g))
            rec['stationary_512_to_1024']=compare_values(oldobs,final)
            ex.iso.evaluate(z,theta,stats);rec['hand']=stats['fingers']
            rec['hand_adjacent']=difference(finger_quantities({'fingers':prior['fingers']},oldobs['drive_torque_Nm']*1000,
                                   oldobs['contact_J']*1000),finger_quantities(stats,mo,ec))
            # At the actual 1024 stationary point, first test the previous angular rule. Only an unresolved
            # same-field force there triggers the independent 2048 read. The radial read fixes nt at 1024.
            rec['independent']={}
            check512=ctrl.read(coarse,z,dd)[2]
            rec['independent']['g5t512']=dict(physics=compare_values(check512,final),observed=check512,stationary=ctrl.allowed(check512))
            axes=[(3,1024,16)]
            if not ctrl.allowed(check512):axes.append((5,2048,32))
            for order,nt,cap in axes:
                other=rule(order,nt,cap,0.)
                try:
                    _,g_other,reading=ctrl.read(other,z,dd)
                    axis=dict(physics=compare_values(reading,final),observed=reading,stationary=ctrl.allowed(reading))
                    if not axis['stationary']:
                        axis['arrays']=preserve_arrays(a.out,{other.name+'_shell_gradient':other(z)[1],
                                                             other.name+'_projected_total':g_other})
                    rec['independent'][other.name]=axis
                finally:other.stream.close()
            fields=[('loaded',16,{'fingers':stats['fingers']},z,dd)]
            levels={ij:read_level(shell,fields,*ij)[0] for ij in ((48,512),(96,256),(96,512))}
            rec['face_grid']=[96,512];rec['peak_coordinates']=levels[96,512]['extrema']
            rec['face_sampling']=dict(radial=compare_envelopes(levels[48,512],levels[96,512]),
                                      angular=compare_envelopes(levels[96,256],levels[96,512]))
            before_peaks={k:v['fine'] for k,v in prior['face_adjacent'].items()}
            rec['face_adjacent']=difference(before_peaks,envelope(levels[96,512]))
            rec['peak_locations']=read_locations(shell,z,rec['peak_coordinates'],stats['fingers'],raw(z))
            rec['equator']=ring_measure(shell,z,theta);rec['stage']='stationary 1024 field';flush()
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
