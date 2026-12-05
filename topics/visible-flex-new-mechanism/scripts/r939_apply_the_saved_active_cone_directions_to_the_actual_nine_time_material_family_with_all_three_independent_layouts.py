"""Apply only already certified full-model material directions to the real movie.

Restore the entire nine-time family, all required true bases and old caches.
No solver, full model assembly, old physical baseline or initial reference
evaluation is performed. Every new true amplitude is gated on four layouts.
"""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
from scipy import sparse
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as conic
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
    tr=cfg['retained_full_cone_trials']
    out=a.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,
        new_field_cache_hits=0,new_models=0,new_solver_attempts=0,new_work_amplitudes=0,
        new_held_amplitudes=0,accepted_layers=0,new_adapter_audit_calls=0,new_adapter_audit_points=0,
        repeated_old_models=0,new_initial_reference_points=0,old_graphs_or_pdes=0,
        saved_full_models_checked=0,retained_current_fields_read=0,retained_source_caches_read=0)
    book=dict(status='started',rows=[],counts=counts)
    def emit(kind,data):
        book['rows'].append(dict(kind=kind,**data));book['wall_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False,indent=2)+'\n')
        tmp.replace(out/'summary.json')
        print('ACTUAL_ACTIVE_CONE_MATERIAL '+kind+' '+json.dumps(data,default=mat.scalar,allow_nan=False),flush=True)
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
        family=dict(np.load(a.input/tr['family_file'],allow_pickle=False))
        times=family['times'].copy();controls=family['coeff'].copy()
        assert len(times)==9 and np.all(np.diff(times)>0) and times[0]==0 and times[-1]==1
        assert str(np.asarray(family['reference']).item())==reference
        assert int(family['source_movie_run'])==47546980289 and not np.any(controls[0])
        assert np.array_equal(family['knots'],np.asarray(op['knots']))
        assert int(family['angular'])==op['angular'] and float(family['entry_bound'])==op['entry_bound']
        definition=str(np.asarray(family['physical_definition']).item())
        (out/'physical-definition.json').write_text(definition+'\n')
        M=actual.Movie(cfg,a.input)
        S={i:mat.Cached(Frame(M,times[i],op['chunk']),i,out,counts,
            definition+';time='+str(float(times[i]))) for i in tr['frame_order']}
        layers={i:[] for i in tr['frame_order']};current={}
        for i in tr['frame_order']:
            for cc in controls[i]:
                if np.any(cc):
                    layer=mat.Layer(op['knots'],op['angular'],op['entry_bound'])
                    layer.c[:]=cc;layer.certificate();layers[i].append(layer)
            # Names start beyond every old saved source index.
            S[i].serial=1000
            for k,r in enumerate(refs):
                d=dict(np.load(a.input/f'baseline-{i}-{k}.npz',allow_pickle=False))
                old=dict(np.load(a.input/f'selected-{i}-{k}.npz',allow_pickle=False))
                for q in (d,old):
                    assert np.array_equal(q['x'],r['x']) and np.array_equal(q['u'],r['u'])
                    assert np.max(abs(q['reference_G']-r['G']))<2e-12
                S[i].seed(d['x'],d['u'],d['W'])
                current[(i,k)]=mat.unpack(old['W']);counts['retained_current_fields_read']+=1
                emit('restored_current',dict(time_index=i,time=float(times[i]),layout=k,
                    points=len(r['x']),metric=mat.metric(r['G'],mat.gram(old['W'])),
                    file=file_record(a.input/f'selected-{i}-{k}.npz')))
            for name in tr['saved_source_caches'].get(str(i),[]):
                S[i].restore_cache(a.input/name);counts['retained_source_caches_read']+=1
        def save_family():
            np.savez_compressed(out/'active-cone-updated-nine-time-material-family.npz',
                coeff=controls,times=times,knots=op['knots'],angular=op['angular'],entry_bound=op['entry_bound'],
                reference=reference,physical_definition=definition,source_movie_run=47546980289,
                parent_material_run=int(tr['parent_material_run']),conic_direction_run=int(tr['direction_run']),
                layer_order='last new layer acts first, before the entire saved post-joint Movie',
                time_rule='convex quintic interpolation of every coefficient in actual tau; initial controls exactly zero')
        save_family()
        for i in tr['frame_order']:
            i=int(i);r=refs[0];x=r['x'];u=r['u'];G=r['G']
            for stage in tr['stages'][str(i)]:
                F=current[(i,0)];before=mat.metric(G,mat.tensor(F));p0=before['gram']
                layer=mat.Layer(op['knots'],op['angular'],op['entry_bound'])
                prefix=f'model-{i}-{stage}'
                choice=next(q for q in tr['directions'] if q['time_index']==i and q['stage']==stage)
                report=choice['report']
                assert report['finite_numeric_gate_passed'] and report['status']=='Solved'
                assert len(layers[i])==stage and not np.any(controls[i,stage:])
                d=dict(np.load(a.input/(prefix+'-data.npz'),allow_pickle=False))
                solution=dict(np.load(a.input/choice['solution_file'],allow_pickle=False))
                A=sparse.load_npz(a.input/(prefix+'-matrix.npz')).tocsc()
                assert np.array_equal(d['base_W'],mat.pack(F))
                assert np.array_equal(d['base_material_coeff'],controls[i,:stage])
                assert np.array_equal(d['reference_G'],G)
                assert str(np.asarray(d['reference']).item())==reference
                ml=int(d['linear_rows']);peak=int(d['peak_index']);n=len(x)
                meta=dict(points=n,linear_rows=ml,variables=len(d['objective']),peak_index=peak)
                raw=conic.audit(A,d['rhs'],d['objective'],solution['primal'],solution['dual'],solution['slack'],meta)
                assert raw['available']
                R=A[ml:].tocsr();jj=6*np.arange(n)
                Et=(R[jj+3]-R[jj])*.5;Ed=-R[jj+1];E01=-R[jj+2]
                H=d['Hbase'].copy();zz=solution['primal']
                H[:,0,0]+=(Et+Ed)@zz;H[:,0,1]+=E01@zz;H[:,1,0]=H[:,0,1]
                H[:,1,1]+=(Et-Ed)@zz
                spectral=float(np.max(abs(np.linalg.eigvalsh(H)))-zz[peak])
                transport=float(np.max(abs(solution['material_gradient']-A[ml:,:peak].T@solution['dual'][ml:])))
                defects=[raw['maximum_stationarity'],raw['maximum_primal_equation'],
                    abs(raw['signed_primal_dual_gap']),spectral,transport]
                defects.extend(-raw[k] for k in ('minimum_actual_linear_margin','minimum_actual_soc_margin',
                    'minimum_solver_linear_margin','minimum_solver_soc_margin','minimum_dual_linear_margin','minimum_dual_soc_margin'))
                if max(defects)>tr['numeric_gate']:raise ArithmeticError('Saved complete model no longer passes its original gate')
                z=np.asarray(solution['direction']).copy()
                assert z.shape==layer.c.shape
                assert np.array_equal(z,np.stack((zz[:layer.size],zz[layer.size:peak]),axis=1))
                assert abs(float(zz[peak])-report['predicted_peak'])<1e-14
                counts['saved_full_models_checked']+=1
                emit('retained_model_checked',dict(time_index=i,stage=stage,
                    maximum_original_numeric_defect=max(defects),full_spectral_violation=spectral,
                    maximum_material_transport_error=transport,source_report=report))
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
        for i in tr['frame_order']:
            t=times[i]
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
