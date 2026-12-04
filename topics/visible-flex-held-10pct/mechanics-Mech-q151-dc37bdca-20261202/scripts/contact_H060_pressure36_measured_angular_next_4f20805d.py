"""Continue only the angular shell integration of the actual 1024-angle 4149-direction pressure-region state."""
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
    from contact_H060_80_footprint_fine_source_4f20805d import restore_parent
    rr,zp=archive(reg,folder)
    with zp as z:
        s=json.loads(member(z,rr,'footprint_angular_summary.json'))
        sp=json.loads(member(z,rr,'angular_spectrum.json'))['spectrum']
        ptr=json.loads(member(z,rr,'progress.json'))
        fields=raw_arrays(z,rr,reg['state_file'])
        x,d=fields['x'],fields['d'];md=json.loads(fields['metadata'].item())
        check(rr['script_sha256']==s['producer_sha256']==reg['producer_sha256'] and
              rr['outputs']['footprint_angular_summary.json']['sha256']==reg['summary_sha256'] and
              rr['outputs']['angular_spectrum.json']['sha256']==s['spectrum_sha256']==reg['spectrum_sha256'] and
              rr['outputs']['progress.json']['sha256']==reg['progress_sha256'],'Different signed 1024 field')
        origin=s['parent']
        check(s['stage']=='complete' and s['source_rule']==md['rule']==ptr['rule']=='g5t1024' and
              s['endpoint']==ptr['file']==reg['state_file'] and s['source_rule']==s['final']['source_rule'] and
              rr['outputs'][reg['state_file']]['sha256']==ptr['state_sha256']==reg['state_sha256'] and
              raw(x)==md['x_sha256']==reg['x_sha256']==ptr['x_sha256'] and
              raw(d)==md['d_sha256']==reg['d_sha256']==ptr['d_sha256'] and
              x.shape==(4155,) and np.array_equal(d,np.zeros(2)) and s['stage']=='complete' and
              origin==md['origin']==ptr['origin'] and md['observed']==ptr['observed']==s['final'] and
              md['model_contract']==ptr['model_contract'] and s['plan_sha256']==reg['producer_plan_sha256'],
              'Different pressure36, actual 1024 endpoint or actuator')
        check(sp['dimension']==len(sp['sorted_eigenvalues'])==4149 and
              all(sp[k]==v for k,v in s['spectrum_head'].items()) and s['spectrum_head']==reg['spectrum'] and
              np.all(np.diff(sp['sorted_eigenvalues'])>=0) and sp['sorted_eigenvalues'][0]==sp['active_side_lowest'],
              'Different complete original 4149-direction spectrum')
        fine=s['independent']['g5t2048']
        check(fine['stationary']==False and fine['observed']['x_sha256']==raw(x) and fine['observed']['d_sha256']==raw(d)
              and fine['observed']['projected_inf']==reg['measured_2048_inf'] and
              s['independent']['g3t1024']['stationary'] and s['final']['proper_pose'] and
              s['final']['projected_inf']<=2.e-5,'Wrong independent source gradient or physical branch')
        def array(info,shape):
            value=raw_arrays(z,rr,info['path'])['values']
            check(tuple(info['shape'])==value.shape==shape and raw(value)==info['raw_sha256']
                  and rr['outputs'][info['path']]['sha256']==info['npz_sha256'],'Changed actual angular derivative')
            return value
        grad={k:array(s['terminal_arrays'][k],v) for k,v in [('shell_gradient',(4155,)),('contact_gradient',(4155,)),
                            ('contact_travel_gradient',(2,)),('projected_total',(4149,))]}
        for name,shape in [('shell_gradient',(4155,)),('projected_total',(4149,))]:
            key='g5t2048_'+name
            check(fine['arrays'][key]==reg['registered_fine_arrays'][key],'Unregistered finer source array')
            grad[key]=array(fine['arrays'][key],shape)
    _,_,base,frame,contract=restore_parent(origin,folder)
    check(md['model_contract']['previous']==contract and
          md['model_contract']['source_parent_state']==origin['state_sha256'] and
          s['original_512']['x_sha256']==base['final']['x_sha256'],'Wrong previous pressure-space branch')
    frame.update(grad)
    return x,d,s,frame,contract,base,md['model_contract']


