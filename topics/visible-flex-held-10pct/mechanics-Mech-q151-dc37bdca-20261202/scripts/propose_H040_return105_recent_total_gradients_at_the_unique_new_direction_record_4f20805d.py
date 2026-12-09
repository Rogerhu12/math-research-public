"""Use recent signed TOTAL gradients for future return-105 proposals only.

The inverse seed is a positive scalar identity, with no accumulated shell
secants. The original material search, points, acceptance and source rules
remain authoritative. Saved directions retain their original model and radius.
"""
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
from pathlib import Path
import re
import textwrap

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H040-return105-recent-total-scalar-inverse-v1'
MODE='recent positive total-gradient L-BFGS with scalar inverse seed'
POLICY=['parameters/contact_H040_return105_recent_total_gradient_policy_4f20805d.json','0db517aea70ed17b647af097f2c387f570bbb111b6527d755829408e8de0fce5']
DIRECTION='total_gradient_direction.json'
TRIAL='total_gradient_trial_'
MODEL='total_gradient_model_'
LAYOUT='q151-return105-complete-history-sidecars-v1'


def check(ok,message):
    if not ok:raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path,value,immutable=False):
    data=encoded(value)
    check(len(data)<100000,'Oversize complete proposal document')
    path.parent.mkdir(parents=True,exist_ok=True)
    if immutable and path.exists():
        check(path.read_bytes()==data,'Different immutable proposal record')
        return
    temp=path.with_suffix('.tmp')
    temp.write_bytes(data)
    temp.replace(path)


def reference(path,out):
    return dict(member=path.relative_to(out).as_posix(),bytes=path.stat().st_size,sha256=digest(path))


def policy():
    path=BASE/POLICY[0]
    check(digest(path)==POLICY[1],'Different return-105 total-gradient policy')
    p=json.loads(path.read_bytes())
    check(p['schema']=='q151-H040-return105-recent-total-scalar-inverse-policy-v1' and
          (p['history_window'],p['physical_size'],p['allowed_size'],p['positive_curvature_relative'],
           p['maximum_unit_step'],p['direction_mode'])==(4,657,650,1e-9,1,MODE) and
          p['protected_radius_mode'] is True and p['stored_shell_secant_y_used'] is False and
          p['source_integrations_for_proposal']==0 and
          p['scientific_acceptance']==dict(stationarity=2e-5,adjacent_relative_change=.02,changed=False),
          'Different source, coordinates, proposal policy or scientific thresholds')
    return p


def expand_receipt(ref,root=BASE):
    path=(root/ref[0]).resolve()
    check(path.is_relative_to(root.resolve()) and digest(path)==ref[1],'Different received field')
    value=json.loads(path.read_bytes())
    docs=value.get('history_documents')
    if docs is None:return value
    check(value.get('history_layout')==LAYOUT and set(docs)=={'accepted_steps','directions'},
          'Different semantic history representation')
    for key,items in docs.items():
        check(key not in value and isinstance(items,list),'Ambiguous expanded history')
        rows=[]
        for index,item in enumerate(items):
            leaf=Path(item['file'])
            check(leaf.name==item['file'] and leaf.suffix=='.json','Unsafe history sidecar')
            source=path.parent/leaf
            data=source.read_bytes()
            check(len(data)==item['bytes']<100000 and sha256(data).hexdigest()==item['sha256'],
                  'Different complete history sidecar')
            doc=json.loads(data)
            check(doc['schema']==LAYOUT and doc['category']==key and doc['page']==index and
                  doc['offset']==len(rows) and isinstance(doc['rows'],list) and
                  len(doc['rows'])==item['count'],'Different ordered scientific history')
            rows.extend(doc['rows'])
        check(len(rows)==value[key+'_count'],'Different expanded history count')
        value[key]=rows
    return value


