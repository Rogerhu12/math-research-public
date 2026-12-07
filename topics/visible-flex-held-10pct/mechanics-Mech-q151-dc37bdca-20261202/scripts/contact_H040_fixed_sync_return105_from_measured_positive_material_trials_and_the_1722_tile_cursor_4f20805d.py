"""Resume the measured 650-direction material line search at fixed return 105 degrees."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as physical
import read_H040_fixed_sync_return105_actual_positive_source_correction_and_material_cursors_4f20805d as reader

BASE=Path(__file__).resolve().parents[1]
check,raw,save=physical.check,physical.raw,physical.save


def signed(pair):
    return physical.signed(pair)


def restore(a,p):
    previous=signed(p['measured'])
    inspection=signed(p['reader_plan'])
    model=signed(inspection['physical_plan'])
    prior=signed(model['received'])
    check(physical.digest(Path(reader.__file__))==p['reader'][1] and
          physical.digest(Path(physical.__file__))==inspection['worker'][1] and
          inspection['archive']==previous['archive']==p['archive'] and
          previous['physical_plan']==inspection['physical_plan'] and
          (previous['last_persisted_x'],previous['last_persisted_d'])==(model['x'],model['d']) and
          previous['accepted_updates']==[] and previous['stop']['actual_positive_material_source_stop.json']['type']=='TimeoutError',
          'Different current held field, stopping condition or original worker')
    archive=a.grid_dir/'original_positive_source_650.zip'
    physical.download(p['archive'],archive)
    check(archive.stat().st_size==p['archive']['archive_bytes'] and physical.digest(archive)==p['archive']['archive_sha256'],
          'Different original measured trial archive')
    replay=dict(archive=inspection['archive'],physical_plan=inspection['physical_plan'],physical_worker=inspection['worker'],
                new_path_controls=0,new_integrations=0,new_equilibria=0)
    with ZipFile(archive) as z:
        reader.collect(z,inspection,model,prior,replay)
        replay['read_complete']=True
        check(previous==replay,'Different archived response, trial groups or cursor')
        kept=0
        for name,(size,digest) in previous['member_sources'].items():
            path=Path(name)
            if path.parts[0]!='material_fields':continue
            check('..' not in path.parts and not path.is_absolute() and path.suffix in ('.json','.npz'),
                  'Invalid source member path')
            b=z.read(name)
            check(len(b)==size and sha256(b).hexdigest()==digest,'Different original '+name)
            target=a.out/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b);kept+=1
    rows={v['x']:v for v in previous['material_progress']}
    center=rows.pop(model['x'])
    active=rows[p['trial_x']]
    check(kept==63 and center['record'] and center['positive_rectangles']['done']==center['positive_rectangles']['total']==30 and
          center['residuals']['8']==previous['measured_rules']['g5t1024']['orders']['8']['actual']['projected_inf'] and
          len(rows)==9 and all(v['rule']=='g5t1024' and v['d']==model['d'] for v in rows.values()) and
          (active['uniform_tiles']['done'],active['uniform_tiles']['total'])==(1722,2218) and 'positive_rectangles' not in active and
          all(v.get('record') and v['uniform_tiles']['done']==v['uniform_tiles']['total']==2218 and
              v['positive_rectangles']['done']==v['positive_rectangles']['total']==30
              for k,v in rows.items() if k!=p['trial_x']),
          'Different complete material trials or remaining 496 background tiles')
    save(a.out/'received_positive_material_correction_cursor.json',dict(source=p['measured'],archive=p['archive'],current=model['x'],
         travel=model['d'],endpoint=model['endpoint'],material_members=kept,completed_trial_fields=sorted(set(rows)-{p['trial_x']}),
         unfinished_trial=active,signed_source=p['physical_plan']))
    return rows,model


def recovered_trials(ctrl,x,d,delta,rows,partial):
    # The archived native direction is reproducible only on the same operator.
    matches={}
    for j in range(13):
        alpha=2.**-j
        nx,nd=ctrl.trial(x,d,alpha*delta)
        q=raw(nx)
        if q in rows:
            check(q not in matches and raw(nd)==rows[q]['d'],'Different trial displacement or travel')
            matches[q]=j
    check(set(matches)==set(rows) and matches[partial]==max(matches.values()),
          'The actual archived trial fields differ from the original direction and step lengths')
    # Fields absent before the unfinished trial may have failed the original cheap pose check.
    for j in set(range(matches[partial]))-set(matches.values()):
        nx,_=ctrl.trial(x,d,(2.**-j)*delta)
        pose=ctrl.ex.pose_branch(nx,ctrl.p.end=='sync')
        check(not pose['proper_pose'] or np.max(abs(ctrl.rows@nx))>=1.e-7,'Missing earlier admissible trial')
    return matches


def lengths(out,req,model,rows,ctrl,measure,x,d,delta,base,slope,it):
    first=(it==0 and raw(x)==model['x'] and raw(d)==model['d'])
    measured=[]
    if first:
        matches=recovered_trials(ctrl,x,d,delta,rows,req['trial_x'])
        measured=[(2.**-j,key) for key,j in sorted(matches.items(),key=lambda item:item[1])]
    else:
        measured=[(1.,None)]
    alpha=measured[0][0]
    history=[]
    for j in range(13):
        expected=None
        if j<len(measured):alpha,expected=measured[j]
        check(np.isfinite(alpha) and 0<alpha<=1 and slope<0,'Invalid descent step')
        nx,nd=ctrl.trial(x,d,alpha*delta)
        q=raw(nx); travel=raw(nd)
        if expected is not None:check(q==expected,'Different retained material trial')
        if q==raw(x) and travel==raw(d):break
        arrays=(x,d,delta,nx,nd)
        meta=dict(plan=req['physical_plan'][1],origin=model['endpoint'],operator=ctrl.operator_identity,
                  iteration=it,alpha=alpha,slope=slope,payload=[raw(t) for t in arrays])
        tmp=out/'pending_positive_material_trial.tmp'
        with tmp.open('wb') as f:
            np.savez(f,metadata=np.array(json.dumps(meta)),parent_x=x,parent_d=d,delta=delta,trial_x=nx,trial_d=nd)
        tmp.replace(out/'pending_positive_material_trial.npz')
        # Control returns here only if the unchanged acceptance test did not choose this trial.
        yield alpha
        recorded=out/'material_fields'/(q+'_'+travel)/'g5t1024_measured.json'
        next_alpha=alpha*.5
        entry=dict(alpha=alpha,x=q,d=travel,complete=recorded.exists())
        if recorded.exists():
            _,other=measure(nx,nd,5)  # A completed numerical record reloads the signed arrays without integration.
            # Energy and gradient are both the complete G5/order-8 potential, including the contact term.
            kd=float((delta@other[1]-slope)/alpha)
            ke=float(2*((other[0]-base[0])-alpha*slope)/(alpha*alpha))
            good=[k for k in (kd,ke) if np.isfinite(k) and k>0]
            if good:next_alpha=min(next_alpha,-slope/max(good))
            entry.update(energy_Nmm=other[0],armijo_bound_Nmm=base[0]+1.e-4*alpha*slope,
                         projected_inf=other[2]['projected_inf'],directional_derivative=float(delta@other[1]),
                         secant_curvature=kd if np.isfinite(kd) else None,energy_curvature=ke if np.isfinite(ke) else None)
        history.append(entry)
        save(out/'last_positive_material_line_search.json',dict(origin=model['endpoint'],current_x=raw(x),current_d=raw(d),
             iteration=it,initial_slope_Nmm=slope,initial_potential_Nmm=base[0],rejected=history,
             next_alpha=measured[j+1][0] if j+1<len(measured) else next_alpha))
        # Initial archived fields are visited in their original order; no earlier source work is repeated.
        alpha=next_alpha


def run(a):
    check(physical.digest(a.plan)==a.plan_sha256,'Different continuation request')
    p=json.loads(a.plan.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    rows,model=restore(a,p)
    check(model['case']=='fixed_sync105' and model['W_shape']==[657,650] and model['A_shape']==[7,657] and
          model['fixture']==[.4,'fixed','sync',123] and model['correct'] and p['physical_plan']==signed(p['reader_plan'])['physical_plan'],
          'Different original fixed synchronous control')
    child=copy(a);child.plan=BASE/p['physical_plan'][0];child.plan_sha256=p['physical_plan'][1]
    original=physical.after
    body=inspect.getsource(original)
    def change(old,new):
        nonlocal body
        check(body.count(old)==1,'Different existing positive material correction')
        body=body.replace(old,new)
    change('            for j in range(13):\n                guard();alpha=2.**(-j)',
           '            for alpha in measured_lengths(ctrl,measure,x,d,delta,v,slope,it):\n                guard()')
    change('if alpha<.5:radius=max(1e-8,radius*.5)',
           'if alpha<.5:radius=max(1e-8,min(radius*.5,2*alpha*float(np.linalg.norm(delta))))')
    change('None of the thirteen original Armijo trial lengths reduced the measured high-rule potential',
           'No tested material step satisfied the actual high-rule Armijo condition')
    def measured_lengths(ctrl,measure,x,d,delta,v,slope,it):
        return lengths(a.out,p,model,rows,ctrl,measure,x,d,delta,v,slope,it)
    env=dict(original.__globals__,measured_lengths=measured_lengths)
    exec(compile(body,str(Path(__file__).resolve())+'::measured_positive_steps','exec'),env)
    with patch.object(physical,'after',env['after']):
        return physical.run(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'actual_positive_material_source_stop.json',dict(type=type(exc).__name__,error=str(exc),
                                                                      trace=traceback.format_exc()[-5000:]))
        raise
