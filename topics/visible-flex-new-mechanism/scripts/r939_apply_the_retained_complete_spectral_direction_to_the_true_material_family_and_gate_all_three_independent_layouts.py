"""Evaluate the one retained full-spectral-conic direction on actual surfaces.

No solver, old model assembly, old PDE or initial reference field is run.
New material amplitudes and all their true two-jets are retained. Three
independent layouts gate the final family update as well as the full work set.
"""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_restore_the_complete_time_and_material_two_jet_of_the_fixed_direction_angular_shape_from_its_single_coefficient_file as actual

def record(path):
    data=Path(path).read_bytes()
    return dict(name=Path(path).name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
class Frame:
    def __init__(self,movie,chunk):self.movie,self.chunk=movie,int(chunk)
    def eval(self,x,u,second=True):
        pieces=[self.movie.eval(1.,x[k:k+self.chunk],u[k:k+self.chunk],True)
                for k in range(0,len(x),self.chunk)]
        return {key:np.concatenate([v[key] for v in pieces]) for key in ('X','T','acc')}

def main():
    p=argparse.ArgumentParser()
    for key in ('config','input','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['common_material']
    out=a.out;out.mkdir(parents=True,exist_ok=True);tick=time.perf_counter_ns()
    counts=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,baseline_cache_hits=0,
        new_field_cache_hits=0,new_actual_work_trials=0,new_actual_held_trials=0,
        accepted_new_material_layers=0,new_models=0,new_solver_attempts=0,
        old_actual_fields_recomputed=0,new_initial_reference_points=0)
    summary=dict(status='started',rows=[],counts=counts)
    def emit(kind,data):
        row=dict(kind=kind,**data);summary['rows'].append(row)
        summary['wall_ns']=time.perf_counter_ns()-tick
        (out/'summary.json').write_text(json.dumps(summary,default=mat.scalar,sort_keys=True,indent=2)+'\n')
        print('ACTUAL_CONIC_MATERIAL '+kind+' '+json.dumps(data,default=mat.scalar,sort_keys=True),flush=True)
    def save(name,x,u,F,G,**extra):
        path=out/name
        np.savez_compressed(path,x=x,u=u,W=mat.pack(F),G=mat.tensor(F),reference_G=G,
            q=F.get('q',x),angle=F.get('a',u),J=F.get('J',np.broadcast_to(np.eye(2),(len(x),2,2))),
            **extra)
        return record(path)
    try:
        family=dict(np.load(a.input/'new-angular-world-complete-material-family.npz',allow_pickle=False))
        d=dict(np.load(a.input/'model-4-1-data.npz',allow_pickle=False))
        ref=dict(np.load(a.input/'actual-fixed-initial-full-work-six-jet.npz',allow_pickle=False))
        raw=dict(np.load(a.input/'full-spectrum-conic-raw-solution.npz',allow_pickle=False))
        conic_report=json.loads((a.input/'conic-pilot-summary.json').read_bytes())
        assert conic_report['solver']['finite_linear_numeric_gate_passed']
        reference=str(np.asarray(family['reference']).item())
        assert reference==cfg['continuation']['reference_hash']
        assert mat.digest((ref['x'],ref['u'],ref['W']))==reference
        assert str(np.asarray(d['reference']).item())==reference
        assert np.array_equal(d['x'],ref['x']) and np.array_equal(d['u'],ref['u'])
        coeff=family['coeff'].copy();assert coeff.shape[0]==5 and coeff.shape[1]==2
        assert not np.any(coeff[0]) and not np.any(coeff[4,1])
        assert np.array_equal(coeff[4,:1],d['base_material_coeff'])
        definition=str(np.asarray(family['physical_definition']).item())
        movie=actual.Movie(cfg,a.input)
        S=mat.Cached(Frame(movie,op['physical_chunk']),4,out,counts,definition+';time=1.0')
        caches=sorted(a.input.glob('actual-common-frame-4-*.npz'))
        for f in caches:S.restore_cache(f)
        layers=[]
        for control in coeff[4,:1]:
            layer=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
            layer.c[:]=control;layer.certificate();layers.append(layer)
        x=ref['x'];u=ref['u'];G=ref['G'];cuts=ref['cuts']
        # This must be a hit of the retained physical cache, not old paid work.
        qcheck=x.copy();acheck=u.copy()
        for ll in reversed(layers):qcheck,acheck,_,_=ll.jet(qcheck,acheck)
        basekey=mat.digest((qcheck,acheck))
        if basekey not in S.saved:
            raise ArithmeticError('Complete retained cache is missing the exact baseline; no old field reevaluated')
        if not (np.array_equal(qcheck,d['base_q']) and np.array_equal(acheck,d['base_angle'])):
            raise ArithmeticError('Reconstructed old material labels differ before any physical evaluation')
        calls0=counts['new_actual_six_jet_calls']
        baseline=mat.compose(S,layers,x,u)
        mismatch=float(np.max(abs(mat.pack(baseline)-d['base_W'])))
        if counts['new_actual_six_jet_calls']!=calls0:
            counts['old_actual_fields_recomputed']+=1
            raise ArithmeticError('Exact saved base was not restored from its retained physical cache')
        if mismatch>2e-8:raise ArithmeticError('Retained material family and actual base six-jet differ')
        def metrics(F,GG=G):return mat.metric(GG,mat.tensor(F))
        before=metrics(baseline);p0=before['gram']
        independent=[]
        for k in range(3):
            h=dict(np.load(a.input/f'independent-reference-{k}.npz',allow_pickle=False))
            old=dict(np.load(a.input/f'independent-{k}-4.npz',allow_pickle=False))
            assert np.array_equal(h['x'],old['x']) and np.array_equal(h['u'],old['u'])
            assert np.max(abs(h['G']-old['reference_G']))<2e-12
            independent.append((h,old,mat.metric(h['G'],mat.gram(old['W']))))
        layer=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
        nu=2*layer.size
        z=np.stack((raw['primal'][:layer.size],raw['primal'][layer.size:nu]),axis=1)
        maximum=float(np.max(abs(z)));shrink=(1-2.**-40)/max(1.,maximum)
        z*=shrink
        predicted=(1-shrink)*p0+shrink*conic_report['solver']['predicted_peak']
        gap=p0-predicted
        emit('restored',dict(reference=reference,retained_cache_files=len(caches),
            base_six_jet_error=mismatch,before=before,raw_maximum_control=maximum,
            uniform_box_shrink=shrink,convex_predicted_peak=predicted,
            candidate_model_run=47546019651,old_models_repeated=0,old_physical_fields_recomputed=0))
        if gap<=max(1e-9,1e-7*p0):raise ArithmeticError('No retained conic descent to evaluate')
        selected=None
        for trial_id,alpha in enumerate(cfg['continuation']['amplitudes']):
            layer.c[:]=alpha*z*layer.box;certificate=layer.certificate()
            F=mat.compose(S,layers+[layer],x,u);counts['new_actual_work_trials']+=1
            K=mat.curvature(F);sourceK=mat.curvature(S.eval(F['q'],F['a']))
            chain=float(np.max(abs(K-sourceK)))
            if chain>2e-7:raise ArithmeticError('Actual material curvature chain gate failed')
            value=metrics(F);required=max(1e-9,cfg['continuation']['armijo']*alpha*gap)
            work_ok=value['gram']<=p0-required
            rec=save(f'actual-conic-work-trial-{trial_id}.npz',x,u,F,G,alpha=alpha,reference=reference)
            emit('work_trial',dict(trial=trial_id,alpha=alpha,before=before,actual=value,
                required_decrease=required,work_passed=work_ok,curvature_chain_error=chain,
                sampled_curvature_peak=float(np.max(abs(K))),
                minimum_actual_map_determinant=float(np.linalg.det(F['J']).min()),
                certificate=certificate,file=rec))
            if not work_ok:continue
            held=[];all_good=True
            for k,(h,old,oldmetric) in enumerate(independent):
                FF=mat.compose(S,layers+[layer],h['x'],h['u'])
                counts['new_actual_held_trials']+=1
                KK=mat.curvature(FF);SK=mat.curvature(S.eval(FF['q'],FF['a']))
                error=float(np.max(abs(KK-SK)))
                if error>2e-7:raise ArithmeticError('Independent true material curvature chain gate failed')
                newmetric=mat.metric(h['G'],mat.tensor(FF))
                accepted=newmetric['gram']<oldmetric['gram']-cfg['continuation']['held_decrease']
                all_good=all_good and accepted
                rec=save(f'actual-conic-held-{trial_id}-{k}.npz',h['x'],h['u'],FF,h['G'],
                         alpha=alpha,reference=reference)
                row=dict(trial=trial_id,layout=k,alpha=alpha,points=len(h['x']),before=oldmetric,
                    actual=newmetric,passed=accepted,curvature_chain_error=error,
                    sampled_curvature_peak=float(np.max(abs(KK))),file=rec)
                held.append(row);emit('held_trial',row)
            if all_good:
                selected=dict(trial=trial_id,alpha=alpha,work=value,held=held,certificate=certificate)
                coeff[4,1]=layer.c;counts['accepted_new_material_layers']=1
                save('actual-conic-selected-work.npz',x,u,F,G,alpha=alpha,reference=reference)
                np.savez_compressed(out/'actual-conic-accepted-layer.npz',coeff=layer.c,knots=layer.k,
                    angular=layer.na,entry_bound=layer.entry_bound,reference=reference,alpha=alpha)
                break
        family['coeff']=coeff
        family['continuation_run']=np.asarray(47546019651,dtype=np.int64)
        family['continuation']=np.asarray('one exact finite spectral direction; true work and all three held layouts gated')
        np.savez_compressed(out/'actual-conic-complete-material-family.npz',**family)
        emit('accepted' if selected else 'no_accepted_layer',dict(selected=selected,
            initial_coefficients_exactly_zero=bool(not np.any(coeff[0])),
            same_fixed_reference=reference,
            every_time_material_rule='same convex quintic interpolation of each coefficient in actual time',
            full_time_metric_claim=False,physical_image_changed=False,
            file=record(out/'actual-conic-complete-material-family.npz')))
        summary['status']='complete'
    except Exception as exc:
        summary.update(status='failed',error=repr(exc),traceback=traceback.format_exc())
        emit('failure',dict(error=repr(exc),traceback=summary['traceback']))
    finally:
        summary['files']=[record(f) for f in sorted(out.iterdir()) if f.is_file() and f.suffix=='.npz']
        emit('complete',dict(status=summary['status'],counts=counts,
            scientific_wall_ns=time.perf_counter_ns()-tick,files=summary['files']))
    return 0 if summary['status']=='complete' else 1

if __name__=='__main__':raise SystemExit(main())
