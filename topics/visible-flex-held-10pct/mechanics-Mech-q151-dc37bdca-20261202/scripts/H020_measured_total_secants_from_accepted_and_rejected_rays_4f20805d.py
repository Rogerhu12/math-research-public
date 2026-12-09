"""Use measured total-force changes from distinct physical search rays for new proposals."""
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path

MODEL_DIR = 'peak_field/measured_total_secant_models'
TOTAL_DIR = 'peak_field/measured_total_secant_endpoints'
MODE = 'full shifted model with verified measured total secants'
FALLBACK = 'original diagonal direction on the measured total secant model'
POLICY = dict(max_distinct_rays=8, curvature_relative=1.e-12, radius=2.,
    selection='shortest verified completely rejected step on the signed ray; otherwise its accepted secant',
    model='current contact, independent springs and projected natural reference; one update per ray',
    nonpositive_model_quadratic='positive rank-one symmetric secant correction',
    new_material_integrations=0)


class Unavailable(ValueError):
    """An optional measured secant cannot be attributed to its signed endpoints."""


def require(test, message):
    if not test:
        raise Unavailable(message)


def ref(root, path):
    data = path.read_bytes()
    return [path.relative_to(root).as_posix(), len(data), sha256(data).hexdigest()]


def immutable(root, directory, i, owner, arrays, raw):
    import numpy as np
    buffer = BytesIO()
    payload = {k:raw(a) for k,a in arrays.items()}
    np.savez_compressed(buffer, metadata=np.array(json.dumps(dict(owner=owner,payload=payload))), **arrays)
    body = buffer.getvalue()
    sha = sha256(body).hexdigest()
    path = root / directory / ('%03d_%s.npz' % (i,sha))
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        require(path.read_bytes()==body,'Changed immutable measured secant evidence')
    else:
        tmp = path.with_suffix('.tmp')
        tmp.write_bytes(body)
        tmp.replace(path)
    return [path.relative_to(root).as_posix(), len(body), sha]


def arrays_at(root, item, raw):
    import numpy as np
    name = Path(item[0])
    require(not name.is_absolute() and '..' not in name.parts and name.as_posix()==item[0],
            'Invalid optional secant attachment path')
    path = root / name
    require(ref(root,path)==item,'Different optional secant attachment signature')
    with np.load(path,allow_pickle=False) as archive:
        meta = json.loads(archive['metadata'].item())
        data = {k:archive[k].copy() for k in archive.files if k!='metadata'}
    require({k:raw(a) for k,a in data.items()}==meta['payload'],'Different optional secant array payload')
    return meta,data


def field_vector(v, n):
    import numpy as np
    return v.shape==(n,) and v.dtype.kind=='f' and v.dtype.itemsize==8 and np.isfinite(v).all()


def accepted_pair(root, work, record, unpack, raw):
    import numpy as np
    a,meta = unpack(work/record['step_file'],record['step_key'])
    s,y,delta = a['s'],a['y'],a['delta']
    j = record['index']
    alpha = record['group_alphas'][j]
    key = record['group_key']
    require(meta['identity']==record['step_key'] and record['source']=='g5t4096' and
            key['parent']==record['parent']==record['step_key']['parent'] and
            key['points'][j]==record['endpoint']==record['step_key']['endpoint'] and
            key['frame']['operator']==record['operator'] and raw(delta)==key['direction'] and
            all(field_vector(v,1931) for v in (s,y,delta)) and raw(alpha*delta)==raw(s),
            'Different accepted physical total secant')
    return s,y,delta,dict(kind='accepted', vector=ref(root,work/record['step_file']),
                          alpha=alpha, endpoint=record['endpoint'], step_key=record['step_key'])


def update(matrix, s, y):
    import numpy as np
    applied = matrix @ s
    sy,sbs = float(s@y),float(s@applied)
    threshold = POLICY['curvature_relative']*float(np.linalg.norm(s))*float(np.linalg.norm(y))
    values = dict(sTy=sy if math.isfinite(sy) else None,sBs=sbs if math.isfinite(sbs) else None,
                  threshold=threshold if math.isfinite(threshold) else None)
    if not all(math.isfinite(v) for v in (sy,sbs,threshold)) or sy<=threshold:
        return matrix,dict(values,method='skip insufficient positive measured curvature')
    if sbs>0:
        candidate = matrix+np.outer(y,y)/sy-np.outer(applied,applied)/sbs
        method='BFGS'
    else:
        w=y-applied
        denom=float(w@s)
        values['rank_one_denominator']=denom if math.isfinite(denom) else None
        if not math.isfinite(denom) or denom<=0:
            return matrix,dict(values,method='skip unusable rank-one denominator')
        candidate=matrix+np.outer(w,w)/denom
        method='positive rank-one'
    if not np.isfinite(candidate).all():
        return matrix,dict(values,method='skip nonfinite update')
    return candidate,dict(values,method=method)


