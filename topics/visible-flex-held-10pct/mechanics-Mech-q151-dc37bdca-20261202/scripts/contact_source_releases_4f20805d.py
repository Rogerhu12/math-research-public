"""Release source-path endpoints selected at the same material controls as the original held-cycle protocol."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import numpy as np

from contact_F15_30deg_fine_4f20805d import check, digest, raw
from contact_source_path_history_4f20805d import encoded, put
from contact_source_predict_correct_4f20805d import candidate, source_comparison


def selected(history):
    ids = sorted(map(int, history.doc['nodes']))
    rows = {i: history.restore(i)[2] for i in ids}
    mandatory = {i for i in (9,18,72) if i in rows}
    reasons = {i:['original outward angle '+str(rows[i]['theta_deg'])] for i in mandatory}
    complete = ids == list(range(145))
    if complete:
        maximum = max(ids,key=lambda i:rows[i]['actual']['total_potential_J'])
        minimum = min(ids,key=lambda i:rows[i]['actual']['amplitude_ratio'])
        reasons.setdefault(maximum,[]).append('actual full-cycle maximum potential')
        reasons.setdefault(minimum,[]).append('actual full-cycle minimum two-component amplitude')
    return reasons,complete


def sample_parent(history,i,kind,sh,ex,cp,p,physical,low,high,probe,guard):
    from contact_source_release_control_4f20805d import ReleaseControl
    from contact_F15_held_face_peaks_4f20805d import read_level, envelope, compare_envelopes
    x0,d0,parent = history.restore(i)
    theta = np.deg2rad(parent['theta_deg'])
    top = ex.constraint_rows[:6]
    if kind=='polar':
        A = top
        W = ex.W if p.end=='free' else ex.Wrel
    else:
        A, W = ex.constraint_rows, ex.W
    check(parent['stationary_on_fine_rule'] and raw(x0)==parent['actual']['x_sha256'] and
          raw(d0)==parent['actual']['d_sha256'], 'Different loaded source parent')
    ctrl = ReleaseControl(sh,ex,cp,p,theta,physical,kind,W,A)
    origin = dict(parent_index=i, parent_endpoint=parent['endpoint'], loaded_x=raw(x0), loaded_fingers=raw(d0),
                  physical=physical, release=kind, theta_deg=parent['theta_deg'], operator=ctrl.operator_identity)
    folder = history.out/'release_source'/('%03d-%s'%(i,kind))
    folder.mkdir(parents=True,exist_ok=True)
    progress = folder/'progress.json'
    def obj(data,suffix):
        name = sha256(data).hexdigest()+suffix
        f = folder/name
        if f.exists():check(digest(f)==name.split('.')[0],'Changed release checkpoint')
        else:put(f,data)
        return name
    def arrays(x,e):
        f = BytesIO()
        np.savez_compressed(f,x=x,extra=e)
        return obj(f.getvalue(),'.npz')
    def open_arrays(name):
        check(Path(name).name==name and digest(folder/name)==name.split('.')[0],'Changed release field')
        with np.load(folder/name,allow_pickle=False) as f:return f['x'].copy(),f['extra'].copy()
    state = dict(schema='q151-true-held-source-release-v1',origin=origin, attempts={},stage='received loaded parent')
    if progress.exists():
        state=json.loads(progress.read_bytes())
        check(state['origin']==origin,'Different held parent, shape space or released hand')
        if state.get('complete'):return state
    def flush():put(progress,encoded(state))
    def write_trial(label,x,e,ob):
        ptr=state['attempts'].setdefault(label,{})
        prior=ptr.get('state')
        ptr.update(state=arrays(x,e),x_sha256=raw(x),extra_sha256=raw(e),projected_inf=ob['projected_inf'],
                   rule=ob['source_rule'])
        flush()
        keep={q.get('state') for q in state['attempts'].values()}
        if prior and prior not in keep:(folder/prior).unlink(missing_ok=True)
    def solve(label,x,e):
        old = state['attempts'].get(label,{})
        if old.get('state'):
            x,e = open_arrays(old['state'])
            check(raw(x)==old['x_sha256'] and raw(e)==old['extra_sha256'],'Wrong restored release iterate')
            if old.get('final'):
                return x,e,old['final']
        x,e,technology = candidate(ctrl,low,high,x,e,lambda q,r,ob:write_trial(label,q,r,ob),guard)
        ob = technology['final_fine']
        write_trial(label,x,e,ob)
        if ctrl.allowed(ob):
            state['attempts'][label]['final']=ob
            state['attempts'][label]['mixed_same_final_field']=technology['mixed_same_final_field']
        flush()
        return x,e,ob
    label='from_loaded'
    x,e,ob=solve(label,x0,ctrl.initial(d0))
    for repeat in range(3):
        if not ctrl.allowed(ob):
            state.update(stage='unresolved release stationarity',chosen=label);flush();return state
        rec=state['attempts'][label]
        if 'spectrum' in rec:
            spectrum=rec['spectrum']
            with np.load(folder/rec['lowest_mode'],allow_pickle=False) as z:mode=z['mode']
            check(digest(folder/rec['lowest_mode'])==rec['lowest_mode'].split('.')[0],'Wrong retained release mode')
        else:
            pending=folder/'matrix_columns'
            pending.mkdir(exist_ok=True)
            prefix=sha256(encoded(dict(operator=ctrl.operator_identity,x=raw(x),extra=raw(e),
                        step=p.hessian_step,source=high.name))).hexdigest()
            bank={}
            size=W.shape[1]+len(e)
            def columns(t,j,v):
                # A signed 32-column block caps manifest length and permits restart without repeating finished blocks.
                first=32*(j//32);width=min(32,size-first);key=(t,first)
                f=pending/(prefix+'-'+float(t).hex()+'-'+str(first)+'.npz')
                if key not in bank:
                    if f.exists():
                        with np.load(f,allow_pickle=False) as archive:
                            values=archive['values'].copy()
                            check(values.shape==(size,width) and raw(values)==archive['raw_sha256'].item() and
                                  int(archive['first'])==first and archive['prefix'].item()==prefix,
                                  'Corrupt released-hand tangent block')
                        bank[key]=(values,True)
                    else:bank[key]=(np.empty((size,width)),False)
                values,ready=bank[key]
                if v is None:
                    return values[:,j-first] if ready else None
                values[:,j-first]=v
                if j-first+1==width:
                    b=BytesIO()
                    np.savez_compressed(b,values=values,raw_sha256=raw(values),first=first,prefix=prefix)
                    put(f,b.getvalue());bank[key]=(values,True)
                return v
            spectrum, mode = ctrl.spectrum(high,x,e,guard,columns)
            b=BytesIO();np.savez_compressed(b,mode=mode)
            rec.update(spectrum=spectrum,lowest_mode=obj(b.getvalue(),'.npz'))
            flush()
            for f in pending.glob(prefix+'-*.npz'):f.unlink()
        if spectrum['classification']!='resolved_negative' or repeat==2:break
        choices=[]
        for sign in (-1,1):
            sub='negative_%d_%+d'%(repeat,sign)
            xx,ee=ctrl.trial(x,e,sign*.03*mode)
            xx,ee,trial=solve(sub,xx,ee)
            if ctrl.allowed(trial):choices.append((trial['total_potential_J'],sub,xx,ee,trial))
        if not choices:break
        energy,other,xx,ee,trial=min(choices,key=lambda z:z[0])
        if energy>=ob['total_potential_J']-1.e-13:break
        label,x,e,ob=other,xx,ee,trial
    state.update(chosen=label,stage='independent source and face checks',stationary=ctrl.allowed(ob));flush()
    _,_,hand=ctrl.contact(x,e)
    shape=ex.iso.evaluate(x,theta,hand)
    fields=[('release',i,{'fingers':hand['fingers']},x,ctrl.split(e)[0])]
    records={}
    for nr,nt in ((24,512),(48,256),(48,512)):
        guard();records[nr,nt]=read_level(sh,fields,nr,nt)[0]
    last=records[48,512]
    axes={}
    for axis in ('radial_probe','angular_probe'):
        guard();source=probe(axis)
        try:
            check_value=ctrl.read(source,x,e)[2]
            axes[axis]=dict(rule=source.name,projected_inf=check_value['projected_inf'],
                       stationary=ctrl.allowed(check_value),observables=source_comparison(check_value,ob))
        finally:source.stream.close()
    state.update(stage='complete',complete=True,observed=ob,shape=shape,contact=hand,source_axes=axes,
                 fine_faces=envelope(last),radial_faces=compare_envelopes(records[24,512],last),
                 angular_faces=compare_envelopes(records[48,256],last),peaks=last['extrema'],
                 spectrum_classification=state['attempts'][label]['spectrum']['classification'])
    flush();return state


def process(history,sh,ex,cp,p,physical,low,high,probe,guard):
    reasons,complete=selected(history)
    out=dict(all_145_actual_loading_points_available=complete,release_selection=reasons,states=[])
    path=history.out/'source_releases_summary.json'
    put(path,encoded(out))
    for i in sorted(reasons):
        for kind in ('waist','polar'):
            guard()
            result=sample_parent(history,i,kind,sh,ex,cp,p,physical,low,high,probe,guard)
            row=dict(index=i,hand=kind,stage=result['stage'],complete=result.get('complete',False))
            if row['complete']:
                obs=result['observed']
                row.update(state=result['attempts'][result['chosen']]['state'],amplitude_ratio=obs['amplitude_ratio'],
                  C_over_C0=obs['C_over_C0'],potential_J=obs['total_potential_J'],projected_inf=obs['projected_inf'],
                  signed_finger_N=obs['finger_N'],spectrum=result['spectrum_classification'],
                  stationary_axes={k:v['stationary'] for k,v in result['source_axes'].items()})
            out['states'].append(row);put(path,encoded(out))
    return out
