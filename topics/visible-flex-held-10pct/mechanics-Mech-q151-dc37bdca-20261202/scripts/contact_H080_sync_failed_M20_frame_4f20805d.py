"""Restore the measured seven-control M20 chart produced before the first nonlinear update."""
from hashlib import sha256
from io import BytesIO
import json
import subprocess
import sys
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_H040_force_surface_signed_terminals_4f20805d import branch_archive
from contact_source_path_inputs_4f20805d import member


def failed_frame(registration,anchor,old_plan_sha256,folder,output=None):
    run,archive=branch_archive(registration,folder)
    with archive as z:
        sm=json.loads(member(z,run,'ritz_summary.json'))
        detail=json.loads(member(z,run,'ritz_result.json'))
        error=json.loads(member(z,run,'failure_small.json'))
        check(sm['stage']==detail['stage']=='actual target residual measured' and
              sm['parent']==detail['parent']==anchor and
              sm['producer_sha256']==detail['producer_sha256']==run['script_sha256']==registration['producer_sha256'] and
              sm['plan_sha256']==detail['plan_sha256']==old_plan_sha256 and
              run['outputs']['ritz_result.json']['sha256']==sm['detailed_sha256']==registration['detailed_sha256'] and
              run['outputs']['ritz_summary.json']['sha256']==registration['summary_sha256'] and
              run['outputs']['failure_small.json']['sha256']==registration['failure_sha256'] and
              'progress.json' not in run['outputs'] and not any(n.startswith(('states/','completed/')) for n in z.namelist()) and
              error['type']=='ValueError' and error['message']=='Different enriched shell chart or spring coordinates' and
              any((f['file'],f['function'])==('contact_held_actual_fine_direction_4f20805d.py','correct') for f in error['frames']),
              'Wrong failed producer, nonlinear stage, or recorded exception')
        check(sm['initial']==detail['initial'] and sm['inclusion']==detail['inclusion'] and
              (sm['fixed_K'],sm['old_M'],sm['target_M'],sm['old_full_allowed'],sm['fine_full_allowed'])==(24,16,20,2384,2960),
              'Wrong signed M16 to M20 transfer')
        frame=sm['target_frame'];refs=frame['files']
        check(frame==detail['target_frame'] and sm['target_frame_identity']=={k:v for k,v in frame.items() if k!='files'},
              'Target-frame declarations disagree')
        n=2967; names={'A'}|{f'{key}_rows_{j}' for key in ('W','H0') for j in range(0,n,128)}
        check(set(refs)==names,'Incomplete signed M20 frame')
        def read(name,shape):
            r=refs[name];path='reference_arrays/'+name+'.npz'
            check(r['path']==path and r['npz_sha256']==run['outputs'][path]['sha256'],'Wrong matrix member '+name)
            data=member(z,run,path)
            with np.load(BytesIO(data),allow_pickle=False) as stored:
                check(stored.files==['values'],'Wrong NPZ members '+name)
                a=stored['values']
            check(a.dtype==np.float64 and a.shape==shape and list(shape)==r['shape'] and
                  raw(a)==r['raw_sha256']==run['outputs'][path]['npy_raw_payload_sha256']['values.npy'],
                  'Wrong matrix data '+name)
            if output is not None:
                dst=output/path;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(data)
            return a
        A=read('A',(7,n));arrays={'A':A}
        for key,width in [('W',2960),('H0',n)]:
            M=np.empty((n,width))
            for start in range(0,n,128):
                rows=min(128,n-start);M[start:start+rows]=read(f'{key}_rows_{start}',(rows,width))
            arrays[key]=M
    check(all(raw(v)==frame[k+'_sha256'] for k,v in arrays.items()) and
          frame['W_sha256']==sm['inclusion']['fine_W_sha256'] and
          sm['initial']['actual']['finger_travel_mm']==[0.,0.] and sm['initial']['retained_full_2384_inf']<=2.e-5 and
          sm['initial']['new_shell_576_inf']==sm['initial']['actual']['projected_inf']>2.e-5,
          'Saved chart or the measured unbalanced initial field changed')
    return arrays,frame,sm,error


