"""Start the H020 free-pole and H080 fixed/synchronous paths in the full low-order phase chart."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
from time import monotonic
import traceback

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_639_first_return_4f20805d import follow,restore
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.registration)==a.registration_sha256,'Different initial-value problem')
    reg=json.loads(a.registration.read_bytes())
    for k,h in reg['implementations'].items():check(digest(BASE/'scripts'/k)==h,'Different physical path source '+k)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    restore(a,__file__)
    h,gap,end_mode=reg['fixture'];soft=gap=='compliant';free=end_mode=='free'
    check((h,gap,end_mode) in ((.2,'fixed','free'),(.2,'compliant','free'),(.8,'fixed','sync')),'Unknown held fixture')
    if free and a.resume:
        registration=json.loads(a.resume.read_bytes())
        r,z=branch_archive(registration,a.grid_dir/'restart')
        with z:(a.out/'polar_direction.npz').write_bytes(member(z,r,'polar_direction.npz'))
    path=BASE/reg['frame_plan'];check(digest(path)==reg['frame_plan_sha256'],'Different augmented material chart')
    q=json.loads(path.read_bytes())
    for name,hash_value in q['implementations'].items():check(digest(BASE/'scripts'/name)==hash_value,'Different chart source '+name)
    if h==.2:
        from contact_H020_sync_captured_force_Newton_4f20805d import read as measured_frame
        from contact_sync_budget_captured_state_4f20805d import install
        source=measured_frame(q,a.grid_dir/'H020-material',materialize_native=True)
        check(source['h']==h,'Wrong body thickness')
    else:
        from contact_H080_soft_sync45_measured_phase_continue_4f20805d import source as measured_frame
        from contact_H080_fixed_free50_phase_parent_4f20805d import install
        source=measured_frame(q,a.grid_dir/'H080-material')
    F=source['frame'];seven=F['A_sync'];w7=F['W_sync'];H=F['H0']
    check((seven.shape,w7.shape,H.shape)==((7,639),(639,632),(639,639)) and
          {k:raw(F[k]) for k in ('H0','A_sync','W_sync')}==reg['frame_arrays'] and
          len(source['arrays'])==84,'Different archived gauge, natural matrix or material coordinates')
    if free:
        from contact_H080_soft_sync45_release_actual634_4f20805d import polar_frame
        # Releasing only the lower yaw in shape space adds one H0-normalized column.
        # Upper polar control and the two lab-frame spheres remain in the loaded experiment.
        A=seven[:6];W=polar_frame(a.out,seven,w7,H)
        check(np.array_equal(W[:,:632],w7) and W.shape==(639,633) and
              raw(A)==raw(seven[:6]),'Different six-row free-pole body frame')
    else:
        A,W=seven,w7
    native=reg['native_cycle'];rr,z=archive(native,a.grid_dir/'native_history')
    with z:
        check(rr['source_fields_sha256']==source['geometry'] and rr['outputs']['cycle.json']['sha256']==reg['native_cycle_sha256'] and
              rr['outputs']['states.npz']['sha256']==reg['native_states_sha256'],'Different original held cycle')
        cycle=json.loads(member(z,rr,'cycle.json'));old=raw_arrays(z,rr,'states.npz')
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.gap,param.end,param.nr,param.nt,param.K,param.M,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (h,gap,end_mode,16,128,12,8,10.,1.,48,1536,128.,2e-5,2e-5) and old['x'].shape==(145,627) and
          old['d'].shape==(145,2) and (soft or not old['d'].any()) and json.loads(old['metadata'].item())==cycle and
          np.array_equal(old['theta_deg'],[r['theta_deg'] for r in cycle['states']]),'Different play cycle, constraints or directions')
    for k,hash_value in source['geometry'].items():check(digest(a.cache/k)==hash_value,'Different canonical geometry '+k)
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Different frozen source registration')
    model=cycle['model_source_sha256'];limit=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=limit:raise TimeoutError('Retained the actual accepted prefix and any current same-control iterate')
    with tempfile.TemporaryDirectory(prefix='q151-natural-held-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),json.loads(manifest.read_bytes()));sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different loaded material and contact model')
        geom=Q151Geometry.from_cache(a.cache);sh=install(a.cache,a.grid_dir/'registered-native',source,geom)
        top,lower=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==side))[:,None]) for side in (1,-1)]
        actual=top if free else np.vstack((top,lower[-1]))
        check(A.shape==actual.shape and np.max(np.linalg.norm(A-actual,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1e-7,'Different admissible loaded controls')
        def whiten(rows):
            if not free and rows.shape==top.shape:
                check(np.allclose(rows,top,atol=1e-12,rtol=1e-12),'Different released upper rows')
                return None
            check(rows.shape==actual.shape and np.allclose(rows,actual,atol=1e-12,rtol=1e-12),'Different loaded constraints')
            return W
        param.contact_radial,param.contact_angular=96,3072
        param.penalty=reg['penalty']
        check(param.penalty==(128. if soft else 256.),'Different contact penalty')
        cp=Contact(sh,96,3072,param.radius);sh.whitener=whiten
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W if free else None
        masses=[raw(b.weights) for b in cp.bands]
        check(len(masses)==25,'Incomplete own fingertip quadrature')
        model_id=dict(fixture=[h,gap,end_mode],start='natural zero shape and both travels initially zero',native=native['receipt_sha256'],
                      frame=reg['frame_plan_sha256'],geometry=source['geometry'],A=raw(A),W=raw(W),H0=raw(H),
                      source_rule='g5t512',centers=raw(cp.rest_centers),reference_weights=masses,
                      pad=[96,3072,param.penalty],spring_coordinates=2 if soft else 0)
        save(a.out/'own_low_chart_geometry.json',dict(model=model_id,source_seven=raw(seven),source_allowed=raw(w7),
            released_yaw_direction=raw(W[:,-1]) if free else None,shape_coordinates=639,loaded_dimension=W.shape[1]+2*int(soft),
            fine_band_material_nodes=[dict(q=raw(b.q),u=raw(b.u),side=raw(b.side)) for b in cp.bands],
            chart_role='Only the registered material rule, H0 and body frame are inherited. The independent loaded field is not a chronological predecessor.'))
        return follow(a,reg,param,sh,ex,cp,W,geom,old,model_id,guard)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Supply both restart identifiers')
    try:sys.exit(run(a))
    except Exception as error:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(error).__name__,reason=str(error),
                                                     trace=traceback.format_exc()[-5200:]))
        raise
