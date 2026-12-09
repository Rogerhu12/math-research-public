"""Propose future 652-coordinate directions from signed recent TOTAL gradients.

The existing 657-coordinate material search remains authoritative. This module
reads saved endpoints only; it performs no material integration. Stored shell
secant_y is retained as history and is never relabelled as a TOTAL difference.
"""
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
from pathlib import Path
import re

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-657-recent-total-scalar-inverse-v1'
MODE='recent positive 652-total-gradient L-BFGS with scalar inverse seed'
POLICY=['parameters/contact_H080_soft_sync90_657_recent_total_gradient_policy_4f20805d.json',
        '1540edddcaa9c5c001d740e3531e329d6105b25fda0f1ec5eeeae11f6534756d']
MODELS='recent_total_models'
QUALITY='recent_total_quality'
KEY='recent_total_model'


def check(value,message):
    if not value:raise ValueError(message)


def encoded(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def policy():
    data=(BASE/POLICY[0]).read_bytes()
    check(sha256(data).hexdigest()==POLICY[1],'Different 657 TOTAL proposal policy')
    p=json.loads(data)
    check(p['schema']=='q151-H080-657-recent-total-scalar-inverse-policy-v1' and
          (p['history_window'],p['physical_size'],p['shell_allowed_size'],p['total_size'],
           p['spring_coordinates'],p['source_rule'],p['positive_curvature_relative'],
           p['maximum_unit_step'],p['direction_mode'])==
          (4,657,650,652,2,'g5t512_rect8',1e-9,1,MODE) and
          p['inverse_seed']=='positive scalar identity' and
          p['stored_shell_secant_y_used'] is False and p['protected_radius_mode'] is True and
          p['source_integrations_for_proposal']==0 and
          p['scientific_acceptance']==dict(stationarity=2e-5,adjacent_relative_change=.02,changed=False),
          'Different coordinates, original curvature rule or physical acceptance')
    return p


def reference(name,body):
    return [name,len(body),sha256(body).hexdigest()]


def local_reader(root):
    root=Path(root).resolve()
    def read(name):
        p=(root/name).resolve()
        check(p.is_relative_to(root),'Unexpected proposal source path')
        if not p.is_file():return None
        body=p.read_bytes()
        return body,reference(name,body)
    return read


def array_bank(np,raw,read,name,shapes,owner=None):
    found=read(name)
    if found is None:return None
    body,ref=found
    with np.load(BytesIO(body),allow_pickle=False) as f:
        check(set(f.files)==set(shapes)|{'metadata'},'Different signed direction payload layout')
        m=json.loads(f['metadata'].item())
        a={k:f[k].copy() for k in shapes}
    check(m['payload']=={k:raw(v) for k,v in a.items()} and
          all(v.shape==shapes[k] and np.isfinite(v).all() for k,v in a.items()) and
          all(m.get(k)==v for k,v in (owner or {}).items()),
          'Different signed direction arrays or owner')
    return m,a,ref


def accepted(np,raw,read,work):
    found=read(work+'/accepted_material_field.npz')
    if found is None:return None
    body,ref=found
    keys=('x','d','secant_s','secant_y')
    with np.load(BytesIO(body),allow_pickle=False) as f:
        check(set(f.files)==set(keys)|{'metadata'},'Different accepted field layout')
        m=json.loads(f['metadata'].item());a={k:f[k].copy() for k in keys}
    i=len(m['history'])
    check([q['i'] for q in m['history']]==list(range(i)) and
          m['payload']==[raw(a[k]) for k in keys] and
          a['x'].shape==(657,) and a['d'].shape==(2,) and
          a['secant_s'].shape==a['secant_y'].shape==(i,650) and
          all(np.isfinite(v).all() for v in a.values()),
          'Different accepted 657 field or retained shell-step prefix')
    return m,a,ref


def recent(np,raw,read,work,i,owner,g,steps,history):
    """Read at most the last four transitions, including the two spring steps."""
    check(len(history)==i and steps.shape==(i,650) and g.shape==(652,) and
          np.isfinite(g).all(),'Different TOTAL history window')
    root=work+'/surface_search/'
    shapes=dict(x=(657,),d=(2,),g=(652,),delta=(652,))
    samples=[];missing=[]
    frame={k:owner[k] for k in ('plan','endpoint','operator')}
    for j in range(max(0,i-policy()['history_window']),i):
        row=history[j];alpha=row['alpha']
        first=array_bank(np,raw,read,root+str(j)+'/direction.npz',shapes,dict(frame,i=j))
        following=(array_bank(np,raw,read,root+str(j+1)+'/direction.npz',shapes,dict(frame,i=j+1))
                   if j+1<i else None)
        tname=root+str(j)+'/trial_'+float(alpha).hex()+'.npz'
        dname=root+str(j)+'/decision_'+float(alpha).hex()+'.json'
        if first is None or (j+1<i and following is None) or read(tname) is None or read(dname) is None:
            missing.append(dict(i=j,reason='signed complete endpoint, trial or decision absent'))
            continue
        fm,left,fref=first
        check((fm['x'],fm['d'],fm['g'])==tuple(raw(left[k]) for k in ('x','d','g')) and
              (j==0 or [fm['x'],fm['d']]==[history[j-1]['x'],history[j-1]['d']]),
              'Different actual parent of a recent TOTAL pair')
        expected=dict(i=j,plan=owner['plan'],operator=owner['operator'],parent=fm['x'],travel=fm['d'],
                      delta=raw(left['delta']),alpha=alpha)
        tm,trial,tref=array_bank(np,raw,read,tname,dict(x=(657,),d=(2,)),expected)
        target=[row['x'],row['d']]
        check([raw(trial[k]) for k in ('x','d')]==target,'Different actual accepted trial endpoint')
        if j+1==i:
            right=g
            next_source=dict(current_direction=True,i=i,x=owner['x'],d=owner['d'],g=raw(g))
            check(target==[owner['x'],owner['d']],'Different current TOTAL endpoint')
        else:
            nm,nv,nref=following;right=nv['g']
            check([nm['x'],nm['d']]==target and
                  [nm[k] for k in ('x','d','g')]==[raw(nv[k]) for k in ('x','d','g')],
                  'Different following signed TOTAL endpoint')
            next_source=dict(current_direction=False,source=nref)
        db,dref=read(dname);decision=json.loads(db)
        check(decision['i']==j and decision['alpha']==alpha and decision['accepted'] is True and
              decision['parent']==[fm['x'],fm['d']] and decision['trial']==target and
              decision['delta']==raw(left['delta']) and
              decision['parent_g']==raw(left['g']) and decision['trial_g']==raw(right),
              'Different actual accepted decision for a recent TOTAL pair')
        s=alpha*left['delta']
        check(raw(s[:650])==raw(steps[j]) and
              np.array_equal(trial['d'],left['d']+s[650:]),
              'Different original shell step or either signed spring update')
        y=right-left['g']
        source=dict(i=j,alpha=alpha,parent=fref,trial=tref,decision=dref,following=next_source,
                    accepted_point=target,parent_gradient=raw(left['g']),following_gradient=raw(right),
                    full_step=raw(s),retained_shell_step=raw(steps[j]),total_difference=raw(y),
                    spring_step=raw(s[650:]),
                    step_definition='original accepted alpha*delta; first650 equals stored secant_s')
        samples.append((s,y,source))
    return samples,missing


def propose(np,raw,g,radius,samples):
    p=policy();rows=[];chosen=[]
    check(g.shape==(652,) and np.isfinite(g).all() and math.isfinite(radius) and radius>0,
          'Different actual TOTAL gradient or radius')
    for index,(s,y,source) in enumerate(samples):
        ns=float(np.linalg.norm(s));ny=float(np.linalg.norm(y))
        sy=float(s@y);yy=float(y@y);bound=p['positive_curvature_relative']*ns*ny
        good=all(math.isfinite(v) for v in (ns,ny,sy,yy,bound))
        selected=bool(good and ns>0 and ny>0 and yy>0 and sy>bound)
        scalar=lambda v:v if math.isfinite(v) else None
        rows.append(dict(source=source,selected=selected,s_norm=scalar(ns),total_y_norm=scalar(ny),
                         s_total_y=scalar(sy),total_y_squared=scalar(yy),selection_bound=scalar(bound)))
        if selected:chosen.append((index,s,y,sy,yy))
    record=dict(method=MODE,pair_checks=rows,selected_pairs=len(chosen),
                selected_indices=[v[0] for v in chosen],inverse_seed='positive scalar identity',
                stored_shell_secant_y_used=False,legacy_matrix_used=False,new_material_integrations=0)
    if not chosen:return None,None,dict(record,reason='no positive complete recent TOTAL pair')
    gamma=float(chosen[-1][3]/chosen[-1][4])
    if not math.isfinite(gamma) or gamma<=0:
        return None,None,dict(record,reason='invalid positive scalar inverse seed')
    q=g.copy();weights=[]
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        for index,s,y,sy,yy in reversed(chosen):
            a=float(s@q)/sy;weights.append(a);q=q-a*y
        z=gamma*q
        for (index,s,y,sy,yy),a in zip(chosen,reversed(weights),strict=True):
            beta=float(y@z)/sy;z=z+s*(a-beta)
        unscaled=-z
        norm=float(np.linalg.norm(unscaled));slope=float(unscaled@g)
    if not np.isfinite(unscaled).all() or not all(math.isfinite(v) for v in (norm,slope)) or norm<=0 or slope>=0:
        return None,None,dict(record,reason='nonfinite or non-descent inverse proposal')
    scale=min(1.,radius/norm);delta=scale*unscaled
    actual=float(delta@g);curvature=-scale*actual;selected_norm=float(np.linalg.norm(delta))
    if (not np.isfinite(delta).all() or not np.any(delta) or
            not all(math.isfinite(v) for v in (actual,curvature,selected_norm)) or
            actual>=0 or curvature<=0 or selected_norm<=0):
        return None,None,dict(record,reason='invalid radius-limited TOTAL proposal')
    record.update(route='recent TOTAL',mode=MODE,gamma=gamma,scale=scale,radius=radius,
                  unscaled_norm=norm,unscaled_slope_Nmm=slope,actual_slope_Nmm=actual,
                  curvature_Nmm=curvature,curvature_definition='-scale * actual_slope_Nmm',
                  curvature_origin='Directional curvature of the proposed inverse-BFGS model, not the retained shell Hessian.',
                  norm=selected_norm,reason='positive recent TOTAL pairs',shift=0.)
    return delta,unscaled,record


def write_model(np,raw,root,work,i,owner,epoch,frame,prefix,arrays,algorithm):
    m=dict(schema=SCHEMA+'/model',epoch=epoch,owner=owner,frame=frame,accepted_prefix=prefix,
           algorithm=algorithm,payload={k:raw(v) for k,v in arrays.items()})
    stream=BytesIO()
    np.savez_compressed(stream,metadata=np.array(encoded(m).decode()),**arrays)
    body=stream.getvalue();signature=sha256(body).hexdigest()
    name=work+'/'+MODELS+'/'+str(i)+'/'+signature+'.npz'
    path=root/name;path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():check(path.read_bytes()==body,'Different immutable TOTAL model')
    else:
        temp=path.with_suffix('.tmp');temp.write_bytes(body);temp.replace(path)
    return reference(name,body)


def read_model(np,raw,read,ref,work):
    check(type(ref) is list and len(ref)==3 and
          re.fullmatch(re.escape(work+'/'+MODELS+'/')+r'[0-9]+/[0-9a-f]{64}\.npz',ref[0]) and
          Path(ref[0]).stem==ref[2],'Different content-addressed TOTAL model name')
    found=read(ref[0]);check(found is not None and found[1]==ref,'Missing or different TOTAL model member')
    body,_=found
    with np.load(BytesIO(body),allow_pickle=False) as f:
        keys={'gradient','steps','total_differences','unscaled','delta'}
        check(set(f.files)==keys|{'metadata'},'Different TOTAL proposal input layout')
        m=json.loads(f['metadata'].item());a={k:f[k].copy() for k in keys}
    k=len(m['algorithm']['pair_checks'])
    check(m['schema']==SCHEMA+'/model' and 0<=k<=4 and
          a['gradient'].shape==a['unscaled'].shape==a['delta'].shape==(652,) and
          a['steps'].shape==a['total_differences'].shape==(k,652) and
          m['payload']=={n:raw(v) for n,v in a.items()} and all(np.isfinite(v).all() for v in a.values()),
          'Different saved TOTAL proposal payload')
    return m,a


def proposed(inner,root,work,epoch,ctrl,i,owner,x,d,v,h,radius,direction,legacy_mode):
    np,raw=inner.np,inner.raw
    read=local_reader(root);stored=accepted(np,raw,read,work)
    if stored is None:
        check(i==0,'Missing original accepted field for TOTAL history')
        history=[];steps=np.empty((0,650));prefix=dict(count=0,history=sha256(encoded([])).hexdigest(),shell_steps=raw(steps))
    else:
        m,a,ref=stored;history=m['history'];steps=a['secant_s']
        check(len(history)==i and m['plan']==owner['plan'] and m['origin']==owner['endpoint'] and
              m['radius']==radius and [raw(a[k]) for k in ('x','d')]==[raw(x),raw(d)],
              'Different actual field, retained radius or accepted prefix')
        prefix=dict(count=i,history=sha256(encoded(history)).hexdigest(),shell_steps=raw(steps))
    check(ctrl.W.shape==(657,650) and ctrl.A.shape[1]==657 and ctrl.soft and len(d)==2 and
          v[1].shape==(652,) and v[2]['source_rule']=='g5t512_rect8' and
          v[2]['operator_identity']==ctrl.operator_identity and
          [v[2]['x_sha256'],v[2]['d_sha256']]==[raw(x),raw(d)],
          'Different physical 657 TOTAL source')
    samples,missing=recent(np,raw,read,work,i,owner,v[1],steps,history)
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        step,unscaled,record=propose(np,raw,v[1],radius,samples)
    record['missing_endpoints']=missing
    if step is None:
        step,shift=direction(h,v[1],radius)
        value=float(step@(h@step))
        record.update(route='original fallback',mode=legacy_mode,shift=float(shift),
                      legacy_matrix_used=True,matrix_sha256=raw(h),matrix_shape=list(h.shape),
                      curvature_Nmm=value if math.isfinite(value) else None,
                      curvature_origin='Original unshifted assembled contact and retained shell model.',
                      curvature_definition='delta @ (legacy_h @ delta)',
                      actual_slope_Nmm=float(step@v[1]),norm=float(np.linalg.norm(step)),radius=radius)
        unscaled=step.copy()
    else:shift=0.
    check(step.shape==(652,) and np.isfinite(step).all() and float(step@v[1])<0,
          'Invalid actual material descent after proposal or original fallback')
    arrays=dict(gradient=v[1].copy(),
                steps=np.stack([s for s,y,r in samples]) if samples else np.empty((0,652)),
                total_differences=np.stack([y for s,y,r in samples]) if samples else np.empty((0,652)),
                unscaled=unscaled,delta=step.copy())
    frame=dict(W=raw(ctrl.W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference),operator=ctrl.operator_identity,
               source_rule=v[2]['source_rule'])
    ref=write_model(np,raw,root,work,i,owner,epoch,frame,prefix,arrays,record)
    compact=dict(schema=SCHEMA+'/direction',epoch=epoch,inputs=ref,route=record['route'],mode=record['mode'],
                 delta=raw(step),g=raw(v[1]),radius=radius,shift=float(shift),
                 curvature_Nmm=record['curvature_Nmm'],norm=record['norm'],
                 source_rule=frame['source_rule'])
    return step,shift,compact


def protected_radius(helper,p,mode,alpha,norm,radius,model):
    source=inspect.getsource(helper.quality_radius)
    before="    protected = mode == 'new diagonally preconditioned projected gradient'"
    after="    protected = mode in ('new diagonally preconditioned projected gradient', TOTAL_MODE)"
    check(source.count(before)==1,'Different original radius protection')
    scope=dict(helper.quality_radius.__globals__,TOTAL_MODE=MODE)
    exec(compile(source.replace(before,after),str(HERE)+'::protected_total_radius','exec'),scope)
    return scope['quality_radius'](p,mode,alpha,norm,radius,model)


def feedback_value(helper,thresholds,model,direction,decision):
    value=helper.scalar_model(decision['alpha'],decision['slope_Nmm'],model['curvature_Nmm'],
                              decision['parent_Nmm'],decision['trial_Nmm'])
    radius=reason=None
    if decision['accepted']:
        if model['route']=='recent TOTAL':
            radius,reason=protected_radius(helper,thresholds,model['mode'],decision['alpha'],
                                            model['norm'],direction['radius'],value)
        else:
            radius,reason=helper.quality_radius(thresholds,model['mode'],decision['alpha'],
                                                model['norm'],direction['radius'],value)
    return dict(model=value,accepted=decision['accepted'],previous_radius=direction['radius'],
                norm=model['norm'],mode=model['mode'],next_radius=radius,reason=reason,
                curvature_origin=('inverse-BFGS directional model' if model['route']=='recent TOTAL'
                                  else 'original unshifted assembled matrix'),
                runtime_slope_source='original measured decision',new_material_integrations=0)
