"""Compare the actual H.4 i59 and i89 held states on the finer moving finger pads."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H040_force_surface_signed_terminals_4f20805d import measured_parent
from contact_thin_compliant_historical_sources_4f20805d import correct_one,recover


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different registration')
    plan=json.loads(a.plan.read_bytes());names=plan['correct']
    check(digest(measured_parent.__code__.co_filename)==plan['branch_loader_sha256']
          and digest(correct_one.__code__.co_filename)==plan['corrector_sha256']
          and digest(BASE/plan['original_producer_plan'])==plan['original_producer_plan_sha256']
          and names==['force_candidate','surface_candidate']
          and (plan['previous_pad'],plan['actual_pad'])==([48,1536],[96,3072]),'Different source or fixture')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    parent={name:measured_parent(plan['parents'][name],a.grid_dir/'signed') for name in names}
    one,two=(parent[name] for name in names);fr=one['frame'];A,W=fr['A'],fr['W'];prior=one['contract']
    check(prior==two['contract'] and one['parameters']==two['parameters'] and
          one['original_source']==two['original_source']==plan['native_source'] and
          all(np.array_equal(fr[k],two['frame'][k]) for k in ('A','W','H0')) and
          all(plan['states'][n]==plan['parents'][n]['original_history'] for n in names),
          'Original physical chart or chronological identity differs')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different registered geometry')
    manifest=json.loads(mf.read_bytes())
    check(prior['geometry']==manifest['source_fields_sha256'],'Different material field')
    for fn,h in prior['geometry'].items():check(digest(a.cache/fn)==h,'Different source '+fn)
    contract=dict(parent_contract=prior,source=plan['native_source'],model=prior['model'],geometry=prior['geometry'],
          A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(fr['H0']),K=12,M=8,h_mm=.4,gap='compliant',end='free',
          contact=[96,3072,128.,1.],source_rule='g5t512',producer_sha256=digest(__file__),
          starting_fields={n:[plan['parents'][n][k] for k in ('summary_sha256','endpoint_sha256','x_sha256','d_sha256')] for n in names})
    identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    receipt=dict(schema='q151-two-signed-H040-histories-on-finer-pads-v1',stage='two actual source fields',
          producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,original=plan['native_source'],
          frame=plan['parents'][names[0]]['physical_frame'],branches={},
          histories={n:dict(origin=plan['states'][n],native=parent[n]['final'],prior_spectrum=parent[n]['spectrum'],
                         native_field_role='signed prior G5 equilibrium with 48x1536 pads') for n in names})
    restored,old=recover(a,plan,receipt)
    if restored:check(all(np.array_equal(restored[k],fr[k]) for k in ('A','W','H0')),'Different partial frame')
    receipt['branches'].update(old.get('branches',{}))
    def flush():save(a.out/'soft_history_summary.json',receipt)
    flush();deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('The separately signed historical fields are resumable')
    from contact_resume_4f20805d import freeze
    with tempfile.TemporaryDirectory(prefix='source-H040-pad-') as work:
        before=[Path(fn).stem for fn in prior['model'] if Path(fn).stem in sys.modules]
        frozen,_=freeze(Path(work),manifest);sys.path.insert(0,str(frozen.resolve()))
        from q151_geometry import Q151Geometry
        from contact_cycle_4f20805d import Experiment,FreeShell,Contact
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        seen=loaded_sources(frozen,prior['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(seen['actual_files_match_signed'],'Different imported mechanics implementation')
        p=argparse.Namespace(**one['parameters'])
        check((p.h,p.K,p.M,p.nr,p.nt,p.gap,p.end,p.radius,p.penalty,p.finger_stiffness,p.gtol,
               p.contact_radial,p.contact_angular)==(.4,12,8,16,128,'compliant','free',10.,128.,1.,2.e-5,48,1536),
              'Different mechanical fixture')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,16,128,12,8,.4,grid_dir=a.grid_dir)
        sh._geom=geom;sh._reference=fr['H0'];cp0=Contact(sh,48,1536,p.radius);cp=Contact(sh,96,3072,p.radius)
        check(np.allclose(cp0.rest_centers,cp.rest_centers,rtol=0,atol=1.e-12),'Sphere rest positions changed')
        def signed_W(rows):
            check(rows.shape==(6,627) and np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,
                  'Different six actual mean pose constraints')
            return W
        sh.whitener=signed_W
        try:ex=Experiment(sh,cp,p)
        finally:del sh.whitener
        check(ex.W is ex.Wrel is W and np.max(abs(A@W/np.linalg.norm(A,axis=1)[:,None]))<1.e-7,'Wrong allowed chart')
        ex.constraint_rows=A;p.contact_radial,p.contact_angular=96,3072
        receipt['reference_arrays']=preserve_arrays(a.out,{k:fr[k] for k in ('A','W','H0')})
        receipt['actual_model_files']=seen
        ctx=SimpleNamespace(p=p,ex=ex,sh=sh,W=W,cp=cp,out=a.out,producer=receipt['producer_sha256'],
                            identity=identity,contract=contract,report=receipt,flush=flush,guard=guard)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.));events=[]
        def record(evt):
            events.append(evt);save(a.out/'material_checks.json',dict(events=events))
        def rule(nt,cap,order,part):
            st=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,part*budget,4,guard)
            if part:st=ShoulderMomentTangent(st,record)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(512,32,5,.7)
        try:
            mixed=rule(256,16,3,.3)
            try:
                controls={};sources={}
                for name in names:
                    src=parent[name];x,d=src['x'],src['d'];prev=src['final'];sf=src['frame']
                    theta=np.deg2rad(plan['states'][name]['theta_deg'])
                    c0=LoadedControl(sh,ex,cp0,W,p,theta,identity+'/coarse');ctrl=LoadedControl(sh,ex,cp,W,p,theta,identity)
                    fields={k:prev[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                    high.bind_signed(x,1000.*prev['shell_J'],sf['shell_gradient'],fields)
                    _,gp,obs=c0.read(high,x,d);_,gc,gd,_,s0=cp0.value(x,theta,d,p.penalty)
                    check(np.allclose(gp,sf['projected_total'],rtol=2.e-7,atol=2.e-9) and
                          np.allclose(gc,sf['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
                          np.allclose(gd,sf['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8) and
                          np.allclose(obs['finger_N'],prev['finger_N'],rtol=2.e-7,atol=2.e-8) and
                          all(np.isclose(obs[k],prev[k],rtol=2.e-7,atol=2.e-10) for k in
                              ('drive_torque_Nm','total_potential_J','projected_C_mm','projected_S_mm','amplitude_ratio')),
                          'Different signed 48x1536 physical field '+name)
                    now=ctrl.read(high,x,d);ec,gc,gd,_,st=cp.value(x,theta,d,p.penalty)
                    fine_g=np.r_[W.T@(sf['shell_gradient']+gc),gd+p.finger_stiffness*d]
                    check(high.traversals==0 and len(fine_g)==623 and np.allclose(now[1],fine_g,rtol=2.e-7,atol=2.e-9),
                          'Different fine-pad force or spring reaction on original x,d')
                    dst=a.out/'branches'/name/'initial_fine_pad';dst.mkdir(parents=True,exist_ok=True)
                    saved=preserve_arrays(dst,dict(contact_gradient=gc,contact_travel_gradient=gd,projected_total=fine_g))
                    receipt['histories'][name]['fine_pad_initial']=dict(observed=now[2],fingers=st['fingers'],
                            prior_fingers=s0['fingers'],shell_traversals=high.traversals,
                            relative_directory=str(dst.relative_to(a.out)),arrays=saved)
                    controls[name]=ctrl;sources[name]=now
                receipt['stage']='both original and finer pad fields saved';flush()
                done=[]
                for name in names:
                    src=parent[name];x,d=src['x'],src['d'];q=plan['states'][name];ctrl=controls[name]
                    z,travel,res=correct_one(ctx,name,q,(x,d,src['final']),ctrl,high,mixed,rule,sources[name])
                    done.append(res['stage']=='complete')
                    if not done[-1]:continue
                    grid=plan['report_face_grids'][name]
                    check(grid==([96,512] if name=='force_candidate' else [48,512]),'Wrong matched surface grid')
                    extra=a.out/'branches'/name/'same_grid_physics.json'
                    if extra.is_file():
                        doc=json.loads(extra.read_bytes())
                        check(doc['identity']==identity and doc['prior_x']==raw(x) and
                              doc['actual_x']==raw(z) and doc['actual_d']==raw(travel) and doc['grid']==grid,
                              'Different retained matched measurements')
                        continue
                    def surface(field,ds,fingers,existing):
                        if grid==[48,512]:return existing
                        items=[('loaded',q['index'],{'fingers':fingers},field,ds)]
                        return envelope(read_level(sh,items,*grid)[0])
                    previous=surface(x,d,src['hand']['fingers'],src['surface'])
                    actual=previous if np.array_equal(x,z) else surface(z,travel,res['hand']['fingers'],res['surface'])
                    gf=res['terminal_arrays']['files']['shell_gradient'];fp=a.out/'branches'/name/gf['path']
                    check(digest(fp)==gf['npz_sha256'],'Different terminal shell derivative')
                    with np.load(fp,allow_pickle=False) as zf:gs=zf['values'].copy()
                    check(raw(gs)==gf['raw_sha256'],'Different final gradient values')
                    _,gc,gd,_,_=cp.value(z,ctrl.theta,travel,p.penalty)
                    doubled=np.r_[W.T@(gs+2*gc),2*gd+p.finger_stiffness*travel]
                    save(extra,dict(identity=identity,prior_x=raw(x),actual_x=raw(z),actual_d=raw(travel),grid=grid,
                        prior=previous,actual=actual,adjacent=difference(previous,actual),
                        previous_same_field_48_to_96=difference(src['surface'],previous) if grid[0]==96 else None,
                        current_same_field_48_to_96=difference(res['surface'],actual) if grid[0]==96 else None,
                        same_field_kp256_projected_inf=float(max(abs(doubled))),
                        base_penalty_N_mm3=p.penalty,same_field_extra_shell_traversals=0))
                receipt['stage']='complete' if all(done) else 'one or more actual finer-pad fields unresolved';flush()
                return 0 if all(done) else 2
            finally:mixed.stream.close()
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('cache','grid-dir','out','plan'):ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--kernel-cache-mib',type=float,default=6500.)
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--resume-artifact-id',type=int)
    ap.add_argument('--resume-zip-sha256')
    a=ap.parse_args()
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256):ap.error('A resumed archive needs its original SHA')
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:]));raise
