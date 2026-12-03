"""Test the next allowed Cartesian Ritz order from one actual stationary K16 contact field."""
import argparse
from copy import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_F15_order20_inputs_4f20805d import load


def run(a):
    from contact_resume_4f20805d import freeze
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    plan,older,meta,x,d,starting_frame=load(a.parent_plan,a.parent_plan_sha256,a.grid_dir)
    K16=meta['model_contract'];K12=K16['parent_model_contract'];historical=json.loads(DEFAULT.read_bytes())
    manifest=BASE/historical['frozen_model_manifest']
    check(digest(manifest)==historical['frozen_model_manifest_sha256'],'Different frozen fixture manifest')
    native=json.loads(manifest.read_bytes())
    for path,h in K12['geometry'].items():
        check(digest(a.cache/path)==h,'Wrong accepted physical geometry '+path)
    for path,h in K12['implementations'].items():
        check(digest(BASE/'scripts'/path)==h,'Wrong signed source implementation '+path)
    r=dict(schema='q151-held-F15-K16-K20-adjacent-v1',stage='signed-K16',parent=plan,
           producer_sha256=digest(__file__),new_equilibria=0,updates=[],timing_seconds={},
           signed_K16_spectrum=older['spectrum_head'],original_K16_optimization_updates=older['prior_updates'],
           original_K16_recorded_phase_seconds=older['prior_phase_seconds'],original_K16_archive_member_times=older['prior_output_times'])
    def flush():
        save(a.out/'order20_result.json',r)
        sm={k:r[k] for k in ('schema','stage','parent','producer_sha256','new_equilibria','frozen_frame','space','initial',
            'final','endpoint','local_indentation','adjacent','face_adjacent','face_sampling','independent_source','spectrum_head','terminal_arrays','signed_K16_spectrum','K16_contact_probe_refinement',
            'K20_contact_probe_refinement','original_K16_optimization_updates','original_K16_recorded_phase_seconds',
            'original_K16_archive_member_times','timing_seconds','K20_predictor','K16_measured_hotspots') if k in r}
        sm['detailed_sha256']=digest(a.out/'order20_result.json');save(a.out/'order20_summary.json',sm)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('The last accepted K20 field is preserved')
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-K20-') as tmp:
        frozen,_=freeze(Path(tmp),native);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum,assemble_loaded
        from contact_source_switch_bound_4f20805d import refine
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_ritz_source_correct_4f20805d import correct,stationary,compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_F15_nested_ritz_4f20805d import audit_field,contact_inclusion,pose_inclusion,embed
        from contact_F15_nested_ritz_4f20805d import coordinate_indices as old_indices,nested_tangent as old_tangent
        from contact_F15_ritz_order_map_4f20805d import coordinate_indices,nested_tangent
        model={Path(k).name:v for k,v in K12['frozen_model'].items() if k.startswith('scripts/') and k.endswith('.py')}
        sources=loaded_sources(frozen,model,(FreeShell,Experiment,Contact,Q151Geometry),[])
        r['actual_module_sources']=sources;flush();check(sources['actual_files_match_signed'],'Wrong actual physical coefficients')
        p=argparse.Namespace(**K12['parameters']);theta=float(np.deg2rad(K12['theta_deg']))
        check((p.K,p.M,p.h,p.nr,p.nt,p.contact_radial,p.contact_angular,p.gap,p.end,p.penalty,p.gtol)==
              (12,8,.6,16,128,48,1536,'fixed','free',128.,2.e-5) and abs(theta-np.pi/6)<1.e-12
              and K12['waist_qmax_source_units']==min(L,np.ceil(.30*p.nr/L)*L/p.nr),'Different physical control')
        geo=Q151Geometry.from_cache(a.cache)
        def shell(k):
            obj=FreeShell(a.cache,p.nr,p.nt,k,p.M,p.h,grid_dir=a.grid_dir);obj._geom=geo
            return obj
        def pose(sh):
            return sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
        sh12,sh16,sh20=[shell(k) for k in (12,16,20)]
        A12,A16,A20=[pose(q) for q in (sh12,sh16,sh20)]
        W12=starting_frame['W'];H12=sh12.reference_stiffness();oldH=starting_frame['H0']
        h0diff=float(np.linalg.norm(H12-oldH)/np.linalg.norm(oldH))
        replay=W12.T@(H12-oldH)@W12
        metric=float(np.linalg.norm(replay,2)/max(1.,np.linalg.norm(W12.T@oldH@W12,2)))
        aerr=np.linalg.norm(A12-starting_frame['A'],axis=1)/np.linalg.norm(starting_frame['A'],axis=1)
        check(max(aerr)<2.e-10 and h0diff<2.e-8 and metric<2.e-4,'Original K12 reference frame differs')
        i,j=old_indices(sh12,sh16)
        W16,wrep=old_tangent(sh12,sh16,starting_frame['A'],W12,A16,i,j)
        r['frozen_frame']=dict(signed_K16_A=K16['A_sha256'],actual_K16_A=raw(A16),signed_K16_W=K16['W_sha256'],
                  actual_K16_W=raw(W16),preserved_K12_W=raw(W12),K12_H0_relative=h0diff,K12_metric_relative=metric,
                  K12_A_row_relative=aerr.tolist(),K12_to_K16_reconstruction=wrep)
        flush();check(raw(A16)==K16['A_sha256'] and raw(W16)==K16['W_sha256'],'Exact signed K16 chart could not be reconstructed')
        kept,added=coordinate_indices(sh16,sh20)
        r['field_inclusion']=audit_field(sh16,sh20,x,kept)
        W,sp=nested_tangent(sh16,sh20,A16,W16,A20,kept,added);r['space']=sp
        ex0=Experiment(sh16,None,p);ex0.W=W16;ex0.constraint_rows=A16
        ex=copy(ex0);ex.shell=sh20;ex.W=ex.Wrel=W;ex.constraint_rows=A20
        cp=Contact(sh20,p.contact_radial,p.contact_angular,p.radius)
        z0=embed(x,sh20.size,kept)
        r['K16_measured_hotspots']=older.get('prior_peak_locations',{})
        r['contact_inclusion']=contact_inclusion(sh16,sh20,cp,x,z0,d,theta,p,kept)
        r['pose_inclusion']=pose_inclusion(sh16,sh20,ex0,ex,x,z0,kept);flush()
        ex.iso=None
        del sh12,starting_frame,H12,oldH,sh16,ex0
        norm=A20/np.linalg.norm(A20,axis=1)[:,None]
        origin=dict(K16=plan['K16'],direction=plan['direction'])
        contract=dict(K16=K16,A_sha256=raw(A20),W_sha256=raw(W),nested_K=20,M=8,source='g5t512',added=204,
                      producer_sha256=digest(__file__))
        def cache_state(z,obs):
            q=snapshot(a.out,z,d,origin,contract,'K20-'+obs['source_rule'],obs)
            r['last_accepted']={k:q[k] for k in ('state_sha256','file','x_sha256')};flush()
            return q
        def rule(nt,cap,order,mb):
            item=StreamedShell(sh20,SimpleNamespace(geometry=geo),None,'source',nt,None,cap,order,
                                 a.grid_dir,mb,a.tile_rings,guard)
            item.order20_label=f'g{order}t{nt}'
            return item
        active_grads={}
        def fg(rule,z):
            guard();begin=time.monotonic();u,gs,info=rule.evaluate(z)
            timing=r['timing_seconds'].setdefault('source_evaluate_by_rule',{})
            key=rule.order20_label
            row=timing.setdefault(key,dict(calls=0,seconds=0.))
            row['calls']+=1;row['seconds']+=time.monotonic()-begin
            c,gc,gd,m,stats=cp.value(z,theta,d,p.penalty)
            C,S=sh20.natural_observables+sh20.observables@z
            g=W.T@(gs+gc);ob=dict(info)
            ob.update(source_rule=rule.order20_label,total_potential_J=(u+c)/1000,contact_J=c/1000,drive_torque_Nm=m/1000,
              finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in stats['fingers']],
              C_over_C0=float(C/sh20.natural_C),projected_S_mm=float(S),amplitude_ratio=float(np.hypot(C,S)/abs(sh20.natural_C)),
              projected_inf=float(max(abs(g))),retained_825_inf=float(max(abs(g[:825]))),appended_204_inf=float(max(abs(g[825:]))),
              constraint_residual=float(np.max(abs(norm@z))),x_sha256=raw(z),**ex.pose_branch(z,False))
            active_grads.clear();active_grads[raw(z)]=(gs.copy(),gc.copy(),g.copy())
            return u+c,g,ob
        main=rule(512,32,5,.66*a.kernel_cache_mib)
        mixed=rule(256,16,3,.34*a.kernel_cache_mib)
        try:
            r['physical_field_calibration']=main.check_actual_field(z0)
            parent_W=embed(W16,sh20.size,kept)
            bet=time.monotonic()
            original=older['signed_full_spectrum']
            constraint=refine(original,cp,z0,theta,d,p.penalty,parent_W,p.hessian_step,p.gtol,guard)
            if constraint.get('reason','').startswith('The stored lowest probe also switched'):
                first_shell,cal=main.tangent(z0,W)
                hc=assemble_loaded(cp,z0,theta,d,p.penalty,parent_W,guard=guard)[0]
                constraint=refine(original,cp,z0,theta,d,p.penalty,parent_W,p.hessian_step,p.gtol,guard,
                                  full=first_shell[:825,:825]+hc)
                constraint['reassembled_K20_initial_shell_HVP_error']=cal
                # Use this exact K20 tangent once at the identical point below.
                tangent_impl=main.tangent
                def same_point_tangent(at,columns):
                    if raw(at)==raw(z0) and raw(columns)==raw(W):return first_shell,cal
                    return tangent_impl(at,columns)
                main.tangent=same_point_tangent
            r['K16_contact_probe_refinement']=constraint
            r['timing_seconds']['parent_same_field_contact_probe']=time.monotonic()-bet;flush()
            start=fg(main,z0);old=older['final'];r['initial']=start[2]
            for k,rec in compare_values(old,start[2]).items():
                check(rec['absolute']<=2.e-11+2.e-8*abs(rec['coarse']),'The embedded physical parent changed '+k)
            check(abs(old['projected_inf']-start[2]['retained_825_inf'])<=3.e-8+2.e-6*old['projected_inf'],
                  'The 825 old projected residual components do not reproduce their parent norm')
            r['stage']='K20-initialized';flush()
            parent_fine=start;z=z0;partial_kind=None
            if a.resume_artifact_id:
                folder=a.grid_dir/'partial-K20';folder.mkdir(exist_ok=True)
                arc=folder/(str(a.resume_artifact_id)+'.zip')
                if not arc.is_file():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                              '--out',str(folder),str(a.resume_artifact_id)],check=True)
                check(digest(arc)==a.resume_zip_sha256,'Wrong partial K20 archive')
                import hashlib
                from io import BytesIO
                with ZipFile(arc) as f: data=f.read('states/'+a.resume_sha256+'.npz')
                check(hashlib.sha256(data).hexdigest()==a.resume_sha256,'Wrong partial K20 state')
                with np.load(BytesIO(data),allow_pickle=False) as f:
                    z=f['x'].copy();q=json.loads(f['metadata'].item())
                    check(raw(z)==q['x_sha256'] and raw(f['d'])==q['d_sha256']==raw(d) and q['origin']==origin
                          and q['model_contract']==contract and q['rule'] in ('K20-g5t512','K20-g3t256')
                          and q['rule']=='K20-'+q['observed']['source_rule'],'Different partial physical state')
                    partial_kind=q['rule']
                start=fg(main,z)
            if stationary(start[2],p.gtol) and (partial_kind!='K20-g3t256' or start[0]<=parent_fine[0]+1.e-10):
                final=start[2]
            else:
                r['new_equilibria']=1
                base=time.monotonic()
                if partial_kind in (None,'K20-g3t256') and 'reassembled_K20_initial_shell_HVP_error' not in constraint:
                    mstart=fg(mixed,z);trial,mp=correct(mixed,cp,z,d,theta,W,p,fg,mstart,cache_state,guard,r['updates'])
                    r['timing_seconds']['mixed_predictor_correction']=time.monotonic()-base
                    test=fg(main,trial)
                    r['K20_predictor']=dict(mixed_final=mp,fine_at_mixed=test[2],old_fine_J=parent_fine[2]['total_potential_J'],
                        trial_fine_J=test[2]['total_potential_J'],accepted=False)
                    if test[2]['proper_pose'] and test[2]['constraint_residual']<1.e-7 and test[0]<=parent_fine[0]+1.e-10:
                        z,start=trial,test;r['K20_predictor']['accepted']=True
                    else:z=z0;start=fg(main,z)
                    flush()
                base=time.monotonic()
                if stationary(start[2],p.gtol):final=start[2]
                else:z,final=correct(main,cp,z,d,theta,W,p,fg,start,cache_state,guard,r['updates'])
                r['timing_seconds']['final_fine_correction']=time.monotonic()-base
            r['final']=final;r['adjacent']=compare_values(old,final)
            sv=cache_state(z,final);dst=a.out/'completed'/Path(sv['file']).name;dst.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/sv['file'],dst);check(digest(dst)==sv['state_sha256'],'Corrupt K20 endpoint')
            r['endpoint']=str(dst.relative_to(a.out));flush()
            if not stationary(final,p.gtol):
                r['stage']='incomplete-stationarity';flush();return 2
            fit_stats=cp.value(z,theta,d,p.penalty)[4]
            fit=Isometry(sh20).evaluate(z,theta,fit_stats)
            r['local_indentation']=dict(fingers=fit_stats['fingers'],fitted_family=fit)
            if raw(z) not in active_grads:fg(main,z)
            gs,gc,g=active_grads[raw(z)]
            parts=dict(shell_gradient=gs,contact_gradient=gc,projected_total=g,A=A20)
            for name,matrix in [('W',W),('H0',sh20.reference_stiffness())]:
                # Raw chunks stay below 2.2 MB each; reconstruct by increasing row offset.
                for first in range(0,len(matrix),256):
                    parts[name+'_rows_'+str(first)]=matrix[first:first+256]
            r['terminal_arrays']=dict(x_sha256=raw(z),W_sha256=raw(W),H0_sha256=raw(sh20.reference_stiffness()),
                                      files=preserve_arrays(a.out,parts));active_grads.clear();flush()
            peak_start=time.monotonic()
            if raw(z)==raw(z0):
                r['face_sampling']=older['global_face_envelopes']['sampling']['K16']
                field=older['global_face_envelopes']['K16']
            else:
                finger=cp.value(z,theta,d,p.penalty)[4]['fingers'];rs=[('loaded',0,{'fingers':finger},z,d)]
                levels={}
                for nr,nt in ((24,512),(48,256),(48,512)):
                    guard();levels[nr,nt]=read_level(sh20,rs,nr,nt)[0]
                field=envelope(levels[48,512])
                r['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                        angular=compare_envelopes(levels[48,256],levels[48,512]))
            r['timing_seconds']['independent_hotspot_reads']=time.monotonic()-peak_start
            from contact_held_grid_from_terminal_4f20805d import difference
            r['face_adjacent']=difference(older['global_face_envelopes']['K16'],field)
            r['independent_source']={}
            for lab,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                other=rule(nt,cap,order,0)
                try:
                    _,_,ob=fg(other,z)
                    r['independent_source'][lab]=dict(projected_inf=ob['projected_inf'],stationary=stationary(ob,p.gtol),
                                                     quantities=compare_values(ob,final))
                finally:
                    other.close()
                flush()
            base=time.monotonic()
            hs,checkH=main.tangent(z,W)
            r['timing_seconds']['full_fine_shell_tangent']=time.monotonic()-base;base=time.monotonic()
            spc=full_loaded_spectrum(hs,lambda v:main.energy_gradient(v)[1],cp,z,theta,d,p.penalty,W,
                                     p.hessian_step,p.gtol,final['proper_pose'],guard=guard)
            r['timing_seconds']['full_fine_contact_spectrum_and_directional_checks']=time.monotonic()-base
            r['spectrum']=spc;r['shell_HVP_check']=checkH
            if spc['classification']=='inconclusive_active_set_switch_at_probe':
                Hc=assemble_loaded(cp,z,theta,d,p.penalty,W,guard=guard)[0]
                r['K20_contact_probe_refinement']=refine(spc,cp,z,theta,d,p.penalty,W,p.hessian_step,p.gtol,guard,full=hs+Hc)
            r['spectrum_head']={k:spc[k] for k in ('classification','dimension','active_side_lowest','tolerance','projected_inf')}
            r['stage']='complete';flush()
        finally:
            main.close();mixed.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','parent-plan'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--parent-plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-sha256');p.add_argument('--resume-zip-sha256')
    a=p.parse_args()
    if min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)):
        p.error('Invalid physical integration budget or partial-state identity')
    try:
        return run(a)
    except Exception as ex:
        a.out.mkdir(parents=True,exist_ok=True)
        frames=traceback.extract_tb(ex.__traceback__)
        save(a.out/'failure_small.json',dict(type=type(ex).__name__,message=str(ex)[:500],
              frames=[dict(file=Path(k.filename).name,line=k.lineno,function=k.name) for k in frames[-5:]]))
        raise


if __name__=='__main__':
    sys.exit(main())
