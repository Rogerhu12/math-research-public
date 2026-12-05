"""Select a finite end pose by hard path lengths, then evaluate its complete fixed-reference material motion."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion

core=motion.coupled
TAU=2*np.pi


def layout(nr,na,offset):
    # The polar splice and sharp lower collar both receive interior sites in every layout.
    x=np.unique(np.r_[0.,.003,.012,.026,.05,.08,.14,.24,.5,.8,.94,.98,.995,1.,
                       (np.arange(nr)+offset)/nr])
    x,u=np.meshgrid(x,TAU*(np.arange(na)+offset)/na,indexing='ij')
    return x.ravel(),u.ravel()


def measured(Y,R):
    W=np.linalg.inv(np.linalg.cholesky(R['I']))
    eig=np.linalg.eigvalsh(W@Y['I']@W.transpose(0,2,1))
    return dict(gram=float(abs(eig-1).max()),mu=[float(eig.min()),float(eig.max())],
                curvature=float(abs(Y['K']).max()),radius=float(np.linalg.norm(Y['X'],axis=1).max()))


def path_read(M,bank,t,params,opts):
    n=len(bank['lower_angles'])
    low=M.eval(t,np.zeros(n),bank['lower_angles'],params)['X']
    high=M.eval(t,np.ones(n),bank['lower_angles'],params)['X']
    vec=high[bank['b']]-low[:,None,:]
    ratio=np.linalg.norm(vec,axis=-1)/bank['paths']
    ij=np.unravel_index(np.argmax(ratio),ratio.shape)
    return dict(largest_chord_over_path=float(ratio[ij]),source=int(ij[0]),target=int(bank['b'][ij]),
                required_positive_tensor_error=max(0.,float(ratio[ij]**2-1)),chord=vec[ij].tolist(),
                length=float(bank['paths'][ij]),coarse_length=float(bank['coarse_lengths'][ij]))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['single_movie'];folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();book=[]
    def emit(k,v):
        row=dict(kind=k,**v);book.append(row)
        s=json.dumps({'rows':book},default=core.root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(s);p.replace(out/'summary.json')
        print('ONE_TRUE_MOVIE',k,json.dumps(v,default=core.root.scalar,allow_nan=False),flush=True)
    init=motion.restore(cfg,folder,'moving-reference',emit)[0];M=motion.Motion(init,op)
    emit('definition',dict(S=M.cap.S,cut=M.cap.alpha,initial_h=M.h0,H=M.H,yaw=M.cap.yaw,initial_radius=M.initial_radius,
          old_and_new_cap_floor=M.open_floor,initial_hard_ceiling=op['lower_hard_ceiling'],
          minimum_vertical_jacobian=min(M.cap.lower_jacobian(h) for h in op['h_range'])))
    bank=motion.rim_bank(M,op)
    rows=motion.score_caps(M,bank,op)
    np.savez_compressed(out/'original-material-path-and-two-rim-bank.npz',**{k:v for k,v in bank.items() if k!='upper'},
                        **{'upper_'+k:v for k,v in bank['upper'].items()})
    (out/'registered-rim-height-windows.json').write_text(json.dumps(rows,allow_nan=False))
    per_shape=[]
    for h in op['terminal_shapes']:
        best=max((v for v in rows if v['h']==h),key=lambda s:s['ceiling'])
        per_shape.append(best)
    emit('path_bank',dict(shapes=per_shape,poses=len(rows),reference_paths=bank['paths'].size,
          maximum_two_quadrature_length_difference=bank['rim_max_length_difference'],
          minimum_path=float(bank['paths'].min()),maximum_path=float(bank['paths'].max())))
    shortlist=[]
    for h in op['terminal_shapes']:
        for yaw in op['terminal_yaws']:
            rr=[r for r in rows if r['h']==h and r['yaw']==yaw]
            if not rr:continue
            best=max(rr,key=lambda r:r['ceiling'])
            if abs(h-M.h0)<1e-12:continue
            shortlist.append(best)
    # Choose separated end poses independently of their registered full-surface errors.
    high=sorted(shortlist,key=lambda r:-r['ceiling'])
    near=sorted(shortlist,key=lambda r:-min(.16,r['ceiling'])+.055*abs(r['phase']-np.pi/2)+.06*abs(r['yaw']))
    options=[]
    for k in range(max(len(high),len(near))):
        for row in (high[k],near[k]):
            if row not in options:options.append(row)
        if len(options)>=op['shortlist']:break
    x,u=layout(*op['selection_layout']);R=motion.stack_read(init,x,u,M.chunk)
    evaluated=[]
    for row in options:
        lift=float(np.clip(min(op['desired_lift'],row['ceiling']-op['lift_margin']),op['min_lift'],op['desired_lift']))
        p={k:row[k] for k in ('h','yaw','phase')};p.update(lift=lift)
        Y=M.eval(1.,x,u,p);dig=measured(Y,R)
        pr=path_read(M,bank,1.,p,op)
        cand=dict(parameters=p,ceiling=row['ceiling'],unmarked_lower=max(0.,M.H+lift-M.initial_radius),
                  hard=pr,**dig)
        cand['priority']=(dig['gram']+.35*max(0.,dig['curvature']-op['B'])+8*pr['required_positive_tensor_error']
                          +3*max(0.,op['visible_lower']-cand['unmarked_lower']))
        evaluated.append(cand)
    emit('end_poses',dict(candidates=evaluated))
    chosen=min(evaluated,key=lambda v:v['priority'])
    visible=[s for s in evaluated if s['unmarked_lower']>=op['visible_lower'] and s['hard']['required_positive_tensor_error']<op['epsilon']]
    end=[('marked',chosen)]
    if visible:
        best=min(visible,key=lambda s:s['priority'])
        if best is not chosen:end.append(('visible',best))
    else:
        # Measure a visible motion even if a hard path already rejects this family at the requested metric tolerance.
        best=dict(max(evaluated,key=lambda s:s['ceiling']));best['parameters']=dict(best['parameters'],lift=op['desired_lift'])
        end.append(('visible_probe',best))
    for name,selected in end:
        p=selected['parameters']
        eps0=max(0.,M.H+p['lift']-M.initial_radius)
        np.savez_compressed(out/f'whole-interval-{name}-definition.npz',initial_h=M.h0,H=M.H,S=M.cap.S,cut=M.cap.alpha,yaw0=M.cap.yaw,
             shape_window=op['shape_window'],world_window=op['world_window'],phase_window=op['phase_window'],
             initial_radius=M.initial_radius,lower_material_phase=np.pi/2,**p)
        emit('selected',dict(name=name,parameters=p,unmarked_lower=eps0))
        for lev,desc in enumerate(op['layouts']):
            x,u=layout(*desc);R=motion.stack_read(init,x,u,M.chunk)
            # Keep the already-evaluated common reference six-jet once per mesh.
            path=out/f'actual-initial-entire-reference-{lev}.npz'
            if not path.exists():
                np.savez_compressed(path,x=x,u=u,reference_X=R['X'],reference_T=R['T'],reference_acc=R['acc'],
                                    reference_N=R['N'],reference_K=R['K'],reference_I=R['I'])
            for j,t in enumerate(op['times']):
                Y=M.eval(t,x,u,p)
                dig=measured(Y,R);hard=M.hard(t,p)
                clouds=core.previous.prior.phys.cloud(Y['X'],Y['N'],hard,op['r'])
                path_stats=path_read(M,bank,t,p,op)
                # A physical identity on the hard waist is combined with the true material quarter phase.
                emit('time_slice',dict(name=name,layout=lev,t=t,cloud=clouds,hard=path_stats,**dig))
                np.savez_compressed(out/f'{name}-time-{j}-layout-{lev}.npz',x=x,u=u,X=Y['X'],T=Y['T'],
                                    acc=Y['acc'],N=Y['N'],I=Y['I'],K=Y['K'],time=t)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=p.name,bytes=p.stat().st_size,
           sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.suffix=='.npz']))


if __name__=='__main__':
    main()
