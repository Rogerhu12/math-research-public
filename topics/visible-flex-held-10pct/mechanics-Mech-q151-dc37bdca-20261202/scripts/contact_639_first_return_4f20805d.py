"""Follow a loaded shell through its first chronological return on a registered 639-coordinate chart."""
import json
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
from time import monotonic
import numpy as np

from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_source_path_inputs_4f20805d import member
from contact_source_path_history_4f20805d import History
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive

def restore(a,producer):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    check(digest(a.resume)==a.resume_sha256,'Different hand history resume registration')
    reg=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(reg,a.grid_dir/'restart')
    with pack as z:
        pointer=json.loads(member(z,rr,'source_path_progress.json'))
        check(rr['script_sha256']==digest(producer) and pointer['request_sha256']==a.registration_sha256 and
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
            check(not f.is_absolute() and '..' not in f.parts,'Invalid history member')
            dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))


def correct(control, fine, x, d, current, keep, record, guard):
    """Reuse a material matrix only for directions. Rebuild contact for every accepted state."""
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    W=control.W;n=W.shape[1]
    nf=2 if control.soft else 0
    check(W.shape==(639,639-(7 if control.p.end=='sync' else 6)) and len(current[1])==n+nf and
          control.p.h>0 and control.p.gap in ('compliant','fixed') and current[2]['operator_identity']==control.operator_identity and
          current[2]['x_sha256']==raw(x) and current[2]['d_sha256']==raw(d) and fine.name=='g5t512',
          'Expected the registered 639-coordinate shell and current finger variables')
    x=x.copy();d=d.copy()
    radius=2.; material=None;age=0;bad=0
    for it in range(200):
        guard()
        if control.allowed(current[2]):return x,d,current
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


def follow(a,registration,param,sh,ex,cp,W,geom,old,model_id,guard):
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,source_comparison
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
    from contact_held_finger_vector_4f20805d import finger_vectors
    from contact_measured_force_phase_continue_4f20805d import save_gradient
    from contact_held_source_event_continuation_4f20805d import advance,registered_stability_events
    from contact_source_face_axes_4f20805d import peak_batch
    from contact_held_private_tile_transport_4f20805d import attach
    native=registration['native_cycle']
    dof=W.shape[1]+2*int(param.gap=='compliant')
    A=ex.constraint_rows
    identity=sha256(json.dumps(model_id,sort_keys=True).encode()).hexdigest()
    hist=History(a.out,model_id,a.registration_sha256)
    known={}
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
            if i%4 and str(i) not in registration['event_indices'] and i!=a.through_index:return
            x,d,row=hist.restore(i)
            dest=a.out/('physical_%03d.json'%i)
            if dest.exists():
                prior=json.loads(dest.read_bytes());check(prior['endpoint']==row['endpoint'] and prior['model']==identity,
                      'Different same-state face/source read');return
            guard();bind(x)
            theta=np.deg2rad(row['theta_deg']);ctrl=LoadedControl(sh,ex,cp,W,param,theta,identity)
            current=ctrl.read(high,x,d)
            check(ctrl.allowed(current[2]) and ctrl.operator_identity==row['operator_identity'],'Different stored path field')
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
            if i==0:
                check(not np.any(declared) and not np.any(travel),'Different natural-A initial field')
                bind(declared);observed=ctrl.read(high,declared,travel)[2]
                prior=(declared,travel,dict(endpoint='declared-natural-A-at-zero',theta_deg=0.,actual=observed))
            else:
                prior=hist.restore(i-1);bind(prior[0])
            # Same-coordinate original candidates are used only when the chronological selector calls for one.
            alt=(np.r_[old['x'][i],np.zeros(12)],old['d'][i].copy(),dict(source=native['receipt_sha256'],
                 index=i,x_sha256=raw(old['x'][i]),d_sha256=raw(old['d'][i]),kind='native same-control candidate'))
            def solve(pred,fine,x,d,record,deadline):
                bind(x);start=ctrl.read(fine,x,d);log=[]
                def note(row):
                    event(dict(path_index=i,**row));log.append({k:row[k] for k in ('kind','iteration','elapsed_s') if k in row})
                xx,dd,final=correct(ctrl,fine,x,d,start,record,note,deadline)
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
                 resumed_candidates=sorted(saved),selected_seed=row['selected_seed'],allowed_coordinates=dof))
        if a.through_index==144:
            final_x,final_d,accepted=hist.restore(144)
            measured=json.loads((a.out/'physical_144.json').read_bytes())
            check(accepted['endpoint']==measured['endpoint'] and accepted['actual']['x_sha256']==raw(final_x)
                  and accepted['actual']['d_sha256']==raw(final_d),'Different true return field for release')
            save(a.out/'release_parent_144.json',dict(model=identity,endpoint=accepted['endpoint'],
                 x=raw(final_x),d=raw(final_d),shell_gradient=measured['shell_gradient'],held=accepted['actual'],
                 held_control_rows=raw(A),count=len(A),allowed=dof,source='g5t512',
                 status='actual held field registered for independent waist and polar releases'))
        save(a.out/'prefix_complete.json',dict(through=a.through_index,accepted_indices=sorted(map(int,hist.doc['nodes'])),
             origin='natural A at zero and both finger travels initially zero',actual_end=hist.restore(a.through_index)[2],
             phase_work_scope='F15 plus twelve normalized intermediate angular directions; adjacent space, loading-angle increment and releases are separate.',
             native_scope='Original fields supply same-control candidates through the chronological selector. The first return is registered separately for each hand release.'))
        return 0
    finally:
        high.stream.close()
        if low is not None:low.stream.close()
        save(a.out/'fixed_geometry_cache.json',{'g%dt%d'%key:stats for key,stats in fixed_samples.items()})


