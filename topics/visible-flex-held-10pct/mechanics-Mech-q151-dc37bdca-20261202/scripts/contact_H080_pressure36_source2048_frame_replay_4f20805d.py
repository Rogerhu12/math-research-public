"""Correct the actual soft H.8 pressure-footprint field on 2048 source angles with both spring travels free."""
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

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_H080_pressure36_measured_1024_4f20805d import measured
from contact_H080_pressure36_signed_factor_coordinates_4f20805d import checked_frame
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def restore(a):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different angular continuation registration')
    run,pack=branch_archive(json.loads(a.resume.read_bytes()),a.grid_dir/'resume')
    with pack as z:
        doc=json.loads(member(z,run,'angular_summary.json'))
        check(doc['plan_sha256']==a.plan_sha256 and doc['producer_sha256']==run['script_sha256']==digest(__file__),'Different physical angular continuation')
        for key in run['outputs']:
            k=Path(key)
            if k.is_absolute() or '..' in k.parts:continue
            if key in ('angular_summary.json','progress.json','initial2048.json','spectrum2048.json','indentation2048.json','retained_frame_replay.json') or (
                len(k.parts)>1 and k.parts[0] in ('states','reference_arrays','initial_work','independent_work','retained_frame') and k.suffix in ('.json','.npz')):
                f=a.out/k;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(member(z,run,key))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different H.8 source angular refinement');plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for name,sha in plan['implementation'].items():check(digest(BASE/'scripts'/name)==sha,'Different measured method '+name)
    blocked=plan['previous_attempt'];official=BASE/blocked['receipt_path']
    check(digest(official)==blocked['receipt_sha256'],'Different previous actual attempt')
    previous=json.loads(official.read_bytes());where=official.parent/'output'
    failure=where/'failure_small.json';partial=where/'angular_summary.json'
    check(previous['run_id']==blocked['run'] and previous['source_sha']==blocked['source_sha'] and previous['case']==blocked['case']
          and previous['solver_step']=='failure' and previous['script_sha256']==blocked['producer_sha256'] and
          digest(failure)==blocked['failure_sha256']==previous['outputs']['failure_small.json']['sha256'] and
          digest(partial)==blocked['summary_sha256']==previous['outputs']['angular_summary.json']['sha256'] and
          json.loads(failure.read_bytes())['message']=='Different retained physical 2997 shell columns' and
          json.loads(partial.read_bytes())['parent']==q and 'progress.json' not in previous['outputs'] and
          'initial2048.json' not in previous['outputs'],'The failed producer has unregistered accepted progress')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a)
    m=measured(q,a.grid_dir/'parents');s=m['summary'];prior=m['original_plan'];f=s['final']
    for name,sha in prior['implementation'].items():check(digest(BASE/'scripts'/name)==sha,'Different physical operator '+name)
    reg=json.loads(DEFAULT.read_bytes());mp=BASE/reg['frozen_model_manifest'];check(digest(mp)==reg['frozen_model_manifest_sha256'],'Different material registration')
    manifest=json.loads(mp.read_bytes());check(manifest['source_fields_sha256']==m['root']['geometry'],'Different material geometry')
    for k,sha in manifest['source_fields_sha256'].items():check(digest(a.cache/k)==sha,'Different material data '+k)
    stop=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('Accepted actual-field derivatives and physical checkpoints are retained')
    report=a.out/'angular_summary.json'
    out=json.loads(report.read_bytes()) if report.exists() else dict(parent=q,producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
         stage='measured 1024 field and unchanged true reference',previous_spectrum=s['spectrum_head'],old=f,old_full_gradient_replay_inf=m['full_gradient_replay_inf'])
    check(out['parent']==q and out['producer_sha256']==digest(__file__) and out['plan_sha256']==a.plan_sha256,'Wrong physical continuation')
    def flush():save(report,out)
    flush()
    with tempfile.TemporaryDirectory(prefix='soft-H080-2048-') as td:
        before=[Path(k).stem for k in m['root']['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from contact_footprint_source_tangent_4f20805d import FootprintStream
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_held_actual_fine_direction_4f20805d import correct
        from contact_held_grid_from_terminal_4f20805d import finger_quantities,difference
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_held_material_equator_4f20805d import ring_measure
        from contact_held_exterior_local_indentation_4f20805d import read_indentation
        from contact_inactive_native_band_4f20805d import install
        from contact_measured_outer_band_evidence_4f20805d import registered_separation
        from contact_two_spring_activity_probes_4f20805d import refine
        check(loaded_sources(frozen,m['root']['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],'Different physical model')
        p=argparse.Namespace(**m['phys']);p.contact_radial,p.contact_angular,p.penalty=96,3072,128.;theta=np.deg2rad(270.)
        check((p.h,p.gap,p.end,p.K,p.M,p.finger_stiffness,p.gtol)==(.8,'compliant','free',12,8,1.,2e-5),'Different shell or spring controls')
        geom=Q151Geometry.from_cache(a.cache);original=FreeShell(a.cache,16,128,24,20,.8,grid_dir=a.grid_dir);original._geom=geom
        fr=m['bulk_frame'];original._reference=fr['H0'];fpt=Footprints.from_pressure(original,prior['pressure_peaks'],prior['radius_factors'])
        signed=m['contract']['local_basis']
        check(len(signed)==len(fpt.patches)==2 and fpt.size==36,'Different number of localized directions')
        for calculated,archived in zip(fpt.patches,signed):
            check(calculated.keys()==archived.keys() and calculated['source_peak']==archived['source_peak'] and calculated['label']==archived['label'],
                  'Different measured finger or material location')
            for field in calculated.keys()-{'source_peak','label'}:
                check(np.isclose(calculated[field],archived[field],rtol=2.e-12,atol=2.e-12),'Different natural metric or pressure radius '+field)
        fpt=Footprints(signed)
        shell=augmented_shell(original,fpt);base=Contact(original,96,3072,10.);bands=prior['outer_band_documentation']
        def oldinfo(k):
            file=BASE/bands[k]['path'];check(digest(file)==bands[k]['sha256'],'Different fine-pad registration')
            return json.loads(file.read_bytes())
        sep=registered_separation(oldinfo('replay'),oldinfo('summary'),oldinfo('plan'));wanted=sep['original'];current=[raw(b.weights) for b in base.bands]
        check(current[1:]==wanted[1:] and len(current)==len(wanted)==25,'Different moving pad quadrature')
        outer=None
        if current!=wanted:
            lim=sep['limit'];outer=install(base,lim['current_native_weight_sha256'],lim['signed_native_weight_sha256'],current,wanted,raw,
                                            lambda problem:save(a.out/'outer_band_failure.json',problem))
        cp=augmented_contact(base,shell,fpt)
        if outer is not None:
            band=cp.bands[0];check(not np.any(outer.outer[band.extra[0].keys//len(band.u)]),'Footprint reached a protected outer material row')
            normal=type(band).candidates.__get__(band,type(band))
            def verify(z,centers,radius,h):
                outer(z[:original.size],centers,radius,h);return normal(z,centers,radius,h)
            band.candidates=verify
        W0=fr['W'];added,coupling=m['added'],m['coupling'];W=np.zeros((3003,2997))
        W[:2967,:2961]=W0;W[2967:,2961:]=added;W[:2967,2961:]=-W0@coupling
        A=np.column_stack((fr['A'],np.zeros((6,36))));check(raw(A)==m['contract']['A_sha256'],'Different supported pose')
        def reuse(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and not np.any(rows[:,2967:]),
                  'The material support changes a polar control');return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        replay=checked_frame(W,A,m,a.out,guard)
        out['retained_frame_replay']=dict(source_sha256=m['source_contract']['physical_W'],current_sha256=raw(W),
                matched_original=replay['matches_original_combined_bytes'],method=replay['method'],
                receipt_sha256=digest(a.out/'retained_frame_replay.json'));flush()
        contract=dict(parent=m['source_contract'],source='g5t2048',endpoint=q['endpoint_sha256'],producer=digest(__file__),physical_W=raw(W),
                      spring_indices=[2997,2998],source_plan=a.plan_sha256)
        control=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        check(control.soft and control.stiffness==1.,'Two independent spring travels are required')
        def event(e):
            with (a.out/'matrix_events.jsonl').open('a',encoding='utf-8') as o:o.write(json.dumps(e)+'\n')
        def rule(order,nt,cap,part):
            st=FootprintStream(original,fpt,added,W0,coupling,event,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                               a.grid_dir,a.kernel_cache_mib*part,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        def details(ob):return {k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
        def load_vector(folder,rec):
            file=folder/rec['path'];check(digest(file)==rec['npz_sha256'],'Changed angular material derivative')
            with np.load(file,allow_pickle=False) as z:v=z['values'].copy()
            check(raw(v)==rec['raw_sha256'] and list(v.shape)==rec['shape'],'Changed angular material coefficients');return v
        def keep(z,d,ob):
            p0=snapshot(a.out,z,d,q,contract,'g5t2048',ob);out['last_field']={k:p0[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush()
            return p0
        high=rule(5,2048,32,1.);z0,d0=m['x'],m['d']
        try:
            oldrule=ShellRule(None,'g5t1024');oldrule.bind_signed(z0,1000.*f['shell_J'],m['fields']['shell_gradient'],details(f))
            v0=control.read(oldrule,z0,d0)
            check(np.allclose(v0[1],m['fields']['projected_total'],rtol=2e-7,atol=2e-8) and abs(v0[2]['total_potential_J']-f['total_potential_J'])<2e-10,
                  'Original 2999 projected forces or shell/finger energy changed')
            ini=a.out/'initial2048.json';ir=a.out/'initial_work';ir.mkdir(exist_ok=True)
            target=m['independent_observed'];high.bind_signed(z0,1000.*target['shell_J'],m['independent_shell_gradient'],details(target))
            if ini.is_file():
                rec=json.loads(ini.read_bytes());ob=rec['observed'];check(rec['owner']==contract and ob['x_sha256']==raw(z0) and ob['d_sha256']==raw(d0),'Changed initial 2048 source field')
                high.bind_signed(z0,1000.*ob['shell_J'],load_vector(ir,rec['shell_gradient']),details(ob))
            start=control.read(high,z0,d0);ob=start[2]
            check(high.traversals==0 and raw(high(z0)[1])==q['readback_raw_sha256'] and np.isclose(ob['total_potential_J'],target['total_potential_J'],atol=2e-10,rtol=2e-8),
                  'The signed G5x2048 shell gradient or potential failed the initial zero-traversal replay')
            check(np.isclose(ob['projected_inf'],q['readback_inf'],rtol=2.e-5,atol=2.e-8) and np.allclose(ob['finger_N'],f['finger_N'],atol=2e-7,rtol=2e-7),
                  'The independently measured 2048 residual or actual two fingers did not reproduce')
            if not ini.exists():save(ini,dict(owner=contract,observed=ob,shell_gradient=preserve_arrays(ir,{'gs':high(z0)[1]})['gs']))
            out['initial']=ob;out['initial_source_traversals']=high.traversals;flush();ptr=a.out/'progress.json';z,d=z0,d0
            if ptr.exists():
                last=json.loads(ptr.read_bytes());file=a.out/last['file']
                check(digest(file)==last['state_sha256'] and last['origin']==q and last['model_contract']==contract and last['rule']=='g5t2048','Wrong previously accepted 2048 state')
                with np.load(file,allow_pickle=False) as zz:z,d=zz['x'].copy(),zz['d'].copy();md=json.loads(zz['metadata'].item())
                check(md['model_contract']==contract and md['observed']==last['observed'] and raw(z)==md['x_sha256']==last['x_sha256'] and raw(d)==md['d_sha256']==last['d_sha256'],
                      'Changed accepted 2048 physical coefficients')
            already='state_arrays' in out and out.get('endpoint_sha256')==out.get('last_field',{}).get('state_sha256')
            if already:
                term=out['final'];high.bind_signed(z,1000.*term['shell_J'],load_vector(a.out,out['state_arrays']['shell_gradient']),details(term))
            now=control.read(high,z,d)
            def step(info):
                with (a.out/'accepted_trials.jsonl').open('a',encoding='utf-8') as o:o.write(json.dumps(info,allow_nan=False)+'\n')
            if not control.allowed(now[2]):z,d,now=correct(control,high,z,d,now,keep,step,guard)
            final=now[2]
            if already:
                check(control.allowed(final) and raw(z)==out['final']['x_sha256'] and raw(d)==out['final']['d_sha256'] and
                      abs(final['projected_inf']-out['final']['projected_inf'])<2e-8,'A signed terminal field moved during replay')
                final=out['final']
            else:
                point=keep(z,d,final);out.update(endpoint=point['file'],endpoint_sha256=point['state_sha256'],final=final);flush()
            check(final['total_potential_J']<=ob['total_potential_J']+2e-11,'The 2048 correction increased the actual potential')
            if not control.allowed(final):out['stage']='2048 source equilibrium unresolved';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,d,p.penalty);ex.iso.evaluate(z,theta,stats)
            if not already:
                gs=high(z)[1];joint=np.r_[W.T@(gs+gc),gd+d];check(np.allclose(joint,now[1],atol=2e-8,rtol=2e-7),'Different complete terminal 2999 gradient')
                out['state_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,spring_gradient=d,projected_total=joint))
                out['fingers']=stats['fingers'];out['adjacent_source_equilibria']=compare_values(f,final);out['stage']='actual 2048 stationary field';flush()
            out.setdefault('independent',{})
            for order,nt,cap in ((3,2048,16),(5,4096,32)):
                name='g%dt%d'%(order,nt);bank=a.out/'independent_work'/name
                if name in out['independent']:
                    prev=out['independent'][name];check(prev['observed']['x_sha256']==raw(z) and prev['observed']['d_sha256']==raw(d),'Different independent terminal field')
                    load_vector(bank,prev['shell_gradient']);continue
                other=rule(order,nt,cap,0.)
                try:
                    alt=control.read(other,z,d);bank.mkdir(exist_ok=True,parents=True)
                    ref=preserve_arrays(bank,{'gs':other(z)[1]})['gs']
                    out['independent'][name]=dict(observed=alt[2],stationary=control.allowed(alt[2]),shell_gradient=ref,physics=compare_values(alt[2],final));flush()
                finally:other.stream.close()
            if 'face_adjacent' not in out:
                if raw(z)==raw(z0) and np.array_equal(d,d0):
                    peaks={k:v['fine'] for k,v in s['face_adjacent'].items()};coords=s['peak_coordinates'];axis=s['face_sampling']
                else:
                    inp=[('loaded',54,{'fingers':stats['fingers']},z,d)]
                    allp={k:read_level(shell,inp,*k)[0] for k in ((24,512),(48,256),(48,512))}
                    peaks=envelope(allp[(48,512)]);coords=allp[(48,512)]['extrema']
                    axis=dict(radial=compare_envelopes(allp[(24,512)],allp[(48,512)]),angular=compare_envelopes(allp[(48,256)],allp[(48,512)]))
                out.update(matched_face_grid=[48,512],peak_coordinates=coords,face_sampling=axis,
                           face_adjacent=difference({k:v['fine'] for k,v in s['face_adjacent'].items()},peaks),locations=read_locations(shell,z,coords,stats['fingers'],raw(z)),
                           equator=ring_measure(shell,z,theta));flush()
                try:
                    data=read_indentation(cp,z,theta,d,p.penalty,stats);file=a.out/'indentation2048.json';save(file,data);out['indentation_sha256']=digest(file)
                except Exception as err:out['indentation_read_error']=dict(type=type(err).__name__,message=str(err)[:350])
                flush()
            if outer is not None:out['outer_band_actual']=outer.record()
            path=a.out/'spectrum2048.json'
            if out.get('stage')=='complete' and path.is_file():
                p0=json.loads(path.read_bytes());check(p0['owner']==[raw(z),raw(d),control.operator_identity] and digest(path)==out['spectrum_sha256'],'Different retained 2048 spectrum');return 0
            spec,cal=control.spectrum(high,z,d,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==2999 and abs(spec['projected_inf']-final['projected_inf'])<2e-8,'Incomplete actual 2048 spectrum')
            further=None
            if spec['classification']=='inconclusive_active_set_switch_at_probe' and spec['original_contact_gradient_validation']['all_probed_HVPs_consistent']:
                further=refine(spec,cp,z,theta,d,p.penalty,W,p.finger_stiffness,p.hessian_step,p.gtol,guard)
            save(path,dict(owner=[raw(z),raw(d),control.operator_identity],spectrum=spec,material_calibration=cal,same_field_soft_probe_refinement=further))
            out.update(spectrum_head={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')},
                       effective_classification=further['final_classification'] if further is not None else spec['classification'],
                       spectrum_sha256=digest(path),stage='complete');flush();return 0
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','plan','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--minutes',type=float,default=270.);a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('The signed continuation and its hash are both required')
    try:sys.exit(run(a))
    except Exception as e:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(error=type(e).__name__,message=str(e),trace=traceback.format_exc()[-2400:]));raise