def write_receipt(path,value):
    # Pages consist of complete scientific records, never arbitrary text slices.
    result=dict(value)
    if 'accepted_steps' not in result and 'directions' not in result:
        save(path,result)
        return dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))
    check('accepted_steps' in result and 'directions' in result,'Incomplete full history representation')
    result.pop('history_documents',None)
    result.pop('history_layout',None)
    documents={}
    for key in ('accepted_steps','directions'):
        if key not in result:continue
        rows=result.pop(key);pages=[];batch=[];offset=0
        def flush():
            nonlocal batch,offset
            if not batch:return
            index=len(pages)
            doc=dict(schema=LAYOUT,category=key,page=index,offset=offset,rows=batch)
            name=path.stem+'_'+key+'_%03d.json'%index
            save(path.parent/name,doc)
            source=path.parent/name
            pages.append(dict(file=name,bytes=source.stat().st_size,sha256=digest(source),count=len(batch)))
            offset+=len(batch);batch=[]
        for row in rows:
            if batch and len(encoded(dict(schema=LAYOUT,category=key,page=len(pages),
                                         offset=offset,rows=batch+[row])))>=70000:flush()
            check(len(encoded(row))<65000,'One scientific history record is too large')
            batch.append(row)
        flush()
        documents[key]=pages
        result[key+'_count']=len(rows)
    if documents:
        check(set(documents)=={'accepted_steps','directions'},'Incomplete history categories')
        result.update(history_layout=LAYOUT,history_documents=documents)
    save(path,result)
    return dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))


def recent_samples(search,ctrl,x,d,v,radius,i,legacy):
    np,raw=legacy.np,legacy.raw
    path=search.out/'accepted_material_field.npz'
    if not path.exists():return [],[]
    with np.load(path,allow_pickle=False) as f:
        m=json.loads(f['metadata'].item())
        a={k:f[k].copy() for k in ('x','d','secant_s','secant_y')}
    hist=m['history']
    check(m['payload']==[raw(a[k]) for k in ('x','d','secant_s','secant_y')] and
          len(hist)==i and [r['i'] for r in hist]==list(range(i)) and
          a['secant_s'].shape==a['secant_y'].shape==(i,650) and
          a['x'].shape==(657,) and a['d'].shape==(2,) and
          (raw(a['x']),raw(a['d']))==(raw(x),raw(d)) and m['radius']==radius and
          all(np.isfinite(t).all() for t in a.values()),
          'Different actual accepted field, radius or shell-step prefix')
    frame=dict(marker=search.marker,operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),
               H0=raw(ctrl.shell._reference))
    samples,missing=[],[]
    def endpoint(j):
        name=search.folder/str(j)/'direction.npz'
        if not name.exists():return None
        expected=search.model['x'] if j==0 else hist[j-1]['x']
        owner=dict(frame,i=j,x=expected,d=raw(d))
        meta,arr=legacy.read_arrays(name,owner)
        check(set(arr)=={'x','d','gradient','delta'} and arr['x'].shape==(657,) and
              arr['d'].shape==(2,) and arr['gradient'].shape==arr['delta'].shape==(650,) and
              (meta['x'],meta['d'],meta['gradient'],meta['delta'])==
              tuple(raw(arr[k]) for k in ('x','d','gradient','delta')),
              'Different signed total-gradient endpoint')
        return meta,arr,reference(name,search.out)
    for j in range(max(0,i-policy()['history_window']),i):
        first=endpoint(j)
        last=endpoint(j+1) if j+1<i else None
        if first is None or (j+1<i and last is None):
            missing.append(dict(i=j,reason='saved total-gradient endpoint absent'));continue
        meta,left,lref=first
        step=a['secant_s'][j].copy()
        check(raw(step)==raw(hist[j]['alpha']*left['delta']) and
              hist[j]['d']==raw(d),'Different actual accepted coordinate step')
        if j+1==i:
            check(hist[j]['x']==raw(x),'Different current total-gradient endpoint')
            right=v[1]
            rref=dict(current_direction=True,i=i,x=raw(x),d=raw(d),gradient=raw(right))
        else:
            rm,ra,rref0=last
            check(rm['x']==hist[j]['x'],'Different accepted endpoint field')
            right=ra['gradient'];rref=dict(current_direction=False,source=rref0)
        check(right.shape==(650,) and np.isfinite(right).all(),'Different measured total-gradient size')
        y=right-left['gradient']
        source=dict(i=j,alpha=hist[j]['alpha'],accepted_x=hist[j]['x'],d=hist[j]['d'],
                    parent=lref,following=rref,parent_gradient=raw(left['gradient']),
                    following_gradient=raw(right),step=raw(step),total_difference=raw(y))
        samples.append((step,y,source))
    return samples,missing


