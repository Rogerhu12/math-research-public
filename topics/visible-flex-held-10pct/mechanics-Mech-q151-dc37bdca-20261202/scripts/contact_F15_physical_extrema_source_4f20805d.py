"""Shared-source-block reads of the signed 120-degree return and 90-degree outgoing physical parents."""
import argparse
import gzip
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
from zipfile import ZipFile

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_multiple_source_tiles_4f20805d import evaluate_many


def parents(a):
    observed=getattr(a,'observed_cycle_peak_plan',None)
    path=observed if observed is not None else BASE/'parameters/contact_F15_physical_extrema_4f20805d.json'
    expected='af52ae2599155ad20c12f6badd086496e7c3b77c0882708041cdeda4874918ea' if observed is not None else '8904e906879624442f1ce5a7e697a47d2529d04daa96dfe36dea71e214b01acb'
    check(digest(path)==expected,'Different physical peak parents')
    plan=json.loads(path.read_bytes())
    official=BASE/plan['receipt_path']
    check(digest(official)==plan['receipt_sha256'],'Wrong completed cycle receipt')
    run=json.loads(official.read_bytes())
    check(str(run['run_id'])==str(plan['run']) and run['source_sha']==plan['source_sha'] and run['case']==plan['case'],
          'Wrong original physical job')
    directory=a.grid_dir/'F15-peaks';directory.mkdir(parents=True,exist_ok=True)
    archive=directory/(str(plan['artifact_id'])+'.zip')
    if not archive.is_file():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(directory),str(plan['artifact_id'])],check=True)
    check(digest(archive)==plan['zip_sha256'],'Wrong complete parent archive')
    with ZipFile(archive) as zf:
        def read(name):
            data=zf.read(name)
            official=run['outputs'][name]
            check(len(data)==official['bytes'] and hashlib.sha256(data).hexdigest()==official['sha256'],
                  'Wrong completed-cycle member '+name)
            return data
        cycle=json.loads(read('cycle.json'))
        saved_read=json.loads(gzip.decompress(read('readback.json.gz')))
        buf=read('states.npz')
    check(saved_read['cycle_sha256']==run['outputs']['cycle.json']['sha256']
          and saved_read['state_archive_sha256']==run['outputs']['states.npz']['sha256'],'Wrong independent field archive')
    if observed is not None:
        src=plan['surface_selection']
        check(digest(BASE/src['report'])==src['sha256'],'Changed physical peak comparison')
        summary=json.loads((BASE/src['report']).read_bytes())['cases'][src['case']]
        claim=summary['envelopes']['loaded']['surface_abs']['fine']
        records=sorted((v for v in saved_read['records'] if v['group']=='loaded'),key=lambda v:v['index'])
        check([r['index'] for r in records]==list(range(145)),'Incomplete loading/unloading candidate list')
        def abs_surface(record):
            e=record['fine']['extrema']
            return max(abs(e[k]['strain']) for k in ('exterior_min','exterior_max','interior_min','interior_max'))
        winner=max(records,key=abs_surface)
        selected=plan['states']['outgoing_80']
        check(winner['index']==selected['index']==summary['control_states'][claim['state']]['index']
              and winner['coefficient_raw_sha256']==selected['x_sha256']==summary['control_states'][claim['state']]['x_sha256']
              and abs_surface(winner)==selected['fine_surface_abs']==claim['value']
              and summary['input_sha256']['held_physical_loaded.csv']==src['independent_table_sha256'],
              'The actual archived two-surface maximum selects a different material field')
    state={}
    with np.load(BytesIO(buf),allow_pickle=False) as d:
        check(json.loads(d['metadata'].item())==cycle and d['x'].shape==(145,627)
              and d['release_x'].shape==(8,627) and {k+'.npy':raw(d[k]) for k in d.files}==
              run['outputs']['states.npz']['npy_raw_payload_sha256'],'Different complete native coefficient payload')
        for name,cfg in plan['states'].items():
            i=cfg['index'];x=d['x'][i].copy();travel=d['d'][i].copy();row=cycle['states'][i]
            rec,=[v for v in saved_read['records'] if v['group']=='loaded' and v['index']==i]
            check(raw(x)==cfg['x_sha256']==rec['coefficient_raw_sha256'] and abs(row['theta_deg']-cfg['theta_deg'])<1.e-8 and
                  row['direction']==cfg['direction'] and np.all(travel==0) and row['stationary'] and
                  rec['passes_discrete_2pct']==cfg.get('already_independent_producer_gate',True) and np.isclose(row['theta_deg'],d['theta_deg'][i],rtol=0,atol=1.e-10),
                  'Different extremum source '+name)
            state[name]=(x,travel,row)
    return plan,cycle,state


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    plan,cycle,states=parents(a)
    cfg=json.loads(DEFAULT.read_bytes())
    m=BASE/cfg['frozen_model_manifest']
    check(digest(m)==cfg['frozen_model_manifest_sha256'],'Wrong frozen physical model')
    manifest=json.loads(m.read_bytes())
    for path,h in manifest['source_fields_sha256'].items():
        check(digest(a.cache/path)==h,'Wrong source geometry '+path)
    r=dict(schema='q151-held-fixed-physical-peak-shared-source-v1',stage='signed-parents',parent=plan,
           driver_sha256=digest(Path(__file__)),physical_equilibrium_attempts=0,states={})
    def flush():
        save(a.out/'physical_peaks_shared.json',r)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-peaks-frozen-') as directory:
        preloaded=[Path(k).stem for k in cycle['model_source_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(directory),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from q151_geometry import Q151Geometry
        for k,h in cycle['model_source_sha256'].items():
            check(digest(frozen/k)==h,'Wrong coefficient-producing source '+k)
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Different held model')
        shell=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache);shell._geom=geom
        contact=Contact(shell,p.contact_radial,p.contact_angular,p.radius)
        ex=Experiment(shell,contact,p);W=ex.W;A=ex.constraint_rows
        if getattr(a,'observed_cycle_peak_plan',None) is not None:
            from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
            imported=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),preloaded)
            r['runtime_sources']=imported;flush()
            check(imported['actual_files_match_signed'],'Actual imported code differs from original model')
            r['reference_frame_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=shell.reference_stiffness()))
            r['selection']=plan['surface_selection'];flush()
        check(W.shape==(627,621) and np.linalg.matrix_rank(W)==621,'Unexpected original full allowed tangent')
        check(np.allclose(contact.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9) and
              np.isclose(shell.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Different physical pose or amplitude grid')
        controls=A/np.linalg.norm(A,axis=1)[:,None]
        contacts={}
        for k,(x,d,row) in states.items():
            ue,ge=shell.energy_gradient(x)
            theta=np.deg2rad(row['theta_deg'])
            cp,cg,gd,moment,details=contact.value(x,theta,d,p.penalty)
            C,S=shell.natural_observables+shell.observables@x
            g0=float(np.max(abs(W.T@(ge+cg))))
            check(np.isclose((ue+cp)/1000,row['total_potential_J'],rtol=2.e-7,atol=2.e-10) and
                  np.isclose(moment/1000,row['drive_torque_Nm'],rtol=2.e-7,atol=2.e-9) and
                  np.allclose(-gd,[f['outward_center_force_N'] for f in row['fingers']],rtol=2.e-7,atol=2.e-7) and
                  np.isclose(np.hypot(C,S)/abs(shell.natural_C),row['projected_amplitude_ratio'],rtol=2.e-7,atol=2.e-9)
                  and g0<=p.gtol and ex.pose_branch(x,False)['proper_pose'] and np.max(abs(controls@x))<1.e-7,
                  'The native signed extremum fails its physical replay '+k)
            contacts[k]=(cp,cg,gd,moment)
            r['states'][k]=dict(x_sha256=raw(x),theta_deg=row['theta_deg'],direction=row['direction'],
                    native_projected_inf=g0,native_physical_potential_J=(ue+cp)/1000,
                    native_torque_Nm=moment/1000,native_finger_N=(-gd).tolist(),C_over_C0=float(C/shell.natural_C),
                    amplitude_ratio=float(np.hypot(C,S)/abs(shell.natural_C)),force_area_mm2=[f['active_area_mm2'] for f in details['fingers']])
        src=dict(parameters=cycle['parameters'],A_sha256=raw(A),W_sha256=raw(W),model=cycle['model_source_sha256'],
                 physical_geometry=manifest['source_fields_sha256'],run=plan['run'],zip_sha256=plan['zip_sha256'])
        r['stage']='native-extrema-replayed';flush()
        deadline=time.monotonic()+a.minutes*60
        def guard():
            if time.monotonic()>=deadline:
                raise TimeoutError('Latest tile integration checkpoint retained')
        selected=cfg['rules'][a.rule]
        grid=StreamedShell(shell,SimpleNamespace(geometry=geom),None,selected['kind'],selected['angular'],
                           selected['radial'],selected['cap'],selected['order'],a.grid_dir,0,a.tile_rings,guard)
        try:
            if a.restore:
                check(digest(a.restore)==a.restore_sha256,'Different partial source integral')
            all_fields={k:v[0] for k,v in states.items()}
            values,performance=evaluate_many(grid,all_fields,src,checkpoint=a.out/'partial_source_tiles.npz',
                                             restore=a.restore,save_every=a.save_every)
            r['source_rule']=grid.rule;r['stream_performance']=performance
            for k,(u,g,info) in values.items():
                cp,cg,gd,moment=contacts[k]
                projected=W.T@(g+cg)
                r['states'][k]['source_same_field']=dict(**info,total_potential_J=float((u+cp)/1000),
                    source_projected_inf=float(np.max(abs(projected))),source_projected_l2=float(np.linalg.norm(projected)),
                    stationary_on_source_rule=bool(np.max(abs(projected))<=p.gtol),
                    hand_moment_Nm=moment/1000,hand_force_N=(-gd).tolist())
            r['stage']='complete';flush()
        finally:
            grid.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--observed-cycle-peak-plan',type=Path)
    p.add_argument('--rule',choices=('g3t256','g5t256','g5t512'),default='g5t512')
    p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--save-every',type=int,default=64)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--restore',type=Path)
    p.add_argument('--restore-sha256')
    a=p.parse_args()
    if min(a.tile_rings,a.minutes,a.save_every)<=0 or bool(a.restore)!=bool(a.restore_sha256):
        p.error('Invalid source rule, checkpoint or time budget')
    try:
        return run(a)
    except TimeoutError as err:
        save(a.out/'incomplete.json',dict(stage='time_budget',message=str(err)));return 2


if __name__=='__main__':
    sys.exit(main())
