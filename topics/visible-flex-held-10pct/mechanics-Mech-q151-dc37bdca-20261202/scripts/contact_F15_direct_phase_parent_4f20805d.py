"""Compare a fixed F15 physical source equilibrium with its strictly appended direct material-phase fields."""
import argparse
from copy import copy
from io import BytesIO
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

for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import anchor,K12_backup,native_fields


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Different direct-phase request');plan=json.loads(a.parent_plan.read_bytes())
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    cycle,_,_,native=native_fields(plan,a.grid_dir/'archives')
    parent=plan['anchor'];x,d,old,oldspec,target,frame,_=anchor(parent,a.grid_dir/'archives')
    signed=BASE/Path(parent['receipt_path']).parent/'output'/parent['summary_member']
    check(digest(signed)==parent['summary_sha256'],'Different independently sampled parent envelope')
    sm=json.loads(signed.read_bytes())
    if parent['kind']=='K16-spatial':old_env=sm['global_face_envelopes']['K16']
    elif parent['kind'] in ('K12-fine-finger','K12-penalty'):old_env=sm['physical_sampling']['fine']
    else:old_env=sm['read_envelopes']['fine']
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Changed original material manifest');frozen_spec=json.loads(manifest.read_bytes())
    for k,v in frozen_spec['source_fields_sha256'].items():check(digest(a.cache/k)==v,'Changed physical geometry '+k)
    r=dict(schema='q151-actual-F15-strictly-appended-direct-midphases-v1',stage='signed-parent',request=plan,
           old_spectrum=oldspec,producer_sha256=digest(__file__),original_parent_final=old)
    def flush():
        save(a.out/'direct_phase_result.json',r)
        small={k:r[k] for k in ('schema','stage','request','old_spectrum','producer_sha256','basis','normalization',
            'allowed_space','embedded_source','final','endpoint','source_blind_axes','independent_faces','physical_adjacent',
            'face_adjacent','actual_indentation','spectrum','iteration_counts') if k in r}
        if 'spectrum' in small:
            sp=small['spectrum'].get('spectrum',{})
            small['spectrum']={k:sp[k] for k in ('classification','dimension','active_side_lowest','projected_inf','tolerance') if k in sp}
        small['detail_sha256']=digest(a.out/'direct_phase_result.json');save(a.out/'direct_phase_summary.json',small)
    flush();deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Last accepted phase-space state is retained')
    with tempfile.TemporaryDirectory(prefix='q151-true-material-phases-') as tmp:
        before=[Path(k).stem for k in cycle['model_source_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),frozen_spec);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_F15_nested_ritz_4f20805d import coordinate_indices,nested_tangent,embed,pose_inclusion
        from contact_F15_append_direct_midphases_4f20805d import build,representation,complete_allowed,same_material_contact
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,candidate,certificate,source_comparison
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference
        r['actual_imported_modules']=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(r['actual_imported_modules']['actual_files_match_signed'],'Different actual mechanics implementation')
        p=argparse.Namespace(**cycle['parameters'])
        check(p.h==.6 and p.gap=='fixed' and p.end=='free' and p.gtol==2.e-5 and not d.any(),'Unexpected parent fixture')
        p.contact_radial=target['radial'];p.contact_angular=target['angular'];p.penalty=target['penalty']
        geom=Q151Geometry.from_cache(a.cache)
        def make(k):
            sh=FreeShell(a.cache,p.nr,p.nt,k,p.M,p.h,grid_dir=a.grid_dir);sh._geom=geom
            return sh
        K=target['K'];orig=make(K);ex0=Experiment(orig,None,p);A0=ex0.constraint_rows
        if K==16:
            backup=K12_backup(a.grid_dir/'archives');coarse=make(12)
            j,extra=coordinate_indices(coarse,orig)
            W0,_=nested_tangent(coarse,orig,backup['A'],backup['W'],A0,j,extra)
            del coarse,backup
            check(raw(A0)==target['A_sha256'],'Different original K16 upper patch')
        else:
            W0=frame['W'];rows=np.linalg.norm(A0-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
            H0=orig.reference_stiffness();small=np.linalg.norm(W0.T@(H0-frame['H0'])@W0,2)/max(1.,np.linalg.norm(W0.T@frame['H0']@W0,2))
            check(max(rows)<2.e-10 and small<2.e-4 and np.linalg.norm(H0-frame['H0'])<2.e-8*np.linalg.norm(frame['H0']),
                  'Different original K12 physical frame')
        check(raw(W0)==target['W_sha256'] and len(x)==orig.size,'Wrong full old coordinate frame')
        ex0.W=W0;fine=make(K)
        def phase_progress(v):
            r['basis']=v;flush()
        r['basis']=build(orig,fine,geom,progress=phase_progress);rep=representation(orig,fine,geom)
        r['function_consistency']=rep
        full_source=max(r0['full_relative'] for comp in rep['independent_offgrid'].values() for r0 in comp.values())
        r['normalization']=dict(normalized_native_independent_max=max(rep['normalized_native_column_relative']),
                      full_offgrid_direct_source_max=full_source,fixed_normalization_threshold=rep['normalized_threshold'],
                      passes=rep['all_normalized_native_columns_pass'] and full_source<=rep['normalized_threshold'])
        r['stage']='actual-normalized-functions';flush()
        if not r['normalization']['passes']:return 2
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None]);kept,added,W,r['allowed_space']=complete_allowed(orig,fine,A0,W0,A)
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A;ex.iso=Isometry(fine)
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius)
        theta=np.deg2rad(target['theta_deg']);z0=embed(x,fine.size,kept)
        r['zero_extension_upper_pose']=pose_inclusion(orig,fine,ex0,ex,x,z0,kept)
        r['zero_extension_fingers']=same_material_contact(orig,fine,cp,x,z0,d,theta,p);flush()
        model=dict(parent_W=raw(W0),actual_W=raw(W),actual_A=raw(A),old_K=K,old_M=p.M,
                   appended_material_phases=list(np.arange(7.5,180.,15.)),producer_sha256=digest(__file__),
                   phase_implementation=digest(BASE/'scripts/contact_F15_append_direct_midphases_4f20805d.py'))
        import hashlib
        model_sha=hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,float(theta),model_sha)
        disk=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(n,cap,order,cache):
            return ShellRule(StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',n,None,cap,order,
                        a.grid_dir,cache,a.tile_rings,guard),'g'+str(order)+'t'+str(n))
        mixed=rule(256,16,3,disk*.34);hi=rule(512,32,5,disk*.66)
        def keep(z,dd,ob):
            state=snapshot(a.out,z,dd,parent,model,'F15-plus-direct-phase',ob)
            r['last_accepted']={k:state[k] for k in ('file','state_sha256','x_sha256')};flush()
            return state
        try:
            current=ctrl.read(hi,z0,d);r['embedded_source']=current[2]
            for k,rec in compare_values(old,current[2]).items():
                check(rec['absolute']<=2.e-11+2.e-8*abs(rec['coarse']),'Embedded original source quantity differs '+k)
            oldmax=float(max(abs(current[1][:W0.shape[1]])))
            check(abs(oldmax-old['projected_inf'])<=3.e-8+2.e-6*old['projected_inf'],'Retained true source gradient differs')
            r['embedded_source']['old_allowed_inf']=oldmax
            r['embedded_source']['added_twelve_inf']=float(max(abs(current[1][W0.shape[1]:])))
            z=z0;flush()
            if a.resume_artifact_id:
                folder=a.grid_dir/'partial-direct-phase';folder.mkdir(exist_ok=True);pack=folder/(str(a.resume_artifact_id)+'.zip')
                if not pack.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(folder),str(a.resume_artifact_id)],check=True)
                check(digest(pack)==a.resume_zip_sha256,'Wrong intermediate phase artifact')
                with ZipFile(pack) as zz:b=zz.read('states/'+a.resume_sha256+'.npz')
                check(hashlib.sha256(b).hexdigest()==a.resume_sha256,'Wrong retained phase state')
                with np.load(BytesIO(b),allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());z=f['x'].copy()
                    check(m['model_contract']==model and m['origin']==parent and m['x_sha256']==raw(z) and
                          m['d_sha256']==raw(f['d'])==raw(d),'Different retained physical trial')
                current=ctrl.read(hi,z,d)
            z,d,t=candidate(ctrl,mixed,hi,z,d,keep,guard,initial_fine=current)
            final=t['final_fine'];r['final']=final;r['history']=t
            r['iteration_counts']=dict(mixed_calls=mixed.traversals,fine_calls=hi.traversals,
                                        mixed_optimized=t['predictor_optimized'],fine_optimized=t['fine_optimized'])
            ep=keep(z,d,final);r['endpoint']=ep['file'];flush()
            if not ctrl.allowed(final):r['stage']='unresolved-fine-residual';flush();return 2
            r['physical_adjacent']=compare_values(old,final);r['source_blind_axes']={}
            for label,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                check_rule=rule(nt,cap,order,0.)
                try:
                    obs=ctrl.read(check_rule,z,d)[2]
                    r['source_blind_axes'][label]=dict(projected_inf=obs['projected_inf'],stationary=ctrl.allowed(obs),
                                                        same_field=source_comparison(obs,final))
                finally:check_rule.stream.close()
                flush()
            _,_,_,_,stats=cp.value(z,theta,d,p.penalty)
            fit=ex.iso.evaluate(z,theta,stats);r['actual_indentation']=dict(fingers=stats['fingers'],fitted_family=fit)
            if raw(z)==raw(z0):
                r['independent_faces']=dict(fine=old_env,source_sha256=parent['summary_sha256'],
                         scope='Identical inherited displacement, contact nodes and hotspot sampling.')
            else:
                levels={}
                for nr,nt in ((24,512),(48,256),(48,512)):
                    guard();levels[nr,nt]=read_level(fine,[('loaded',0,{'fingers':stats['fingers']},z,d)],nr,nt)[0]
                r['independent_faces']=dict(fine=envelope(levels[48,512]),radial=compare_envelopes(levels[24,512],levels[48,512]),
                                            angular=compare_envelopes(levels[48,256],levels[48,512]))
            r['face_adjacent']=difference(old_env,r['independent_faces']['fine']);flush()
            r['spectrum']=certificate(ctrl,hi,z,d,{},guard);r['stage']='complete';flush()
        finally:
            mixed.stream.close();hi.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','parent-plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--parent-plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=7600.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-sha256')
    a=p.parse_args()
    if min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)):
        p.error('Invalid physical integration budget or partial identity')
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(err).__name__,message=str(err)[:500],
              frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(err.__traceback__)[-5:]]))
        raise


if __name__=='__main__':sys.exit(main())
