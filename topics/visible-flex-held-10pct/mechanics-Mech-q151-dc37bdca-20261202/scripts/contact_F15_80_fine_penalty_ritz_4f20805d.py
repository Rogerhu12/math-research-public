"""Compare the actual 80-degree fine-finger h=0.6 equilibrium with a strictly nested higher Cartesian Ritz order."""
import argparse
from copy import copy
from hashlib import sha256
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

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import anchor


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Wrong actual hand and Ritz parent')
    plan=json.loads(a.parent_plan.read_bytes())
    parent=plan['anchor']
    check(parent['kind']=='K12-penalty' and plan['target_K']==16,'Expected registered K12 doubled-penalty field and K16')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    x,d,old,old_spec,registered,frame,gs=anchor(parent,a.grid_dir/'parents')
    runfile=BASE/parent['receipt_path']
    official=json.loads(runfile.read_bytes())
    def source_file(name):
        path=runfile.parent/'output'/name
        check(digest(path)==official['outputs'][name]['sha256'],'Different published '+name)
        return json.loads(path.read_bytes())
    sm=source_file(parent['summary_member'])
    progress=source_file('progress.json')
    check(progress['x_sha256']==raw(x) and progress['state_sha256']==parent['endpoint_sha256'] and
          progress['observed']==old,'The published physical model belongs to another endpoint')
    prior_contract=progress['model_contract']
    orig=prior_contract['parent_contract']['parent_contract']['original_source']
    cfg=json.loads(DEFAULT.read_bytes())
    manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Frozen geometry plan differs')
    spec=json.loads(manifest.read_bytes())
    check(spec['source_fields_sha256']==orig['physical_geometry'],'Frozen geometry and measured parent differ')
    for path,sha in orig['physical_geometry'].items():check(digest(a.cache/path)==sha,'Different material field '+path)
    r=dict(schema='q151-true-80-degree-hand-K12-K16-v1',stage='signed-parent',parent=parent,
           producer_sha256=digest(__file__),old_spectrum=old_spec,timing_s={})
    def flush():
        save(a.out/'ritz_result.json',r)
        keys=('schema','stage','parent','producer_sha256','old_spectrum','inclusion','reference',
              'initial','final','iterations','endpoint','hand_adjacent','quantities_adjacent','source_axes',
              'face_adjacent','face_sampling','spectrum_head','spectrum_refinement','timing_s','terminal_arrays')
        summary={k:r[k] for k in keys if k in r}
        summary['detailed_sha256']=digest(a.out/'ritz_result.json')
        save(a.out/'ritz_summary.json',summary)
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Retained K16 candidate can resume')
    with tempfile.TemporaryDirectory(prefix='q151-80-space-') as td:
        before=[Path(k).stem for k in orig['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),spec)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import coordinate_indices,nested_tangent,embed,audit_field,pose_inclusion,contact_inclusion
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        modules=loaded_sources(frozen,orig['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(modules['actual_files_match_signed'],'Different actual mechanical coefficient source')
        r['loaded_modules']=modules
        p=argparse.Namespace(**orig['parameters'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.gtol)==(.6,16,128,12,8,'fixed','free',2.e-5)
              and registered['radial']==96 and registered['angular']==3072 and registered['penalty']==256
              and registered['theta_deg']==80 and not d.any(),'Different registered 80-degree hand')
        p.contact_radial=96;p.contact_angular=3072;p.penalty=256.
        theta=np.deg2rad(80.)
        geom=Q151Geometry.from_cache(a.cache)
        def shell(k):
            sh=FreeShell(a.cache,p.nr,p.nt,k,p.M,p.h,grid_dir=a.grid_dir)
            sh._geom=geom
            return sh
        coarse,fine=shell(12),shell(16)
        ex0=Experiment(coarse,None,p)
        A0=ex0.constraint_rows
        W0=frame['W'];H0=coarse.reference_stiffness()
        Aerr=np.linalg.norm(A0-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
        Hdiff=H0-frame['H0']
        metric=np.linalg.norm(W0.T@Hdiff@W0,2)/max(1.,np.linalg.norm(W0.T@frame['H0']@W0,2))
        check(max(Aerr)<2.e-10 and metric<2.e-4 and np.linalg.norm(Hdiff)<2.e-8*np.linalg.norm(frame['H0'])
              and raw(W0)==registered['W_sha256'],'Different six upper control rows or parent preconditioner')
        r['reference']=dict(A_rows=Aerr.tolist(),reference_scaled_change=float(metric),old_W=raw(W0))
        kept,add=coordinate_indices(coarse,fine)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        W,inc=nested_tangent(coarse,fine,frame['A'],W0,A,kept,add)
        r['inclusion']=inc
        r['material_field']=audit_field(coarse,fine,x,kept)
        ex0.W=W0
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius)
        z0=embed(x,fine.size,kept)
        r['old_pose']=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept)
        r['material_hand']=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept)
        ex.iso=Isometry(fine)
        parent_gc=frame['parent_contact_gradient'];parent_full=frame['parent_projected_total']
        del coarse,ex0,H0,Hdiff,frame
        contract=dict(parent_contract=prior_contract,W_sha256=raw(W),A_sha256=raw(A),K=16,M=8,
              contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,theta_deg=80.,
              source_rule='g5t512',producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,float(theta),identity)
        ctrl.refine_contact_switch=True
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.)
        budget=min(a.kernel_cache_mib,available)
        def rule(nt,cap,order,cache):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                a.grid_dir,cache,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        mixed=rule(256,16,3,.34*budget);high=rule(512,32,5,.66*budget)
        def keep(z,dd,ob):
            ptr=snapshot(a.out,z,dd,parent,contract,ob['source_rule'],ob)
            r['last_field']=dict(path=ptr['file'],x_sha256=raw(z),npz_sha256=ptr['state_sha256'])
            flush();return ptr
        try:
            here=ctrl.read(high,z0,d)
            initial=here[2]
            for key,rec in compare_values(old,initial).items():
                check(rec['absolute']<=2.e-11+2.e-8*abs(rec['coarse']),'Zero-extension changed '+key)
            retained=float(max(abs(here[1][:W0.shape[1]])))
            check(abs(retained-old['projected_inf'])<=3.e-8+2.e-6*old['projected_inf'],'The old projected gradient changed')
            fine_shell_gradient=high(z0)[1];fine_contact_gradient=cp.value(z0,theta,d,p.penalty)[1]
            discrepancies={}
            for label,fine_g,old_g in [('shell',fine_shell_gradient[kept],gs),('finger',fine_contact_gradient[kept],parent_gc),
                                       ('all_621_projected',here[1][:W0.shape[1]],parent_full)]:
                error=float(np.max(abs(fine_g-old_g)))
                check(error<=2.e-8+2.e-7*np.max(abs(old_g)),'Retained derivative differs in '+label)
                discrepancies[label]=error
            r['initial']=dict(projected_inf=initial['projected_inf'],retained=retained,added=float(max(abs(here[1][W0.shape[1]:]))),
                              all_signed_component_errors=discrepancies)
            z=z0
            if a.resume_artifact_id:
                folder=a.grid_dir/'80-partial';folder.mkdir(exist_ok=True);pack=folder/(str(a.resume_artifact_id)+'.zip')
                if not pack.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                   '--out',str(folder),str(a.resume_artifact_id)],check=True)
                check(digest(pack)==a.resume_zip_sha256,'Wrong partial K16 archive')
                with ZipFile(pack) as zz:b=zz.read('states/'+a.resume_sha256+'.npz')
                check(sha256(b).hexdigest()==a.resume_sha256,'Wrong partial K16 state')
                with np.load(BytesIO(b),allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());z=f['x'].copy()
                    check(m['model_contract']==contract and m['origin']==parent and raw(z)==m['x_sha256'] and
                          m['d_sha256']==raw(f['d'])==raw(d) and m['rule'] in ('g3t256','g5t512'),'Different partial K16 hand')
                here=ctrl.read(high,z,d)
            r['stage']='actual source relaxation';flush();t=time.monotonic()
            z,dd,tr=candidate(ctrl,mixed,high,z,d,keep,guard,initial_fine=here)
            final=tr['final_fine'];r['final']=final;r['trace']=tr
            r['iterations']=dict(mixed=mixed.traversals,fine=high.traversals,mixed_optimized=tr['predictor_optimized'],
                               fine_optimized=tr['fine_optimized'])
            r['timing_s']['source_relaxation']=time.monotonic()-t
            sv=keep(z,dd,final);end=a.out/'completed'/Path(sv['file']).name
            end.parent.mkdir(exist_ok=True);shutil.copyfile(a.out/sv['file'],end)
            check(digest(end)==sv['state_sha256'],'Wrong completed K16 endpoint')
            r['endpoint']=str(end.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                r['stage']='unresolved source stationarity';flush();return 2
            uc,gc,gd,m,stats=cp.value(z,theta,d,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gsh=high(z)[1];gp=W.T@(gsh+gc)
            check(abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Saved terminal derivative is not the actual fine gradient')
            arrays=dict(A=A,shell_gradient=gsh,contact_gradient=gc,projected_total=gp)
            for name,matrix in [('H0',fine.reference_stiffness()),('W',W)]:
                for first in range(0,len(matrix),256):arrays[name+'_rows_'+str(first)]=matrix[first:first+256]
            r['terminal_arrays']=dict(files=preserve_arrays(a.out,arrays),x_sha256=raw(z),d_sha256=raw(d),W_sha256=raw(W))
            r['quantities_adjacent']=compare_values(old,final)
            coeff=z[:fine.basis.size].reshape(fine.basis.shape)
            r['added_Cartesian_coefficient_norms']={str(j+1):float(np.linalg.norm(coeff[:,j,:])) for j in range(12,16)}
            r['current_hand']=dict(measured=finger_quantities(stats,m,uc),fit=fit,fingers=stats['fingers'])
            r['hand_adjacent']=difference(sm['contact_grid_quantities'],r['current_hand']['measured'])
            r['source_axes']={}
            for name,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                other=rule(nt,cap,order,0.)
                try:
                    v=ctrl.read(other,z,d)[2]
                    r['source_axes'][name]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),physics=compare_values(v,final))
                finally:other.stream.close()
            t=time.monotonic();fields=[('loaded',16,{'fingers':stats['fingers']},z,d)];levels={}
            for nr,nt in ((24,512),(48,256),(48,512)):
                guard();levels[nr,nt]=read_level(fine,fields,nr,nt)[0]
            env=envelope(levels[48,512]);r['current_peak_coordinates']=levels[48,512]['extrema']
            r['face_adjacent']=difference(sm['physical_sampling']['fine'],env)
            r['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                    angular=compare_envelopes(levels[48,256],levels[48,512]))
            r['timing_s']['peak_reads']=time.monotonic()-t;flush();t=time.monotonic()
            spectral,hcheck=ctrl.spectrum(high,z,d,guard)
            r['spectrum']=spectral;r['HVP_check']=hcheck
            r['spectrum_head']={k:spectral[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            if 'same_discrete_field_refinement' in spectral:r['spectrum_refinement']=spectral['same_discrete_field_refinement']
            r['timing_s']['full_current_spectrum']=time.monotonic()-t
            r['stage']='complete';flush()
        finally:mixed.stream.close();high.stream.close()
    return 0


def main():
    pr=argparse.ArgumentParser(description=__doc__)
    for name in ('out','cache','grid-dir','parent-plan'):pr.add_argument('--'+name,type=Path,required=True)
    pr.add_argument('--parent-plan-sha256',required=True);pr.add_argument('--minutes',type=float,default=270.)
    pr.add_argument('--kernel-cache-mib',type=float,default=6500.);pr.add_argument('--tile-rings',type=int,default=4)
    pr.add_argument('--resume-artifact-id',type=int);pr.add_argument('--resume-zip-sha256');pr.add_argument('--resume-sha256')
    a=pr.parse_args()
    if min(a.minutes,a.tile_rings)<=0 or not (bool(a.resume_artifact_id)==bool(a.resume_zip_sha256)==bool(a.resume_sha256)):
        pr.error('Invalid physical run budget or resume identity')
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(err).__name__,message=str(err)[:600],
             frames=[dict(file=Path(k.filename).name,line=k.lineno,function=k.name) for k in traceback.extract_tb(err.__traceback__)[-6:]]))
        raise


if __name__=='__main__':sys.exit(main())
