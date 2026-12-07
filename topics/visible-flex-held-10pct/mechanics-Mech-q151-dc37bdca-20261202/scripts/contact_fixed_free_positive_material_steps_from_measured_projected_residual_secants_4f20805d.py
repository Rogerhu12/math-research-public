"""Continue a fixed-travel positive-material search with measured projected-force secants."""
import argparse
import ast
from copy import copy
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

import contact_continue_three_held_fields_from_their_measured_positive_material_trials_4f20805d as prior

BASE=prior.BASE
MARK='fixed_free_measured_secant_search_origin.json'


def load_multiplier(spec,np):
    path=BASE/spec[0]
    prior.check(prior.digest(path)==spec[1],'Different measured-direction selector')
    source=path.read_text()
    definitions=[n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='multipliers']
    prior.check(len(definitions)==1,'Missing bounded measured-direction selector')
    names={'np':np}
    exec(compile(ast.get_source_segment(source,definitions[0]),str(path)+'::multipliers','exec'),names)
    return names['multipliers']


def high_gradient(search,physical,point,operator):
    x,d=point
    root=search.folder.parent/'material_fields'/(x+'_'+d)
    record=root/(search.rule+'_measured.json')
    if not record.is_file():return None
    row=json.loads(record.read_bytes())['orders']['8']
    obs=row['actual']
    prior.check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                (x,d,operator,search.rule+'_rect8'),'Different complete high-rule endpoint')
    return physical.array(root/search.rule/'order_8',row['arrays']['projected_total'],search.ndof)


def history_samples(search,physical,current,g,i,accepted_plan,operator):
    np=search.np;path=search.folder.parent/'accepted_material_field.npz'
    if not path.is_file():return []
    with np.load(path,allow_pickle=False) as z:
        meta=json.loads(z['metadata'].item())
        x,d,steps,ys=[z[k] for k in ('x','d','secant_s','secant_y')]
    hist=meta['history'];raw=search.raw
    prior.check((raw(x),raw(d))==current and not np.any(d) and not search.soft and i==len(hist) and
                meta['origin']==search.model['endpoint'] and meta['plan']==accepted_plan and
                meta['payload']==[raw(v) for v in (x,d,steps,ys)] and steps.shape==ys.shape==(i,search.ndof),
                'Different fixed-travel accepted history')
    samples=[];cache={current:g}
    for j in range(max(0,i-4),i):
        start=(hist[j-1]['x'],hist[j-1]['d']) if j else (search.model['initial_x'],search.model['initial_d'])
        end=(hist[j]['x'],hist[j]['d'])
        prior.check(start[1]==end[1]==current[1] and hist[j]['i']==j,'Different parent of accepted fixed-travel step')
        for pt in (start,end):
            if pt not in cache:cache[pt]=high_gradient(search,physical,pt,operator)
        if cache[start] is not None and cache[end] is not None:
            samples.append((steps[j],cache[end]-cache[start],dict(i=j,parent=start,endpoint=end,g=[raw(cache[start]),raw(cache[end])])))
    return samples


def nearest_trial(search,physical,ctrl,current,g,i,archive_dir):
    if not archive_dir.is_dir():return None
    owner=dict(i=i,x=current[0],d=current[1],operator=ctrl.operator_identity,projected=search.raw(g),origin=search.marker)
    m,v=search.journal.read_arrays(archive_dir/'direction.npz',owner)
    delta=v['delta'];raw=search.raw
    prior.check(delta.shape==g.shape and raw(delta)==m['delta'] and raw(v['gradient'])==raw(g),
                'Different measured trial direction')
    nearest=None
    for path in archive_dir.glob('trial_*.npz'):
        alpha=float.fromhex(path.stem[6:])
        _,point=search.journal.read_arrays(path,dict(i=i,parent=current[0],travel=current[1],delta=m['delta'],
                    operator=ctrl.operator_identity,marker=search.marker,alpha=alpha))
        key=(raw(point['x']),raw(point['d']))
        prior.check(0<alpha<=1 and key[1]==current[1],'Different fixed travel in measured trial')
        if nearest is not None and alpha>=nearest[0]:continue
        value=high_gradient(search,physical,key,ctrl.operator_identity)
        if value is not None:
            nearest=(alpha,alpha*delta,value-g,dict(trial=key,alpha=alpha,parent=current,g=[raw(g),raw(value)]))
    return None if nearest is None else nearest[1:]


