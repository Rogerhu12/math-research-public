"""Check and, when required, equilibrate compact displacements at the actual pressure peaks of the measured 80-degree shell."""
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

def saved_checkpoint(a,origin):
    if not a.resume_plan:return None
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    reg=json.loads(a.resume_plan.read_bytes())
    run,pack=branch_archive(reg,a.grid_dir/'partial')
    with pack as z:
        reference=json.loads(member(z,run,'local_reference.json'))
        state=raw_arrays(z,run,reg['endpoint'])
        meta=json.loads(state['metadata'].item());x,d=state['x'],state['d']
        check(reference['source']==origin and reference['producer_sha256']==run['script_sha256']==digest(__file__)
              and meta['origin']==origin and meta['x_sha256']==raw(x) and meta['d_sha256']==raw(d)
              and x.shape==(4155,) and np.array_equal(d,np.zeros(2))
              and run['outputs'][reg['endpoint']]['sha256']==reg['endpoint_sha256'],
              'Different registered footprint checkpoint')
        matrices={}
        for k,shape in [('local_W',(36,36)),('source_local_H0',(36,36)),('coupling',(4113,36))]:
            rec=reference['arrays'][k];value=raw_arrays(z,run,rec['path'])['values']
            check(value.shape==shape and raw(value)==rec['raw_sha256'] and
                  run['outputs'][rec['path']]['sha256']==rec['npz_sha256'],'Changed local reference '+k)
            matrices[k]=value
        return x,d,meta['model_contract'],matrices,reference['common_native_metric']


