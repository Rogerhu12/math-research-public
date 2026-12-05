"""Complete fixed-reference material models on one actual whole-time spindle.

The only changed physical input is the recorded smaller scalar polar lift.
All old physical two-jets are transported by an exact scalar composition;
all new source evaluations, sparse models, primal and dual fields are retained.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_build_spectral_support_planes_for_true_full_material_refinement_on_retained_two_jets as support
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r939_transport_a_saved_complete_spindle_movie_to_a_new_rim_height_without_reevaluating_the_underlying_surface as reheight
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as initial
PER=2*np.pi

def covered(op,order,angular,phase,include_knots):
    k=np.asarray(op['knots'],float);g,_=leggauss(order)
    middle=((k[:-1,None]+k[1:,None])/2+(k[1:,None]-k[:-1,None])*g/2).ravel()
    hard=np.array([0.,.0006,.0018,.004,.008,.989,.996,.9981,.9995,1.])
    x=np.unique(np.r_[middle,hard,k if include_knots else []])
    u=PER*(np.arange(angular)+phase)/angular
    xx,uu=np.meshgrid(x,u,indexing='ij')
    h=np.histogram2d(xx.ravel(),uu.ravel()%PER,bins=(k,np.linspace(0,PER,op['angular']+1)))[0]
    if h.min()<=0:raise ArithmeticError('An actual material spline cell is empty')
    return xx.ravel(),uu.ravel(),h

def layout(nr,na,phase):
    x=np.unique(np.r_[0.,.003,.012,.026,.05,.08,.14,.24,.5,.8,.94,.98,.995,1.,
                       (np.arange(nr)+phase)/nr])
    x,u=np.meshgrid(x,PER*(np.arange(na)+phase)/na,indexing='ij')
    return x.ravel(),u.ravel()

def fundamental(F):
    T=F['T'];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return N,-np.einsum('nk,nijk->nij',N,F['acc'])

def file_record(p):
    raw=p.read_bytes()
    return dict(name=p.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def save_state(out,name,x,u,F,G,**extra):
    p=out/name
    np.savez_compressed(p,x=x,u=u,W=mat.pack(F),G=mat.tensor(F),reference_G=G,
        q=F.get('q',x),angle=F.get('a',u),J=F.get('J',np.broadcast_to(np.eye(2),(len(x),2,2))),**extra)
    return file_record(p)

class Frame:
    def __init__(self,M,t,parameters):
        self.motion,self.time,self.parameters=M,float(t),dict(parameters)
    def eval(self,x,u,second=True):
        if self.time==0.:return self.motion.world.eval(x,u,second)
        return self.motion.eval(self.time,x,u,self.parameters)

def main():
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['common_material']
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,
        new_field_cache_hits=0,new_full_models=0,solver_attempts=0,new_actual_trials=0,
        accepted_material_layers=0,repeated_unchanged_models=0,old_scientific_fits=0,
        old_path_banks=0,old_pose_selections=0,new_physical_optimization_steps=0,
        algebraically_reheighted_fields=0,algebraically_reheighted_points=0)
    book=dict(status='begin',rows=[],counts=counts)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));book['counts']=dict(counts)
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
        print('SINGLE_INITIAL_MATERIAL',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        init=initial.restore_initial(cfg,args.input)
        M=motion.Motion(init,cfg['single_movie']);parameters=dict(op['endpoint'])
        times=np.asarray(cfg['single_movie']['times'],float);assert len(times)==9 and times[0]==0 and times[-1]==1
        with np.load(args.input/'whole-interval-marked-definition.npz') as old:
            for key,value in op['old_endpoint'].items():
                if abs(float(old[key])-value)>3e-14:raise ArithmeticError('The retained movie has a different endpoint')
            if not np.array_equal(old['world_window'],np.asarray(cfg['single_movie']['world_window'])):
                raise ArithmeticError('The recorded scalar reheight window changed')
        definition=json.dumps(dict(initial=op['actual_initial_definition'],whole_time_source=cfg['dependency_blobs'][op['motion_path']],
            endpoint=parameters,single_movie=cfg['single_movie'],material='true common x,u; no repeated forward labels'),
            sort_keys=True,separators=(',',':'))
        book['physical_definition']=definition
        (out/'physical-definition.json').write_text(definition+'\n')
        surfaces=[mat.Cached(Frame(M,t,parameters),i,out,counts,definition+';frame='+str(i)) for i,t in enumerate(times)]
        oldgrids=[];reference_parts=[];baseline_parts=[[] for _ in times]
        for k in range(2):
            with np.load(args.input/f'actual-initial-entire-reference-{k}.npz') as d:
                x=d['x'];u=d['u'];R={key:d['reference_'+key] for key in ('X','T','acc')}
                W=mat.pack(R)
                if np.max(abs(mat.gram(W)-d['reference_I']))>2e-12:raise ArithmeticError('Retained initial Gram disagrees')
                oldgrids.append((x,u));reference_parts.append(W);surfaces[0].seed(x,u,W)
            for i,t in enumerate(times):
                with np.load(args.input/f'marked-time-{i}-layout-{k}.npz') as d:
                    if not(np.array_equal(d['x'],x) and np.array_equal(d['u'],u)):
                        raise ArithmeticError('Retained common material coordinates changed')
                    if abs(float(d['time'])-t)>2e-15:raise ArithmeticError('Retained movie time differs')
                    F={key:d[key] for key in ('X','T','acc','N','I','K')}
                Y=reheight.transport(F,t,op['old_endpoint']['lift'],parameters['lift'],cfg['single_movie']['world_window'])
                W=mat.pack(Y)
                if i==0:
                    err=float(np.max(abs(W-reference_parts[-1])))
                    if err>2e-8:raise ArithmeticError('The identity-time movie changed the actual initial six-jet')
                    W=reference_parts[-1]
                else:
                    counts['algebraically_reheighted_fields']+=1;counts['algebraically_reheighted_points']+=len(x)
                baseline_parts[i].append(W);surfaces[i].seed(x,u,W)
        oldx=np.concatenate([g[0] for g in oldgrids]);oldu=np.concatenate([g[1] for g in oldgrids])
        baseline=[np.concatenate(w,axis=1) for w in baseline_parts]
        oldhash=mat.digest((oldx,oldu,baseline[0]))
        # The new restoration and scalar composition are audited against old,
        # already-paid points only; no path bank, cap selection or old fit runs.
        ids=np.linspace(3,len(oldx)-4,11).astype(int)
        for i in (0,1,4,8):
            W=mat.pack(surfaces[i].eval(oldx[ids],oldu[ids]));delta=abs(W-baseline[i][:,ids])
            error=delta.max(axis=(1,2));scaled=float(np.max(delta/np.maximum(1.,abs(baseline[i][:,ids]))))
            emit('restoration_and_reheight_audit',dict(frame=i,time=times[i],errors=error,scaled=scaled))
            if error[0]>2e-9 or scaled>7e-8:raise ArithmeticError('The exact restored physical input or reheight chain failed')
        cx,cu,occupancy=covered(op,op['work_order'],op['work_angular'],op['work_phase'],True)
        x=np.r_[cx,oldx];u=np.r_[cu,oldu]
        cuts=np.r_[0,len(cx),len(cx)+len(oldgrids[0][0]),len(x)].astype(int)
        R=surfaces[0].eval(cx,cu);Wref=np.concatenate((mat.pack(R),baseline[0]),axis=1)
        G=mat.gram(Wref);reference=mat.digest((x,u,Wref));Rfull=mat.unpack(Wref)
        N0,II0=fundamental(Rfull)
        np.savez_compressed(out/'actual-fixed-initial-full-work-six-jet.npz',x=x,u=u,W=Wref,G=G,N=N0,II=II0,
            cuts=cuts,occupancy=occupancy,reference=reference,old_reference=oldhash,definition=definition)
        surfaces[0].seed(x,u,Wref)
        emit('coverage',dict(points=len(x),new_points=len(cx),paid_points=len(oldx),true_radial_cells=len(op['knots'])-1,
            true_angular_cells=op['angular'],minimum_cell_occupancy=int(occupancy.min()),
            maximum_cell_occupancy=int(occupancy.max()),reference=reference,old_reference=oldhash,
            same_actual_initial_metric=True,finite_coverage_only=True,endpoint=parameters))
        def metrics(F):
            I=mat.tensor(F);return [mat.metric(G[a:b],I[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
        def peak(ms):return max(row['gram'] for row in ms)
        all_layers=[[] for _ in times]
        zero=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
        controls=np.zeros((len(times),op['layers'],zero.size,2));derivative_checked=False
        def save_family():
            np.savez_compressed(out/'single-initial-complete-material-family.npz',coeff=controls,knots=op['knots'],
                angular=op['angular'],entry_bound=op['derivative_entry_bound'],times=times,reference=reference,
                initial_work_hash=oldhash,physical_definition=definition,layer_order='last layer acts first')
        for i in op['frame_order']:
            W=np.concatenate((mat.pack(surfaces[i].eval(cx,cu)),baseline[i]),axis=1)
            surfaces[i].seed(x,u,W);F=mat.unpack(W);base=metrics(F);initial_peak=peak(base)
            f=save_state(out,f'covered-baseline-{i}.npz',x,u,F,G,reference=reference)
            emit('baseline',dict(frame=i,time=times[i],metrics=base,file=f,
                curvature_peak=float(np.max(abs(mat.curvature(F))))))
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
                            ms=metrics(trial);p=peak(ms);required=max(1e-9,op['armijo']*alpha*gap)
                            emit('true_trial',dict(frame=i,stage=stage,alpha=alpha,baseline_peak=p0,
                                actual_peak=p,required_decrease=required,metrics=ms,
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
        layouts=[(k,*layout(*desc),dict(kind='independent_shifted',parameters=desc))
                 for k,desc in enumerate(op['independent'])]
        hx,hu,hist=covered(op,op['held_order'],op['held_angular'],op['held_phase'],False)
        layouts.append((len(layouts),hx,hu,dict(kind='all_true_cells_independent_gauss',order=op['held_order'],
            angular=op['held_angular'],phase=op['held_phase'],minimum_cell_occupancy=int(hist.min()))))
        for k,hx,hu,description in layouts:
            R=surfaces[0].eval(hx,hu);GG=mat.tensor(R)
            save_state(out,f'independent-reference-{k}.npz',hx,hu,R,GG,reference=reference)
            for i in range(1,len(times)):
                new=mat.compose(surfaces[i],all_layers[i],hx,hu);K=mat.curvature(new);ms=mat.metric(GG,mat.tensor(new))
                f=save_state(out,f'independent-{k}-{i}.npz',hx,hu,new,GG,curvature=K,reference=reference)
                emit('independent',dict(frame=i,time=times[i],layout=description,selected=ms,points=len(hx),
                    curvature_peak=float(np.max(abs(K))),minimum_map_determinant=float(np.linalg.det(new['J']).min()),file=f))
        # Complete material maps are defined at every time by convex smoothstep
        # interpolation of every saved coefficient layer, including zero layers.
        # Geometry and metric between nodes remain separate unproved conditions.
        save_family();book['status']='complete'
        emit('complete',dict(reference=reference,old_reference=oldhash,counts=counts,
            scientific_wall_ns=time.perf_counter_ns()-start,fixed_actual_initial_metric=True,
            new_physical_input='same 475300 all-time family with the recorded smaller scalar lift',
            coordinate_time_extension='piecewise quintic smoothstep of each coefficient array; same exact global box',
            full_time_metric_claim=False,full_time_reach_claim=False,files=[file_record(p) for p in sorted(out.glob('*.npz'))]))
    except BaseException as e:
        book['status']='partial';emit('failure',dict(error=repr(e),scientific_wall_ns=time.perf_counter_ns()-start));raise

if __name__=='__main__':main()