def propose(np,raw,g,radius,samples):
    p=policy();rows=[];chosen=[]
    check(g.shape==(650,) and np.isfinite(g).all() and math.isfinite(radius) and radius>0,
          'Different current total-gradient coordinates')
    for s,y,source in samples:
        ns,ny=float(np.linalg.norm(s)),float(np.linalg.norm(y))
        sy=float(s@y);yy=float(y@y)
        bound=p['positive_curvature_relative']*ns*ny
        finite=all(math.isfinite(t) for t in (ns,ny,sy,yy,bound))
        selected=finite and ns>0 and ny>0 and yy>0 and sy>bound
        row=dict(source=source,selected=bool(selected),s_norm=ns if math.isfinite(ns) else None,
                 total_y_norm=ny if math.isfinite(ny) else None,s_total_y=sy if math.isfinite(sy) else None,
                 total_y_squared=yy if math.isfinite(yy) else None,
                 selection_bound=bound if math.isfinite(bound) else None)
        rows.append(row)
        if selected:chosen.append((s,y,sy,yy,source))
    record=dict(method=MODE,pair_checks=rows,selected_pairs=len(chosen),stored_shell_secant_y_used=False,
                inverse_seed='positive scalar identity',legacy_matrix_used=False,new_material_integrations=0)
    if not chosen:return None,None,dict(record,outcome='original fallback',reason='no positive recent total pair')
    gamma=float(chosen[-1][2]/chosen[-1][3])
    if not math.isfinite(gamma) or gamma<=0:
        return None,None,dict(record,outcome='original fallback',reason='invalid scalar inverse seed')
    q=g.copy();alphas=[]
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        for s,y,sy,yy,source in reversed(chosen):
            alpha=float(s@q)/sy;alphas.append(alpha);q=q-alpha*y
        z=gamma*q
        for (s,y,sy,yy,source),alpha in zip(chosen,reversed(alphas),strict=True):
            beta=float(y@z)/sy;z=z+s*(alpha-beta)
        unscaled=-z
        norm=float(np.linalg.norm(unscaled));slope=float(unscaled@g)
    if not np.isfinite(unscaled).all() or not all(math.isfinite(t) for t in (norm,slope)) or norm<=0 or slope>=0:
        return None,None,dict(record,outcome='original fallback',reason='nonfinite or non-descent inverse model')
    scale=min(1.,radius/norm);delta=scale*unscaled;actual=float(delta@g);bq=-scale*actual
    actual_norm=float(np.linalg.norm(delta))
    if (not np.isfinite(delta).all() or not np.any(delta) or not math.isfinite(actual) or actual>=0 or
            not math.isfinite(bq) or bq<=0 or not math.isfinite(actual_norm) or actual_norm<=0):
        return None,None,dict(record,outcome='original fallback',reason='invalid radius-limited total proposal')
    arrays=dict(gradient=g.copy(),steps=np.stack([q[0] for q in chosen]),
                total_differences=np.stack([q[1] for q in chosen]),
                unscaled=unscaled.copy(),delta=delta.copy())
    record.update(outcome='recent total-gradient direction',gamma=gamma,
        selected_sources=[q[4] for q in chosen],scale=scale,unscaled_norm=norm,unscaled_slope_Nmm=slope,
        actual_slope_Nmm=actual,curvature_Nmm=bq,curvature_definition='-scale * actual_slope_Nmm',
        curvature_origin='Directional curvature of this inverse-BFGS model; not the legacy h or measured shell tangent.',
        selected_norm=actual_norm,radius=radius,
        gradient=raw(g),delta=raw(delta),unscaled_direction=raw(unscaled),
        steps=raw(arrays['steps']),total_differences=raw(arrays['total_differences']))
    return delta,arrays,record