def finished_rejections(root, sub, saved, delta, frame, raw):
    """Read decisions only on complete registered paired groups of this one parent ray."""
    candidates=[]
    for path in sorted(sub.glob('[0-9][0-9]/decision_[01].json')):
        rec=json.loads(path.read_bytes())
        if (rec.get('accepted') is not False or rec.get('armijo_eligible') is not False or
                rec.get('selected') is not False or rec.get('parent_x')!=saved['parent'][0] or
                rec.get('parent_d')!=saved['parent'][1]):
            continue
        loc=path.parent
        result_path=loc/'selection_result.json'
        if not result_path.is_file():
            continue
        result=json.loads(result_path.read_bytes())
        n=int(path.stem[-1])
        installed=next((c for c in result['candidates'] if c['index']==n and c['observation']==rec), None)
        if (result['selected_index'] is not None or installed is None or rec.get('selection_criteria',{}).get('projected_finite') is not True):
            continue
        pm=ref(root,loc/'points.npz')
        meta,points=arrays_at(root,pm,raw)
        anchor=meta['owner']; key=anchor['trial']
        require(anchor['parent']==saved and key['frame']==frame and key['parent']==saved['parent'] and
                key['direction']==raw(delta) and key['projected']==saved['projected'] and
                key['alphas'][n]==rec['alpha'] and key['points'][n]==[rec['x'],rec['d']] and
                [raw(points['x'+str(n)]),raw(points['d'+str(n)])]==key['points'][n],
                'Different signed completed-rejection point')
        candidates.append((float(rec['alpha']),path,n,rec,anchor,pm,ref(root,result_path)))
    return sorted(candidates,key=lambda v:(v[0],v[1].as_posix()))


def rejected_pair(root, sub, frame, delta, ctrl, raw):
    import numpy as np
    dref=ref(root,sub/'direction.npz')
    dm,dvec=arrays_at(root,dref,raw)
    saved=dm['owner']
    require(saved['frame']==frame and raw(dvec['delta'])==raw(delta) and
            ctrl.operator_identity==frame['operator'] and raw(ctrl.W)==frame['W'],
            'Different physical frame of the retained search ray')
    candidates=finished_rejections(root,sub,saved,delta,frame,raw)
    require(bool(candidates),'No complete rejected group on this signed ray')
    reasons=[]
    for selected in candidates:
        try:
            s,y,source,parent,total=rejected_endpoint(root,frame,delta,ctrl,raw,saved,dref,selected)
            sy=float(s@y)
            threshold=POLICY['curvature_relative']*float(np.linalg.norm(s))*float(np.linalg.norm(y))
            require(math.isfinite(sy) and math.isfinite(threshold) and sy>threshold,
                    'Insufficient positive measured curvature')
            source['shorter_unavailable']=reasons
            return s,y,source,parent,total
        except (ValueError,KeyError,IndexError,FileNotFoundError) as exc:
            reasons.append(dict(alpha=selected[0],reason=str(exc)))
    raise Unavailable('No eligible signed rejected secant: '+str(reasons))


