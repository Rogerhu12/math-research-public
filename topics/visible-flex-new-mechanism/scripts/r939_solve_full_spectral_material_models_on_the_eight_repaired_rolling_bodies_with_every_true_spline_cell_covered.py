"""New covered-cell material models on the eight truly repaired rolling images.

Every old physical fit, mirror root and initial held field is restored.
This changes only full two-coordinate material maps. Finite-grid improvement,
the exact map certificate and the unchanged physical geometry have separate
claims. The complete sparse models and every new physical two-jet are retained.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse
import r939_restore_eight_repaired_rolling_images_and_compose_their_existing_two_labels_exactly_once_before_new_full_material_maps as repaired
import r939_build_spectral_support_planes_for_true_full_material_refinement_on_retained_two_jets as support
mat=repaired.material
PER=2*np.pi

def covered(op,order,angular,phase,include_knots):
    k=np.asarray(op['knots'],float);g,_=leggauss(order)
    middle=((k[:-1,None]+k[1:,None])/2+(k[1:,None]-k[:-1,None])*g/2).ravel()
    hard=np.array([0.,.0006,.0018,.004,.008,.989,.996,.9981,.9995,1.])
    x=np.unique(np.r_[middle,hard,k if include_knots else []])
    u=PER*(np.arange(angular)+phase)/angular
    xx,uu=np.meshgrid(x,u,indexing='ij')
    h=np.histogram2d(xx.ravel(),uu.ravel()%PER,bins=(k,np.linspace(0,PER,op['angular']+1)))[0]
    if h.min()<=0:raise ArithmeticError('A true radial/angular spline cell has no work point')
    return xx,uu,h

def save_state(out,name,x,u,F,G,**extra):
    p=out/name
    np.savez_compressed(p,x=x,u=u,W=mat.pack(F),G=mat.tensor(F),
        reference_G=G,q=F.get('q',x),angle=F.get('a',u),
        J=F.get('J',np.broadcast_to(np.eye(2),(len(x),2,2))),**extra)
    raw=p.read_bytes()
    return dict(name=p.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def main():
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['covered_material']
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,inverse_search_tables=0,
        baseline_cache_hits=0,new_field_cache_hits=0,replayed_mirror_roots=0,new_physical_steps=0,
        old_physical_LPs=0,new_full_models=0,new_actual_trials=0,accepted_material_layers=0)
    book=dict(status='begin',rows=[],counts=counts)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));book['counts']=counts
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
        print('COVERED_REPAIRED_MATERIAL',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        surfaces,oldgrids,baseline,definitions=repaired.restore(cfg,args.input,out,counts,emit)
        times=cfg['recut_disks']['times'];assert len(surfaces)==9
        # The two held initial fields have already been paid for in 47522749133.
        for k in range(2):
            with np.load(args.input/'material'/f'independent-{k}-0.npz') as a:
                xx=a['x'].ravel();uu=a['u'].ravel();W=a['W'].reshape(6,-1,3)
                if np.max(abs(mat.gram(W)-a['reference_G'].reshape(-1,2,2)))>2e-12:
                    raise ArithmeticError('The retained initial held tensor differs')
                surfaces[0].seed(xx,uu,W)
        oldx=np.concatenate([a[0] for a in oldgrids]);oldu=np.concatenate([a[1] for a in oldgrids])
        oldhash=mat.digest((oldx,oldu,baseline[0]))
        if oldhash!=op['initial_paid_work_hash']:raise ArithmeticError('The fixed actual initial image changed')
        book['reference']=dict(physical_initial='47520653003 variant A frame zero',
            old_work_hash=oldhash,physical_repair='47521648917 eight later actual frames',
            definitions=definitions,unchanged_initial_metric=True)
        # Only the new restoration interface is audited here, at retained points.
        ids=np.linspace(3,len(oldx)-4,8).astype(int)
        for i in range(1,9):
            W=mat.pack(surfaces[i].eval(oldx[ids],oldu[ids]))
            delta=abs(W-baseline[i][:,ids]);error=delta.max(axis=(1,2))
            scaled=float(np.max(delta/np.maximum(1.,abs(baseline[i][:,ids]))))
            emit('adapter_audit',dict(frame=i,time=times[i],errors=error,scaled=scaled))
            if error[0]>2e-9 or scaled>5e-8:raise ArithmeticError('The true repaired image or saved labels were replayed incorrectly')
        xx,uu,occupancy=covered(op,op['work_order'],op['work_angular'],op['work_phase'],True)
        cx=xx.ravel();cu=uu.ravel()
        x=np.r_[cx,oldx];u=np.r_[cu,oldu]
        cuts=np.r_[0,len(cx),len(cx)+len(oldgrids[0][0]),len(x)].astype(int)
        ref_new=surfaces[0].eval(cx,cu)
        Wref=np.concatenate((mat.pack(ref_new),baseline[0]),axis=1);G=mat.gram(Wref)
        refhash=mat.digest((x,u,Wref))
        np.savez_compressed(out/'fixed-reference-covered-work.npz',x=x,u=u,W=Wref,G=G,cuts=cuts,
            reference=refhash,old_reference=oldhash,occupancy=occupancy)
        emit('coverage',dict(points=len(x),new_covered_points=len(cx),old_paid_points=len(oldx),
            true_radial_cells=len(op['knots'])-1,true_angular_cells=op['angular'],
            minimum_cell_occupancy=int(occupancy.min()),maximum_cell_occupancy=int(occupancy.max()),
            reference=refhash,old_reference=oldhash,finite_coverage_only=True))
        def metrics(F):
            I=mat.tensor(F)
            return [mat.metric(G[a:b],I[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
        def peak(ms):return max(row['gram'] for row in ms)
        all_layers=[[] for i in range(9)]
        controls=np.zeros((9,op['layers'],mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound']).size,2))
        derivative_checked=False
        for i in op['frame_order']:
            # New grid and previously retained grids are concatenated without
            # evaluating any old baseline point again.
            W=np.concatenate((mat.pack(surfaces[i].eval(cx,cu)),baseline[i]),axis=1)
            surfaces[i].seed(x,u,W);F=mat.unpack(W);base=metrics(F)
            initial_peak=peak(base)
            initial_file=save_state(out,f'covered-baseline-{i}.npz',x,u,F,G,reference=refhash)
            emit('baseline',dict(frame=i,time=times[i],metrics=base,file=initial_file,
                curvature_peak=float(np.max(abs(mat.curvature(F))))))
            for stage in range(op['layers']):
                layer=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
                before=metrics(F);p0=peak(before)
                prefix=f'model-{i}-{stage}'
                def capture(A,b,c,bounds):
                    sparse.save_npz(out/(prefix+'-matrix.npz'),A,compressed=True)
                    lo=np.array([-np.inf if z[0] is None else z[0] for z in bounds])
                    hi=np.array([np.inf if z[1] is None else z[1] for z in bounds])
                    np.savez_compressed(out/(prefix+'-data.npz'),rhs=b,objective=c,lower=lo,upper=hi,
                        x=x,u=u,reference=refhash,frame=i,stage=stage)
                    emit('model_saved',dict(frame=i,stage=stage,rows=A.shape[0],columns=A.shape[1],
                        nonzeros=A.nnz,matrix=prefix+'-matrix.npz',data=prefix+'-data.npz'))
                t0=time.perf_counter_ns()
                z,report=support.model(F,G,layer,x,u,trust=op['trust'],stabilization=op['stabilization'],
                    capture=capture,solve_options=dict(time_limit=op['solver_seconds'],maxiter=op['solver_iterations']))
                counts['new_full_models']+=1
                report.update(frame=i,stage=stage,wall_ns=time.perf_counter_ns()-t0)
                emit('linear_model',report)
                selected=None
                if z is not None:
                    np.savez_compressed(out/f'direction-{i}-{stage}.npz',normalized=z,box=layer.box,
                        knots=layer.k,reference=refhash)
                    # A new chain is checked at a deterministic nontrivial
                    # subset before using its first model.
                    if not derivative_checked:
                        ids=np.linspace(7,len(x)-8,25).astype(int)
                        small=dict(X=F['X'][ids],T=F['T'][ids],acc=F['acc'][ids])
                        dI=support.evaluate_direction(small,layer,x[ids],u[ids],z)
                        Li=np.linalg.inv(np.linalg.cholesky(G[ids]))
                        an=Li@dI@Li.transpose(0,2,1);rows=[]
                        if np.max(abs(an))<1e-10:raise ArithmeticError('The derivative audit direction is accidentally zero')
                        for h in op['gradient_steps']:
                            layer.c[:]=h*z*layer.box
                            plus=mat.tensor(mat.compose(surfaces[i],all_layers[i]+[layer],x[ids],u[ids]))
                            layer.c[:]=-h*z*layer.box
                            minus=mat.tensor(mat.compose(surfaces[i],all_layers[i]+[layer],x[ids],u[ids]))
                            fd=Li@((plus-minus)/(2*h))@Li.transpose(0,2,1)
                            err=float(np.max(abs(fd-an))/max(1.,float(np.max(abs(an)))))
                            rows.append(dict(step=h,normalized_error=err,analytic_peak=float(np.max(abs(an))),
                                numerical_peak=float(np.max(abs(fd)))))
                        layer.c[:]=0.
                        emit('chain_derivative',dict(frame=i,stage=stage,values=rows))
                        if min(row['normalized_error'] for row in rows)>2e-4:
                            raise ArithmeticError('The actual repaired full material derivative failed')
                        derivative_checked=True
                    for alpha in op['amplitudes']:
                        layer.c[:]=alpha*z*layer.box
                        cert=layer.certificate()
                        trial=mat.compose(surfaces[i],all_layers[i]+[layer],x,u)
                        counts['new_actual_trials']+=1
                        ms=metrics(trial);p=peak(ms)
                        emit('true_trial',dict(frame=i,stage=stage,alpha=alpha,baseline_peak=p0,
                            actual_peak=p,metrics=ms,minimum_map_determinant=float(np.linalg.det(trial['J']).min()),
                            curvature_peak=float(np.max(abs(mat.curvature(trial))))))
                        if p<p0-max(1e-9,1e-7*p0):
                            selected=(alpha,trial,ms,cert);break
                if selected is None:
                    layer.c[:]=0.;cert=layer.certificate();ms=before;alpha=0.
                else:
                    alpha,F,ms,cert=selected;counts['accepted_material_layers']+=1
                all_layers[i].append(layer);controls[i,stage]=layer.c
                np.savez_compressed(out/f'accepted-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                    angular=layer.na,entry_bound=layer.entry_bound,reference=refhash,alpha=alpha)
                save_state(out,f'covered-selected-{i}-{stage}.npz',x,u,F,G,reference=refhash)
                emit('accepted',dict(frame=i,stage=stage,alpha=alpha,metrics=ms,
                    initial_peak=initial_peak,certificate=cert,actual_improvement=alpha>0))
                np.savez_compressed(out/'repaired-covered-material-family.npz',coeff=controls,knots=op['knots'],
                    angular=op['angular'],entry_bound=op['derivative_entry_bound'],times=times,reference=refhash,
                    physical_initial=oldhash)
        layouts=[]
        for k,layout in enumerate(op['independent']):
            xx,uu=mat.cap.joint.layout(*layout)
            layouts.append((k,xx,uu,dict(kind='original_independent',definition=layout),True))
        xx,uu,h=covered(op,op['held_order'],op['held_angular'],op['held_phase'],False)
        layouts.append((len(layouts),xx,uu,dict(kind='all_true_cells_independent_gauss',
            order=op['held_order'],angular=op['held_angular'],phase=op['held_phase'],
            minimum_cell_occupancy=int(h.min())),False))
        for k,xx,uu,definition,compare_baseline in layouts:
            qx=xx.ravel();qu=uu.ravel();initial=mat.compose(surfaces[0],[],qx,qu);GG=mat.tensor(initial)
            save_state(out,f'held-{k}-0.npz',qx,qu,initial,GG,reference=refhash)
            for i in range(1,9):
                base_metric=None
                if compare_baseline:
                    old=mat.compose(surfaces[i],[],qx,qu);base_metric=mat.metric(GG,mat.tensor(old))
                    save_state(out,f'held-baseline-{k}-{i}.npz',qx,qu,old,GG,reference=refhash)
                new=mat.compose(surfaces[i],all_layers[i],qx,qu);K=mat.curvature(new)
                ms=mat.metric(GG,mat.tensor(new))
                file=save_state(out,f'held-{k}-{i}.npz',qx,qu,new,GG,curvature=K,reference=refhash)
                emit('independent',dict(frame=i,time=times[i],layout=definition,baseline=base_metric,
                    selected=ms,points=len(qx),curvature_peak=float(np.max(abs(K))),
                    minimum_map_determinant=float(np.linalg.det(new['J']).min()),file=file))
        book['status']='complete'
        emit('complete',dict(reference=refhash,old_reference=oldhash,counts=counts,
            scientific_wall_ns=time.perf_counter_ns()-start,physical_images_unchanged_from_repaired_input=True,
            coordinate_claim_only=True,common_metric_tolerance_met=False,
            coordinate_time_extension='Use quintic smoothstep convex interpolation of each saved coefficient layer.',
            files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                for p in sorted(out.glob('*.npz'))]))
    except BaseException as e:
        book['status']='partial'
        emit('failure',dict(error=repr(e),scientific_wall_ns=time.perf_counter_ns()-start));raise
if __name__=='__main__':main()
