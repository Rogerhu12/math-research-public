"""Follow the compliant or fixed waist grip on the H040 shell with a lower pole free to rotate."""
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
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_639_first_return_4f20805d import follow,restore


def run(a):
    from contact_H040_two_actual_623_phase_parents_4f20805d import geometry_arrays,install
    from contact_resume_4f20805d import freeze
    check(digest(a.registration)==a.registration_sha256,'Different path registration')
    reg=json.loads(a.registration.read_bytes())
    check(reg['gap']=='compliant','Expected the compliant lower-free fixture')
    attempt=reg['previous_attempt'];path=BASE/attempt['receipt_path']
    check(digest(path)==attempt['receipt_sha256'],'Changed previous attempt')
    prior=json.loads(path.read_bytes())
    check(prior['case']==attempt['case'] and prior['solver_step']=='failure' and
          prior['script_sha256']==attempt['original_script_sha256'] and
          set(prior['outputs'])=={'failure_small.json','W1_native_material_capture/capture.json'} and
          prior['outputs']['failure_small.json']['sha256']==attempt['failure_sha256'],
          'Different prehistory failure')
    for k,h in reg['implementations'].items():check(digest(BASE/'scripts'/k)==h,'Different physical implementation '+k)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    restore(a,__file__)
    native=reg['native_cycle'];nr,pack=archive(native,a.grid_dir/'native_history')
    with pack as z:
        check(nr['outputs']['cycle.json']['sha256']==reg['native_cycle_sha256'] and
              nr['outputs']['states.npz']['sha256']==reg['native_states_sha256'],'Different historical state bank')
        cycle=json.loads(member(z,nr,'cycle.json'));old=raw_arrays(z,nr,'states.npz')
    param=argparse.Namespace(**cycle['parameters'])
    gap=reg['gap'];soft=gap=='compliant'
    check(gap in ('fixed','compliant') and
          (param.h,param.gap,param.end,param.nr,param.nt,param.K,param.M,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.4,gap,'free',16,128,12,8,10.,1.,48,1536,128.,2e-5,2e-5) and
          old['x'].shape==(145,627) and old['d'].shape==(145,2) and json.loads(old['metadata'].item())==cycle and
          (soft or not old['d'].any()) and np.array_equal(old['theta_deg'],[v['theta_deg'] for v in cycle['states']]),
          'Different natural shell, loaded fixture, motions or original angle bank')
    owner=reg['frame_from_275'];rr,pack=branch_archive(owner,a.grid_dir/'registered_frame')
    with pack as z:
        doc=json.loads(member(z,rr,'frame.json'));t=json.loads(member(z,rr,'fields/surface_candidate/terminal.json'))
        check(rr['script_sha256']==owner['producer_sha256'] and rr['source_fields_sha256']==nr['source_fields_sha256'] and
              rr['outputs']['frame.json']['sha256']==owner['frame_sha256'] and
              rr['outputs']['fields/surface_candidate/terminal.json']['sha256']==owner['terminal_sha256'] and
              t['stage']=='accepted source, independent rules and peaks' and
              (t['origin']['index'],t['origin']['direction'],t['origin']['theta_deg'],t['full_allowed'])==(89,'decreasing',275.,635),
              'Different registered 0.4 mm body frame owner')
        def read(rec,prefix=''):
            key=prefix+rec['path'];v=raw_arrays(z,rr,key)['values']
            check(rr['outputs'][key]['sha256']==rec['npz_sha256'] and raw(v)==rec['raw_sha256'] and list(v.shape)==rec['shape'],
                  'Different physical array '+key)
            return v
        F={k:read(v) for k,v in doc['arrays'].items()}
        if soft:
            prefix='fields/surface_candidate/'
            last=raw_arrays(z,rr,prefix+t['endpoint']);xo,do=last['x'],last['d']
            G={k:read(v,prefix) for k,v in t['gradient_arrays'].items()}
            check(rr['outputs'][prefix+t['endpoint']]['sha256']==t['endpoint_sha256'] and
                  raw(xo)==t['final']['x_sha256'] and raw(do)==t['final']['d_sha256'] and
                  G['shell_gradient'].shape==G['contact_gradient'].shape==(639,) and G['projected_total'].shape==(635,),
                  'Different independent compliant 275 degree reference')
    A,W,H=F['A'],F['W'],F['H0']
    if not soft:
        guide=reg['fixed_penalty_reference'];path=BASE/guide['progress']
        check(digest(path)==guide['progress_sha256'],'Different independent 75 degree reference')
        original=json.loads(path.read_bytes())['model_contract']
        check((original['theta_deg'],original['gap'],original['end'],original['contact_radial'],
               original['contact_angular'],original['penalty'])==(75.,'fixed','free',96,3072,reg['target_penalty']),
              'Different contact rule at the independent fixed-finger reference')
    cap=reg['capture']
    check((A.shape,W.shape,H.shape)==((6,639),(639,633),(639,639)) and
          {k:raw(v) for k,v in F.items()}==reg['frame_arrays'] and
          doc['owner']['native_geometry']==cap['capture_sha256'],'Different six-row 639-coordinate frame')
    names,values=geometry_arrays(cap,a.grid_dir/'registered_material',a.grid_dir)
    check(names[15:]==doc['owner']['new_labels'] and
          {k:raw(values['triangle_'+k]) for k in names[15:]}==doc['owner']['new_triangles'],
          'Different twelve direct material columns')
    regular=json.loads(DEFAULT.read_bytes());source=BASE/regular['frozen_model_manifest']
    check(digest(source)==regular['frozen_model_manifest_sha256'],'Different frozen model registration')
    manifest=json.loads(source.read_bytes());geometry=nr['source_fields_sha256'];model=cycle['model_source_sha256']
    for k,h in geometry.items():check(digest(a.cache/k)==h,'Changed natural geometry '+k)
    limit=monotonic()+a.minutes*60.
    def guard():
        if monotonic()>=limit:raise TimeoutError('Recorded the chronological accepted nodes and latest same-control iterate')
    with tempfile.TemporaryDirectory(prefix='q151-h040-first-return-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different executed shell or hand')
        geom=Q151Geometry.from_cache(a.cache);base=FreeShell(a.cache,16,128,12,8,.4,grid_dir=a.grid_dir)
        sh=install(base,TiledGeometry(geom),values,names);base._reference=H[:627,:627];sh._reference=H
        top=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==1))[:,None])
        check(np.max(np.linalg.norm(A-top,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(abs((top/np.linalg.norm(top,axis=1)[:,None])@W))<1e-7,'Different physical pole pose')
        def whiten(rows):
            check(rows.shape==top.shape and np.allclose(rows,top,rtol=1e-12,atol=1e-12),'Different six constrained rows')
            return W
        param.contact_radial,param.contact_angular=96,3072
        source_params=reg['measured_source_parameters'];path=BASE/source_params['path']
        args=rr['job']['args']
        check(args[args.index('--plan')+1]=='{task}/'+source_params['path'] and
              digest(path)==source_params['sha256']==args[args.index('--plan-sha256')+1],
              'Different measured reference parameters')
        measured=json.loads(path.read_bytes())['native_physical_parameters']
        check(measured['penalty']==reg['target_penalty']==param.penalty and
              measured['finger_stiffness']==param.finger_stiffness and
              (measured['h'],measured['gap'],measured['end'])==(.4,'compliant','free'),
              'Different source parameters at the reference state')
        param.penalty=measured['penalty']
        param.finger_stiffness=measured['finger_stiffness']
        check(param.penalty==(128. if soft else 256.),'Different registered penalty')
        cp=Contact(sh,96,3072,param.radius)
        sh.whitener=whiten
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        masses=[raw(b.weights) for b in cp.bands]
        check(len(masses)==25,'Incomplete refined finger quadrature')
        info=dict(native=native,frame_document=owner['frame_sha256'],geometry_capture=cap['capture_sha256'],
                  reference_weights=masses,centers=raw(cp.rest_centers),fine_band_material_nodes=[
                      dict(q=raw(b.q),u=raw(b.u),side=raw(b.side)) for b in cp.bands])
        if soft:
            final=t['final'];near=ShellRule(None,'g5t512')
            near.bind_signed(xo,1000*final['shell_J'],G['shell_gradient'],{k:final[k] for k in
                            ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            c=last['metadata'].item();contract=json.loads(c)['model_contract']
            theta=np.deg2rad(275.)
            contract_hash=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            check(contract_hash==source_params['owner'] and float(theta).hex()==source_params['theta_hex'] and
                  t['operator']==source_params['operator'],'Different source state or angle')
            ref=LoadedControl(sh,ex,cp,W,param,theta,contract_hash)
            _,g,o=ref.read(near,xo,do)
            E,gc,gd,moment,stats=cp.value(xo,theta,do,param.penalty)
            vectors={'projected_total':g,'contact_gradient':gc,'contact_travel_gradient':gd,
                     'spring_gradient':param.finger_stiffness*do}
            differences={k:dict(actual=raw(v),reference=raw(G[k]),max_abs=float(np.max(abs(v-G[k]))),
                                agrees=bool(np.allclose(v,G[k],rtol=2e-7,atol=2e-8))) for k,v in vectors.items()}
            observed=['x_sha256','d_sha256','projected_inf','projected_l2','finger_N','finger_area_mm2',
                      'finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
                      'contact_J','finger_J','total_potential_J','constraint_residual','proper_pose']
            replay=dict(owner=contract_hash,theta_hex=float(theta).hex(),penalty_repr=repr(param.penalty),
                        stiffness_repr=repr(param.finger_stiffness),operator=o['operator_identity'],
                        expected_operator=t['operator'],permitted_pose=bool(ref.allowed(o)),
                        source_traversals=near.traversals,source_shell_gradient=raw(G['shell_gradient']),
                        observed={k:o[k] for k in observed},reference={k:final[k] for k in observed},
                        gradients=differences,contact_geometry=info,
                        runtime={k:os.environ.get(k) for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})
            save(a.out/'independent_275_replay.json',replay)
            check(near.traversals==0 and t['operator']==o['operator_identity'] and ref.allowed(o) and
                  all(np.allclose(v,G[k],rtol=2e-7,atol=2e-8) for k,v in [('projected_total',g),('contact_gradient',gc),
                    ('contact_travel_gradient',gd),('spring_gradient',param.finger_stiffness*do)]) and
                  np.allclose(o['finger_N'],final['finger_N'],atol=2e-8,rtol=2e-7) and
                  abs(o['upper_drive_torque_Nm']-final['upper_drive_torque_Nm'])<3e-8,
                  'Different registered independent 275 degree contact and source')
            info['independent_275']=dict(endpoint=t['endpoint_sha256'],actual=o,source_traversals=near.traversals,role='field readback')
        save(a.out/'source_geometry_and_contact.json',info)
        model_id=dict(fixture='H040-'+gap+'-free',start='natural A at zero with both travels zero',
            native=native['receipt_sha256'],capture=cap['capture_sha256'],frame=owner['frame_sha256'],
            geometry=geometry,A=raw(A),W=raw(W),H0=raw(H),source_rule='g5t512',pad=[96,3072,param.penalty],
            centers=raw(cp.rest_centers),reference_weights=masses,spring_coordinates=2 if soft else 0)
        return follow(a,reg,param,sh,ex,cp,W,geom,old,model_id,guard)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','cache','registration'):parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Supply both restart identifiers')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,error=str(exc),
                                                    trace=traceback.format_exc()[-5200:]))
        raise