def rejected_endpoint(root,frame,delta,ctrl,raw,saved,dref,selected):
    import numpy as np
    alpha,path,n,rec,anchor,pref,result_ref=selected
    result=json.loads((root/result_ref[0]).read_bytes())
    wm,wa=arrays_at(root,result['native_work'],raw)
    sm,sa=arrays_at(root,result['completed_material_group'],raw)
    require(result['points_member']==pref and result['native_work'][0]==(path.parent/'work.npz').relative_to(root).as_posix() and
            wm['identity']['paired']==anchor and wm['identity']['group']==anchor['trial'] and
            sm['identity']=={k:v for k,v in wm['identity'].items() if k!='paired'} and
            wm['done']==sm['done']==wm['identity']['schedule_length']==2218 and bool(wa['valid'][n]) and
            sa['G'].shape==wa['G'].shape==(2,1935) and raw(sa['G'])==raw(wa['G']) and
            raw(wa['G'][n])==rec['shell_gradient_sha256'],'Different signed full shell gradient or material cursor')
    _,points=arrays_at(root,pref,raw)
    xx,dd=points['x'+str(n)],points['d'+str(n)]
    if rec.get('decision_gradient_binding'):
        parentref=rec['decision_gradient_binding']
        meta,arrays=arrays_at(root,parentref,raw)
        require(meta['owner']['candidate_direction']==dref and
                meta['owner']['candidate_owner']==saved and
                [raw(arrays['x']),raw(arrays['d'])]==saved['parent'] and
                meta['owner']['live_owner']['projected']==rec['decision_parent_projected_sha256'],
                'Different original live parent of a retained rejection')
        parent=arrays['g']
        parent_hash=rec['decision_parent_projected_sha256']
    else:
        choice=json.loads((root/dref[0]).with_name('choice.json').read_bytes())
        parentref=choice['inputs']
        m,vals=arrays_at(root,parentref,raw)
        parent=vals['g']
        parent_hash=choice['projected_sha256']
        require(raw(vals['delta'])==raw(delta) and m['owner']['frame']==frame and
                m['owner']['parent']==saved['parent'] and parent_hash==saved['projected'],
                'Different saved proposal gradient or retained ray')
    require(field_vector(parent,1931) and raw(parent)==parent_hash,'Different actual parent total gradient')
    endpoint_ref=rec.get('measured_ray_trial_total') or rec.get('decision_trial_gradient')
    if endpoint_ref:
        end_meta,end=arrays_at(root,endpoint_ref,raw)
        ep=end_meta['owner']
        require(ep['point']==[rec['x'],rec['d']] and ep['iteration']==saved['iteration'] and
                ep['alpha']==alpha and ep['projected']==rec['projected_sha256'],
                'Different original rejected endpoint attachment')
        gt=end['g']
        delivery='signed total-gradient array'
    else:
        # Same order and same projection as LoadedControl.read, using its actual saved shell force.
        _,gc,gd,_,_=ctrl.cp.value(xx,ctrl.theta,dd,ctrl.p.penalty)
        gt=np.r_[ctrl.W.T@(wa['G'][n]+gc),gd+ctrl.stiffness*dd]
        delivery='saved shell gradient with the original live contact and spring projection'
    require(field_vector(gt,1931) and raw(gt)==rec['projected_sha256'],
            'Reconstructed total does not match the archived decision hash')
    source=dict(kind='complete rejected trial',alpha=alpha,endpoint=[rec['x'],rec['d']],
        direction=dref,points=pref,selection=result_ref,work=result['native_work'],
        standard=result['completed_material_group'],decision=ref(root,path),index=n,
        parent_gradient=parentref,parent_total=parent_hash,trial_total=rec['projected_sha256'],
        shell_hash=rec['shell_gradient_sha256'],endpoint_attachment=endpoint_ref,delivery=delivery,
        original_parent_slope=rec['slope_Nmm'],original_endpoint_slope=rec['directional_derivative_Nmm'])
    return alpha*delta,gt-parent,source,parent,gt


def recent(moves):
    seen=set()
    records=[]
    for i in range(len(moves)-1,-1,-1):
        move=moves[i]
        key=(tuple(move['parent']),move['group_key'].get('direction'))
        if not key[1] or key in seen:
            continue
        seen.add(key)
        records.append((i,move))
        if len(records)==POLICY['max_distinct_rays']:
            break
    return list(reversed(records))


