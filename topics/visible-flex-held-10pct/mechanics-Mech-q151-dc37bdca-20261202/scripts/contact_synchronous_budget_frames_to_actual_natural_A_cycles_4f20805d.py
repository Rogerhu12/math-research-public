"""Advance the measured H020 fixed and H040 spring-supported synchronous hands from natural A to their first return."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
from time import monotonic
import traceback
from types import SimpleNamespace

for thread_variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[thread_variable]='1'

from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays

require=check

def restore(a):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    require(digest(a.resume)==a.resume_sha256,'Different hand history resume registration')
    reg=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(reg,a.grid_dir/'restart')
    with pack as z:
        pointer=json.loads(member(z,rr,'source_path_progress.json'))
        require(rr['script_sha256']==digest(__file__) and pointer['request_sha256']==a.registration_sha256 and
                rr['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different path or accepted candidate')
        paths={'source_path_progress.json'}
        for row in pointer['candidates'].values():
            paths.add('path_objects/'+row['state'])
            if row.get('entry'):paths.add('path_objects/'+row['entry'])
        for row in pointer['nodes'].values():
            for key in ('summary','detail'):paths.add('path_objects/'+row[key])
        for name in rr['outputs']:
            f=Path(name)
            if (f.parts[0]=='materials' and f.suffix=='.npz') or name.startswith(('source_step_','physical_','node_time_')) and f.suffix=='.json':
                paths.add(name)
        for name in paths:
            f=Path(name)
            require(not f.is_absolute() and '..' not in f.parts,'Invalid history member')
            dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))


def correct(control, fine, x, d, current, keep, record, guard, index, previous_search):
    """Reuse a material matrix only for directions. Rebuild contact for every accepted state."""
    import numpy as np
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    W=control.W;n=W.shape[1]
    nf=2 if control.soft else 0
    check(W.shape==(639,639-(7 if control.p.end=='sync' else 6)) and len(current[1])==n+nf and
          (control.p.h,control.p.gap,control.p.end) in ((.2,'fixed','sync'),(.4,'compliant','sync')) and current[2]['operator_identity']==control.operator_identity and
          current[2]['x_sha256']==raw(x) and current[2]['d_sha256']==raw(d) and fine.name=='g5t512',
          'Expected the actual 639-coordinate synchronous shell and current finger variables')
    x=x.copy();d=d.copy()
    radius=2.; material=None;age=0;bad=0
    # Only the preceding equilibrium's search matrix can warm the next load. Contact is always current.
    endpoint=(raw(x),raw(d))
    if previous_search.get('index')==index-1 and previous_search.get('endpoint')==endpoint:
        material=previous_search['matrix'];linearization=previous_search['linearization'];age=5
        record(dict(kind='previous_material_search',index=index,previous=index-1,endpoint=endpoint,
                    actual_linearization=linearization,maximum_directions_before_current_tangent=1))
    for it in range(200):
        guard()
        if control.allowed(current[2]):
            if material is not None:
                previous_search.update(index=index,endpoint=(raw(x),raw(d)),matrix=material,linearization=linearization)
            return x,d,current
        t=monotonic()
        if material is None or age>=6:
            material,cal=fine.stream.tangent(x,W)
            check(material.shape==(n,n) and np.isfinite(material).all(),'Invalid fine material tangent')
            age=0;linearization=raw(x)
            record(dict(kind='fresh_material_tangent',iteration=it,x_sha256=linearization,
                        full_shell_HVP_check=cal,elapsed_s=monotonic()-t))
        hc,_,_,meta=assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,W,
                   spring_stiffness=control.stiffness,guard=guard)
        hc[:n,:n]+=material
        st,shift=direction(hc,current[1],radius)
        slope=float(st@current[1])
        event=dict(kind='fine_direction',iteration=it,x_sha256=raw(x),d_sha256=raw(d),
                   material_linearization=linearization,material_age=age,
                   pad_active_set=meta['active_set_sha256'],radius=radius,shift=shift,
                   gradient_inf=current[2]['projected_inf'],energy_before_J=current[0]/1000.,
                   slope_Nmm=slope,trials=[])
        accepted=False
        for k in range(13):
            guard();alpha=2.**(-k);v=st*alpha
            tx,td=control.trial(x,d,v)
            try:
                trial=control.read(fine,tx,td)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                event['trials'].append(dict(alpha=alpha,degenerate=True));continue
            E,g,o=trial
            ok=bool(o['proper_pose'] and o['constraint_residual']<1.e-7 and
                    np.isfinite(E) and np.isfinite(g).all() and E<=current[0]+1.e-4*alpha*slope)
            event['trials'].append(dict(alpha=alpha,energy_J=E/1000.,gradient_inf=o['projected_inf'],
                 constraint=o['constraint_residual'],proper_pose=o['proper_pose'],accepted=ok))
            if not ok:continue
            predicted=-float(alpha*slope+.5*v@(hc@v))
            rho=float((current[0]-E)/predicted) if predicted>0. else None
            event.update(accepted=True,accepted_step_norm=float(np.linalg.norm(v)),gain_ratio=rho,
                         actual_delta_J=(E-current[0])/1000.,x_after=raw(tx),d_after=raw(td))
            # Publish signed physical state before diagnostics; a timeout preserves the last true G5 point.
            x,d,current=tx,td,trial;keep(x,d,o)
            age+=1;bad=0;accepted=True
            if alpha<.5 or rho is None or rho<.15:
                radius=max(1.e-8,.5*radius);material=None
            elif rho>.7 and alpha==1. and np.linalg.norm(v)>.65*radius:
                radius=min(100.,2.*radius)
            break
        if not accepted:
            event['accepted']=False;bad+=1
            radius=max(1.e-9,radius*.2)
            if age>0:material=None
        event['elapsed_s']=monotonic()-t;record(event)
        if bad>=4:return x,d,current
    return x,d,current

def execute(a):
    import numpy as np
    from contact_source_path_history_4f20805d import History
    from contact_resume_4f20805d import freeze
    if digest(a.registration)!=a.registration_sha256:
        raise ValueError('Different path registration')
    registration=json.loads(a.registration.read_bytes())
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    for name,h in registration['implementations'].items():
        require(digest(BASE/'scripts'/name)==h,'Different operator '+name)
    source=BASE/registration['field_registration']
    require(digest(source)==registration['field_registration_sha256'],'Different signed reference field')
    q=json.loads(source.read_bytes())
    gap=registration['gap']; thickness=registration['h_mm']
    if (thickness,gap)==(.2,'fixed'):
        from contact_H020_sync_captured_force_Newton_4f20805d import read as read_geometry
        anchor=54
    elif (thickness,gap)==(.4,'compliant'):
        from contact_H040_softsync115_G5_current_tangent_recovery_4f20805d import read as read_geometry
        anchor=23
    else:
        raise ValueError('Different held fixture')
    soft=gap=='compliant'; permitted=632+2*int(soft)
    restore(a)
    p=read_geometry(q,a.grid_dir/'geometry-owner',materialize_native=True)
    rr,z=archive(q['original_cycle'],a.grid_dir/'chronological-native')
    with z:
        cycle_sha=rr['outputs']['cycle.json']['sha256']
        require(rr['source_fields_sha256']==p['geometry'] and cycle_sha==registration['cycle_sha256'] and
                rr['outputs']['states.npz']['sha256']==registration['states_sha256'],
                'Different native chronological history, coefficient fields or material sources')
        cycle=json.loads(member(z,rr,'cycle.json'))
        old=raw_arrays(z,rr,'states.npz')
        require(old['x'].shape==(145,627) and old['d'].shape==(145,2) and json.loads(old['metadata'].item())==cycle and
                np.array_equal(old['theta_deg'],[v['theta_deg'] for v in cycle['states']]),'Different angular schedule or original graph')
        states_digest=rr['outputs']['states.npz']['sha256']
    param=argparse.Namespace(**cycle['parameters'])
    require((param.h,param.K,param.M,param.nr,param.nt,param.gap,param.end,param.radius,param.finger_stiffness,
             param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
            (thickness,12,8,16,128,gap,'sync',10.,1.,48,1536,128.,2e-5,2e-5) and
            p['h']==thickness and p['gap']==gap and len(p['arrays'])==84 and
            p['origin']['index']==anchor and
            abs(old['theta_deg'][anchor]-p['origin']['theta_deg'])<1.e-10 and
            raw(old['x'][anchor])==p['origin']['x_sha256'] and raw(old['d'][anchor])==p['origin']['d_sha256'] and
            registration['pad']==[96,3072] and (soft or not np.any(old['d'])),
            'Different material owner, original drive or two-finger constraint')
    end=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=end:raise TimeoutError('Chronological budget; latest accepted candidate is preserved')
    mf=json.loads(DEFAULT.read_bytes())
    mfpath=BASE/mf['frozen_model_manifest']
    require(digest(mfpath)==mf['frozen_model_manifest_sha256'],'Different frozen source')
    manifest=json.loads(mfpath.read_bytes())
    for k,h in p['geometry'].items():require(digest(a.cache/k)==h,'Different geometry '+k)
    model=cycle['model_source_sha256']
    F=p['frame'];A,W=F['A_sync'],F['W_sync']
    with tempfile.TemporaryDirectory(prefix='q151-held-synchronous-history-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_sync_budget_captured_state_4f20805d import install
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,source_comparison
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_held_finger_vector_4f20805d import finger_vectors
        from q151_ritz import D
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        from contact_held_source_event_continuation_4f20805d import advance,registered_stability_events
        from contact_source_face_axes_4f20805d import peak_batch
        from contact_held_private_tile_transport_4f20805d import attach
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different loaded model before replay')
        geom=Q151Geometry.from_cache(a.cache)
        sh=install(a.cache,a.grid_dir/'current-material',p,geom)
        top,bot=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==sg))[:,None]) for sg in (1,-1)]
        actual=np.vstack((top,bot[-1]))
        require(W.shape==(639,632) and A.shape==(7,639) and
                max(np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
                np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1e-7,'Different seven held rows')
        def whitening(rows):
            if rows.shape==A.shape:
                require(np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Changed seven controls')
                return W
            require(rows.shape==top.shape and np.array_equal(rows,top),'Different unused released rows')
            return None
        co=Contact(sh,48,1536,param.radius)
        sh.whitener=whitening
        try:ex=Experiment(sh,co,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None
        # This isolated archive field supplies an independent replay of the installed model at the original rule.
        # Its displacement and finger travels do not seed the continuation from natural A.
        xo,do,old_result=p['x'],p['d'],p['observed']
        near=ShellRule(None,'g5t512');gm=p['header']
        near.bind_signed(xo,gm['Nmm'],p['g'],gm['material'])
        angle=np.deg2rad(p['contract']['theta_deg'])
        ctl=LoadedControl(sh,ex,co,W,param,angle,p['owner'])
        _,pg,observed=ctl.read(near,xo,do)
        require(near.traversals==0 and len(pg)==permitted and observed['operator_identity']==old_result['operator_identity'] and
                observed['proper_pose'] and observed['constraint_residual']<1e-7 and
                max(abs(observed[k]-old_result[k]) for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J',
                    'projected_inf','projected_l2','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio'))<2e-8 and
                np.allclose(observed['finger_N'],old_result['finger_N'],atol=2e-8,rtol=2e-7),
                'Different archived source operator, forces or two end moments')
        old_bands=[raw(b.weights) for b in co.bands];centers=co.rest_centers.copy()
        ex.contact=None
        del ctl,co
        cp=Contact(sh,96,3072,param.radius);ex.contact=cp
        require(np.array_equal(cp.rest_centers,centers) and len(cp.bands)==25 and len(old_bands)==13,
                'Different fine material rule or sphere centers')
        masses=[raw(b.weights) for b in cp.bands]
        model_id=dict(start='natural A',h_mm=thickness,fixture=gap+'-sync',native=q['original_cycle']['receipt_sha256'],
                      native_states_sha256=states_digest,material=dict(owner=p['owner'],capture=q['anchor']['members']['captured_native/capture.json']),
                      native_cycle_sha256=cycle_sha,own_reference_document=q['anchor']['receipt_sha256'],source_geometry=p['geometry'],
                      A=raw(A),W=raw(W),H0=raw(F['H0']),source_rule='g5t512',centers=raw(centers),
                      bands=masses,contact=[96,3072,128.],shell=639,allowed_shell=632,spring_coordinates=2*int(soft))
        save(a.out/'reference_replay.json',dict(material=model_id['material'],anchor_index=anchor,reference_x=raw(xo),
             reference_d=raw(do),reference_was_equilibrium=False,operator=observed['operator_identity'],current=observed,
             old_full_shell_gradient=raw(p['g']),old_projected_gradient=raw(pg),frame={k:raw(v) for k,v in F.items()},
             original_weights=old_bands,fine_weights=masses,fine_band_coordinates=[dict(q=raw(b.q),u=raw(b.u),side=raw(b.side)) for b in cp.bands],
             natural_A_initial=True))
        identity=sha256(json.dumps(model_id,sort_keys=True).encode()).hexdigest()
        hist=History(a.out,model_id,a.registration_sha256)
        known={};previous_search={}
        material=a.out/'materials';material.mkdir(exist_ok=True)
        def event(row):
            with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        fixed_samples={}
        def rule(order,nt,cap,frac):
            st=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if frac:fixed_samples[(order,nt)]=attach(st,a.grid_dir,frac*a.kernel_cache_mib,dict(model=identity,order=order,nt=nt),guard)
            return ShellRule(ShoulderMomentTangent(st,event),'g%dt%d'%(order,nt))
        high=rule(5,512,32,.8);low=None
        try:
            low=rule(3,256,16,.2)
            def bind(x):
                path=material/('saved_g5_'+raw(x)+'.npz')
                if not path.exists():return
                with np.load(path,allow_pickle=False) as f:gg=f['gradient'].copy();md=json.loads(f['metadata'].item())
                check(md['owner']==identity and md['x']==raw(x) and md['g']==raw(gg) and gg.shape==(639,),
                      'Different saved physical shell derivative')
                high.bind_signed(x,md['Nmm'],gg,md['material'])
            def keep_shell(x):
                u,gg,parts=high(x)
                ptr=save_gradient(material,x,u,gg,parts,identity)
                return dict(file=str(ptr.relative_to(a.out)),npz_sha256=digest(ptr),raw_sha256=raw(gg))
            def read_physics(i):
                x,d,row=hist.restore(i)
                dest=a.out/('physical_%03d.json'%i)
                if dest.exists():
                    prior=json.loads(dest.read_bytes());check(prior['endpoint']==row['endpoint'] and prior['model']==identity,
                          'Different same-state face/source read');return
                guard();bind(x)
                theta=np.deg2rad(row['theta_deg']);ctrl=LoadedControl(sh,ex,cp,W,param,theta,identity)
                ctrl.refine_contact_switch=True
                current=ctrl.read(high,x,d)
                require(ctrl.allowed(current[2]) and ctrl.operator_identity==row['operator_identity'],'Different stored path field')
                stats=cp.value(x,theta,d,param.penalty)[4]
                axes={}
                if i>0:
                    for order,nt,cap in ((3,512,16),(5,256,32)):
                        alt=rule(order,nt,cap,0.)
                        try:
                            read=ctrl.read(alt,x,d)[2]
                            axes[alt.name]=dict(stationary=ctrl.allowed(read),projected_inf=read['projected_inf'],
                                                quantities=source_comparison(read,current[2]))
                        finally:alt.stream.close()
                measured=peak_batch(sh,[('path',i,stats,x,d)],48,512,guard)[0]
                forces=finger_vectors(cp,x,theta,d,param.penalty,stats,guard)
                save(dest,dict(index=i,theta=row['theta_deg'],model=identity,endpoint=row['endpoint'],source_axes=axes,
                               shell_gradient=keep_shell(x),face=measured,shape=ex.iso.evaluate(x,theta,stats),hand=forces,
                               actual=current[2],spectrum=row.get('selected_spectrum_classification')))
            declared=np.zeros(639);travel=np.zeros(2)
            for i in range(a.through_index+1):
                guard()
                if str(i) in hist.doc['nodes']:
                    read_physics(i)
                    continue
                started=monotonic();theta_deg=float(old['theta_deg'][i])
                check(abs(theta_deg-(5*i if i<=72 else 5*(144-i)))<1e-10, 'Different loaded angular traversal')
                ctrl=LoadedControl(sh,ex,cp,W,param,np.deg2rad(theta_deg),identity)
                ctrl.refine_contact_switch=True
                if i==0:
                    check(not np.any(declared) and not np.any(travel),'Different natural-A initial field')
                    bind(declared);observed=ctrl.read(high,declared,travel)[2]
                    prior=(declared,travel,dict(endpoint='declared-natural-A-at-zero',theta_deg=0.,actual=observed))
                else:
                    prior=hist.restore(i-1);bind(prior[0])
                # Same-coordinate original candidates are used only when the chronological selector calls for one.
                alt=(np.r_[old['x'][i],np.zeros(12)],old['d'][i].copy(),dict(source=q['original_cycle']['receipt_sha256'],
                     index=i,x_sha256=raw(old['x'][i]),d_sha256=raw(old['d'][i]),kind='native same-control candidate'))
                def solve(pred,fine,x,d,record,deadline):
                    bind(x);start=ctrl.read(fine,x,d);log=[]
                    def note(row):
                        event(dict(path_index=i,**row));log.append({k:row[k] for k in ('kind','iteration','elapsed_s') if k in row})
                    xx,dd,final=correct(ctrl,fine,x,d,start,record,note,deadline,i,previous_search)
                    mixed=ctrl.read(pred,xx,dd)[2]
                    return xx,dd,dict(initial_fine=start[2],final_fine=final[2],optimizations=log,
                        mixed_same_final_field=dict(stationary=ctrl.allowed(mixed),physics=source_comparison(mixed,final[2])))
                ctrl.solve_candidate=solve
                def record(idx,name,sx,sd,x,d,ob):
                    if ob['source_rule']=='g5t512':keep_shell(x)
                    hist.record(idx,name,sx,sd,x,d,ob)
                    live={v['x_sha256'] for v in hist.doc['candidates'].values()}
                    for old_file in material.glob('saved_g5_*.npz'):
                        if old_file.stem.removeprefix('saved_g5_') not in live:old_file.unlink()
                saved=hist.candidates(i)
                for cx,cd,entry in saved.values():bind(cx)
                x,d,row=advance(ctrl,low,high,prior,alt,theta_deg,i,[],known,record,guard,restored=saved,finish=hist.finish,
                      stability_events=registered_stability_events(registration['event_indices']),gradient_trials=8)
                if not row['stationary_on_fine_rule']:
                    save(a.out/'unresolved.json',row);return 2
                keep_shell(x);hist.node(row);loaded_seconds=monotonic()-started
                read_physics(i)
                save(a.out/('node_time_%03d.json'%i),dict(index=i,theta_deg=theta_deg,accepted_x=raw(x),accepted_d=raw(d),
                     chronological_solve_seconds_this_attempt=loaded_seconds,readback_seconds=monotonic()-started-loaded_seconds,
                     resumed_candidates=sorted(saved),selected_seed=row['selected_seed'],allowed_coordinates=permitted))
            if a.through_index==144:
                final_x,final_d,accepted=hist.restore(144)
                measured=json.loads((a.out/'physical_144.json').read_bytes())
                check(accepted['endpoint']==measured['endpoint'] and accepted['actual']['x_sha256']==raw(final_x)
                      and accepted['actual']['d_sha256']==raw(final_d),'Different true return field for release')
                save(a.out/'release_parent_144.json',dict(model=identity,endpoint=accepted['endpoint'],
                     x=raw(final_x),d=raw(final_d),shell_gradient=measured['shell_gradient'],held=accepted['actual'],
                     seven_control_rows=raw(A),allowed=permitted,source='g5t512',
                     status='actual held field registered for independent waist and polar releases'))
            save(a.out/'prefix_complete.json',dict(through=a.through_index,accepted_indices=sorted(map(int,hist.doc['nodes'])),
                 origin='natural A with seven held controls and two zero initial finger travels',actual_end=hist.restore(a.through_index)[2],
                 phase_work_scope='F15 plus twelve normalized intermediate angular directions; adjacent space, loading-angle increment and releases are separate.',
                 reference_control_index=anchor))
            return 0
        finally:
            high.stream.close()
            if low is not None:low.stream.close()
            save(a.out/'fixed_geometry_cache.json',{'g%dt%d'%key:stats for key,stats in fixed_samples.items()})

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Resume registration and SHA must be given together')
    try:sys.exit(execute(a))
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure.json',dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
