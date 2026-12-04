"""Source work and conditional correction at both observed pressure footprints of the 0.4 mm spring-held 270-degree field."""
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

# Reproduce the measured AMD AVX2 source coordinates on AVX512 hosts.
DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1',
          'NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy();env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)

import numpy as np
from scipy.linalg import cho_factor,cho_solve
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H040_M16_measured_phase_pressure_parent_4f20805d import measured,original_frame
from contact_F15_native_frame_replay_4f20805d import preserve_arrays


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
        scale=np.finfo(float).eps*36*32*max(1.,np.linalg.norm(small,2),np.linalg.norm(P.T@lift,2))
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
            scope='Literal old columns and all 36 physical fields are retained. When the original native reference cannot separate them, the G5 local reference is used and common-native metric resolution remains open.')


def run(a):
    from contact_H040_actual_angular_budget_phase_input_4f20805d import read_partial
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Wrong actual pressure parent')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    for key,h in plan['implementations'].items():check(digest(BASE/'scripts'/key)==h,'Different implementation '+key)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True);restore(a)
    data=measured(q,a.grid_dir/'phase')
    if a.read_parent_only:
        save(a.out/'registered_parent.json',dict(origin=q,original_x=raw(data['x']),original_d=raw(data['d']),
             opening_N=data['final']['finger_N'],travel_mm=data['d'].tolist(),full_allowed=data['terminal']['full_allowed'],
             spectrum=data['terminal']['spectrum_head'],gradient_shapes={k:list(m.shape) for k,m in data['fields'].items()},
             registered_gradient_inf=float(np.max(abs(data['fields']['projected_total']))),
             native_basis_identity=data['phase_frame']['W'],new_shell_or_contact_integrations=0))
        return 0
    ancestor=read_partial(data['partial'],a.grid_dir/'registered-ritz')
    x,d,f,t,gs=(data[k] for k in ('x','d','final','terminal','fields'))
    reg=json.loads(DEFAULT.read_bytes());ref=BASE/reg['frozen_model_manifest'];check(digest(ref)==reg['frozen_model_manifest_sha256'],'Different geometry manifest')
    mf=json.loads(ref.read_bytes());phys=ancestor['physics']
    check(mf['source_fields_sha256']==phys['geometry']==data['source_model']['geometry'],'Different original material')
    for key,h in phys['geometry'].items():check(digest(a.cache/key)==h,'Different canonical source '+key)
    end=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=end:raise TimeoutError('Saved accepted state and any completed reference border are retained')
    path=a.out/'pressure_summary.json'
    doc=json.loads(path.read_bytes()) if path.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),anchor=q,stage='registered phase equilibrium')
    check((doc['plan'],doc['producer'],doc['anchor'])==(a.plan_sha256,digest(__file__),q),'Different saved pressure job')
    save(path,doc)
    with tempfile.TemporaryDirectory(prefix='q151-H040-source-pressure-') as td:
        model=phys['model'];prior=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),mf);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_H040_free_K24_material_peak_chart_4f20805d import build
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
        from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_pressure_phase_stationary_4f20805d import stationary_field
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),prior)['actual_files_match_signed'],'Different active shell/contact model')
        p=argparse.Namespace(**phys['parameters']);p.contact_radial,p.contact_angular,p.penalty=96,3072,128.
        check((p.h,p.end,p.gap,p.finger_stiffness,p.radius,p.gtol)==(.4,'free','compliant',1.,10.,2e-5),'Different spring fixture')
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,24,16,.4,grid_dir=a.grid_dir);old._geom=tiled
        old._reference=ancestor['frame']['H0'];bulk=shared_shell(old);build(old,bulk,tiled,lambda _:guard())
        A0,W0,H0=original_frame(data,old,bulk,ancestor['frame'],a.out,guard)
        # Preserve exactly the producer's original sampling layout, including its contact-band tensor shapes.
        fcp=Contact(bulk,96,3072,10.);theta=float(np.deg2rad(270.));ce,cg,gd,mo,st=fcp.value(x,theta,d,128.)
        fingers=t['hand']['fingers']
        check(np.allclose(cg,gs['contact_gradient'],rtol=2e-7,atol=2e-8) and
              np.allclose(gd,gs['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
              abs(ce/1000-f['contact_J'])<2e-10 and abs(mo/1000-f['drive_torque_Nm'])<2e-8 and
              [s['active_nodes'] for s in st['fingers']]==[s['active_nodes'] for s in fingers],
              'Different source contact or two-finger balance')
        centers=[dict(label=label,pressure_peak_material=v['peak_material'],area_mm2=v['active_area_mm2'])
                 for label,v in zip(('plus','minus'),fingers)]
        check(centers==plan['pressure_centers'],'Different measured pressure center or coverage area')
        foot=Footprints.from_pressure(bulk,centers,plan['radius_factors'])
        check(foot.size==36,'Different pressure displacement space')
        shell=augmented_shell(bulk,foot);cp=augmented_contact(fcp,shell,foot);z=np.r_[x,np.zeros(36)]
        add_contact,cinfo=contact_terms(fcp,x,theta,d,p,foot)
        _,gc,travel,_,_=cp.value(z,theta,d,128.)
        check(np.allclose(gc[:len(x)],cg,rtol=2e-7,atol=2e-8) and np.allclose(gc[len(x):],add_contact,rtol=2e-9,atol=2e-10)
              and np.allclose(travel,gd,rtol=2e-7,atol=2e-8),'Different embedded contact work')
        direction=np.random.default_rng(15140).normal(size=36);direction/=np.linalg.norm(direction)
        owner=dict(origin=q['endpoint_sha256'],x=raw(x),d=raw(d),plan=a.plan_sha256,patches=foot.patches,source='g5t512')
        def new_work():
            g,G,L,info=shell_terms(bulk,x,foot,RadialRule(geom,5,512,32),512,direction)
            fd=info['central_shell_action_Nmm'];force=info['source_action_Nmm']
            check(abs(force-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(force)),'Independent pressure virtual work disagrees')
            return dict(g=g,gram=G,source_map=L),info
        partial,virtual=saved(a.out/'screen',owner,new_work)
        mats,metric=saved(a.out/'reference',owner,lambda:frame(shell,bulk,foot,A0,W0,H0,partial['source_map'],guard))
        n=len(x);W=np.block([[W0,mats['top']],[np.zeros((36,W0.shape[1])),mats['local']]])
        H=np.block([[H0,mats['cross']],[mats['cross'].T,mats['small']]]);shell._reference=H
        A=np.column_stack((A0,np.zeros((6,36))))
        check(W.shape==(2439,2433) and np.array_equal(W[:n,:2397],W0) and not W[n:,:2397].any()
              and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Lost original admissible columns or upper constraints')
        def reuse(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Different upper frame')
            return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ex.W=ex.Wrel=W;ex.constraint_rows=A
        contract=dict(origin=q['endpoint_sha256'],original_operator=t['operator'],A=raw(A),W=raw(W),H0=raw(H),patches=foot.patches,
                      physical=2439,allowed_shell=2433,spring_coordinates=2,source='g5t512',common_face=[48,512],plan=a.plan_sha256)
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        def record(v):
            with (a.out/'material_tangent.jsonl').open('a',encoding='utf-8') as out:out.write(json.dumps(v)+'\n')
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        def rule(order,nt,cap,share):
            st=PhasePressureStream(bulk,foot,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            total=np.r_[gs['shell_gradient'],partial['g']]
            high.bind_signed(z,1000*f['shell_J'],total,{k:f[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            start=ctrl.read(high,z,d);external=np.r_[start[1][:2397],start[1][-2:]]
            check(high.traversals==0 and start[1].shape==(2435,) and np.allclose(external,gs['projected_total'],rtol=2e-7,atol=2e-8)
                  and abs(start[2]['total_potential_J']-f['total_potential_J'])<2e-10,'Zero embedding changed force, potential or physical position')
            hits={}
            for name,pos in t['face']['coordinates'].items():
                val=foot.scalar_jets(pos['chart'],np.array([pos['q']]),np.array([pos['u_rad']]),pos['side'])
                hits[name]=dict(material=pos,window=val[0,0,::6].tolist(),any_displacement_or_derivative=bool(np.any(val)))
            save(a.out/'same_state.json',dict(origin=q,original=f,initial=start[2],new_work=start[1][2397:-2].tolist(),
                 original_residual_inf=float(np.max(abs(external))),central_shell_action=virtual,contact_action=cinfo,peak_coverage=hits,
                 natural_metric=metric,old_peak_locations=t['face']['coordinates'],potential_reused_exact_shell_gradient=True))
            doc.update(stage='complete original field and 36 added pressures',frame=contract,same_state_sha256=digest(a.out/'same_state.json'),
                       added_residual=float(np.max(abs(start[1][2397:-2]))));save(path,doc)
            terminal=stationary_field(a.out/'field',ctrl,high,start,(z,d),q,contract,guard,rule,t['face'],[(3,512,16),(5,256,32)])
            doc.update(stage=terminal['stage'],terminal_sha256=digest(a.out/'field'/'terminal.json'),final=terminal['final'],
                       full_loaded_spectrum=terminal.get('spectrum_head'),common_native_metric=metric['common_native_metric'],
                       endpoint=terminal['endpoint'],endpoint_sha256=terminal['endpoint_sha256'])
            if 'face' in terminal:
                doc['same_48_by_512']=difference(t['face']['envelope'],terminal['face']['envelope'])
                doc['held_quantities']=compare_values(f,terminal['final'])
                doc['face_axes']={k:terminal['face'][k] for k in ('radial','angular')}
            save(path,doc);return 0 if terminal['stage']=='complete' else 2
        finally:high.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--read-parent-only',action='store_true')
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.);a=parser.parse_args()
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-6500:]))
        raise


if __name__=='__main__':sys.exit(main())
