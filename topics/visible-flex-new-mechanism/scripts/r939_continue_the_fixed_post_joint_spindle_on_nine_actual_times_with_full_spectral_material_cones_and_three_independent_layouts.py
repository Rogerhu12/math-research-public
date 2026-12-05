"""Nine-time full material continuation on one fixed actual475469 spindle movie.

The original initial six-jets and already evaluated times are restored.
Only new time/label evaluations and fresh full spectral models are computed.
All true amplitudes, rejected fields and full finite loads are retained.
"""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_solve_full_spectral_material_cones_from_the_reviewed_joint_derivative_and_retain_complete_physical_loads as fit
import r939_restore_the_whole_spindle_film_after_joint_positive_material_and_exact_cap_fixing_spatial_cone_updates as actual

def file_record(p):
    p=Path(p)
    with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=digest)

class Frame:
    def __init__(self,movie,t,chunk):self.movie,self.time,self.chunk=movie,float(t),int(chunk)
    def eval(self,x,u,second=True):
        values=[self.movie.eval(self.time,x[j:j+self.chunk],u[j:j+self.chunk],True)
                for j in range(0,len(x),self.chunk)]
        return {key:np.concatenate([v[key] for v in values]) for key in ('X','T','acc')}

def main():
    p=argparse.ArgumentParser()
    for key in ('config','input','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['nine_time_material']
    out=a.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,
        new_field_cache_hits=0,new_models=0,new_solver_attempts=0,new_work_amplitudes=0,
        new_held_amplitudes=0,accepted_layers=0,new_adapter_audit_calls=0,new_adapter_audit_points=0,
        repeated_old_models=0,new_initial_reference_points=0,old_graphs_or_pdes=0)
    book=dict(status='started',rows=[],counts=counts)
    def emit(kind,data):
        book['rows'].append(dict(kind=kind,**data));book['wall_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False,indent=2)+'\n')
        tmp.replace(out/'summary.json')
        print('NINE_TIME_FULL_SPECTRUM '+kind+' '+json.dumps(data,default=mat.scalar,allow_nan=False),flush=True)
    def save(name,x,u,F,G,**extra):
        path=out/name
        np.savez_compressed(path,x=x,u=u,W=mat.pack(F),G=mat.tensor(F),reference_G=G,
            q=F.get('q',x),angle=F.get('a',u),J=F.get('J',np.broadcast_to(np.eye(2),(len(x),2,2))),
            **extra)
        return file_record(path)
    try:
        refs=[]
        for name in ['actual-fixed-initial-full-work-six-jet.npz']+[f'independent-reference-{k}.npz' for k in range(3)]:
            d=dict(np.load(a.input/name,allow_pickle=False))
            if np.max(abs(mat.gram(d['W'])-d['G']))>2e-12:
                raise ArithmeticError('A retained initial Gram differs from its complete two-jet')
            refs.append(d)
        reference=mat.digest((refs[0]['x'],refs[0]['u'],refs[0]['W']))
        assert reference==op['reference_hash']
        with np.load(a.input/'new-angular-world-complete-material-family.npz',allow_pickle=False) as d:
            anchors=d['times'].copy()
        times=np.r_[anchors[0],np.column_stack(((anchors[:-1]+anchors[1:])/2,anchors[1:])).ravel()]
        assert len(times)==9 and np.all(np.diff(times)>0) and times[0]==0 and times[-1]==1
        definition=json.dumps(dict(run=47546980289,adapter=op['adapter_blob'],
            accepted_fields=op['accepted_fields'],fixed_reference=reference,
            rule='complete post-joint Movie; new independent material layers act before this entire saved map'),
            sort_keys=True,separators=(',',':'))
        (out/'physical-definition.json').write_text(definition+'\n')
        M=actual.Movie(cfg,a.input)
        S=[mat.Cached(Frame(M,t,op['chunk']),i,out,counts,definition+';time='+str(float(t)))
           for i,t in enumerate(times)]
        for d in refs:S[0].seed(d['x'],d['u'],d['W'])
        # At these two old anchor times every new physical/material joint layer
        # is exactly zero by the stored activation rule.
        for field in M.fields:
            if float(field['time_activation'][0])<float(times[4]):
                raise ArithmeticError('The retained earlier pose fields are no longer the same movie')
        retained={}
        for i,records in ((2,[f'posed-original-material-1-{k}.npz' for k in (-1,0,1,2)]),
                          (4,[f'posed-original-material-2-{k}.npz' for k in (-1,0,1,2)]),
                          (8,[f'joint-terminal-source-{k}.npz' for k in range(4)])):
            for k,name in enumerate(records):
                d=dict(np.load(a.input/name,allow_pickle=False));r=refs[k]
                if not (np.array_equal(d['x'],r['x']) and np.array_equal(d['u'],r['u'])):
                    raise ArithmeticError('Retained actual labels are not the common initial labels')
                if np.max(abs(d['reference_G']-r['G']))>2e-12:
                    raise ArithmeticError('A retained actual frame uses a different reference tensor')
                S[i].seed(d['x'],d['u'],d['W']);retained[(i,k)]=dict(file=file_record(a.input/name),points=len(d['x']))
            # New complete adapter consistency gate; only a small explicit
            # comparison is paid, never a repeated full old field.
            r=refs[0];ids=np.unique(np.linspace(7,len(r['x'])-8,17,dtype=int))
            F=M.eval(float(times[i]),r['x'][ids],r['u'][ids],True)
            counts['new_adapter_audit_calls']+=1;counts['new_adapter_audit_points']+=len(ids)
            old=np.load(a.input/records[0],allow_pickle=False)['W'][:,ids]
            error=np.max(abs(mat.pack(F)-old),axis=(1,2))
            emit('adapter_audit',dict(time=float(times[i]),time_index=i,points=len(ids),component_maxima=error,
                position_gate=2e-9,tangent_gate=2e-8,acceleration_gate=2e-7))
            if error[0]>2e-9 or np.max(error[1:3])>2e-8 or np.max(error[3:])>2e-7:
                raise ArithmeticError('The new full-time adapter disagrees with the retained actual two-jet')
        zero=mat.Layer(op['knots'],op['angular'],op['entry_bound'])
        controls=np.zeros((len(times),op['new_layers'],zero.size,2))
        layers=[[] for _ in times]
        current={}
        def save_family():
            np.savez_compressed(out/'nine-time-positive-material-family-on-the-fixed-post-joint-movie.npz',
                coeff=controls,times=times,knots=op['knots'],angular=op['angular'],entry_bound=op['entry_bound'],
                reference=reference,physical_definition=definition,source_movie_run=47546980289,
                layer_order='last new layer acts first, before the entire saved post-joint Movie',
                time_rule='convex quintic interpolation of every coefficient in actual tau; initial controls exactly zero')
        save_family()
        # Complete finite nine-time baseline on one initial metric, before any
        # frame is altered. Initial and three already paid times are cache hits.
        for i,t in enumerate(times):
            for k,r in enumerate(refs):
                F=S[i].eval(r['x'],r['u']);current[(i,k)]=F
                metric=mat.metric(r['G'],mat.tensor(F));K=mat.curvature(F)
                file=save(f'baseline-{i}-{k}.npz',r['x'],r['u'],F,r['G'],reference=reference,time=t)
                emit('baseline',dict(time_index=i,time=t,layout=k,points=len(r['x']),metric=metric,
                    sampled_curvature_peak=float(np.max(abs(K))),
                    restored=bool(i==0 or (i,k) in retained),file=file))
        emit('baseline_complete',dict(times=times,fixed_reference=reference,
            initial_field_recomputed=False,finite_time_and_material_audit_only=True))
        for i in op['frame_order']:
            i=int(i);r=refs[0];x=r['x'];u=r['u'];G=r['G']
            for stage in range(op['new_layers']):
                F=current[(i,0)];before=mat.metric(G,mat.tensor(F));p0=before['gram']
                layer=mat.Layer(op['knots'],op['angular'],op['entry_bound'])
                prefix=f'model-{i}-{stage}';counts['new_models']+=1
                z,report=fit.model(F,G,x,u,layer,r['W'],reference,controls[i,:stage],out,prefix,op['solver'])
                counts['new_solver_attempts']+=1
                emit('model',dict(time_index=i,time=float(times[i]),stage=stage,**report))
                if z is None:
                    emit('stopped_frame',dict(time_index=i,stage=stage,reason='new model failed the original finite numerical gate; no unchanged retry'))
                    break
                rawmax=float(np.max(abs(z)));shrink=(1-2.**-40)/max(1.,rawmax);z*=shrink
                predicted=(1-shrink)*p0+shrink*report['predicted_peak'];gap=p0-predicted
                np.savez_compressed(out/f'direction-{i}-{stage}.npz',normalized=z,box=layer.box,
                    knots=layer.k,reference=reference,uniform_box_shrink=shrink)
                emit('direction',dict(time_index=i,stage=stage,raw_maximum=rawmax,
                    uniform_box_shrink=shrink,actual_base_peak=p0,convex_predicted_peak=predicted))
                if gap<=max(1e-9,1e-7*p0):
                    emit('stopped_frame',dict(time_index=i,stage=stage,reason='no material linear descent in this new model'))
                    break
                selected=None
                for trial_id,alpha in enumerate(op['amplitudes']):
                    layer.c[:]=alpha*z*layer.box;cert=layer.certificate()
                    candidate=mat.compose(S[i],layers[i]+[layer],x,u)
                    counts['new_work_amplitudes']+=1
                    K=mat.curvature(candidate);sourceK=mat.curvature(S[i].eval(candidate['q'],candidate['a']))
                    chain=float(np.max(abs(K-sourceK)))
                    if chain>2e-7:raise ArithmeticError('Actual working material curvature chain failed')
                    value=mat.metric(G,mat.tensor(candidate));required=max(1e-9,op['armijo']*alpha*gap)
                    good=value['gram']<=p0-required
                    file=save(f'work-trial-{i}-{stage}-{trial_id}.npz',x,u,candidate,G,
                        reference=reference,time=times[i],alpha=alpha)
                    emit('work_trial',dict(time_index=i,stage=stage,trial=trial_id,alpha=alpha,
                        before=before,actual=value,required_decrease=required,passed=good,
                        sampled_curvature_peak=float(np.max(abs(K))),same_point_curvature_error=chain,
                        minimum_new_layers_determinant=float(np.linalg.det(candidate['J']).min()),file=file))
                    if not good:continue
                    held={};held_metrics={};all_good=True
                    for k in range(1,4):
                        rr=refs[k];hx=rr['x'];hu=rr['u'];GG=rr['G']
                        old_metric=mat.metric(GG,mat.tensor(current[(i,k)]))
                        HH=mat.compose(S[i],layers[i]+[layer],hx,hu);counts['new_held_amplitudes']+=1
                        KK=mat.curvature(HH);SK=mat.curvature(S[i].eval(HH['q'],HH['a']))
                        chain=float(np.max(abs(KK-SK)))
                        if chain>2e-7:raise ArithmeticError('Independent material curvature chain failed')
                        hm=mat.metric(GG,mat.tensor(HH));hg=hm['gram']<old_metric['gram']-op['held_decrease']
                        all_good=all_good and hg;held[k]=HH;held_metrics[k]=hm
                        file=save(f'held-trial-{i}-{stage}-{trial_id}-{k}.npz',hx,hu,HH,GG,
                            reference=reference,time=times[i],alpha=alpha)
                        emit('held_trial',dict(time_index=i,stage=stage,trial=trial_id,layout=k,alpha=alpha,
                            before=old_metric,actual=hm,passed=hg,sampled_curvature_peak=float(np.max(abs(KK))),
                            same_point_curvature_error=chain,file=file))
                    if all_good:
                        selected=(alpha,candidate,value,held,held_metrics,cert)
                        break
                if selected is None:
                    layer.c[:]=0.
                    emit('stopped_frame',dict(time_index=i,stage=stage,reason='no amplitude passed actual work and all three held decreases'))
                    save_family();break
                alpha,F,ms,held,held_metrics,cert=selected
                controls[i,stage]=layer.c;layers[i].append(layer)
                current[(i,0)]=F
                for k,field in held.items():current[(i,k)]=field
                counts['accepted_layers']+=1
                np.savez_compressed(out/f'accepted-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                    angular=layer.na,entry_bound=layer.entry_bound,reference=reference,
                    time=times[i],time_index=i,stage=stage,alpha=alpha)
                save_family()
                emit('accepted',dict(time_index=i,time=float(times[i]),stage=stage,alpha=alpha,
                    work=ms,held=held_metrics,certificate=cert,physical_image_changed=False))
        for i,t in enumerate(times):
            for k,r in enumerate(refs):
                F=current[(i,k)];value=mat.metric(r['G'],mat.tensor(F));K=mat.curvature(F)
                file=save(f'selected-{i}-{k}.npz',r['x'],r['u'],F,r['G'],reference=reference,time=t)
                emit('selected',dict(time_index=i,time=t,layout=k,points=len(r['x']),metric=value,
                    sampled_curvature_peak=float(np.max(abs(K))),file=file))
        save_family();book['status']='complete'
        emit('definition',dict(fixed_reference=reference,times=times,
            initial_coefficients_exactly_zero=bool(not np.any(controls[0])),
            layerwise_global_derivative_ceiling=.69,layerwise_determinant_lower=.0961,
            hard_identity=[op['knots'][0],op['knots'][-1]],
            time_extension='same positive coefficient ball by convex quintic interpolation in actual tau',
            source_movie=47546980289,physical_image_changed_at_every_time=False,
            full_time_metric_certificate=False,full_reach_certificate=False))
    except Exception as exc:
        book.update(status='failed',error=repr(exc),traceback=traceback.format_exc())
        emit('failure',dict(error=repr(exc),traceback=book['traceback']))
    finally:
        files=[file_record(p) for p in sorted(out.glob('*.npz'))]
        emit('complete',dict(status=book['status'],scientific_wall_ns=time.perf_counter_ns()-start,
            counts=counts,files=files))
    return 0 if book['status']=='complete' else 1

if __name__=='__main__':raise SystemExit(main())