class Directions:
    def __init__(self, a, request, p, inner, modules):
        self.root=a.out
        self.request=request
        self.p=p
        self.inner=inner
        self.native,self.direction=modules
        self.creator=dict(request=request,run_id=int(__import__('os').environ['GITHUB_RUN_ID']),
                          source_commit=__import__('os').environ['GITHUB_SHA'],
                          run_attempt=int(__import__('os').environ['GITHUB_RUN_ATTEMPT']))
        self.ctrl=None

    def __call__(self,g,moves,work,unpack,extra,multipliers,matrix):
        import numpy as np
        raw=self.native.raw
        i=len(moves)
        require(i>11 and not (self.root/self.inner.EPOCH/str(i)/'direction.npz').exists(),
                'A measured proposal may only create a new direction beyond the saved iteration 11')
        require(field_vector(g,1931) and matrix.shape==(1931,1931) and
                np.isfinite(matrix).all(),'Invalid current total model inputs')
        parent=moves[-1]['endpoint']
        frame=moves[-1]['group_key']['frame']
        baseline=raw(matrix)
        history=[]
        payload={}
        for j,record in recent(moves):
            key=record['group_key']
            trace=dict(iteration=j,parent=record['parent'],delta=key.get('direction'))
            try:
                require(key['frame']==frame and frame['operator']==self.ctrl.operator_identity and
                        frame['source']=='g5t4096','Different measured secant coordinates')
                s,y,delta,accepted=accepted_pair(self.root,work,record,unpack,raw)
            except (ValueError,KeyError,IndexError,FileNotFoundError) as exc:
                history.append(dict(trace,action='skip',reason=str(exc)))
                continue
            source=accepted
            try:
                sub=self.root/self.inner.EPOCH/str(j)
                rs,ry,rejected,g0,gt=rejected_pair(self.root,sub,frame,delta,self.ctrl,raw)
                source=rejected
                s,y=rs,ry
                payload['parent_'+str(j)]=g0
                payload['endpoint_'+str(j)]=gt
            except (ValueError,KeyError,IndexError,FileNotFoundError) as exc:
                trace['rejected_source_unavailable']=str(exc)
            matrix,observation=update(matrix,s,y)
            history.append(dict(trace,action='considered',source=source,s=raw(s),y=raw(y),**observation))
        final=raw(matrix)
        numerical_error=None
        try:
            delta,shift=self.direction(matrix,g,POLICY['radius'])
            delta_slope=float(g@delta)
            require(field_vector(delta,1931) and math.isfinite(shift) and shift>=0 and
                    math.isfinite(delta_slope) and delta_slope<0,
                    'Original shifted direction failed its descent check')
            mode=MODE
            shift=float(shift)
        except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
            delta=self.native.previous.diagonal(matrix,g,POLICY['radius'])
            shift=None
            mode=FALLBACK
            numerical_error=dict(type=type(exc).__name__,error=str(exc))
        slope=float(g@delta)
        require(raw(matrix)==final and field_vector(delta,1931) and math.isfinite(slope) and slope<0,
                'No finite descent from the registered proposal')
        owner=dict(schema='q151-H020-measured-total-ray-model-v1',policy=POLICY,creator=self.creator,
                   producer=self.p['entry'],implementation=self.p['ray_implementation'],boundary=self.p['ray_boundary'],
                   iteration=i,parent=parent,frame=frame,projected=raw(g),base_matrix_sha256=baseline,
                   matrix_sha256=final,history=history)
        payload.update(g=g,delta=delta)
        inputs=immutable(self.root,MODEL_DIR,i,owner,payload,raw)
        return delta,dict(mode=mode,producer=self.p['entry'],epoch=self.inner.EPOCH,
            policy=self.p['ray_implementation'],source=self.p['ray_boundary'],inputs=inputs,
            base_matrix_sha256=baseline,matrix_sha256=final,projected_sha256=raw(g),delta=raw(delta),
            radius=POLICY['radius'],shift=shift,actual_slope_Nmm=slope,
            actual_direction_norm=float(np.linalg.norm(delta)),numerical_fallback=numerical_error,
            original_direction=self.p['full_direction'],new_material_integrations=0)

    def record_rejected(self,rec,other,point,alpha,raw,i):
        if rec['accepted'] or i<=11 or not field_vector(other[1],1931):
            return
        choice_path=self.root/self.inner.EPOCH/str(i)/'choice.json'
        if not choice_path.is_file():
            return
        choice=json.loads(choice_path.read_bytes())
        if choice.get('producer')!=self.p['entry']:
            return
        require(raw(other[1])==rec['projected_sha256'] and
                [raw(point[0]),raw(point[1])]==[rec['x'],rec['d']] and rec['alpha']==alpha,
                'Different observed trial gradient')
        owner=dict(kind='actual measured trial total',iteration=i,creator=self.creator,
                   producer=self.p['entry'],choice=choice['inputs'],alpha=alpha,
                   point=[rec['x'],rec['d']],projected=rec['projected_sha256'])
        rec['measured_ray_trial_total']=immutable(self.root,TOTAL_DIR,i,owner,dict(g=other[1]),raw)


def read_pages(folder, manifest):
    members=[]
    for n,item in enumerate(manifest['tables']):
        name='H020_measured_total_ray_inputs_%04d.json' % n
        require(item[0]==name,'Different measured-ray inventory table name')
        path=folder/name
        require(ref(folder,path)==item,'Changed measured-ray inventory table')
        page=json.loads(path.read_bytes())
        require(page['first']==len(members),'Changed measured-ray inventory order')
        members.extend(page['members'])
    require(len(members)==manifest['count'] and len({m[0] for m in members})==len(members),
            'Missing or duplicate measured-ray input')
    return members


def write_pages(folder, members, observations):
    items=[]
    for start in range(0,len(members),16):
        name='H020_measured_total_ray_inputs_%04d.json' % len(items)
        path=folder/name
        chunk=members[start:start+16]
        value=dict(first=start,members=chunk,
                   observed_updates=[observations[item[0]] for item in chunk if item[0] in observations])
        data=(json.dumps(value,indent=2,allow_nan=False)+'\n').encode()
        require(len(data)<100000,'Oversized measured-ray inventory table')
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
        items.append(ref(folder,path))
    return dict(count=len(members),tables=items)
