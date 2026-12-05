"""Apply the actual deformed Koiter/contact Newton corrector to the retained 2435-dimensional G5/4096 field."""
from time import monotonic
import json

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save,snapshot


def stationary_field(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis=None):
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    folder.mkdir(exist_ok=True,parents=True)
    ptrfile=folder/'progress.json';summary=folder/'terminal.json';sf=folder/'spectrum.json'
    x,d=seed;N=len(x);n=ctrl.W.shape[1];nf=2 if ctrl.soft else 0
    check((N,n,nf,ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.end)==(2439,2433,2,.4,24,16,'free')
          and start[1].shape==(2435,) and high.name=='g5t4096' and source_axes==[(3,4096,16),(5,8192,32)],
          'Different 4096-rule angular refinement or spring fixture')
    def keep(x,d,obs):
        check(obs['operator_identity']==ctrl.operator_identity and obs['proper_pose'] and obs['constraint_residual']<1e-7,
              'Different actuator or accepted physical pose')
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        if raw(x) in high.values:
            u,g,parts=high.values[raw(x)]
            newest=save_gradient(folder,x,u,g,parts,ctrl.operator_identity)
        else:newest=None
        ptr=snapshot(folder,x,d,origin,contract,high.name,obs)
        if newest is not None:
            for f in folder.glob('saved_g5_*.npz'):
                if f!=newest:f.unlink()
        return ptr
    v=start
    terminal=json.loads(summary.read_bytes()) if summary.exists() else {}
    if ptrfile.exists():
        last=json.loads(ptrfile.read_bytes());f=folder/last['file']
        check(digest(f)==last['state_sha256'] and last['origin']==origin and last['model_contract']==contract,'Different accepted checkpoint')
        with np.load(f,allow_pickle=False) as saved:
            x,d=saved['x'].copy(),saved['d'].copy();meta=json.loads(saved['metadata'].item())
        check(last['x_sha256']==meta['x_sha256']==raw(x) and last['d_sha256']==meta['d_sha256']==raw(d)
              and meta['origin']==origin and meta['model_contract']==contract and meta['observed']==last['observed']
              and last['rule']==meta['rule']==high.name and x.shape==(N,) and d.shape==(2,),'Different physical checkpoint')
        if terminal.get('stage') in ('real source field','accepted source, independent rules and peaks','complete'):
            check(terminal['endpoint_sha256']==last['state_sha256'] and terminal['final']==last['observed']
                  and terminal['operator']==ctrl.operator_identity,'Different completed parent')
            if terminal['stage']=='complete':
                spec=json.loads(sf.read_bytes())
                check(digest(sf)==terminal['spectrum_sha256'] and spec['owner']==[raw(x),raw(d),ctrl.operator_identity],
                      'Different completed field spectrum')
                return terminal
            rec=terminal['gradient_arrays']['shell_gradient'];pf=folder/rec['path']
            check(digest(pf)==rec['npz_sha256'],'Different signed terminal shell derivative')
            with np.load(pf,allow_pickle=False) as a:gs=a['values'].copy()
            check(raw(gs)==rec['raw_sha256'] and gs.shape==(N,),'Different terminal shell derivative')
            ob=terminal['final'];high.bind_signed(x,1000.*ob['shell_J'],gs,{k:ob[k] for k in
                  ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
        current_gradient=folder/('saved_g5_'+raw(x)+'.npz')
        if current_gradient.exists() and raw(x) not in high.values:
            with np.load(current_gradient,allow_pickle=False) as z:gg=z['gradient'].copy();m=json.loads(z['metadata'].item())
            check(m['owner']==ctrl.operator_identity and m['x']==raw(x) and m['g']==raw(gg) and gg.shape==(N,),
                  'Different saved actual joint physical gradient')
            high.bind_signed(x,m['Nmm'],gg,m['material'])
        v=ctrl.read(high,x,d)
    else:keep(x,d,v[2])
    events=folder/'fine_trials.jsonl'
    def event(s):
        with events.open('a',encoding='utf-8') as out:out.write(json.dumps(s,separators=(',',':'))+'\n')
    if not ctrl.allowed(v[2]):
        Hs=None;radius=2.;age=0;bad=0;assemblies=0
        for it in range(200):
            guard()
            if ctrl.allowed(v[2]):break
            t=monotonic()
            if Hs is None or age>=6:
                if assemblies==0:
                    search=build(5,512,32,0.)
                    try:
                        Hs,cal=search.stream.tangent(x,ctrl.W)
                    finally:
                        search.stream.close()
                    tangent_rule='g5t512'
                else:
                    Hs,cal=high.stream.tangent(x,ctrl.W)
                    tangent_rule=high.name
                assemblies+=1
                age=0;at=raw(x)
                check(Hs.shape==(n,n) and np.isfinite(Hs).all(),'Different loaded material tangent')
                event(dict(step=it,material_field=at,search_tangent_rule=tangent_rule,material_calibration=cal,elapsed_s=monotonic()-t))
            H,_,_,meta=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=ctrl.stiffness,guard=guard)
            H[:n,:n]+=Hs;delta,shift=direction(H,v[1],radius);slope=float(delta@v[1]);trials=[];accepted=False
            if not np.isfinite(slope) or slope>=0:
                if tangent_rule=='g5t512':
                    event(dict(iteration=it,search_tangent_rule=tangent_rule,slope=slope if np.isfinite(slope) else None,
                               fallback='assemble current 4096 tangent'))
                    Hs=None
                    continue
                raise ValueError('Current tangent failed the actual 4096 first variation')
            before=raw(x)
            for j in range(4 if tangent_rule=='g5t512' else 13):
                guard();alpha=2.**(-j);px,pd=ctrl.trial(x,d,alpha*delta)
                try:trial=ctrl.read(high,px,pd)
                except ValueError as e:
                    if str(e)!='Degenerate or nonfinite fine-rule field':raise
                    trials.append(dict(alpha=alpha,degenerate=True));continue
                E,g,ob=trial;ok=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and np.isfinite(g).all()
                                     and E<=v[0]+1e-4*alpha*slope)
                trials.append(dict(alpha=alpha,energy_J=E/1000.,residual=ob['projected_inf'],accepted=ok))
                if ok:
                    pred=-alpha*slope-.5*alpha**2*(delta@H@delta)
                    ratio=(v[0]-E)/pred if pred>0 else 0
                    x,d,v=px,pd,trial;keep(x,d,ob);bad=0;accepted=True;age+=1
                    if alpha<.5 or ratio<.15:radius=max(1e-8,.5*radius);Hs=None
                    elif ratio>.7 and alpha==1 and np.linalg.norm(delta)>.65*radius:radius=min(100.,2*radius)
                    break
            event(dict(iteration=it,old_x=before,shell_linearization=at,contact_active=meta['active_set_sha256'],
                       shift=shift,accepted=accepted,trials=trials))
            if not accepted:
                bad+=1;Hs=None;radius=max(1.e-9,.2*radius)
                if bad>=4:break
    final=v[2]
    check(final['total_potential_J']<=start[2]['total_potential_J']+2e-11,'True source correction increased total potential')
    restored=terminal.get('stage') in ('real source field','accepted source, independent rules and peaks')
    if restored:
        check(raw(x)==terminal['final']['x_sha256'] and raw(d)==terminal['final']['d_sha256'] and
              abs(final['projected_inf']-terminal['final']['projected_inf'])<2e-8 and ctrl.allowed(final),
              'A stored source equilibrium moved during physical replay')
        final=terminal['final']
    else:last=keep(x,d,final)
    if not ctrl.allowed(final):
        t=dict(stage='source residual unresolved',origin=origin,endpoint=last['file'],endpoint_sha256=last['state_sha256'],
               final=final,initial=start[2],operator=ctrl.operator_identity)
        save(summary,t);return t
    if not restored:
        gs=high(x)[1];_,gc,gd,_,st=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        g=ctrl.W.T@(gs+gc);terms=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd)
        if ctrl.soft:
            terms['spring_gradient']=ctrl.stiffness*d;g=np.r_[g,gd+terms['spring_gradient']]
        else:terms['fixed_gap_travel']=d
        check(np.allclose(g,v[1],atol=2e-8,rtol=2e-7),'Different complete terminal residual')
        terms['projected_total']=g
        from contact_held_finger_vector_4f20805d import optional_vectors
        measured=optional_vectors(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,st,guard)
        terminal=dict(finger_vectors=measured,stage='real source field',origin=origin,operator=ctrl.operator_identity,initial=start[2],final=final,
                      initial_to_final=compare_values(start[2],final),endpoint=last['file'],endpoint_sha256=last['state_sha256'],
                      gradient_arrays=preserve_arrays(folder,terms),full_allowed=len(g),
                      hand=dict(fingers=st['fingers'],fit=ctrl.ex.iso.evaluate(x,ctrl.theta,st)),source_axes={})
        save(summary,terminal)
    if terminal['stage']!='accepted source, independent rules and peaks':
        for order,nt,cap in source_axes:
            label='g%dt%d'%(order,nt)
            if label in terminal['source_axes']:continue
            other=build(order,nt,cap,0.)
            seed_replay=None
            try:
                if read_seed_axis is not None and raw(x)==raw(seed[0]) and np.array_equal(d,seed[1]):
                    seed_replay=read_seed_axis(other,x,d)
                obs=ctrl.read(other,x,d)[2]
                axis_dir=folder/'independent'/other.name;axis_dir.mkdir(parents=True,exist_ok=True)
                vector=preserve_arrays(axis_dir,{'shell_gradient':other(x)[1]})['shell_gradient']
            finally:other.stream.close()
            terminal['source_axes'][other.name]=dict(stationary=ctrl.allowed(obs),actual=obs,shell_gradient=vector,
                    source_difference_at_final=compare_values(obs,final),zero_embedding_replay=seed_replay)
            save(summary,terminal)
        if old_face and raw(x)==raw(seed[0]) and np.array_equal(d,seed[1]):
            terminal['face']=old_face
        else:
            fields=[('loaded',origin['index'],{'fingers':terminal['hand']['fingers']},x,d)]
            nr,nt=old_face['grid'];levels=((nr//2,nt),(nr,nt//2),(nr,nt))
            l={k:read_level(ctrl.shell,fields,*k)[0] for k in levels}
            terminal['face']=dict(grid=[nr,nt],envelope=envelope(l[nr,nt]),coordinates=l[nr,nt]['extrema'],
                                 radial=compare_envelopes(l[nr//2,nt],l[nr,nt]),angular=compare_envelopes(l[nr,nt//2],l[nr,nt]))
        terminal['stage']='accepted source, independent rules and peaks';save(summary,terminal)
    spec,cal=ctrl.spectrum(high,x,d,guard)
    check(len(spec['sorted_eigenvalues'])==spec['dimension']==n+nf and abs(spec['projected_inf']-final['projected_inf'])<2e-8,
          'Different actual source spectrum')
    further=None
    if ctrl.soft and spec['classification'] in ('inconclusive_active_set_switch_at_probe','inconclusive_contact_tangent_calibration'):
        from contact_soft_same_field_finger_probes_4f20805d import refine_measured
        further=refine_measured(spec,ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,ctrl.stiffness,ctrl.p.hessian_step,ctrl.p.gtol,guard)
    save(sf,dict(owner=[raw(x),raw(d),ctrl.operator_identity],spectrum=spec,material_calibration=cal,same_field_soft_probe_refinement=further))
    terminal.update(effective_classification=further['final_classification'] if further is not None else spec['classification'],stage='complete',spectrum_sha256=digest(sf),
                    spectrum_head={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')})
    save(summary,terminal);return terminal