def accepted_archive(a,anchor,worker_sha,frame,plan_sha):
    if not a.resume_artifact_id:return None
    folder=a.grid_dir/'actual-ritz-partial';folder.mkdir(exist_ok=True)
    path=folder/(str(a.resume_artifact_id)+'.zip')
    if not path.is_file():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(path)==a.resume_zip_sha256,'Different resumed M20 optimizer ZIP')
    with ZipFile(path) as z:
        sm=json.loads(z.read('ritz_summary.json'));pt=json.loads(z.read('progress.json'))
        check(sm['parent']==anchor and sm['producer_sha256']==worker_sha and sm['plan_sha256']==plan_sha and
              sm['target_frame_identity']=={k:v for k,v in frame.items() if k!='files'} and
              pt['origin']==anchor and pt['state_sha256']==a.resume_sha256 and
              pt['file']=='states/'+a.resume_sha256+'.npz' and sha256(z.read(pt['file'])).hexdigest()==a.resume_sha256,
              'This accepted nonlinear state belongs to another chart or producer')
    return path


def frame_receipt(plan,folder):
    from types import SimpleNamespace
    from contact_H080_fixed_sync_M20_source_descent_4f20805d import correct
    from contact_F15_M16_M20_order_map_4f20805d import coordinate_indices
    q=json.loads(plan.read_bytes())
    a,frame,s,err=failed_frame(q['failed_registration'],q['anchor'],q['original_plan_sha256'],folder)
    def label(m):
        n=24*(2*m+1)*3
        labels=np.r_[0,np.repeat(np.arange(1,m+1),2)]
        return SimpleNamespace(K=24,M=m,size=n+15,enrichment=list(range(15)),angles=tuple(range(15,180,15)),
                               basis=SimpleNamespace(m=labels,shape=(2*m+1,24,3),size=n))
    kept,added=coordinate_indices(label(16),label(20))
    W=a['W'];old_raw=raw(W[kept,:2384])
    check(old_raw==s['inclusion']['old_W_sha256'] and np.count_nonzero(W[added,:2384])==0,
          'Embedded columns do not reproduce the registered parent W')
    rows=a['A']/np.linalg.norm(a['A'],axis=1)[:,None]
    constraint=float(np.max(abs(rows@W)))
    check(constraint<1.e-7,'Restored W violates the seven physical controls')
    ctl=SimpleNamespace(W=W,A=a['A'],soft=False,p=SimpleNamespace(end='sync'),allowed=lambda ob:True)
    x=np.zeros(2967);d=np.zeros(2);here=(0.,np.zeros(2960),{})
    xx,dd,result=correct(ctl,None,x,d,here,None,None,lambda:None)
    check(result is here and np.array_equal(xx,x) and np.array_equal(dd,d),'Corrector shape interface rejected the true registered frame')
    return dict(schema='q151-actual-failed-H080-M20-frame-reception-v1',registration=q['failed_registration'],
                actual_source_M16=q['anchor'],stage=s['stage'],old_failure=err,
                frame={k:dict(shape=list(v.shape),raw_sha256=raw(v)) for k,v in a.items()},files=len(frame['files']),
                original_2384_columns_raw_sha256=old_raw,coefficient_injection_zero_count=int(np.count_nonzero(W[added,:2384])),
                seven_rows_on_W_max_abs=constraint,source_fingerprint=s['inclusion'],two_fixed_travels=s['fixed_travel_mm'],
                actual_m16_residual_after_inclusion=s['initial']['retained_full_2384_inf'],
                actual_m20_residual_on_576_new_directions=s['initial']['new_shell_576_inf'],
                initial_on_current_2960=s['initial']['actual'],corrector_fixed_sync_dimension_interface_test=True,
                nonlinear_accepted_steps=0,new_physical_equilibria=0,new_H0_assemblies=0,new_target_whitenings=0,
                scope='The interface test uses a stationary test vector on the archived matrix dimensions. The measured nonzero added force comes from the original G5 source result before the dimension error. The current target equilibrium and spectrum require the resumed calculation.')


if __name__=='__main__':
    import argparse
    from pathlib import Path
    from contact_F15_30deg_fine_4f20805d import save
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','archives','out'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    save(args.out,frame_receipt(args.plan,args.archives))

