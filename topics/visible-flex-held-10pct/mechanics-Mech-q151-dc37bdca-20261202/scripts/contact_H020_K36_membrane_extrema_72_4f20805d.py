"""Retain the outgoing K36 equilibrium and add independent material patches at measured membrane extrema."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_F15_native_frame_replay_4f20805d import preserve_arrays
from contact_measured_finer_pad_field_4f20805d import load_field,reconstruct_shell

def restore(a):
    if not a.resume:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    check(digest(a.resume)==a.resume_sha256,'Different continuation registration')
    rec=json.loads(a.resume.read_bytes());run,arc=branch_archive(rec,a.grid_dir/'partial')
    with arc as z:
        doc=json.loads(member(z,run,'pressure_summary.json'))
        check(doc['plan']==a.plan_sha256 and doc['producer']==digest(__file__)==run['script_sha256'],'Different physical continuation')
        names=set(z.namelist())
        for key in run['outputs']:
            rel=Path(key)
            if rel.is_absolute() or '..' in rel.parts or rel.suffix not in ('.npz','.json'):continue
            if key in ('pressure_summary.json','same_state.json') or rel.parts[0] in ('reference','screen','field'):
                check(key in names,'A required numerical continuation member is missing '+key)
                dest=a.out/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,run,key))


def saved(folder,owner,compute):
    registry=folder/'identity.json'
    if registry.exists():
        doc=json.loads(registry.read_bytes());check(doc['owner']==owner,'Changed mathematical field or rule')
        arrays={}
        for key,ref in doc['arrays'].items():
            file=folder/ref['path'];check(digest(file)==ref['npz_sha256'],'Different archived calculation '+key)
            with np.load(file,allow_pickle=False) as f:v=f['values'].copy()
            check(list(v.shape)==ref['shape'] and raw(v)==ref['raw_sha256'],'Incorrect archived array '+key)
            arrays[key]=v
        return arrays,doc['info']
    folder.mkdir(parents=True,exist_ok=True);arrays,info=compute()
    save(registry,dict(owner=owner,info=info,arrays=preserve_arrays(folder,arrays)))
    return arrays,info


def frame(shell,bulk,foot,A0,W0,H0,source_map,guard):
    from contact_pressure_retained_phase_frame_4f20805d import material_border
    from q151_ritz import D
    guard();cross,small=material_border(bulk,foot)
    G=W0.T@(H0@W0);G=(G+G.T)/2;P=W0.T@cross
    try:
        cf=cho_factor(G,lower=True,check_finite=False)
        lift=cho_solve(cf,P,check_finite=False)
        sub=small-P.T@lift;sub=(sub+sub.T)/2;e,V=np.linalg.eigh(sub)
        scale=np.finfo(float).eps*foot.size*32*max(1.,np.linalg.norm(small,2),np.linalg.norm(P.T@lift,2))
        resolved=bool(np.isfinite(e).all() and e[0]>scale)
    except np.linalg.LinAlgError:
        e=np.empty(0);scale=None;resolved=False
    if resolved:
        local=V/np.sqrt(e);top=-W0@(lift@local)
    else:
        local=source_map;top=np.zeros((len(W0),foot.size))
    H=np.block([[H0,cross],[cross.T,small]])
    action=shell.hessian_action(np.zeros(shell.size));checks=[]
    for k in (.619,1.117):
        guard();v=np.cos(k*(1+np.arange(shell.size)));v/=np.linalg.norm(v)
        exact=action(v);err=float(np.linalg.norm(H@v-exact)/np.linalg.norm(exact));checks.append(err)
        check(err<2e-8,'New complete physical natural Hessian differs from the Koiter action')
    a=shell.frame(((shell.grid.d<=.1*D)&(shell.grid.side==1))[:,None])
    check(a.shape==(6,len(H)) and np.max(abs(a[:,len(H0):]))==0 and
          max(np.linalg.norm(a[:,:len(H0)]-A0,axis=1)/np.linalg.norm(A0,axis=1))<2e-10,'The waist trial fields changed an upper control row')
    return dict(cross=cross,small=small,local=local,top=top),dict(common_native_metric=bool(resolved),native_schur_eigenvalues=e.tolist(),
            native_resolution=scale,original_A=raw(A0),original_W=raw(W0),original_H0=raw(H0),full_natural_HVP_relative=checks,
            scope='Literal old columns and all new physical fields are retained. When the original native reference cannot separate them, the G5 local reference is used and common-native metric resolution remains open.')


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_source_path_inputs_4f20805d import archive,member
    check(digest(a.plan)==a.plan_sha256,'Different registered membrane fields')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for key,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/key)==h,'Different implementation '+key)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    sm,_,original,prior,phys,x,d,gs,_,_=load_field(plan,a.grid_dir/'registered-fields')
    f=sm['final'];A0,W0,H0=[gs[k] for k in ('A','W','H0')]
    check((q['h_mm'],q['theta_deg'],q['index'],q['direction'])==(.2,295.,59,'increasing') and
          (sm['old_K'],sm['target_K'],sm['fixed_M'],sm['retained_enrichment'])==(32,36,8,27) and
          sm['target_frame_identity']==plan['frame_identity'] and sm['face_comparison_grid']==[48,512] and
          (prior['gap'],prior['end'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
          ('compliant','free',96,3072,128.) and all(r['stationary'] for r in sm['source_axes'].values()),
          'Incorrect outgoing K36 field or physical rules')
    env=json.loads(DEFAULT.read_bytes());mp=BASE/env['frozen_model_manifest']
    check(digest(mp)==env['frozen_model_manifest_sha256'],'Different material model manifest')
    manifest=json.loads(mp.read_bytes());check(manifest['source_fields_sha256']==original['geometry'],'Different registered material')
    gp=BASE/plan['geometry_plan'];check(digest(gp)==plan['geometry_plan_sha256'],'Different retained material chart')
    geometry_plan=json.loads(gp.read_bytes())
    for key,h in original['geometry'].items():
        check(digest(a.cache/key)==h,'Different material source '+key)
    path=a.out/'pressure_summary.json'
    doc=json.loads(path.read_bytes()) if path.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),anchor=q,stage='registered K36 equilibrium')
    check((doc['plan'],doc['producer'],doc['anchor'])==(a.plan_sha256,digest(__file__),q),'Different continuation')
    save(path,doc);end=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=end:raise TimeoutError('Retain completed new virtual work, reference border and accepted physical state')
    with tempfile.TemporaryDirectory(prefix='q151-k36-membrane-') as td:
        imported=[Path(k).stem for k in original['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_H020_phase_radial_chart_4f20805d import enrich_radial_chart as k20
        from contact_H020_phase_K24_radial_chart_4f20805d import enrich_radial_chart as k24
        from contact_H020_phase_K28_radial_chart_4f20805d import enrich_radial_chart as k28
        from contact_H020_phase_K32_radial_chart_4f20805d import enrich_radial_chart as k32
        from contact_H020_phase_K36_radial_chart_4f20805d import enrich_radial_chart as k36
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
        from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_H020_K36_membrane_stationary_4f20805d import stationary_field
        from contact_held_private_tile_transport_4f20805d import attach
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        check(loaded_sources(frozen,original['model'],(FreeShell,Contact,Experiment,Q151Geometry),imported)['actual_files_match_signed'],'Different original model')
        spec=geometry_plan['anchor']
        rr,pack=archive(spec,a.grid_dir/'registered-fields')
        with pack as z:
            source=json.loads(member(z,rr,'ritz_summary.json'))
            check(rr['outputs']['ritz_summary.json']['sha256']==spec['summary_sha256'] and source['target_allowed']==839,'Different K16 phase source')
        bulk,geom=reconstruct_shell(geometry_plan,source,original,phys,{'H0':None},a.cache,a.grid_dir,guard)
        p=argparse.Namespace(**phys);theta=float(np.deg2rad(q['theta_deg']))
        check((p.h,p.gap,p.end,p.finger_stiffness,p.radius,p.gtol,p.penalty)==(.2,'compliant','free',1.,10.,2e-5,128.),'Different springs or tolerances')
        p.contact_radial,p.contact_angular=96,3072
        for order,build in ((20,k20),(24,k24),(28,k28),(32,k32),(36,k36)):
            b=FreeShell(a.cache,16,128,order,8,.2,grid_dir=a.grid_dir);b._geom=bulk._geom
            bulk,_,_=build(bulk,b)
        bulk._reference=H0
        check((bulk.size,bulk.K,bulk.M)==(1863,36,8) and W0.shape==(1863,1857) and A0.shape==(6,1863) and len(bulk.basis.extra)==27,
              'Incorrect restored radial space')
        fcp=Contact(bulk,96,3072,10.)
        ce,cg,gd,mo,st=fcp.value(x,theta,d,p.penalty)
        fingers=sm['current_hand']['fingers']
        check(np.allclose(cg,gs['contact_gradient'],rtol=2e-7,atol=2e-8) and np.allclose(gd,gs['contact_travel_gradient'],rtol=2e-7,atol=2e-8)
              and abs(ce/1000-f['contact_J'])<2e-10 and abs(mo/1000-f['drive_torque_Nm'])<2e-8 and
              [row['active_nodes'] for row in st['fingers']]==[row['active_nodes'] for row in fingers],
              'Different K36 loaded contact or lower boundary')
        measured=sm['current_material_locations']
        check(measured['controlling']['middle_max_abs']==['middle_min'] and measured['x_sha256']==raw(x)
              and [measured['signed_principal_extrema'][k] for k in ('middle_min','middle_max')]==plan['signed_membrane_peaks'],
              'Different measured signed membrane peaks')
        centers=[]
        for label,point in zip(('compressive','tensile'),plan['signed_membrane_peaks']):
            distances=point['current_midsurface_chord_to_pressure_peak_mm']
            nearest=min(measured['fingers'],key=lambda r:distances[r['label']])
            for phase in (0,1):
                m=dict(chart=point['chart'],side=point['side'],q=point['q'],u=(point['u_rad']+phase*np.pi)%(2*np.pi))
                centers.append(dict(label=label+('_opposite' if phase else ''),pressure_peak_material=m,area_mm2=nearest['area_mm2']))
        foot=Footprints.from_pressure(bulk,centers,[5.])
        check(foot.size==72,'Different membrane-local trial coordinates')
        shell=augmented_shell(bulk,foot);cp=augmented_contact(fcp,shell,foot);z=np.r_[x,np.zeros(foot.size)]
        add_contact,cinfo=contact_terms(fcp,x,theta,d,p,foot)
        _,gc,travel,_,_=cp.value(z,theta,d,p.penalty)
        check(np.allclose(gc[:len(x)],cg,rtol=2e-7,atol=2e-8) and np.allclose(gc[len(x):],add_contact,rtol=2e-9,atol=2e-10)
              and np.allclose(travel,gd,rtol=2e-7,atol=2e-8),'Different embedded contact gradient')
        direction=np.random.default_rng(15136).normal(size=foot.size);direction/=np.linalg.norm(direction)
        owner=dict(origin=q['endpoint_sha256'],x=raw(x),d=raw(d),plan=a.plan_sha256,patches=foot.patches,source='g5t512')
        def new_work():
            g,G,L,info=shell_terms(bulk,x,foot,RadialRule(geom,5,512,32),512,direction)
            fd=info['central_shell_action_Nmm'];force=info['source_action_Nmm']
            check(abs(force-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(force)),'Independent pressure virtual work disagrees')
            return dict(g=g,gram=G,source_map=L),info
        partial,virtual=saved(a.out/'screen',owner,new_work)
        mats,metric=saved(a.out/'reference',owner,lambda:frame(shell,bulk,foot,A0,W0,H0,partial['source_map'],guard))
        n=len(x);W=np.block([[W0,mats['top']],[np.zeros((foot.size,W0.shape[1])),mats['local']]])
        H=np.block([[H0,mats['cross']],[mats['cross'].T,mats['small']]]);shell._reference=H
        A=np.column_stack((A0,np.zeros((6,foot.size))))
        check(W.shape==(1935,1929) and np.array_equal(W[:n,:1857],W0) and not W[n:,:1857].any()
              and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Lost original admissible columns or upper constraints')
        def reuse(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Different upper frame')
            return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ex.W=ex.Wrel=W;ex.constraint_rows=A
        contract=dict(origin=q['endpoint_sha256'],original_operator=sm['final']['operator_identity'],A=raw(A),W=raw(W),H0=raw(H),patches=foot.patches,
                      physical=1935,allowed_shell=1929,spring_coordinates=2,source='g5t512',common_face=[48,512],plan=a.plan_sha256)
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        def record(v):
            with (a.out/'material_tangent.jsonl').open('a',encoding='utf-8') as out:out.write(json.dumps(v)+'\n')
        budget=a.kernel_cache_mib
        def rule(order,nt,cap,share):
            st=PhasePressureStream(bulk,foot,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if share:attach(st,a.grid_dir,budget*share,dict(plan=a.plan_sha256,frame=raw(W),order=order,angular=nt),guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        old_face=dict(grid=[48,512],coordinates=sm['current_peak_coordinates'],envelope={k:v['fine'] for k,v in sm['face_adjacent'].items()},**sm['face_sampling'])
        try:
            total=np.r_[gs['shell_gradient'],partial['g']]
            high.bind_signed(z,1000*f['shell_J'],total,{k:f[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            start=ctrl.read(high,z,d);external=np.r_[start[1][:1857],start[1][-2:]]
            check(high.traversals==0 and start[1].shape==(1931,) and np.allclose(external,gs['projected_total'],rtol=2e-7,atol=2e-8)
                  and abs(start[2]['total_potential_J']-f['total_potential_J'])<2e-10,'Zero embedding changed force, potential or physical position')
            hits={}
            for name,pos in sm['current_peak_coordinates'].items():
                val=foot.scalar_jets(pos['chart'],np.array([pos['q']]),np.array([pos['u_rad']]),pos['side'])
                hits[name]=dict(material=pos,window=val[0,0,::6].tolist(),any_displacement_or_derivative=bool(np.any(val)))
            save(a.out/'same_state.json',dict(origin=q,original=f,initial=start[2],new_work=start[1][1857:-2].tolist(),
                 original_residual_inf=float(np.max(abs(external))),central_shell_action=virtual,contact_action=cinfo,peak_coverage=hits,
                 natural_metric=metric,old_peak_locations=sm['current_peak_coordinates'],old_shell_gradient_reused=True,added_shell_gradient_recomputed=True))
            doc.update(stage='complete K36 field and 72 added independent membrane-peak directions',frame=contract,same_state_sha256=digest(a.out/'same_state.json'),
                       added_residual=float(np.max(abs(start[1][1857:-2]))));save(path,doc)
            terminal=stationary_field(a.out/'field',ctrl,high,start,(z,d),q,contract,guard,rule,old_face,[(3,512,16),(5,256,32)])
            doc.update(stage=terminal['stage'],terminal_sha256=digest(a.out/'field'/'terminal.json'),final=terminal['final'],
                       full_loaded_spectrum=terminal.get('spectrum_head'),common_native_metric=metric['common_native_metric'],
                       endpoint=terminal['endpoint'],endpoint_sha256=terminal['endpoint_sha256'])
            if 'face' in terminal:
                doc['same_48_by_512']=difference(old_face['envelope'],terminal['face']['envelope'])
                doc['held_quantities']=compare_values(f,terminal['final'])
                doc['face_axes']={k:terminal['face'][k] for k in ('radial','angular')}
                with np.load(a.out/'field'/terminal['endpoint'],allow_pickle=False) as saved_state:
                    last_x=saved_state['x'].copy()
                check(raw(last_x)==terminal['final']['x_sha256'],'Changed corrected membrane field')
                doc['material_locations']=read_locations(shell,last_x,terminal['face']['coordinates'],terminal['hand']['fingers'],raw(last_x))
            save(path,doc);return 0 if terminal['stage']=='complete' else 2
        finally:high.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.);a=parser.parse_args()
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-6500:]))
        raise


if __name__=='__main__':sys.exit(main())
