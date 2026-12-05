"""Take eight real 2.5-degree held steps from the measured H080 compliant/synchronous 70-degree field."""
import argparse
from copy import copy
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as chronology

HERE=Path(__file__).resolve()
check,digest=chronology.previous.check,chronology.previous.digest
FOLDER='held_70_to_90_step_2p5'
DEGREES=[72.5,75.,77.5,80.,82.5,85.,87.5,90.]


def restored_segment(a):
    if not a.segment_resume:
        return
    from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
    check(digest(a.segment_resume)==a.segment_resume_sha256,'Different fine-segment resume registration')
    opt=json.loads(a.segment_resume.read_bytes())
    spec=opt['archive']
    registered=a.segment.parent.parent / opt['producer_job'][0]
    check(digest(registered)==opt['producer_job'][1],'Different original fine-segment job')
    job=json.loads(registered.read_bytes())
    args=job['args']
    check(job['script']==HERE.name and opt['entry_sha256']==digest(HERE)
          and args[args.index('--segment-sha256')+1]==a.segment_sha256
          and args[args.index('--resume-sha256')+1]==a.resume_sha256
          and args[args.index('--registration-sha256')+1]==a.registration_sha256 and
          spec['archive_name']=='q151-extension-'+str(spec['run_id'])+'-1-'+job['name'],
          'Different fine loading path or parent archive')
    dest=a.grid_dir/('actual_fine_segment_'+str(spec['archive_id'])+'.zip')
    archive_download(spec,dest)
    with ZipFile(dest) as zp:
        names=zp.namelist()
        check(len(names)==len(set(names)),'Duplicate fine-history archive member')
        ptr=FOLDER+'/source_path_progress.json'
        p=json.loads(zp.read(ptr))
        check(p['request_sha256']==a.segment_sha256,'Different partial fine-history contract')
        for name in names:
            f=Path(name)
            if not f.parts or f.parts[0]!=FOLDER or f.suffix not in ('.npz','.json'):
                continue
            check(not f.is_absolute() and '..' not in f.parts,'Invalid fine-history member')
            path=a.out/f
            path.parent.mkdir(exist_ok=True,parents=True)
            data=zp.read(name)
            if path.exists():check(path.read_bytes()==data,'Different existing fine checkpoint')
            else:path.write_bytes(data)


def copy_anchor(coarse,hist,i):
    from contact_source_path_history_4f20805d import put
    key=str(i)
    node=coarse.doc['nodes'][key]
    prefix=key+'/'
    candidates={k:v for k,v in coarse.doc['candidates'].items() if k.startswith(prefix)}
    names={node['summary'],node['detail']}
    for can in candidates.values():
        names.add(can['state'])
        if can.get('entry'):names.add(can['entry'])
    for name in names:
        data=coarse.bytes(name)
        check(hist.obj(data,Path(name).suffix)==name,'Different actual path object at segment root')
    if key in hist.doc['nodes']:
        check(hist.doc['nodes'][key]==node and all(hist.doc['candidates'][k]==v for k,v in candidates.items()),
              'Different historical root in the fine continuation')
    else:
        hist.doc['nodes'][key]=node
        hist.doc['candidates'].update(candidates)
        hist.flush()
    put(hist.out/('source_step_%03d.json'%i),coarse.bytes(node['summary']))


def clone_closure(fn, **replacements):
    names=fn.__code__.co_freevars
    check(set(replacements)<=set(names),'The original physical readback changed its captured arguments')
    def cell(value):
        return (lambda: value).__closure__[0]
    values=tuple(cell(replacements[name]) if name in replacements else old for name,old in zip(names,fn.__closure__))
    return FunctionType(fn.__code__,fn.__globals__,fn.__name__,fn.__defaults__,values)