def run(a):
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Changed source plan')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for name,expected in plan['implementation'].items():
        check(digest(BASE/'scripts'/name)==expected,'Different measured implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    folder=a.grid_dir/'signed'
    native,_,_,identity=native_archive(plan['original'],folder)
    signed=endpoint(q,native,identity,folder);data=signed['physics'];old=signed['final'];fr=signed['frame']
    check(signed['control']==q['registered_control'] and signed['signed_read']['grid']==[96,512] and
          len(signed['x'])==4119 and fr['W'].shape==(4119,4113) and
          q['index']==16 and q['theta_deg']==80. and q['direction']=='increasing' and
          signed['original_spectrum']['classification']=='resolved_positive','Different physical 80-degree source')
    p=argparse.Namespace(**data['parameters'])
    check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.gtol)==(.6,'fixed','free',16,128,12,8,2.e-5),'Different original model')
    p.contact_radial,p.contact_angular,p.penalty=96,3072,256.;theta=np.deg2rad(q['theta_deg'])
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Different source manifest')
    config=json.loads(manifest.read_bytes());check(config['source_fields_sha256']==data['geometry'],'Different reference material')
    for name,want in data['geometry'].items():check(digest(a.cache/name)==want,'Different signed geometry')
    until=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>until:raise TimeoutError('Material-footprint budget reached; last field retained')
    out=dict(schema='q151-held-H060-80-K24-M28-local-pressure-trials-v1',stage='signed 80-degree equilibrium',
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
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_material_equator_4f20805d import ring_measure
        check(loaded_sources(frozen,data['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)['actual_files_match_signed'],
              'Loaded source differs from six signed original modules')
        geom=Q151Geometry.from_cache(a.cache);original=FreeShell(a.cache,p.nr,p.nt,24,28,p.h,grid_dir=a.grid_dir)
        original._geom=geom;original._reference=fr['H0'];x0,d=signed['x'],signed['d'];W0=fr['W'];A0=fr['A']
        anchors=plan['pressure_peaks']
        old_hand=signed['signed_read']['physical_fingers']
        for item,old_f in zip(anchors,old_hand['fingers']):
            check(item['pressure_peak_material']==old_f['peak_material'] and
                  item['area_mm2']==old_f['active_area_mm2'],'Measured pressure location/area differs')
        foot=Footprints.from_pressure(original,anchors,plan['radius_factors'])
        out['compact_shapes']=foot.patches
        out['parent_peak_coverage']={}
        for name,hit in plan['measured_peak_locations'].items():
            u=float(hit['u_rad'])
            vals=foot.scalar_jets(hit['chart'],np.array([hit['q']]),np.array([u]),hit['side'])
            envelopes=vals[0,0,::6]
            out['parent_peak_coverage'][name]=dict(material=[hit['chart'],hit['side'],hit['q'],u],
                         current_midsurface_chord_to_pressure_peak_mm=hit.get('current_midsurface_chord_to_pressure_peak_mm'),
                         compact_position_envelope_at_peak=envelopes.tolist(),inside_any_support=bool(np.any(envelopes>0)))

        shell=augmented_shell(original,foot);basecp=Contact(original,96,3072,10.)
        cbase=basecp.value(x0,theta,d,p.penalty)
        check(np.allclose(cbase[1],fr['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.isclose(cbase[0]/1000,old['contact_J'],rtol=2.e-7,atol=2.e-11),'Original pad work differs')
        cg,tag=contact_terms(basecp,x0,theta,d,p,foot)
        cp=augmented_contact(basecp,shell,foot);x=np.r_[x0,np.zeros(foot.size)]
        ce,gc,gd,mo,stats=cp.value(x,theta,d,p.penalty)
        check(np.isclose(ce,cbase[0],rtol=2.e-12,atol=1.e-12) and np.allclose(gd,cbase[2],rtol=2.e-10,atol=2.e-10)
              and np.allclose(gc[:len(x0)],fr['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gc[len(x0):],cg,rtol=2.e-9,atol=2.e-10),'Independent compact and original contact work differ')
        out['contact_virtual_work']=tag
        direction=np.random.default_rng(15180).normal(size=foot.size);direction/=np.linalg.norm(direction)
        gradient={};gram={};maps={};checks={}
        for label,order,nt,cap in [('g5t512',5,512,32),('g3t512',3,512,16),('g5t1024',5,1024,32)]:
            guard();r=RadialRule(geom,order,nt,cap)
            gradient[label],gram[label],maps[label],checks[label]=shell_terms(original,x0,foot,r,nt,direction)
        primary='g5t512'
        added,coupling,metric=native_metric(original,foot,fr['H0'],W0,gram[primary],maps[primary])
        checkpoint=saved_checkpoint(a,q)
        if checkpoint is not None:
            prior=checkpoint[3]
            gram_error=np.linalg.norm(prior['source_local_H0']-gram[primary])/np.linalg.norm(gram[primary])
            change=np.linalg.solve(added,prior['local_W'])
            metric_error=float(np.max(abs(change.T@change-np.eye(foot.size))))
            lift_error=float(np.linalg.norm(coupling@change-prior['coupling'])/max(1.,np.linalg.norm(prior['coupling'])))
            check(gram_error<2.e-10 and max(metric_error,lift_error)<1.e-7 and
                  checkpoint[4]==metric['joint_native_metric_resolved'],'Changed natural normalization or old-local projection')
            added,coupling=prior['local_W'],prior['coupling']
            out['resume_reference']=dict(natural_matrix_relative=gram_error,natural_metric_max_abs=metric_error,lift_error=lift_error)
        out['natural_reference']=metric
        local_refs=preserve_arrays(a.out,dict(local_W=added,source_local_H0=gram[primary],coupling=coupling))
        save(a.out/'local_reference.json',dict(source=q,producer_sha256=digest(__file__),arrays=local_refs,
             common_native_metric=metric['joint_native_metric_resolved'],scope=metric['reference']))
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
        ctrlid=dict(parent_x=raw(x0),K=24,M=28,local_basis=foot.patches,h=.6,theta=80.,contact=[96,3072,256.],
                    A_sha256=raw(A),old_W_sha256=raw(W0),local_W_sha256=raw(added),local_coupling_sha256=raw(coupling),natural_metric=metric['reference'],source='g5t512',
                    implementation=plan['implementation'])
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(ctrlid,sort_keys=True).encode()).hexdigest())
        ctrl.refine_contact_switch=True
        log=[]
        def record(e):
            log.append(e);save(a.out/'local_material_operator_log.json',dict(events=log))
        def rule(order,nt,cap,fraction):
            stream=FootprintStream(original,foot,added,W0,coupling,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                   a.grid_dir,a.kernel_cache_mib*fraction,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,.66);predict=rule(3,256,16,.34)
        def keep(z,dd,obs):
            ptr=snapshot(a.out,z,dd,q,ctrlid,obs['source_rule'],obs);out['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush()
            return ptr
        try:
            details={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(x,1000*old['shell_J'],np.r_[fr['shell_gradient'],gradient[primary]],details)
            start=ctrl.read(high,x,d);out['initial']=start[2]
            check(high.traversals==0 and np.allclose(start[1][:4113],fr['projected_total'],rtol=2.e-7,atol=2.e-9)
                  and np.allclose(start[1][4113:],added.T@(gradient[primary]+cg)-coupling.T@fr['projected_total'],rtol=2.e-8,atol=2.e-9),
                  'The old gradient or new virtual works changed on joining the fields')
            out['initial_equator']=ring_measure(original,x0,theta)
            out['bulk_inclusion']=dict(physical_old=len(x0),allowed_old=4113,added=foot.size,allowed_total=W.shape[1],
                                         new_upper_nonzero_entries=int(np.count_nonzero(A[:,len(x0):])),old_gradient_inf=float(max(abs(start[1][:4113]))),new_gradient_inf=float(max(abs(start[1][4113:]))))
            flush()
            if checkpoint is None:z,dd,actual=x,d,start
            else:
                z,dd,saved_contract,_=checkpoint
                check(saved_contract==ctrlid,'Retained field belongs to another control, basis or source')
                actual=ctrl.read(high,z,dd)
            z,dd,trace=candidate(ctrl,predict,high,z,dd,keep,guard,initial_fine=actual)
            final=trace['final_fine']
            if final['total_potential_J']>old['total_potential_J']+2.e-11:
                events=[];z,dd,ev=relax(ctrl,high,predict,x,d,start,keep,guard,events);final=ev[2]
            save(a.out/'relaxation.json',trace);last=keep(z,dd,final);out['final']=final
            if not ctrl.allowed(final) or final['total_potential_J']>old['total_potential_J']+2.e-11:
                out['stage']='unresolved augmented source equilibrium';flush();return 2
            fine_gradient=ctrl.read(high,z,dd)[1]
            out['terminal_gradients']=dict(old_4113_inf=float(max(abs(fine_gradient[:4113]))),
                     additional_36_inf=float(max(abs(fine_gradient[4113:]))),complete_inf=float(max(abs(fine_gradient))),
                     common_native_reference=metric['joint_native_metric_resolved'])
            out['old_to_augmented']=compare_values(old,final)
            ef,gcf,gdf,mf,sf=cp.value(z,theta,dd,p.penalty)
            ex.iso.evaluate(x,theta,stats);ex.iso.evaluate(z,theta,sf);out['fingers']=sf['fingers']
            out['hand_adjacent']=difference(finger_quantities(stats,mo,ce),finger_quantities(sf,mf,ef))
            out['endpoint']=last['file'];out['state_arrays']=preserve_arrays(a.out,dict(shell_gradient=high(z)[1],contact_gradient=gcf,contact_travel_gradient=gdf,projected_total=W.T@(high(z)[1]+gcf)))
            out['source_axes']={}
            for label,order,nt,cap in [('g3t512',3,512,16),('g5t1024',5,1024,32)]:
                other=rule(order,nt,cap,0.)
                try:
                    obs=ctrl.read(other,z,dd)[2];out['source_axes'][label]=dict(projected_inf=obs['projected_inf'],
                                     stationary=ctrl.allowed(obs),physics=compare_values(obs,final))
                finally:other.stream.close()
            fields=[('loaded',16,{'fingers':sf['fingers']},z,dd)]
            if raw(z[:len(x0)])==raw(x0) and np.count_nonzero(z[len(x0):])==0:
                read=signed['signed_read'];out['peak_coordinates']=read['peak_coordinates'];out['face_sampling']=read['face_sampling'];peaks=read['fine_envelope']
            else:
                levels={(r,t):read_level(shell,fields,r,t)[0] for r,t in ((48,512),(96,256),(96,512))}
                peaks=envelope(levels[96,512]);out['peak_coordinates']=levels[96,512]['extrema']
                out['face_sampling']=dict(radial=compare_envelopes(levels[48,512],levels[96,512]),
                                         angular=compare_envelopes(levels[96,256],levels[96,512]))
            out['current_peak_locations']=read_locations(shell,z,out['peak_coordinates'],sf['fingers'],raw(z))
            out['face_adjacent']=difference(signed['signed_read']['fine_envelope'],peaks)
            out['finer_equator']=ring_measure(shell,z,theta);out['stage']='stationary enlarged field';flush()
            spec,cal=ctrl.spectrum(high,z,dd,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==4149,'Incomplete augmented loaded spectrum')
            save(a.out/'local_loaded_spectrum.json',dict(spectrum=spec,calibration=cal))
            out['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            out['common_native_reference_classification']=(spec['classification'] if metric['joint_native_metric_resolved']
                      else 'unresolved in the original common native metric; the measured spectrum is reported in the stated block coordinate metric')
            out['spectrum_sha256']=digest(a.out/'local_loaded_spectrum.json')
            out['stage']='complete';flush();return 0
        finally:high.stream.close();predict.stream.close()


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