def run(a):
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different angular correction plan')
    req=json.loads(a.plan.read_bytes());reg=req['anchor']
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
    native,_,_,ident=native_archive(plan['original'],folder)
    old=endpoint(q,native,ident,folder);fr=old['frame'];data=old['physics']
    check(q==base['source'] and old_contract['parent_x']==raw(old['x']) and fr['W'].shape==(4119,4113)
          and q['index']==16 and q['theta_deg']==80. and q['direction']=='increasing'
          and old['control']==q['registered_control'] and old_contract['contact']==[96,3072,256.]
          and old_contract['source']=='g5t512' and parent_contract['source']=='g5t1024' and old_contract['implementation']==plan['implementation'],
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
    rec=dict(schema='q151-h060-local-pressure-same-space-angular-source-correction-v1',stage='registered 1024 field',
             producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,parent=reg,original_1024=prior['final'],
             source_rule='g5t2048',local_metric=prior['local_metric'],old_spectrum=prior['spectrum_head'],
             integration_changes=['angular shell quadrature 1024 to 2048'],new_displacement_columns=0)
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
        contract=dict(previous=parent_contract,source='g5t2048',source_parent_state=reg['state_sha256'],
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
        high=rule(5,2048,32,.70);coarse=rule(5,1024,32,.30)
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
                  'Changed physical 1024 endpoint or pad forces')
            full=prior['independent']['g5t2048']['observed']
            fdet={k:full[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(x,1000*full['shell_J'],local['g5t2048_shell_gradient'],fdet)
            first=ctrl.read(high,x,d)
            measured=full['projected_inf']
            check(np.isclose(first[2]['projected_inf'],measured,rtol=2.e-6,atol=2.e-8) and measured>p.gtol and
                  high.traversals==0 and np.allclose(first[1],local['g5t2048_projected_total'],rtol=2.e-7,atol=2.e-9),
                  'The signed whole 2048 gradient did not replay')
            rec['first_2048_on_signed_1024']=first[2]
            rec['signed_shell_traversals_at_start']={'g5t1024':coarse.traversals,'g5t2048':high.traversals}
            z,dd,actual=x,d,first
            if a.continuation:
                from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
                check(digest(a.continuation)==a.continuation_sha256,'Different later 2048 checkpoint registration')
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
                          and raw(dd)==meta['d_sha256'] and meta['rule']=='g5t2048','Wrong subsequent source point')
                actual=ctrl.read(high,z,dd);rec['continuation']=reg2
            keep(z,dd,actual[2]);events=[];start=time.monotonic()
            # The 1024 tangent supplies trial directions; every accepted energy and gradient uses 2048.
            z,dd,current=relax(ctrl,high,coarse,z,dd,actual,keep,guard,events)
            save(a.out/'angular_iterations.json',events)
            final=current[2];rec['final']=final;rec['relaxation_seconds']=time.monotonic()-start
            ptr=keep(z,dd,final)
            rec['endpoint']=ptr['file']
            if not ctrl.allowed(final) or final['total_potential_J']>first[2]['total_potential_J']+2.e-11:
                rec['stage']='unresolved 2048 equilibrium';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,dd,p.penalty);gs=high(z)[1];g=W.T@(gs+gc)
            check(np.isclose(max(abs(g)),final['projected_inf'],rtol=2.e-7,atol=2.e-9),'Wrong complete gradient')
            rec['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,
                        contact_travel_gradient=gd,projected_total=g))
            rec['stationary_1024_to_2048']=compare_values(oldobs,final)
            ex.iso.evaluate(z,theta,stats);rec['hand']=stats['fingers']
            rec['hand_adjacent']=difference(finger_quantities({'fingers':prior['hand']},oldobs['drive_torque_Nm']*1000,
                                   oldobs['contact_J']*1000),finger_quantities(stats,mo,ec))
            rec['independent']={}
            former=ctrl.read(coarse,z,dd)[2]
            rec['independent']['g5t1024']=dict(observed=former,stationary=ctrl.allowed(former),physics=compare_values(former,final))
            axes=[] if ctrl.allowed(former) else [(5,4096,32)]
            for order,nt,cap in axes:
                other=rule(order,nt,cap,0.)
                try:
                    _,other_g,reading=ctrl.read(other,z,dd)
                    axis=dict(observed=reading,stationary=ctrl.allowed(reading),physics=compare_values(final,reading))
                    if not axis['stationary']:
                        axis['arrays']=preserve_arrays(a.out,{other.name+'_shell_gradient':other(z)[1],other.name+'_projected_total':other_g})
                    rec['independent'][other.name]=axis
                finally:other.stream.close()
            rec['previous_radial_source_observation']=dict(owner=reg['x_sha256'],rule='g3t1024',
                native_parent=prior['independent']['g3t1024']['observed']['projected_inf'],
                scope='Previously stationary on the 1024 parent. No new radial correction was requested.')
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
            rec['stage']='stationary 2048 field';flush()
            from contact_held_exterior_local_indentation_4f20805d import read_indentation
            try:
                indent=read_indentation(cp,z,theta,dd,p.penalty,stats)
                save(a.out/'actual_contact_indentation.json',indent)
                rec['local_indentation_sha256']=digest(a.out/'actual_contact_indentation.json')
            except (ValueError,ArithmeticError) as e:
                rec['local_indentation_unavailable']=str(e)[:400]
            flush()
            further=rec['independent'].get('g5t4096')
            if further is not None and not further['stationary']:
                rec['stage']='2048 stationary; independent angular source residual unresolved'
                rec['current_spectrum_scope']='The original 4149 spectrum belongs to the signed 1024 field. The 2048 point is only a numerical continuation seed.'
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