def comparisons(current,previous):
    import numpy as np
    out={}
    for k in ('finger_N','finger_travel_mm','finger_area_mm2','drive_torque_Nm','upper_drive_torque_Nm',
              'lower_drive_torque_Nm','amplitude_ratio','C_over_C0','projected_C_mm','projected_S_mm',
              'membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J',
              'min_area_ratio','projected_inf','projected_l2'):
        a=np.asarray(current[k],float);b=np.asarray(previous[k],float)
        def one(x,y):
            delta=float(x-y)
            return dict(fine=float(x),coarse=float(y),fine_minus_coarse=delta,
                        relative_to_fine=(abs(delta/float(x)) if x!=0 else None))
        out[k]=one(a,b) if a.ndim==0 else [one(x,y) for x,y in zip(a,b,strict=True)]
    for key in current['quadrature_strain_extrema']:
        a=current['quadrature_strain_extrema'][key];b=previous['quadrature_strain_extrema'][key]
        out[key]=one(a,b)
    return out


def segment(a,p,coarse,shell,ex,cp,param,identity,model,W,F,low,high,rule,bind_old,original_read,
            advance,correct,guard,event):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw,save
    from contact_source_path_history_4f20805d import History
    from contact_source_predict_correct_4f20805d import LoadedControl,source_comparison
    from contact_measured_force_phase_continue_4f20805d import save_gradient
    from contact_639_chronological_chord_and_halfturn_4f20805d import bind_material
    original=json.loads((chronology.previous.BASE/p['coarse_formal'][0]).read_bytes())
    accepted=original['accepted']
    check(len(accepted)==19 and p['degrees']==DEGREES and len(coarse.doc['nodes'])==19 and
          coarse.doc['physical_model']==model==original['physical_model'] and
          model['fixture']=='H080-compliant-sync' and model['pad']==[96,3072,128.,1.] and
          model['reference_weights']==[raw(b.weights) for b in cp.bands] and raw(cp.rest_centers)==model['centers'] and
          raw(W)==model['W'] and raw(ex.constraint_rows)==model['A'] and raw(F['H0'])==model['H0'] and
          W.shape==(639,632) and param.gap=='compliant' and param.end=='sync' and param.h==.8,
          'Different H080 held field, material, seven rows, contact grid or two springs')
    for i in range(19):
        row=accepted[i]
        x,d,doc=coarse.restore(i)
        check(row['index']==i and row['theta_deg']==doc['theta_deg']==5.*i and row['endpoint']==doc['endpoint']
              and (row['x'],row['d'])==(raw(x),raw(d)) and doc['stationary_on_fine_rule']
              and (not i or doc['source_predecessor']==accepted[i-1]['endpoint']),
              'Different original coarse ancestry or actual state')
    coarse70=accepted[14]
    check((coarse70['x'],coarse70['d'],coarse70['endpoint'])==tuple(p['root70'][k] for k in ('x','d','endpoint')),
          'Different measured 70-degree segment root')
    work=a.out/FOLDER
    work.mkdir(parents=True,exist_ok=True)
    restored_segment(a)
    hist=History(work,model,a.segment_sha256)
    mats=work/'materials';mats.mkdir(exist_ok=True)
    for i in (13,14):
        copy_anchor(coarse,hist,i)
    def load(x):
        if bind_material(hist,identity,high,x):return
        bind_old(x)
    def persist(x):
        u,g,part=high(x)
        path=save_gradient(mats,x,u,g,part,identity)
        return dict(file=str(path.relative_to(work)),npz_sha256=digest(path),raw_sha256=raw(g))
    for i in (13,14):
        x,d,rec=hist.restore(i)
        before=high.traversals
        load(x);_,g,_=high(x)
        check(high.traversals==before and raw(g)==accepted[i]['stored']['shell_gradient_raw'],
              'Different archived material derivative at the chronological root')
        persist(x)
    def control(deg):
        return LoadedControl(shell,ex,cp,W,param,np.deg2rad(deg),identity)
    x,d,anchor=hist.restore(14);before=high.traversals
    ctrl=control(70.);actual=ctrl.read(high,x,d)[2]
    check(ctrl.operator_identity==anchor['operator_identity'] and ctrl.allowed(actual) and
          high.traversals==before and all(np.allclose(actual[k],anchor['actual'][k],atol=2e-8,rtol=2e-7)
          for k in ('finger_N','finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm',
                    'projected_inf','membrane_J','bending_J','total_potential_J')),
          'Different 70-degree physical predecessor or material replay')
    local=copy(a);local.out=work;local.through_index=22
    # Only the readback cadence changes here. This table does not request a stability classification.
    read_indices={str(i):['common loading angle'] for i in (16,18,20,22)}
    read=clone_closure(original_read,a=local,hist=hist,bind=load,keep_shell=persist,
                       registration={'event_indices':read_indices})
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls
    read=record_independent_calls(read,hist,identity,model,param.h)
    known={}
    comparison={}
    def extrema(rows):
        def val(ob,label):
            if label.startswith('finger_') and label.endswith('_N'):
                return abs(ob['finger_N'][int(label.split('_')[1])])
            if label in ('mid_abs','exterior_abs','interior_abs'):
                face={'mid_abs':'middle','exterior_abs':'exterior','interior_abs':'interior'}[label]
                v=ob['quadrature_strain_extrema']
                return max(abs(v[face+'_min']),abs(v[face+'_max']))
            if label=='minimum_amplitude_ratio':return ob['amplitude_ratio']
            return abs(ob[label])
        result={}
        for label in ('finger_0_N','finger_1_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm',
                      'mid_abs','exterior_abs','interior_abs','minimum_amplitude_ratio'):
            values=[(val(row['actual'],label),row['theta_deg'],row['endpoint']) for row in rows]
            choose=min if label=='minimum_amplitude_ratio' else max
            ext=choose(t[0] for t in values)
            result[label]=dict(value=ext,at_degrees=[a for v,a,_ in values if v==ext],
                               endpoints=[e for v,_,e in values if v==ext])
        return result
    def summary(status):
        current=[hist.restore(i)[2] for i in sorted(map(int,hist.doc['nodes'])) if i>=14]
        last=current[-1]['theta_deg']
        original_rows=[coarse.restore(i)[2] for i in range(14,19) if 5.*i<=last]
        save(work/'angle_step_comparison.json',dict(status=status,contract=a.segment_sha256,model=identity,
            accepted_root=coarse70,original_coarse_archive=original['producer']['artifact'],
            inherited_original_indices=[0,14],requested_degrees=DEGREES,
            actual_fine_nodes=[int(j) for j in sorted(hist.doc['nodes'],key=int) if int(j)>14],
            observed_extrema=dict(fine=extrema(current),coarse=extrema(original_rows),
                                  fine_interval_deg=[70.,last],coarse_interval_deg=[70.,original_rows[-1]['theta_deg']],
                                  strain_source=high.name,scope='Sampled controls in this interval'),
            common_angle_comparisons=comparison))
    def write_compare(i):
        degree=DEGREES[i-15]
        x,d,now=hist.restore(i)
        prior=hist.restore(i-1)[2]
        check(now['source_predecessor']==prior['endpoint'] and now['theta_deg']==degree and now['stationary_on_fine_rule'],
              'Different actual refined predecessor or physical angle')
        item=dict(index=i,degree=degree,actual_parent=prior['endpoint'],fine_field=now['endpoint'],
                  status=now['selected_spectrum_classification'],source=now['actual'],
                  selected_seed=now['selected_seed'],connected=now['sampled_stationary_chain_from_declared_anchor'])
        if degree%5==0.:
            j=int(degree/5)
            cx,cd,base=coarse.restore(j)
            item.update(coarse_field=base['endpoint'],coarse_classification=base['selected_spectrum_classification'],
                        quantities=comparisons(now['actual'],base['actual']),coefficient_l2_mm=float(np.linalg.norm(x-cx)),
                        travel_difference_mm=(d-cd).tolist())
            oldface=coarse.out/('physical_%03d.json'%j);newface=work/('physical_%03d.json'%i)
            if oldface.exists() and newface.exists():
                bf=json.loads(oldface.read_bytes());nf=json.loads(newface.read_bytes())
                check(bf['endpoint']==base['endpoint'] and nf['endpoint']==now['endpoint'] and
                      bf['model']==nf['model']==identity,'Different face/source comparison field')
                item['independent_reads']=dict(coarse_sha256=digest(oldface),fine_sha256=digest(newface),
                                               coarse_faces=bf['face']['fine_envelope'],fine_faces=nf['face']['fine_envelope'])
        comparison[str(degree)]=item
        save(work/('measured_control_%03d.json'%i),item)
        summary('in progress')
    summary('in progress')
    for i,degree in enumerate(DEGREES,15):
        guard()
        if str(i) in hist.doc['nodes']:
            read(i);write_compare(i)
            if hist.restore(i)[2]['selected_seed']!='source_predecessor':
                summary('secondary equilibrium selected; chronological connection requires examination');return 2
            continue
        px,pd,prior=hist.restore(i-1);load(px)
        ctrl=control(degree)
        def solve(pred,fine,x,d,record,deadline):
            load(x);start=ctrl.read(fine,x,d);logs=[]
            def log(row):
                event(dict(path_index=i,**row))
                logs.append({k:row[k] for k in ('kind','iteration','elapsed_s') if k in row})
            xx,dd,last=correct(ctrl,fine,x,d,start,record,log,deadline)
            mixed=ctrl.read(pred,xx,dd)[2]
            return xx,dd,dict(initial_fine=start[2],final_fine=last[2],optimizations=logs,
                mixed_same_final_field=dict(stationary=ctrl.allowed(mixed),physics=source_comparison(mixed,last[2])))
        ctrl.solve_candidate=solve
        def record(idx,name,sx,sd,x,d,ob):
            if ob['source_rule']==high.name:persist(x)
            hist.record(idx,name,sx,sd,x,d,ob)
            live={v['x_sha256'] for v in hist.doc['candidates'].values()}
            for path in mats.glob('saved_g5_*.npz'):
                if path.stem.removeprefix('saved_g5_') not in live:path.unlink()
        saved=hist.candidates(i)
        for xx,dd,_ in saved.values():load(xx)
        # The physical primary always starts at its own preceding fine equilibrium. An actual
        # coarse field at this very angle is eligible only as a secondary after true descent.
        alt=(px,pd,dict(kind='same predecessor; no distinct eligible same-angle field',theta_deg=degree))
        if degree%5==0.:
            j=int(degree/5);cx,cd,cr=coarse.restore(j)
            before=high.traversals;load(px);bind_old(cx)
            ub,_,ob=ctrl.read(high,px,pd)
            _,gs,_=high(px);ec,gc,gd,_,_=cp.value(px,ctrl.theta,pd,param.penalty)
            uc,gcandidate,oc=ctrl.read(high,cx,cd)
            slope=float((gs+gc)@(cx-px)+(gd+param.finger_stiffness*pd)@(cd-pd))
            check(high.traversals==before and cr['operator_identity']==ctrl.operator_identity and ctrl.allowed(oc) and
                  raw(high(cx)[1])==accepted[j]['stored']['shell_gradient_raw'],
                  'Different coarse comparison field at the same control')
            permitted=bool(slope<0. and uc<ub and uc<=ub+1.e-4*slope and
                           np.isfinite(gcandidate).all() and oc['proper_pose'] and oc['constraint_residual']<1.e-7)
            info=dict(actual_fine_previous=prior['endpoint'],original_coarse_field=cr['endpoint'],
                      true_seed_J=ub/1000.,true_trial_J=uc/1000.,slope_Nmm=slope,armijo=permitted)
            save(work/('same_control_candidate_%03d.json'%i),info)
            if permitted:alt=(cx,cd,dict(kind='actual same-angle coarse candidate after measured descent',**info))
        def events(index,name,parent,x,d,obs,flags):
            previous=parent[2]['actual']
            changed=not np.array_equal(np.asarray(previous['finger_area_mm2'])>0.,np.asarray(obs['finger_area_mm2'])>0.)
            return ['observed change in which physical finger has positive active area'] if changed else []
        x,d,row=advance(ctrl,low,high,(px,pd,prior),alt,degree,i,[],known,record,guard,restored=saved,
                        finish=hist.finish,stability_events=events,gradient_trials=8)
        if not row['stationary_on_fine_rule']:
            save(work/'unresolved.json',row);summary('unresolved actual fine equilibrium');return 2
        persist(x);hist.node(row);write_compare(i)
        read(i);write_compare(i)
        if row['selected_seed']!='source_predecessor':
            summary('secondary equilibrium selected; chronological connection requires examination');return 2
    # One measured event diagnostic: classify the finer endpoint of the largest actual
    # amplitude drop. No jump is presumed by the finite-difference selector.
    changes=[]
    for i in range(15,23):
        old=hist.restore(i-1)[2];now=hist.restore(i)[2]
        changes.append((old['actual']['amplitude_ratio']-now['actual']['amplitude_ratio'],i))
    loss,i=max(changes)
    if loss>0:
        x,d,row=hist.restore(i)
        path=work/'largest_observed_amplitude_drop_spectrum.json'
        if path.exists():
            earlier=json.loads(path.read_bytes())
            check(earlier['endpoint']==row['endpoint'] and earlier['operator']==row['operator_identity'] and
                  earlier['contract']==a.segment_sha256,'Different measured change or spectrum')
        else:
            guard();load(x);ctrl=control(row['theta_deg']);hstate=ctrl.read(high,x,d)
            check(ctrl.allowed(hstate[2]) and ctrl.operator_identity==row['operator_identity'],'Different measured drop field')
            cand=hist.candidates(i)[row['selected_seed']][2]['entry']
            proof=cand.get('spectrum',{}).get('spectrum')
            if proof is None:proof=ctrl.spectrum(high,x,d,guard)[0]
            save(path,dict(contract=a.segment_sha256,index=i,theta_deg=row['theta_deg'],endpoint=row['endpoint'],
                operator=ctrl.operator_identity,amplitude_drop=loss,source=high.name,spectrum=proof))
    summary('eight real half steps completed')
    return 0


