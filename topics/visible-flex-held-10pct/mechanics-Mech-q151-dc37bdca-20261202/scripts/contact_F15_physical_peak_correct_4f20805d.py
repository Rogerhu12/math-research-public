"""Correct a signed, source-nonstationary physical peak of an existing fixed-gap free-bottom cycle."""
import argparse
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

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_F15_physical_extrema_source_4f20805d import parents
from contact_F15_ritz_source_correct_4f20805d import correct,stationary,compare_values


def incoming(a):
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Wrong accepted source readback plan')
    p=json.loads(a.parent_plan.read_bytes())
    official=BASE/p['receipt_path']
    check(digest(official)==p['receipt_sha256'],'Wrong shared readback receipt')
    run=json.loads(official.read_bytes())
    check(str(run['run_id'])==str(p['run']) and run['source_sha']==p['source_sha'] and run['case']==p['case']
          and run['solver_step']=='success' and run['script_sha256']=='238c95acd1fee234ff50e5116e052a3209a73e93d9ffa611e0e3693d5d45abac',
          'Different source-peak producer')
    root=a.grid_dir/'signed_peak_source';root.mkdir(parents=True,exist_ok=True)
    archive=root/(str(p['artifact_id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(root),str(p['artifact_id'])],check=True)
    check(digest(archive)==p['zip_sha256'] and archive.stat().st_size==p['zip_bytes'],'Different shared ZIP')
    checked={}
    with ZipFile(archive) as z:
        for name in ('physical_peaks_shared.json','partial_source_tiles.npz'):
            meta=run['outputs'][name]
            check(z.getinfo(name).file_size==meta['bytes'],'Different shared member length')
            path=root/name
            with z.open(name) as src,path.open('wb') as dst:
                shutil.copyfileobj(src,dst)
            check(digest(path)==meta['sha256']==p['members'][name],'Different shared member contents')
            checked[name]=path
    head=json.loads(checked['physical_peaks_shared.json'].read_bytes())
    perf=head['stream_performance']
    check(head['stage']=='complete' and head['physical_equilibrium_attempts']==0 and
          head['driver_sha256']==run['script_sha256'] and perf['identity']['source']['zip_sha256']==head['parent']['zip_sha256'],
          'Different physics or incomplete shared-grid integration')
    with np.load(checked['partial_source_tiles.npz'],allow_pickle=False) as ar:
        meta=json.loads(ar['metadata'].item());ident=meta['identity']
        check(ident==perf['identity'] and meta['done']==ident['tile_count']
              and meta['explicit_checks']==perf['explicit_checks'],'Partial or different terminal block accumulator')
        check(all(raw(ar[k])==v for k,v in meta['payload'].items()),'Incorrect accumulated physical field arrays')
        signed=run['outputs']['partial_source_tiles.npz'].get('npy_raw_payload_sha256')
        if signed is not None:
            check(signed=={k+'.npy':raw(ar[k]) for k in ar.files},'Incorrect signed array member identities')
        j=ident['names'].index(a.state)
        E=ar['energy_Nmm'][j].copy();grad=ar['gradient'][j].copy()
    check(E.shape==(2,) and grad.shape==(627,) and np.isfinite(grad).all(),'Invalid stored terminal gradient')
    return p,head,ident,E,grad


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    psource,source,ids,En,gs=incoming(a)
    original,cycle,states=parents(a)
    x,d,row=states[a.state]
    head=source['states'][a.state]
    check(source['parent']==original and ids['names'].count(a.state)==1 and
          ids['state_raw_sha256'][a.state]==head['x_sha256']==raw(x) and head['direction']==row['direction'] and
          np.isclose(head['theta_deg'],row['theta_deg'],rtol=0,atol=1.e-10),'Different real peak coefficient field')
    fine0=head['source_same_field']
    expected=psource['source_fields'][a.state]
    check(raw(x)==expected['x_sha256'] and fine0['source_projected_inf']==expected['source_projected_inf']
          and fine0['stationary_on_source_rule']==expected['stationary'],'Physical source residual differs from the signed selection')
    check(not fine0['stationary_on_source_rule'] and fine0['source_projected_inf']>2.e-5,
          'The real peak already passed its signed source stationarity check')
    cfg=json.loads(DEFAULT.read_bytes())
    manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Different original frozen material/geometry')
    native=json.loads(manifest.read_bytes())
    for k,v in native['source_fields_sha256'].items():
        check(digest(a.cache/k)==v,'Different material reference '+k)
    r=dict(schema='q151-existing-free-bottom-peak-source-correction-v1',source_read=psource,selected=a.state,
           stage='signed-raw-source-gradient',new_equilibria=0,updates=[],input_x_sha256=raw(x),
           driver_sha256=digest(__file__),implementation_sha256={k:digest(BASE/'scripts'/k) for k in (
               'contact_F15_ritz_source_correct_4f20805d.py','contact_F15_held_face_peaks_4f20805d.py',
               'contact_parent_stream_rule_4f20805d.py','contact_loaded_tangent_4f20805d.py',
               'contact_multiple_source_tiles_4f20805d.py')})
    def flush():
        save(a.out/'peak_source_result.json',r)
        small={k:r[k] for k in ('schema','stage','selected','input_x_sha256','source_read','new_equilibria','initial','final',
               'endpoint','independent_source','native_to_relaxed','read_envelopes','spectrum_head','peak_checks','resume','held_archive_readback') if k in r}
        small['detailed_sha256']=digest(a.out/'peak_source_result.json')
        save(a.out/'peak_source_summary.json',small)
    if a.held_read_plan:
        helper=BASE/'scripts'/'contact_held_physical_readback_received_4f20805d.py'
        expected_sha='e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb'
        try:
            if digest(helper)!=expected_sha or digest(a.held_read_plan)!=a.held_read_plan_sha256:
                r['held_archive_readback']=dict(status='separate archive helper or plan SHA differs')
            else:
                args=[sys.executable,str(helper),'--plan',str(a.held_read_plan),'--plan-sha256',a.held_read_plan_sha256,
                      '--grid-dir',str(a.grid_dir),'--out',str(a.out/'held_archives')]
                status=subprocess.run(args,check=False).returncode
                r['held_archive_readback']=dict(exit_code=status,script_sha256=expected_sha,
                                                plan_sha256=a.held_read_plan_sha256)
        except OSError as exc:
            r['held_archive_readback']=dict(status=type(exc).__name__)
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('Latest physical iterate remains in the checkpoint')
    with tempfile.TemporaryDirectory(prefix='q151-physical-peaks-frozen-') as folder:
        frozen,_=freeze(Path(folder),native);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum
        from contact_F15_held_face_peaks_4f20805d import read_level,compare_envelopes,envelope
        for k,h in cycle['model_source_sha256'].items():
            check(digest(frozen/k)==h,'Different physical coefficient producer '+k)
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Different physical fixture')
        shell=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache);shell._geom=geom
        cp=Contact(shell,p.contact_radial,p.contact_angular,p.radius)
        ex=Experiment(shell,cp,p);A,W=ex.constraint_rows,ex.W
        check(raw(A)==ids['source']['A_sha256'] and raw(W)==ids['source']['W_sha256'] and W.shape==(627,621),
              'Different prescribed upper material pose or projected coordinates')
        theta=np.deg2rad(row['theta_deg']);scaled=A/np.linalg.norm(A,axis=1)[:,None]
        origin=dict(source_read=psource,original=original['states'][a.state],state=a.state,initial_x_sha256=raw(x))
        contract=dict(original_source=ids['source'],theta_deg=row['theta_deg'],rule='g5t512',
                      original_phase_step_deg=15,original_allowed=621,implementation=r['implementation_sha256'])
        def collect(z,ue,gg,data):
            cp_u,cg,gd,mo,st=cp.value(z,theta,d,p.penalty)
            C,S=shell.natural_observables+shell.observables@z
            g=W.T@(gg+cg);info=dict(data)
            info.update(total_potential_J=(ue+cp_u)/1000,contact_J=cp_u/1000,drive_torque_Nm=mo/1000,
                        finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in st['fingers']],
                        projected_inf=float(np.max(abs(g))),projected_l2=float(np.linalg.norm(g)),
                        constraint_residual=float(np.max(abs(scaled@z))),**ex.pose_branch(z,False),
                        projected_S_mm=float(S),C_over_C0=float(C/shell.natural_C),
                        amplitude_ratio=float(np.hypot(C,S)/abs(shell.natural_C)),x_sha256=raw(z))
            return ue+cp_u,g,info
        def evaluate(rule,z):
            guard()
            ue,gg,data=rule.evaluate(z)
            return collect(z,ue,gg,data)
        def checkpoint(z,ob):
            s=snapshot(a.out,z,d,origin,contract,'g5t512',ob)
            r['last_accepted']=dict(file=s['file'],sha256=s['state_sha256'],x_sha256=raw(z));flush()
            return s
        data={k:fine0[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
        check(np.allclose(En/1000,[data['membrane_J'],data['bending_J']],rtol=1.e-13,atol=1.e-14),
              'The signed block accumulator differs from the source energies')
        start=collect(x,float(En.sum()),gs,data)
        check(np.isclose(start[2]['projected_inf'],fine0['source_projected_inf'],rtol=1.e-8,atol=1.e-11)
              and np.isclose(start[2]['total_potential_J'],fine0['total_potential_J'],rtol=1.e-10,atol=1.e-12)
              and np.allclose(start[2]['finger_N'],fine0['hand_force_N'],rtol=1.e-9,atol=1.e-9)
              and np.isclose(start[2]['drive_torque_Nm'],fine0['hand_moment_Nm'],rtol=1.e-9,atol=1.e-10)
              and start[2]['proper_pose'] and start[2]['constraint_residual']<1.e-7,'Different physical field or contact replay')
        r['initial']=start[2];r['stage']='replayed-source-gradient';flush()
        def grid(nt,ncap,order,cache):
            return StreamedShell(shell,SimpleNamespace(geometry=geom),None,'source',nt,None,ncap,order,
                                 a.grid_dir,cache,a.tile_rings,guard)
        fine=grid(512,32,5,a.kernel_cache_mib)
        try:
            check(fine.rule==ids['rule'],'Reconstituted G5t512 source quadrature differs')
            z=x.copy()
            if a.resume_artifact_id:
                temp=a.grid_dir/'peak_partial';temp.mkdir(exist_ok=True)
                archive=temp/(str(a.resume_artifact_id)+'.zip')
                if not archive.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(temp),str(a.resume_artifact_id)],check=True)
                check(digest(archive)==a.resume_zip_sha256,'Wrong incomplete physical peak archive')
                with ZipFile(archive) as zr:
                    name='states/'+a.resume_sha256+'.npz'
                    path=temp/(a.resume_sha256+'.npz')
                    path.write_bytes(zr.read(name))
                check(digest(path)==a.resume_sha256,'Wrong retained peak field')
                with np.load(path,allow_pickle=False) as ar:
                    info=json.loads(ar['metadata'].item())
                    check(info['origin']==origin and info['model_contract']==contract and info['rule']=='g5t512'
                          and raw(ar['x'])==info['x_sha256'] and raw(ar['d'])==raw(d)==info['d_sha256']
                          and ar['x'].shape==(627,),'Partial field belongs to another physical extremum')
                    z=ar['x'].copy()
                start=evaluate(fine,z)
                r['resume']=dict(file_sha256=a.resume_sha256,x_sha256=raw(z))
            r['new_equilibria']=int(not stationary(start[2],p.gtol));flush()
            z,final=correct(fine,cp,z,d,theta,W,p,evaluate,start,checkpoint,guard,r['updates'])
            check(np.isfinite(z).all(),'Non-finite returned state')
            r['final']=final;s=checkpoint(z,final)
            dest=a.out/'completed'/Path(s['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/s['file'],dest);check(digest(dest)==s['state_sha256'],'Endpoint SHA changed')
            r['endpoint']=str(dest.relative_to(a.out))
            if not stationary(final,p.gtol):
                r['stage']='incomplete_stationarity';flush();return 2
            r['native_to_relaxed']=compare_values(r['initial'],final)
            r['native_to_relaxed_scope']='Actual new equilibrium versus the initial signed field measured on the same source rule'
            r['stage']='stationary-source-peak';flush()
            r['independent_source']={}
            for name,nt,ncap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                other=grid(nt,ncap,order,0)
                try:
                    _,_,ob=evaluate(other,z)
                    r['independent_source'][name]=dict(projected_inf=ob['projected_inf'],stationary=stationary(ob,p.gtol),
                                                       versus_G5t512=compare_values(ob,final))
                finally:
                    other.close()
                flush()
            st=cp.value(z,theta,d,p.penalty)[4]
            rows=[('loaded',0,{'fingers':st['fingers']},z,d)]
            fields={}
            for nr,nt in ((24,512),(48,256),(48,512)):
                guard();fields[nr,nt]=read_level(shell,rows,nr,nt)[0]
            r['read_envelopes']=dict(fine=envelope(fields[48,512]),
                                    radial=compare_envelopes(fields[24,512],fields[48,512]),
                                    angular=compare_envelopes(fields[48,256],fields[48,512]))
            r['read_locations']=fields[48,512];flush()
            tangent,ind=fine.tangent(z,W)
            spectrum=full_loaded_spectrum(tangent,lambda v:fine.energy_gradient(v)[1],cp,z,theta,d,p.penalty,W,
                          p.hessian_step,p.gtol,final['proper_pose'],guard=guard)
            r['spectrum']=spectrum
            r['spectrum_head']={k:spectrum[k] for k in ('classification','dimension','active_side_lowest','tolerance','projected_inf')}
            r['spectrum_head']['cartesian_HVP_check']=ind
            keys=('membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
                  'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
            r['peak_checks']=dict(physical_stationary=stationary(final,p.gtol),positive_full=spectrum['classification']=='resolved_positive',
                independent_source_stationary={k:v['stationary'] for k,v in r['independent_source'].items()},
                independent_source_failed={k:[field for field in keys if v['versus_G5t512'][field]['relative_to_fine'] is None
                                             or v['versus_G5t512'][field]['relative_to_fine']>.02] for k,v in r['independent_source'].items()},
                independent_peak_pass={k:r['read_envelopes'][k]['passes'] for k in ('radial','angular')})
            r['stage']='complete';flush()
        finally:
            fine.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','parent-plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--parent-plan-sha256',required=True)
    p.add_argument('--held-read-plan',type=Path)
    p.add_argument('--held-read-plan-sha256')
    p.add_argument('--state',required=True,choices=('return_120','outgoing_90'))
    p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume-artifact-id',type=int)
    p.add_argument('--resume-zip-sha256')
    p.add_argument('--resume-sha256')
    a=p.parse_args()
    if bool(a.held_read_plan)!=bool(a.held_read_plan_sha256):
        p.error('Specify the real companion archive plan and its SHA together')
    if min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)):
        p.error('Invalid cache, time, block size or signed partial state')
    try:
        return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        frames=traceback.extract_tb(exc.__traceback__)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:640],
             frames=[dict(file=Path(v.filename).name,function=v.name,line=v.lineno) for v in frames[-5:]]))
        raise


if __name__=='__main__':
    sys.exit(main())