def model_write(np,raw,out,folder,parent,epoch,arrays,record):
    meta=dict(schema=SCHEMA+'/model',epoch=epoch,parent=parent,algorithm=record,
              payload={k:raw(v) for k,v in arrays.items()})
    buffer=BytesIO()
    np.savez_compressed(buffer,metadata=np.array(encoded(meta).decode()),**arrays)
    data=buffer.getvalue();path=folder/(MODEL+sha256(data).hexdigest()+'.npz')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():check(path.read_bytes()==data,'Different content-addressed total model')
    else:
        tmp=path.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(path)
    return reference(path,out)


def model_read(np,raw,out,ref):
    name=Path(ref['member']);path=out/name
    check(not name.is_absolute() and '..' not in name.parts and
          re.fullmatch(MODEL+r'[0-9a-f]{64}\.npz',name.name) and
          path.stat().st_size==ref['bytes'] and digest(path)==ref['sha256'] and
          name.stem[len(MODEL):]==ref['sha256'],'Different signed total model member')
    with np.load(path,allow_pickle=False) as f:
        m=json.loads(f['metadata'].item());a={k:f[k].copy() for k in f.files if k!='metadata'}
    check(set(a)=={'gradient','steps','total_differences','unscaled','delta'} and
          m['payload']=={k:raw(v) for k,v in a.items()} and
          a['gradient'].shape==a['unscaled'].shape==a['delta'].shape==(650,) and
          a['steps'].shape==a['total_differences'].shape==(m['algorithm']['selected_pairs'],650) and
          1<=m['algorithm']['selected_pairs']<=4 and all(np.isfinite(v).all() for v in a.values()),
          'Different actual total model arrays')
    return m,a


def protected_radius(old_quality,p,mode,alpha,norm,radius,model):
    source=inspect.getsource(old_quality.quality_radius)
    old="protected = mode == 'new diagonally preconditioned projected gradient'"
    new="protected = mode in ('new diagonally preconditioned projected gradient', TOTAL_MODE)"
    check(source.count(old)==1,'Different original protected radius policy')
    scope=dict(old_quality.quality_radius.__globals__,TOTAL_MODE=MODE)
    exec(compile(source.replace(old,new),str(HERE)+'::protected_radius','exec'),scope)
    return scope['quality_radius'](p,mode,alpha,norm,radius,model)