def run(a):
    import contact_H080_actual_path_resume_original_band_values_4f20805d as bands
    check(digest(a.segment)==a.segment_sha256 and bool(a.segment_resume)==bool(a.segment_resume_sha256),
          'Different angle-step registration')
    p=json.loads(a.segment.read_bytes())
    check(p['degrees']==DEGREES and p['original_request']==a.registration_sha256 and
          p['original_206_resume']==a.resume_sha256 and
          digest(chronology.previous.BASE/p['coarse_formal'][0])==p['coarse_formal'][1] and
          all(digest(HERE.with_name(n))==s for n,s in p['operators'].items()),'Different physical owner or source formal')
    original=bands.changed
    def prepare(fn,edits,scope):
        if fn.__name__!='execute' or edits is not bands.REPLACEMENTS:return original(fn,edits,scope)
        anchor='            declared=np.zeros(639);travel=np.zeros(2)'
        call=('            return local_segment(a,hist,sh,ex,cp,param,identity,model_id,W,F,low,high,rule,bind,'
              'read_physics,advance,correct,guard,event)')
        return original(fn,[*edits,(anchor,call)],dict(scope,local_segment=lambda aa,*vals:segment(aa,p,*vals)))
    old_search=chronology.install_search
    def with_early(stack,args,reg):
        old_search(stack,args,reg)
        from contact_previous_G5_early_trial_and_independent_material_4f20805d import install
        install(stack,args.out/FOLDER)
    with patch.object(bands,'changed',prepare),patch.object(chronology,'install_search',with_early):
        return chronology.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','resume','segment','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume','segment'):parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--segment-resume',type=Path);parser.add_argument('--segment-resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=(144,))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        chronology.previous.shared.save(a.out/'failure_held_angle_refinement.json',dict(
            type=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-4500:]))
        raise
