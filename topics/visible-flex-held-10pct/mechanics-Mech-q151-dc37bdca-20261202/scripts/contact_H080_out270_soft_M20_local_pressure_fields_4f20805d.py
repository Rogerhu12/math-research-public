"""Test 36 compact material displacements at the measured H.8 compliant/free M20 field, preserving both independent spring travels."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
from types import SimpleNamespace
import traceback

for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[variable]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,raw,digest,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays

def saved_checkpoint(a,owner):
    if not a.resume_plan:return {},None,None
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    reg=json.loads(a.resume_plan.read_bytes())
    run,pack=branch_archive(reg,a.grid_dir/'partial')
    rules={};reference=None;state=None
    with pack as z:
        check(run['script_sha256']==owner['worker'] and run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==owner['plan'],
              'Different footprint producer or physical case')
        def values(r,shape):
            v=raw_arrays(z,run,r['path'])['values']
            check(v.shape==shape and raw(v)==r['raw_sha256'] and run['outputs'][r['path']]['sha256']==r['npz_sha256'],
                  'Different saved footprint array')
            return v
        for name in ('g5t512','g3t512','g5t1024'):
            path='screen_'+name+'.json'
            if path not in run['outputs']:continue
            q=json.loads(member(z,run,path))
            check(q['owner']==owner and q['rule']==name and q['report']['active_tiles']>0,'Different physical virtual-work source')
            roots=q['arrays'];rules[name]=(values(roots['gradient_'+name],(36,)),values(roots['gram_'+name],(36,36)),
                                           values(roots['map_'+name],(36,36)),q['report'])
        if 'local_reference.json' in run['outputs']:
            r=json.loads(member(z,run,'local_reference.json'))
            check(r['owner']==owner and set(rules)=={'g5t512','g3t512','g5t1024'},'Different archived natural border')
            mats={k:values(r['arrays'][k],shape) for k,shape in [('local_W',(36,36)),('source_local_H0',(36,36)),('coupling',(2961,36))]}
            check(np.array_equal(mats['source_local_H0'],rules['g5t512'][1]),'Natural Gram differs from the signed primary rule')
            reference=(mats['local_W'],mats['coupling'],r['metric'])
        if 'endpoint' in reg:
            field=raw_arrays(z,run,reg['endpoint']);meta=json.loads(field['metadata'].item())
            x,d=field['x'],field['d']
            check(reference is not None and meta['origin']==owner['source'] and meta['x_sha256']==raw(x) and meta['d_sha256']==raw(d)
                  and x.shape==(3003,) and d.shape==(2,) and np.isfinite(x).all() and np.isfinite(d).all()
                  and run['outputs'][reg['endpoint']]['sha256']==reg['endpoint_sha256'],'Different actual nonlinear checkpoint')
            state=(x,d,meta['model_contract'])
        else:
            check(reg.get('reference_only') is True and rules and 'progress.json' not in run['outputs'],
                  'A known nonlinear endpoint must be selected for preservation')
    return rules,reference,state


def run(a):
    from contact_measured_finer_pad_field_4f20805d import load_field
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Changed source plan')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for name,expected in plan['implementation'].items():
        check(digest(BASE/'scripts'/name)==expected,'Different measured implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    folder=a.grid_dir/'signed'
    src,actual,root,prior,phys,x0,d,fr,_,_=load_field(plan,folder)
    old=src['final'];data=dict(geometry=root['geometry'],model=root['model'],parameters=phys)
    check(actual==q and src['face_comparison_grid']==[48,512] and src['spectrum_head']['classification']=='resolved_positive'
          and src['spectrum_head']['dimension']==2963 and fr['W'].shape==(2967,2961) and
          (q['index'],q['direction'],q['theta_deg'])==(54,'increasing',270.) and d.shape==(2,) and np.all(d>0),
          'Different compliant M20 parent or coordinates')
    p=argparse.Namespace(**phys)
    check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.gtol,p.finger_stiffness)==(.8,'compliant','free',16,128,12,8,2.e-5,1.)
          and (prior['K'],prior['M'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==(24,20,96,3072,128.),
          'Different source material or hand')
    p.contact_radial,p.contact_angular,p.penalty=96,3072,128.;theta=np.deg2rad(q['theta_deg'])
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Different source manifest')
    config=json.loads(manifest.read_bytes());check(config['source_fields_sha256']==data['geometry'],'Different reference material')
    for name,want in data['geometry'].items():check(digest(a.cache/name)==want,'Different signed geometry')
    until=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>until:raise TimeoutError('Material-footprint budget reached; last field retained')
    out=dict(schema='q151-held-H080-270-K24-M20-two-springs-local-36',stage='signed measured 270-degree equilibrium',
             source=q,plan_sha256=a.plan_sha256,producer_sha256=digest(__file__),original=old)
    def flush():save(a.out/'footprint_summary.json',out)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-held-footprint-') as tmp:
        before=[Path(k).stem for k in data['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),config);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
        from contact_footprint_reference_metric_4f20805d import native_metric
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from contact_footprint_source_tangent_4f20805d import FootprintStream
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_held_actual_fine_direction_4f20805d import correct
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_material_equator_4f20805d import ring_measure
        check(loaded_sources(frozen,data['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)['actual_files_match_signed'],
              'Loaded source differs from six signed original modules')
        geom=Q151Geometry.from_cache(a.cache);original=FreeShell(a.cache,p.nr,p.nt,24,20,p.h,grid_dir=a.grid_dir)
        original._geom=geom;original._reference=fr['H0'];W0=fr['W'];A0=fr['A']
        anchors=plan['pressure_peaks']
        old_hand=src['current_hand']
        for item,old_f in zip(anchors,old_hand['fingers']):
            check(item['pressure_peak_material']==old_f['peak_material'] and
                  item['area_mm2']==old_f['active_area_mm2'],'Measured pressure location/area differs')
        foot=Footprints.from_pressure(original,anchors,plan['radius_factors'])
        out['compact_shapes']=foot.patches
        coverage=BASE/plan['coverage_path']
        check(digest(coverage)==plan['coverage_sha256'],'Different signed M20 hotspot map')
        mapped=json.loads(coverage.read_bytes())
        for proposed,measured in zip(foot.patches,mapped['patches']):
            for k in ('radius_mm','sigma0','u0','g_sigma_sigma','g_sigma_u','g_u_u'):
                check(np.isclose(proposed[k],measured[k],rtol=2.e-12,atol=2.e-12),'Different material support '+k)
        out['prior_coverage_sha256']=plan['coverage_sha256']
        out['parent_peak_coverage']={}
        for name,hit in plan['measured_peak_locations'].items():
            u=float(hit['u_rad'])
            vals=foot.scalar_jets(hit['chart'],np.array([hit['q']]),np.array([u]),hit['side'])
            envelopes=vals[0,0,::6]
            out['parent_peak_coverage'][name]=dict(material=[hit['chart'],hit['side'],hit['q'],u],
                         current_midsurface_chord_to_pressure_peak_mm=hit.get('current_midsurface_chord_to_pressure_peak_mm'),
                         compact_position_envelope_at_peak=envelopes.tolist(),inside_any_support=bool(np.any(envelopes>0)))

        shell=augmented_shell(original,foot);basecp=Contact(original,96,3072,10.)
        from contact_inactive_native_band_4f20805d import install
        from contact_measured_outer_band_evidence_4f20805d import registered_separation
        band=plan['outer_band_documentation']
        def received(key):
            source=BASE/band[key]['path']
            check(digest(source)==band[key]['sha256'],'Different original band evidence payload')
            return json.loads(source.read_bytes())
        prior_bands=registered_separation(received('replay'),received('summary'),received('plan'))
        wanted=prior_bands['original'];observed=[raw(b.weights) for b in basecp.bands];lim=prior_bands['limit']
        check(len(observed)==25 and observed[1:]==wanted[1:],'The fine pressure quadrature differs')
        outer=None
        if observed!=wanted:
            outer=install(basecp,lim['current_native_weight_sha256'],lim['signed_native_weight_sha256'],observed,wanted,raw,
                          lambda problem:save(a.out/'outer_band_failure.json',problem))
        out['fine_pad_weights']=dict(original=wanted,current=observed,all_exact=observed==wanted)
        cbase=basecp.value(x0,theta,d,p.penalty)
        check(np.allclose(cbase[1],fr['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.isclose(cbase[0]/1000,old['contact_J'],rtol=2.e-7,atol=2.e-11),'Original pad work differs')
        cg,tag=contact_terms(basecp,x0,theta,d,p,foot)
        cp=augmented_contact(basecp,shell,foot);x=np.r_[x0,np.zeros(foot.size)]
        if outer is not None:
            # All extra columns are identically zero on every outer material row that can carry either weight.
            band0=cp.bands[0]
            check(not np.any(outer.outer[band0.extra[0].keys//len(band0.u)]),'Pressure support reached a native outer-band row')
            normal_candidates=type(band0).candidates.__get__(band0,type(band0))
            def check_outer(z,body_centers,reach,h):
                outer(z[:original.size],body_centers,reach,h)
                return normal_candidates(z,body_centers,reach,h)
            band0.candidates=check_outer
        ce,gc,gd,mo,stats=cp.value(x,theta,d,p.penalty)
        check(np.isclose(ce,cbase[0],rtol=2.e-12,atol=1.e-12) and np.allclose(gd,cbase[2],rtol=2.e-10,atol=2.e-10)
              and np.allclose(gc[:len(x0)],fr['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gd,fr['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gd+p.finger_stiffness*d,fr['projected_total'][-2:],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gc[len(x0):],cg,rtol=2.e-9,atol=2.e-10),'Independent compact and original contact work differ')
        out['contact_virtual_work']=tag
        direction=np.random.default_rng(15180).normal(size=foot.size);direction/=np.linalg.norm(direction)
        owner=dict(source=q,worker=digest(__file__),plan=a.plan_sha256,x=raw(x0),d=raw(d),
                   original_A=raw(A0),original_W=raw(W0),original_H0=raw(fr['H0']),direction=raw(direction))
        saved_rules,saved_ref,checkpoint=saved_checkpoint(a,owner)
        gradient={};gram={};maps={};checks={}
        for label,order,nt,cap in [('g5t512',5,512,32),('g3t512',3,512,16),('g5t1024',5,1024,32)]:
            guard()
            if label in saved_rules:parts=saved_rules[label]
            else:parts=shell_terms(original,x0,foot,RadialRule(geom,order,nt,cap),nt,direction)
            gradient[label],gram[label],maps[label],checks[label]=parts
            measured=preserve_arrays(a.out,{'gradient_'+label:parts[0],'gram_'+label:parts[1],'map_'+label:parts[2]})
            save(a.out/('screen_'+label+'.json'),dict(owner=owner,rule=label,arrays=measured,report=parts[3]))
        primary='g5t512'
        if saved_ref is None:
            added,coupling,metric=native_metric(original,foot,fr['H0'],W0,gram[primary],maps[primary])
        else:
            added,coupling,metric=saved_ref
        out['common_koiter_reference']=metric
        local_refs=preserve_arrays(a.out,dict(local_W=added,source_local_H0=gram[primary],coupling=coupling))
        save(a.out/'local_reference.json',dict(owner=owner,source=q,producer_sha256=digest(__file__),arrays=local_refs,
             common_native_metric=metric['joint_native_metric_resolved'],metric=metric,scope=metric['reference']))
        if saved_rules:
            registration=json.loads(a.resume_plan.read_bytes())
            out['restored_source_work']=dict(artifact=registration['artifact_id'],zip_sha256=registration['zip_sha256'],
                     rules=sorted(saved_rules),restored_natural_border=saved_ref is not None,
                     reused_nonlinear_endpoint=None if checkpoint is None else registration['endpoint_sha256'])
        out['additional_directions']={k:dict(report=checks[k],local_only_virtual_work_inf=float(max(abs(added.T@(gradient[k]+cg)))),
                     natural_gram_relative_to_primary=float(np.linalg.norm(gram[k]-gram[primary])/np.linalg.norm(gram[primary])),
                     projected_difference_inf=float(max(abs(added.T@(gradient[k]-gradient[primary]))))) for k in checks}
        # Compare directional differences against their halving change and summation noise.
        for info in checks.values():
            num=info['central_shell_action_Nmm'];reference=info['source_action_Nmm']
            err=abs(num[-1]-reference)
            check(err<=5*abs(num[0]-num[1])+1.e-6*max(1.,abs(reference)),
                  'Independent material directional work differs from the added field gradient')
        W=np.zeros((len(x),W0.shape[1]+foot.size));W[:len(x0),:W0.shape[1]]=W0;W[len(x0):,W0.shape[1]:]=added;W[:len(x0),W0.shape[1]:]=-W0@coupling
        A=np.column_stack((A0,np.zeros((6,foot.size))))
        def reuse(rows):
            check(rows.shape==A.shape and np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
                  np.count_nonzero(rows[:,len(x0):])==0,'Compact deformation changes polar mean controls')
            return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ctrlid=dict(parent_x=raw(x0),K=24,M=20,local_basis=foot.patches,h=.8,theta=270.,contact=[96,3072,128.],spring_stiffness=1.,original_travel=raw(d),
                    A_sha256=raw(A),old_W_sha256=raw(W0),local_W_sha256=raw(added),local_coupling_sha256=raw(coupling),natural_metric=metric['reference'],source='g5t512',
                    implementation=plan['implementation'])
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(ctrlid,sort_keys=True).encode()).hexdigest())
        check(ctrl.soft and ctrl.stiffness==1.,'Two independent springs are required')
        log=[]
        def record(e):
            log.append(e);save(a.out/'local_material_operator_log.json',dict(events=log))
        def rule(order,nt,cap,fraction):
            stream=FootprintStream(original,foot,added,W0,coupling,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                   a.grid_dir,a.kernel_cache_mib*fraction,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        def keep(z,dd,obs):
            ptr=snapshot(a.out,z,dd,q,ctrlid,obs['source_rule'],obs);out['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush()
            return ptr
        try:
            details={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(x,1000*old['shell_J'],np.r_[fr['shell_gradient'],gradient[primary]],details)
            start=ctrl.read(high,x,d);out['initial']=start[2]
            check(high.traversals==0 and start[1].shape==(2999,) and
                  np.allclose(start[1][:2961],fr['projected_total'][:2961],rtol=2.e-7,atol=2.e-9) and
                  np.allclose(start[1][-2:],fr['projected_total'][-2:],rtol=2.e-7,atol=2.e-9) and
                  np.allclose(start[1][2961:2997],added.T@(gradient[primary]+cg)-coupling.T@fr['projected_total'][:2961],rtol=2.e-8,atol=2.e-9),
                  'Different retained shell, added virtual work, or spring components')
            out['initial_equator']=ring_measure(original,x0,theta)
            out['bulk_inclusion']=dict(physical_old=len(x0),allowed_old_shell=2961,added=foot.size,allowed_shell=W.shape[1],
                allowed_total=len(start[1]),spring_indices=[2997,2998],original_two_finger_coordinates=d.tolist(),
                new_upper_nonzero_entries=int(np.count_nonzero(A[:,len(x0):])),
                old_gradient_inf=float(max(abs(start[1][:2961]))),new_gradient_inf=float(max(abs(start[1][2961:2997]))),
                spring_gradient=start[1][-2:].tolist())
            flush()
            if checkpoint is None:z,dd,actual=x,d,start
            else:
                z,dd,saved_contract=checkpoint
                check(saved_contract==ctrlid,'Retained field belongs to another control, basis or source')
                actual=ctrl.read(high,z,dd)
            def step(e):
                with (a.out/'fine_descent_steps.jsonl').open('a',encoding='utf-8') as f:
                    f.write(json.dumps(e,allow_nan=False,separators=(',',':'))+'\n')
            z,dd,ev=correct(ctrl,high,z,dd,actual,keep,step,guard)
            final=ev[2];last=keep(z,dd,final);out['final']=final
            if not ctrl.allowed(final) or final['total_potential_J']>old['total_potential_J']+2.e-11:
                out['stage']='unresolved augmented source equilibrium';flush();return 2
            fine_gradient=ev[1]
            out['terminal_gradients']=dict(old_shell_2961_inf=float(max(abs(fine_gradient[:2961]))),
                    added_36_inf=float(max(abs(fine_gradient[2961:2997]))),two_springs=fine_gradient[-2:].tolist(),complete_inf=float(max(abs(fine_gradient))),
                    common_native_reference=metric['joint_native_metric_resolved'])
            out['old_to_augmented']=compare_values(old,final)
            ef,gcf,gdf,mf,sf=cp.value(z,theta,dd,p.penalty)
            ex.iso.evaluate(x,theta,stats);ex.iso.evaluate(z,theta,sf);out['fingers']=sf['fingers']
            out['hand_adjacent']=difference(finger_quantities(stats,mo,ce),finger_quantities(sf,mf,ef))
            out['endpoint']=last['file'];out['state_arrays']=preserve_arrays(a.out,dict(shell_gradient=high(z)[1],contact_gradient=gcf,contact_travel_gradient=gdf,spring_gradient=p.finger_stiffness*dd,projected_total=fine_gradient))
            out['source_axes']={}
            for label,order,nt,cap in [('g3t512',3,512,16),('g5t1024',5,1024,32)]:
                other=rule(order,nt,cap,0.)
                try:
                    obs=ctrl.read(other,z,dd)[2];out['source_axes'][label]=dict(projected_inf=obs['projected_inf'],
                                     stationary=ctrl.allowed(obs),physics=compare_values(obs,final))
                finally:other.stream.close()
            fields=[('loaded',54,{'fingers':sf['fingers']},z,dd)]
            if raw(z[:len(x0)])==raw(x0) and np.count_nonzero(z[len(x0):])==0 and np.array_equal(dd,d):
                out['peak_coordinates']=src['current_peak_coordinates'];out['face_sampling']=src['face_sampling'];peaks={k:v['fine'] for k,v in src['face_adjacent'].items()}
            else:
                levels={(r,t):read_level(shell,fields,r,t)[0] for r,t in ((24,512),(48,256),(48,512))}
                peaks=envelope(levels[48,512]);out['peak_coordinates']=levels[48,512]['extrema']
                out['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                         angular=compare_envelopes(levels[48,256],levels[48,512]))
            out['current_peak_locations']=read_locations(shell,z,out['peak_coordinates'],sf['fingers'],raw(z))
            out['face_adjacent']=difference({k:v['fine'] for k,v in src['face_adjacent'].items()},peaks)
            out['matched_face_grid']=[48,512]
            from contact_held_exterior_local_indentation_4f20805d import read_indentation
            try:
                idata=read_indentation(cp,z,theta,dd,p.penalty,sf);dest=a.out/'local_exterior_indentation.json';save(dest,idata)
                out['local_exterior_indentation']=dict(path=dest.name,sha256=digest(dest),completed=True)
            except Exception as e:
                out['local_exterior_indentation']=dict(completed=False,error=type(e).__name__,message=str(e)[:350])
            if outer is not None:out['outer_band_actual']=outer.record()
            out['finer_equator']=ring_measure(shell,z,theta);out['stage']='stationary enlarged field';flush()
            spec,cal=ctrl.spectrum(high,z,dd,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==2999,'Incomplete augmented loaded spectrum')
            save(a.out/'local_loaded_spectrum.json',dict(spectrum=spec,calibration=cal))
            out['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            out['common_native_reference_classification']=(spec['classification'] if metric['joint_native_metric_resolved']
                      else 'unresolved in the original common native metric; the measured spectrum is reported in the stated block coordinate metric')
            out['spectrum_sha256']=digest(a.out/'local_loaded_spectrum.json')
            out['stage']='complete';flush();return 0
        finally:high.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out','cache'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--resume-plan',type=Path)
    a=parser.parse_args()
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure.json',dict(error=type(err).__name__,message=str(err),traceback=traceback.format_exc()[-6200:]));raise


if __name__=='__main__':raise SystemExit(main())
