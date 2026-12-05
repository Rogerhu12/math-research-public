"""Full positive two-material steps on the newly changed47537600200 movie.

The actual475273 initial metric is fixed and restored from complete paid
reference jets. The new world, every actual source two-jet and all finite
linear models/dual loads are retained. No previous physical direction is run.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import brentq
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_build_spectral_support_planes_for_true_full_material_refinement_on_retained_two_jets as support
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r939_restore_the_complete_time_and_material_two_jet_of_the_fixed_direction_angular_shape_from_its_single_coefficient_file as actual
from r939_solve_and_retain_complete_spectral_material_models_and_both_physical_normal_loads_on_one_fixed_initial_whole_time_spindle import fundamental,file_record,save_state
PER=2*np.pi

class Frame:
    def __init__(self,movie,t,chunk):self.movie,self.time,self.chunk=movie,float(t),int(chunk)
    def eval(self,x,u,second=True):
        pieces=[]
        for a in range(0,len(x),self.chunk):
            xx=x[a:a+self.chunk];uu=u[a:a+self.chunk]
            F=self.movie.initial.eval(xx,uu,True) if self.time==0 else self.movie.eval(self.time,xx,uu,True)
            pieces.append({key:F[key] for key in ('X','T','acc')})
        return {key:np.concatenate([v[key] for v in pieces]) for key in ('X','T','acc')}

def main():
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['common_material']
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,
        new_field_cache_hits=0,new_full_models=0,solver_attempts=0,new_actual_trials=0,
        accepted_material_layers=0,repeated_unchanged_models=0,old_scientific_fits=0,
        old_path_banks=0,old_pose_selections=0,new_physical_optimization_steps=0)
    book=dict(status='begin',rows=[],counts=counts)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));book['counts']=dict(counts)
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
        print('NEW_ANGULAR_FULL_MATERIAL',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        M=actual.Movie(cfg,args.input)
        eases=np.asarray(op['ease_nodes'],float)
        times=np.array([0. if e==0 else 1. if e==1 else brentq(lambda t:motion.ease(t)-e,0.,1.,xtol=5e-15) for e in eases])
        definition=json.dumps(dict(actual_initial=op['actual_initial_definition'],
            current_world=cfg['physical_source'],source_adapter=cfg['dependency_blobs'][op['adapter_path']],
            ease_nodes=eases.tolist(),physical_coefficients=cfg['physical_coefficients']),
            sort_keys=True,separators=(',',':'))
        book['physical_definition']=definition;(out/'physical-definition.json').write_text(definition+'\n')
        surfaces=[mat.Cached(Frame(M,t,op['physical_chunk']),i,out,counts,definition+';time='+str(t))
                  for i,t in enumerate(times)]
        restored=[]
        for path in sorted(args.input.glob('resume-actual-common-frame-*.npz')):
            frame=int(path.name.split('-')[-2])
            surfaces[frame].restore_cache(path);restored.append(dict(frame=frame,file=file_record(path)))
        if restored:emit('restored_complete_actual_jets',dict(files=restored,old_calls_repeated=0))
        with np.load(args.input/'actual-fixed-initial-full-work-six-jet.npz') as d:
            oldx=d['x'];oldu=d['u'];oldW=d['W'];oldG=d['G'];oldhash=str(d['reference'])
            oldcuts=d['cuts'];occupancy=d['occupancy']
        if mat.digest((oldx,oldu,oldW))!=oldhash or oldhash!=op['retained_work_reference']:
            raise ArithmeticError('The complete paid initial working reference changed')
        if np.max(abs(mat.gram(oldW)-oldG))>2e-12:raise ArithmeticError('Saved full initial Gram differs')
        surfaces[0].seed(oldx,oldu,oldW)
        with np.load(args.input/'angular-scalar-world-fine-16.npz') as d:
            GG=d['reference_G'];Wht=np.linalg.inv(np.linalg.cholesky(GG))
            eig=np.linalg.eigvalsh(Wht@d['G']@Wht.transpose(0,2,1))
            hot=np.max(abs(eig-1),axis=1);bend=np.max(abs(d['K']),axis=1)
            ids=np.unique(np.r_[np.argsort(hot)[-12:],np.argsort(bend)[-8:],
                               np.linspace(11,len(hot)-13,9).astype(int)])
            extra_x=d['x'][ids];extra_u=d['u'][ids]-PER/4
            extra_G=GG[ids];audit_X=d['X'][ids];audit_T=d['T'][ids];audit_N=d['N'][ids];audit_II=d['II'][ids]
            extreme=int(np.argmax(hot))
            emit('retained_actual_hot_point',dict(points=len(ids),x=float(d['x'][extreme]),
                u=float((d['u'][extreme]-PER/4)%PER),z=float(d['X'][extreme,2]),
                eigenvalues=eig[extreme],peak=float(hot[extreme]),stored_acceleration_available=False))
        Rextra=surfaces[0].eval(extra_x,extra_u);extraW=mat.pack(Rextra)
        delta=mat.tensor(Rextra)-extra_G
        white=np.linalg.inv(np.linalg.cholesky(extra_G))
        error=float(np.max(abs(white@delta@white.transpose(0,2,1))))
        emit('fixed_initial_extra_reference_check',dict(points=len(extra_x),normalized_gram_error=error))
        if error>2e-8:raise ArithmeticError('Stored new-world reference is not the same actual initial metric')
        x=np.r_[oldx,extra_x];u=np.r_[oldu,extra_u];Wref=np.concatenate((oldW,extraW),axis=1)
        G=mat.gram(Wref);reference=mat.digest((x,u,Wref));cuts=np.r_[oldcuts,len(x)].astype(int)
        N0,II0=fundamental(mat.unpack(Wref));surfaces[0].seed(x,u,Wref)
        np.savez_compressed(out/'actual-fixed-initial-full-work-six-jet.npz',x=x,u=u,W=Wref,G=G,N=N0,II=II0,
            cuts=cuts,occupancy=occupancy,reference=reference,old_reference=oldhash,definition=definition)
        emit('coverage',dict(points=len(x),retained_initial_points=len(oldx),new_initial_points=len(extra_x),
            true_radial_cells=len(op['knots'])-1,true_angular_cells=op['angular'],
            minimum_cell_occupancy=int(occupancy.min()),reference=reference,old_reference=oldhash,
            times=times,eases=eases,same_actual_initial_metric=True,finite_coverage_only=True))
        def metrics(F):
            I=mat.tensor(F);return [mat.metric(G[a:b],I[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
        def peak(ms):return max(row['gram'] for row in ms)
        all_layers=[[] for _ in times]
        zero=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
        controls=np.zeros((len(times),op['layers'],zero.size,2));derivative_checked=False
        def save_family():
            np.savez_compressed(out/'new-angular-world-complete-material-family.npz',coeff=controls,knots=op['knots'],
                angular=op['angular'],entry_bound=op['derivative_entry_bound'],times=times,eases=eases,
                reference=reference,initial_work_hash=oldhash,physical_definition=definition,
                layer_order='last layer acts first; convex quintic interpolation in physical time')
        for i in op['frame_order']:
            W=mat.pack(surfaces[i].eval(x,u))
            surfaces[i].seed(x,u,W);F=mat.unpack(W);base=metrics(F);initial_peak=peak(base)
            f=save_state(out,f'covered-baseline-{i}.npz',x,u,F,G,reference=reference)
            emit('baseline',dict(frame=i,time=times[i],ease=eases[i],metrics=base,file=f,
                curvature_peak=float(np.max(abs(mat.curvature(F))))))
            if i==len(times)-1:
                Y=mat.unpack(W[:,-len(extra_x):])
                errX=float(np.max(abs(Y['X']-audit_X)))
                errT=float(np.max(abs(Y['T']-audit_T)))
                NN,IIF=fundamental(Y)
                alignment=np.einsum('ni,ni->n',NN,audit_N)
                errN=float(np.max(abs(np.linalg.norm(audit_N,axis=1)-1.)))
                signed=-np.einsum('nk,nijk->nij',audit_N,Y['acc'])
                errII=float(np.max(abs(signed-audit_II)))
                emit('retained_new_world_audit',dict(frame=i,position=errX,tangent=errT,second_form=errII,
                    stored_normal_unit_error=errN,stored_to_cross_normal_alignment=[float(alignment.min()),float(alignment.max())],
                    cross_convention_second_form_difference=float(np.max(abs(IIF-audit_II))),
                    points=len(extra_x),common_angle_shift=PER/4))
                if errX>2e-9 or errT>2e-8 or errII>2e-7 or errN>2e-10 or np.max(abs(abs(alignment)-1))>2e-10 or alignment.min()*alignment.max()<0:
                    raise ArithmeticError('New whole-time physical adapter disagrees with retained common material data')
            for stage in range(op['layers']):
                layer=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
                before=metrics(F);p0=peak(before);prefix=f'model-{i}-{stage}'
                def capture(A,b,c,bounds):
                    sparse.save_npz(out/(prefix+'-matrix.npz'),A,compressed=True)
                    lo=np.array([-np.inf if z[0] is None else z[0] for z in bounds])
                    hi=np.array([np.inf if z[1] is None else z[1] for z in bounds])
                    np.savez_compressed(out/(prefix+'-data.npz'),rhs=b,objective=c,lower=lo,upper=hi,
                        x=x,u=u,reference=reference,frame=i,stage=stage,base_material_coeff=controls[i,:stage],
                        base_W=mat.pack(F),base_q=F.get('q',x),base_angle=F.get('a',u),
                        base_J=F.get('J',np.broadcast_to(np.eye(2),(len(x),2,2))))
                    emit('model_saved',dict(frame=i,stage=stage,rows=A.shape[0],columns=A.shape[1],
                        nonzeros=A.nnz,matrix=prefix+'-matrix.npz',data=prefix+'-data.npz'))
                def solution_capture(payload,dual_report):
                    payload.update(reference=reference,physical_definition=definition,
                        reference_file='actual-fixed-initial-full-work-six-jet.npz',frame=i,stage=stage)
                    if dual_report['available']:
                        pressure0=2*np.einsum('nij,nij->n',payload['reference_metric_covector'],II0)
                        payload.update(reference_normal_pressure=pressure0)
                        dual_report.update(maximum_absolute_reference_normal_pressure=float(np.max(abs(pressure0))))
                        if dual_report['maximum_material_covector_transport_error']>3e-8:
                            raise ArithmeticError('Finite model covector fails its material transport identity')
                    name=prefix+'-solution-'+str(dual_report['solver_attempt'])+'.npz'
                    np.savez_compressed(out/name,**payload)
                    emit('finite_model_dual',dict(frame=i,stage=stage,file=file_record(out/name),**dual_report))
                tick=time.perf_counter_ns()
                z,report=support.model(F,G,layer,x,u,trust=op['trust'],stabilization=op['stabilization'],
                    capture=capture,solution_capture=solution_capture,solve_methods=op['solver_methods'],
                    solve_options=dict(time_limit=op['solver_seconds'],maxiter=op['solver_iterations']))
                counts['new_full_models']+=1;counts['solver_attempts']+=len(report['solver_attempts'])
                report.update(frame=i,stage=stage,wall_ns=time.perf_counter_ns()-tick)
                emit('linear_model',report);selected=None
                if z is not None:
                    rawmax=float(np.max(abs(z)));shrink=(1.-2.**-40)/max(1.,rawmax)
                    z=z*shrink
                    report['predicted_peak']=(1-shrink)*p0+shrink*report['predicted_peak']
                    emit('uniform_box_shrink',dict(frame=i,stage=stage,factor=shrink,
                        original_maximum=rawmax,maximum=float(np.max(abs(z))),
                        convex_predicted_peak=float(report['predicted_peak'])))
                    np.savez_compressed(out/f'direction-{i}-{stage}.npz',normalized=z,box=layer.box,
                        knots=layer.k,reference=reference)
                    predicted=float(report['predicted_peak']);gap=p0-predicted
                    if gap>max(1e-9,1e-7*p0):
                        if not derivative_checked:
                            ids=np.linspace(7,len(x)-8,25).astype(int)
                            small={key:F[key][ids] for key in ('X','T','acc')}
                            dI=support.evaluate_direction(small,layer,x[ids],u[ids],z)
                            Li=np.linalg.inv(np.linalg.cholesky(G[ids]));an=Li@dI@Li.transpose(0,2,1);rows=[]
                            if np.max(abs(an))<1e-10:raise ArithmeticError('The first material derivative direction is zero')
                            for h in op['gradient_steps']:
                                layer.c[:]=h*z*layer.box
                                plus=mat.tensor(mat.compose(surfaces[i],all_layers[i]+[layer],x[ids],u[ids]))
                                layer.c[:]=-h*z*layer.box
                                minus=mat.tensor(mat.compose(surfaces[i],all_layers[i]+[layer],x[ids],u[ids]))
                                fd=Li@((plus-minus)/(2*h))@Li.transpose(0,2,1)
                                error=float(np.max(abs(fd-an))/max(1.,float(np.max(abs(an)))))
                                rows.append(dict(step=h,normalized_error=error,analytic_peak=float(np.max(abs(an)))))
                            layer.c[:]=0.
                            emit('chain_derivative',dict(frame=i,stage=stage,values=rows))
                            if min(row['normalized_error'] for row in rows)>2e-4:
                                raise ArithmeticError('The nonzero true material chain derivative failed')
                            derivative_checked=True
                        for alpha in op['amplitudes']:
                            layer.c[:]=alpha*z*layer.box;cert=layer.certificate()
                            trial=mat.compose(surfaces[i],all_layers[i]+[layer],x,u);counts['new_actual_trials']+=1
                            Ktrue=mat.curvature(surfaces[i].eval(trial['q'],trial['a']))
                            Kpull=mat.curvature(trial)
                            chain=float(np.max(abs(Ktrue-Kpull)))
                            if chain>2e-7:raise ArithmeticError('Principal curvatures changed under material pullback at identical physical points')
                            save_state(out,f'true-trial-{i}-{stage}-{counts["new_actual_trials"]}.npz',
                                x,u,trial,G,reference=reference,alpha=alpha)
                            ms=metrics(trial);p=peak(ms);required=max(1e-9,op['armijo']*alpha*gap)
                            emit('true_trial',dict(frame=i,stage=stage,alpha=alpha,baseline_peak=p0,
                                actual_peak=p,required_decrease=required,metrics=ms,same_point_curvature_error=chain,
                                minimum_map_determinant=float(np.linalg.det(trial['J']).min()),
                                curvature_peak=float(np.max(abs(mat.curvature(trial))))))
                            if p<=p0-required:selected=(alpha,trial,ms,cert);break
                    else:
                        emit('no_linear_descent',dict(frame=i,stage=stage,current=p0,predicted=predicted))
                if selected is None:
                    layer.c[:]=0.;cert=layer.certificate()
                    np.savez_compressed(out/f'unchanged-stop-{i}-{stage}.npz',coeff=layer.c,reference=reference)
                    emit('stopped_unchanged_frame',dict(frame=i,stage=stage,metrics=before,
                        remaining_layers_are_zero=op['layers']-stage,
                        reason='No accepted true spectral decrease; never rebuild this identical model'))
                    save_family();break
                alpha,F,ms,cert=selected;counts['accepted_material_layers']+=1
                all_layers[i].append(layer);controls[i,stage]=layer.c
                np.savez_compressed(out/f'accepted-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                    angular=layer.na,entry_bound=layer.entry_bound,reference=reference,alpha=alpha)
                f=save_state(out,f'covered-selected-{i}-{stage}.npz',x,u,F,G,reference=reference)
                emit('accepted',dict(frame=i,stage=stage,alpha=alpha,metrics=ms,initial_peak=initial_peak,
                    certificate=cert,file=f))
                save_family()
        for k in range(3):
            with np.load(args.input/f'independent-reference-{k}.npz') as d:
                hx=d['x'];hu=d['u'];WR=d['W'];GG=d['G']
            if np.max(abs(mat.gram(WR)-GG))>2e-12:raise ArithmeticError('A retained complete held reference changed')
            surfaces[0].seed(hx,hu,WR)
            np.savez_compressed(out/f'independent-reference-{k}.npz',x=hx,u=hu,W=WR,G=GG,reference=reference)
            for i in range(1,len(times)):
                parentF=surfaces[i].eval(hx,hu);before=mat.metric(GG,mat.tensor(parentF))
                new=mat.compose(surfaces[i],all_layers[i],hx,hu);K=mat.curvature(new);ms=mat.metric(GG,mat.tensor(new))
                f=save_state(out,f'independent-{k}-{i}.npz',hx,hu,new,GG,curvature=K,reference=reference)
                save_state(out,f'independent-before-{k}-{i}.npz',hx,hu,parentF,GG,reference=reference)
                emit('independent',dict(frame=i,time=times[i],ease=eases[i],layout=k,before=before,
                    selected=ms,points=len(hx),curvature_peak=float(np.max(abs(K))),
                    minimum_map_determinant=float(np.linalg.det(new['J']).min()),file=f))
        save_family();book['status']='complete'
        emit('complete',dict(reference=reference,old_reference=oldhash,counts=counts,
            scientific_wall_ns=time.perf_counter_ns()-start,fixed_actual_initial_metric=True,
            new_physical_input='Actual47537600200 angular scalar film on its true475273 initial metric',
            coordinate_time_extension='Convex quintic smoothstep of every saved coefficient layer in physical time',
            full_time_metric_claim=False,full_time_reach_claim=False,
            files=[file_record(p) for p in sorted(out.glob('*.npz'))]))
    except BaseException as exc:
        book['status']='partial';emit('failure',dict(error=repr(exc),scientific_wall_ns=time.perf_counter_ns()-start));raise

if __name__=='__main__':main()