def candidate(search,g,radius,samples,multipliers):
    np=search.np;selected=[];directions=[]
    for s,y,meta in reversed(samples):
        n=float(np.linalg.norm(s))
        if not n or not np.any(y) or not np.isfinite([s,y]).all():continue
        u=s/n
        if any(abs(float(u@v))>=1-64*np.finfo(float).eps for v in directions):continue
        directions.append(u);selected.append((s,y,meta))
    if not selected:return None
    S=np.column_stack([v[0] for v in selected]);Y=np.column_stack([v[1] for v in selected])
    c=multipliers(g,S,Y)
    if c is None:return None
    step=S@c;change=Y@c;length=float(np.linalg.norm(step));slope=float(g@step);curve=float(step@change)
    if not length or not np.isfinite([length,slope,curve]).all() or slope>=0:return None
    scale=min(1.,radius/length)
    if curve>0:scale=min(scale,-slope/curve)
    step=scale*step;predicted=float(np.max(abs(g+scale*change)))
    if predicted>=float(np.max(abs(g))) or float(g@step)>=0:return None
    return step,dict(samples=[v[2] for v in selected],S=search.raw(S),Y=search.raw(Y),
                     coefficients=(scale*c).tolist(),predicted_inf=predicted,scale=scale)


def run(a):
    plan=prior.signed([str(a.plan),a.plan_sha256])
    prior.check(prior.digest(Path(prior.__file__))==plan['original_worker'][1] and
                (BASE/plan['original_worker'][0]).resolve()==Path(prior.__file__).resolve(),'Different material continuation')
    p=prior.signed(plan['original_request']);job=prior.signed(plan['original_job'])
    case=p['case']
    prior.check(case==plan['case'] and case in ('H040_free75','H080_free50') and
                job['script']==Path(prior.__file__).name and job['args'][:4]==
                ['--plan','{task}/'+plan['original_request'][0],'--plan-sha256',plan['original_request'][1]],
                'Different original fixed-travel execution')
    proof=prior.signed(plan['measured']);earlier=prior.signed(plan['earlier']);arc=plan['archive']
    prior.check(arc==proof['archive'] and [arc[k] for k in ('run_id','job_id','source_commit')]==plan['expected_execution'] and
                arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
                p['restart_archive']==earlier['archive'] and proof['case']==case and proof['archive_read_complete'] and
                proof['accepted_field']['history'][:len(earlier['accepted_field']['history'])]==earlier['accepted_field']['history'] and
                proof['current_x_d']==[proof['accepted_field'][k] for k in ('x','d')],
                'Different measured continuation or accepted prefix')
    original=prior.signed(p['received'])
    req=prior.signed(original['input_parameters']['request'])
    accepted_plan=(req['positive_request'][1] if case=='H080_free50' else original['input_parameters']['request'][1])
    if case=='H040_free75':
        dispatch=prior.module(req['original_dispatch'])
        if any(os.environ.get(k)!=v for k,v in dispatch.PROFILE.items()):
            os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**dispatch.PROFILE))

    import numpy as np
    multipliers=load_multiplier(plan['multiplier'],np)
    physical=prior.module(original['worker']).physical
    before=prior.recover;choose=prior.Search.choose
    origin=dict(entry=prior.digest(Path(__file__)),original_worker=plan['original_worker'],measured=plan['measured'],
                physical_archive=arc,case=case)
    def restore(child,source_worker,reader,settings,source,marker):
        later=plan.get('continued_archive')
        physical_open=prior.open_archive
        def registered_archive(transport,spec,path):
            z=physical_open(transport,spec,path)
            if later and spec==later:
                try:prior.check(json.loads(z.read(MARK))==origin,'Different projected-secant continuation')
                except Exception:
                    z.close()
                    raise
            return z
        with patch.object(prior,'open_archive',registered_archive):
            before(child,source_worker,reader,dict(settings,restart_archive=later or arc),source,marker)
        field=child.out/'accepted_material_field.npz';ref=proof['accepted_field']['state']['source']
        if not later:
            prior.check([field.name,field.stat().st_size,prior.digest(field)]==ref,'Different latest accepted field')
            latest=proof['search']['latest_direction']
            if latest and proof['search']['latest_parent_is_current']:
                f=child.out/latest['source'][0]
                prior.check(f.stat().st_size==latest['source'][1] and prior.digest(f)==latest['source'][2],'Different active search')
        else:
            with np.load(field,allow_pickle=False) as data:hh=json.loads(data['metadata'].item())['history']
            h=proof['accepted_field']['history']
            prior.check(hh[:len(h)]==h,'Different accepted continuation prefix')
        physical.save(child.out/MARK,origin)

    def unmeasured_current_trial():
        table=proof['search']['trials']
        if isinstance(table,dict):
            candidates=[dict(zip(table['columns'],r,strict=True)) for r in table['rows']]
        else:candidates=table
        hashes={(r['x'],r['d']) for r in candidates}
        return any(c['role']=='trial' and (c['x'],c['d']) in hashes and
                   any(c.get(k,{}).get('remaining',0)>0 for k in ('uniform','rectangles'))
                   for c in proof['search']['current_or_pending_material'])

    def select(self,ctrl,x,d,v,h,radius,i,direction):
        work=self.folder/str(i);old_dir=self.folder/('recorded_direction_'+str(i))
        path=work/'direction.npz';current=(self.raw(x),self.raw(d))
        # Keep any unfinished search, including its exact alpha, field and tile cursor.
        # Only a previous explicit end of the line can release its direction at the same iteration.
        if path.exists() and not old_dir.exists() and proof.get('step_stop') and proof.get('last_report_matches_accepted_field') and tuple(proof['current_x_d'])==current:
            latest=proof['search']['latest_direction']
            if latest and latest['iteration']==i and latest['source'][2]==prior.digest(path) and not unmeasured_current_trial():
                work.rename(old_dir)
        if path.exists() or i<=self.first_index:
            return choose(self,ctrl,x,d,v,h,radius,i,direction)
        samples=history_samples(self,physical,current,v[1],i,accepted_plan,ctrl.operator_identity)
        extra=nearest_trial(self,physical,ctrl,current,v[1],i,old_dir)
        if extra is not None:samples.append(extra)
        selected=candidate(self,v[1],radius,samples,multipliers)
        if selected is None:return choose(self,ctrl,x,d,v,h,radius,i,direction)
        delta,model=selected
        meta=dict(origin=self.marker,x=current[0],d=current[1],operator=ctrl.operator_identity,
                  W=self.raw(ctrl.W),A=self.raw(ctrl.A),H0=self.raw(ctrl.shell._reference),i=i,radius=radius,
                  projected=self.raw(v[1]),potential_Nmm=v[0],mode='measured total projected secants',
                  shift=0.,delta=self.raw(delta),slope_Nmm=float(v[1]@delta),original_delta=None,
                  probes=[],old_indices={},choice=model,selector=origin['entry'])
        self.journal.write_arrays(path,meta,x=x,d=d,gradient=v[1],delta=delta)
        self.journal.save(work/'direction.json',meta);self.record=meta
        return delta,0.

    child=copy(a);child.plan=BASE/plan['original_request'][0];child.plan_sha256=plan['original_request'][1]
    with patch.object(prior,'recover',restore),patch.object(prior.Search,'choose',select):
        return prior.run(child)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','out','grid-dir'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=ap.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        (a.out/'fixed_free_measured_secant_stop.json').write_text(json.dumps(dict(type=type(exc).__name__,
            error=str(exc),trace=traceback.format_exc()[-6000:]),separators=(',',':'))+'\n')
        raise
