"""Finish the retained successful direction and independently read the two improved frames.

No old sparse model, old PDE, old path bank or old physical point is recomputed.
The physical input has an independently observed area discrepancy, so this
continuation does not start more pure-material models on that unchanged image.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
import r939_solve_and_retain_complete_spectral_material_models_and_both_physical_normal_loads_on_one_fixed_initial_whole_time_spindle as parent

mat=parent.mat

def read_state(path):
    with np.load(path) as a:
        F=mat.unpack(a['W']);F.update(q=a['q'],a=a['angle'],J=a['J'])
        return F

def main():
    parser=argparse.ArgumentParser()
    for key in ('config','input','retained','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['common_material']
    src=args.retained;out=args.out;out.mkdir(exist_ok=True);tick=time.perf_counter_ns()
    raw=(src/'summary.json').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=cfg['retained_run']['summary_sha256']:raise ValueError('Different retained run')
    old=json.loads(raw);assert old['status']=='partial'
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,new_field_cache_hits=0,
        new_full_models=0,new_solver_calls=0,old_models_replayed=0,new_actual_trials=0,new_accepted_layers=0,
        restored_source_fields=0)
    book=dict(status='begin',parent_run=cfg['retained_run']['run'],parent_counts=old['counts'],rows=[],counts=counts)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row))
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
        print('RETAINED_SPECTRAL_CONTINUATION',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        definition=(src/'physical-definition.json').read_text().strip()
        expected=json.dumps(dict(initial=op['actual_initial_definition'],whole_time_source=cfg['dependency_blobs'][op['motion_path']],
            endpoint=op['endpoint'],single_movie=cfg['single_movie'],
            material='true common x,u; no repeated forward labels'),sort_keys=True,separators=(',',':'))
        if definition!=expected or old['physical_definition']!=definition:raise ValueError('The physical input changed')
        init=parent.initial.restore_initial(cfg,args.input);M=parent.motion.Motion(init,cfg['single_movie'])
        times=np.asarray(cfg['single_movie']['times'],float)
        frames=cfg['continuation']['frames'];surfaces={}
        for i in [0]+frames:
            S=mat.Cached(parent.Frame(M,times[i],op['endpoint']),i,out,counts,definition+';frame='+str(i))
            retained=list(src.glob(f'actual-common-frame-{i}-*.npz'))
            for path in retained:S.restore_cache(path);counts['restored_source_fields']+=1
            S.serial=1+max([int(p.stem.rsplit('-',1)[1]) for p in retained],default=-1)
            surfaces[i]=S
        with np.load(src/'actual-fixed-initial-full-work-six-jet.npz') as a:
            x=a['x'];u=a['u'];G=a['G'];W0=a['W'];cuts=a['cuts'];reference=str(a['reference'])
            if mat.digest((x,u,W0))!=reference or not np.array_equal(G,mat.gram(W0)):
                raise ArithmeticError('The fixed initial reference changed')
            surfaces[0].seed(x,u,W0)
        with np.load(src/'single-initial-complete-material-family.npz') as a:
            controls=a['coeff'].copy()
            if not np.array_equal(a['times'],times) or str(a['reference'])!=reference:
                raise ArithmeticError('The retained material family changed')
            if not np.array_equal(a['knots'],op['knots']):raise ArithmeticError('The material basis changed')
        layers={}
        for i in frames:
            rows=[r for r in old['rows'] if r['kind']=='accepted' and r['frame']==i]
            stages=sorted(r['stage'] for r in rows)
            if stages!=list(range(len(stages))):raise ArithmeticError('Retained accepted layers are not an initial segment')
            layers[i]=[]
            for stage in stages:
                L=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound']);L.c[:]=controls[i,stage]
                layers[i].append(L)
            with np.load(src/f'covered-baseline-{i}.npz') as a:surfaces[i].seed(x,u,a['W'])
        i=cfg['continuation']['frame'];stage=cfg['continuation']['stage']
        reports=[r for r in old['rows'] if r['kind']=='linear_model' and r['frame']==i and r['stage']==stage]
        if len(reports)!=1 or not reports[0]['success'] or len(layers[i])!=stage:
            raise ArithmeticError('The requested successful untried model is not retained')
        report=reports[0];L=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
        with np.load(src/f'direction-{i}-{stage}.npz') as a:
            zraw=a['normalized']
            if not np.array_equal(a['box'],L.box):raise ArithmeticError('The exact coefficient box changed')
        with np.load(src/f'model-{i}-{stage}-data.npz') as a:
            F=mat.unpack(a['base_W']);F.update(q=a['base_q'],a=a['base_angle'],J=a['base_J'])
            rhs=a['rhs'];objective=a['objective']
        with np.load(src/f'model-{i}-{stage}-solution-0.npz') as a:primal=a['primal']
        A=sparse.load_npz(src/f'model-{i}-{stage}-matrix.npz')
        def metrics(F):
            I=mat.tensor(F);return [mat.metric(G[a:b],I[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
        p0=max(r['gram'] for r in metrics(F))
        if abs(p0-report['current_true_peak'])>2e-12:raise ArithmeticError('The retained linearization state changed')
        maximum=float(np.max(abs(zraw)))
        scale=np.nextafter(min(1.,(1.-2.**-40)/max(1.,maximum)),0.)
        z=scale*zraw
        # Uniform scaling is part of the actual line step. Retained duals still
        # belong to the original LP. The new epigraph uses the convex segment
        # from the zero direction with its exact current six-ray peak p0.
        contracted=scale*primal;contracted[2*L.size]+=(1-scale)*p0
        predicted=float(contracted[2*L.size])
        np.savez_compressed(out/'uniformly-contracted-retained-direction.npz',raw=zraw,normalized=z,
            scalar=scale,box=L.box,contracted_primal=contracted,reference=reference)
        emit('retained_direction_contraction',dict(frame=i,stage=stage,raw_maximum=maximum,scalar=scale,
            contracted_maximum=float(np.max(abs(z))),maximum_linear_residual=float(np.max(A@contracted-rhs)),
            original_predicted=report['predicted_peak'],contracted_predicted=predicted,
            original_model_was_not_rebuilt=True,original_model_was_not_resolved=True))
        selected=None;gap=p0-predicted
        if gap<=0:raise ArithmeticError('The stored direction no longer descends')
        for alpha in op['amplitudes']:
            L.c[:]=alpha*z*L.box;certificate=L.certificate()
            trial=mat.compose(surfaces[i],layers[i]+[L],x,u);counts['new_actual_trials']+=1
            ms=metrics(trial);peak=max(r['gram'] for r in ms);required=max(1e-9,op['armijo']*alpha*gap)
            emit('true_trial',dict(frame=i,stage=stage,alpha=alpha,direction_scalar=scale,baseline=p0,
                peak=peak,required_decrease=required,metrics=ms,
                minimum_map_determinant=float(np.linalg.det(trial['J']).min())))
            if peak<=p0-required:selected=(alpha,trial,ms,certificate);break
        if selected is not None:
            alpha,F,ms,certificate=selected;layers[i].append(L);controls[i,stage]=L.c;counts['new_accepted_layers']+=1
            parent.save_state(out,f'continued-selected-{i}-{stage}.npz',x,u,F,G,reference=reference)
            np.savez_compressed(out/f'continued-layer-{i}-{stage}.npz',coeff=L.c,knots=L.k,angular=L.na,
                reference=reference,alpha=alpha,direction_scalar=scale)
            source=surfaces[i].eval(F['q'],F['a'])
            error=float(np.max(abs(mat.curvature(F)-mat.curvature(source))))
            emit('accepted',dict(frame=i,stage=stage,alpha=alpha,metrics=ms,certificate=certificate,
                same_point_curvature_chain_error=error))
            if error>2e-8:raise ArithmeticError('Material composition changed the same-point physical curvatures')
        else:
            emit('retained_direction_not_accepted',dict(frame=i,stage=stage,unchanged_peak=p0))
        np.savez_compressed(out/'completed-two-frame-material-family.npz',coeff=controls,knots=op['knots'],
            angular=op['angular'],entry_bound=op['derivative_entry_bound'],times=times,reference=reference,
            physical_definition=definition,unimproved_times='identity maps, except the retained two improved frames')
        # Localize all four already solved finite support-model loads without
        # evaluating the old source surface or solving any model again.
        duals=[r for r in old['rows'] if r['kind']=='finite_model_dual' and r['available']]
        for row in duals:
            j,k=row['frame'],row['stage'];name=f'model-{j}-{k}'
            with np.load(src/(name+'-solution-0.npz')) as d:
                px=d['normal_pressure'];pr=d['reference_normal_pressure']
                ids=np.argsort(-(abs(px)+abs(pr)))[:12]
                with np.load(src/(name+'-data.npz')) as q:
                    summary=dict(frame=j,stage=k,points=ids,material_x=x[ids],material_u=u[ids],
                        source_x=q['base_q'][ids],source_u=q['base_angle'][ids],
                        target_xyz=q['base_W'][0,ids],reference_xyz=W0[0,ids],
                        target_pressure=px[ids],reference_pressure=pr[ids],
                        sum_absolute_target_pressure=float(np.sum(abs(px))),
                        sum_absolute_reference_pressure=float(np.sum(abs(pr))))
                np.savez_compressed(out/(name+'-pressure-locations.npz'),**summary)
                # Report only scalar aggregates; all actual coordinate vectors
                # and full Q fields stay in the pinned result artifacts.
                emit('retained_pressure',dict(frame=j,stage=k,top_count=len(ids),
                    sum_absolute_target_pressure=summary['sum_absolute_target_pressure'],
                    sum_absolute_reference_pressure=summary['sum_absolute_reference_pressure'],
                    maximum_target=float(np.max(abs(px))),maximum_reference=float(np.max(abs(pr))),
                    coordinates_file=name+'-pressure-locations.npz',original_full_solution=row['file']))
        descriptions=[(k,*parent.layout(*d),dict(kind='independent_shifted',parameters=d))
            for k,d in enumerate(op['independent'])]
        hx,hu,hist=parent.covered(op,op['held_order'],op['held_angular'],op['held_phase'],False)
        descriptions.append((len(descriptions),hx,hu,dict(kind='all_true_cells_independent_gauss',
            order=op['held_order'],angular=op['held_angular'],phase=op['held_phase'],
            minimum_cell_occupancy=int(hist.min()))))
        for k,hx,hu,description in descriptions:
            R=surfaces[0].eval(hx,hu);GG=mat.tensor(R)
            parent.save_state(out,f'independent-reference-{k}.npz',hx,hu,R,GG,reference=reference)
            for i in frames:
                base=surfaces[i].eval(hx,hu);before=mat.metric(GG,mat.tensor(base))
                parent.save_state(out,f'independent-baseline-{k}-{i}.npz',hx,hu,base,GG,reference=reference)
                F=mat.compose(surfaces[i],layers[i],hx,hu);KK=mat.curvature(F);after=mat.metric(GG,mat.tensor(F))
                file=parent.save_state(out,f'independent-selected-{k}-{i}.npz',hx,hu,F,GG,curvature=KK,reference=reference)
                emit('independent',dict(frame=i,time=times[i],layout=description,points=len(hx),
                    before=before,after=after,curvature_peak=float(np.max(abs(KK))),
                    minimum_map_determinant=float(np.linalg.det(F['J']).min()),file=file))
        book['status']='complete'
        emit('complete',dict(scientific_wall_ns=time.perf_counter_ns()-tick,counts=counts,
            parent_scientific_wall_ns=old['rows'][-1]['scientific_wall_ns'],reference=reference,
            no_new_pure_material_models_on_the_unchanged_physical_input=True,
            complete_common_metric_claim=False,complete_geometry_claim=False,
            files=[parent.file_record(p) for p in sorted(out.glob('*.npz'))]))
    except BaseException as exc:
        book['status']='partial';emit('failure',dict(error=repr(exc),scientific_wall_ns=time.perf_counter_ns()-tick));raise

if __name__=='__main__':main()