def search_class(legacy,old_quality,quality_epoch,epoch):
    p=policy()
    check(p['original_quality_helper']==quality_epoch['helper'] and
          p['original_quality_policy']==quality_epoch['policy'],'Different original quality source')
    original=old_quality.search_class(legacy,quality_epoch);np,raw=legacy.np,legacy.raw
    body=textwrap.dedent(inspect.getsource(legacy.MaterialSearch.choose))
    old="mode='updated material secants after an accepted field'"
    check(body.count(old)==1,'Different original new-direction mode')
    body=body.replace(old,'mode=TOTAL_MODE')
    anchor="    check(step.shape==(650,) and np.isfinite(step).all() and meta['slope_Nmm']<0,'Non-descent trial direction')"
    check(body.count(anchor)==1,'Different original direction-record boundary')
    body=body.replace(anchor,"    meta['total_gradient_model']=self._total_model\n"+anchor)
    scope=dict(legacy.MaterialSearch.choose.__globals__,TOTAL_MODE=MODE)
    exec(compile(body,str(HERE)+'::original_direction_record','exec'),scope)
    recorded_choose=scope['choose']

    class TotalSearch(original):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.total_quality=None;self.total_accepted=None;self._total_model=None

        def set_total(self,i,ref):
            path=self.folder/str(i)/'direction.npz'
            m,bank=legacy.read_arrays(path,{})
            model,arrays=model_read(np,raw,self.out,ref)
            parent={k:m[k] for k in ('i','x','d','gradient','radius','operator','W','A','H0')}
            check(m['mode']==MODE and m['total_gradient_model']==ref and model['epoch']==epoch and
                  model['parent']==parent and model['algorithm']['gradient']==raw(bank['gradient']) and
                  raw(arrays['gradient'])==raw(bank['gradient']) and raw(arrays['delta'])==raw(bank['delta']) and
                  model['algorithm']['delta']==m['delta'] and m['shift']==0.,
                  'Different restored total-model direction')
            alg=model['algorithm']
            owner={k:m[k] for k in ('i','x','d','gradient','energy_Nmm','radius','operator','W','A','H0','delta','mode')}
            value=dict(schema=SCHEMA+'/direction',epoch=epoch,owner=owner,
                direction_member=reference(path,self.out),model_member=ref,
                curvature_Nmm=alg['curvature_Nmm'],curvature_definition=alg['curvature_definition'],
                curvature_origin=alg['curvature_origin'],gamma=alg['gamma'],scale=alg['scale'],
                selected_norm=alg['selected_norm'],generated_shift=0.,
                new_material_integrations=0)
            old_quality.save(self.folder/str(i)/DIRECTION,value,immutable=True)
            self.total_quality=value
            return value

        def choose(self,ctrl,x,d,v,h,radius,i,direction):
            self.total_quality=None;self.total_accepted=None;self._total_model=None
            path=self.folder/str(i)/'direction.npz'
            if path.exists():
                step,shift=super().choose(ctrl,x,d,v,h,radius,i,direction)
                if self.record['mode']==MODE:self.set_total(i,self.record['total_gradient_model'])
                return step,shift
            samples,missing=recent_samples(self,ctrl,x,d,v,radius,i,legacy)
            step,arrays,record=propose(np,raw,v[1],radius,samples)
            if step is None:return super().choose(ctrl,x,d,v,h,radius,i,direction)
            record['missing_endpoints']=missing
            parent=dict(i=i,x=raw(x),d=raw(d),gradient=raw(v[1]),radius=radius,
                        operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference))
            self._total_model=model_write(np,raw,self.out,self.folder/str(i),parent,epoch,arrays,record)
            self.quality=None;self.accepted_quality=None
            def selected(_h,_g,_radius):
                check(raw(_g)==raw(v[1]) and _radius==radius,'Different actual total proposal call')
                return step.copy(),0.
            result=recorded_choose(self,ctrl,x,d,v,h,radius,i,selected)
            self.set_total(i,self._total_model)
            return result

        def decision(self,i,alpha,nx,nd,trial,other,v,slope,ok):
            if self.total_quality is None:
                return super().decision(i,alpha,nx,nd,trial,other,v,slope,ok)
            legacy.MaterialSearch.decision(self,i,alpha,nx,nd,trial,other,v,slope,ok)
            q=self.total_quality
            check(q['owner']['i']==i and q['owner']['delta']==self.record['delta'],'Different total quality direction')
            model=old_quality.scalar_model(alpha,float(slope),q['curvature_Nmm'],float(v[0]),float(other[0]))
            record=dict(schema=SCHEMA+'/trial',epoch=epoch,i=i,alpha=float(alpha),
                parent_x=self.record['x'],parent_d=self.record['d'],trial_x=raw(nx),trial_d=raw(nd),
                delta=self.record['delta'],actual_slope_Nmm=float(slope),
                parent_energy_Nmm=float(v[0]),trial_energy_Nmm=float(other[0]),
                total_direction_sha256=digest(self.folder/str(i)/DIRECTION),
                curvature_Nmm=q['curvature_Nmm'],model=model,original_accepted=bool(ok),
                radius_before=self.record['radius'],radius_after=None,radius_update_norm=None,
                radius_update_mode=None,radius_reason='accepted; radius update pending' if ok else 'original trial rejected',
                new_material_integrations=0)
            name=self.folder/str(i)/(TRIAL+float(alpha).hex()+'.json')
            old_quality.save(name,record)
            if ok:self.total_accepted=(name,record)

        def updated_radius(self,i,alpha,delta,radius):
            if self.total_quality is None:return super().updated_radius(i,alpha,delta,radius)
            check(self.total_accepted is not None and self.record['i']==i and self.record['delta']==raw(delta) and
                  self.record['radius']==radius,'Different accepted total-model radius update')
            name,record=self.total_accepted
            check(record['original_accepted'] is True and record['alpha']==alpha,'Different original accepted trial')
            norm=float(np.linalg.norm(delta));mode=self.record['mode']
            value,reason=protected_radius(old_quality,old_quality.policy(),mode,alpha,norm,radius,record['model'])
            record.update(radius_after=float(value),radius_reason=reason,radius_update_norm=norm,radius_update_mode=mode)
            old_quality.save(name,record)
            return value

    return TotalSearch
