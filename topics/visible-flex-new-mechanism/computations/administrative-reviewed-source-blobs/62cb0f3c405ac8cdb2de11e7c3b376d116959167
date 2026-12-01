"""Continue all four actual bounded-response paths with a second almost infinitesimal bending and two fitted quadratic responses."""
import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import solve

from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import Piece,read
from r935_whole_diameter_of_a_bounded_secondary_response_with_free_shape import Endpoint
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import retrieve,history
from r935_mixed_and_pure_quadratic_responses_for_the_actual_thirteenth_meridian_field import fit
from r935_coupled_threefold_and_thirteenfold_position_clocks_on_two_physical_legs import block,expand,proposals,assemble


def returned_labels(o):
    v=o['held']
    through=dict(anchor=v['anchor'],radius=v['tau'],
        phases=[dict(x,physical_leg=x['leg'],meridian_load=x['load']) for x in v['phases']])
    full=o['at_whole_D']['phases']
    ordered=[sorted((x for x in full if x['leg']==i),key=lambda x:x['load']) for i in (0,1)]
    return dict(held=through,endpoint=o['directed'],at_full_upper=ordered)


def run(cfg,path,origin,donor_path,out):
    start=time.monotonic_ns();io=0;cost={}
    doc=dict(identity=cfg['identity'],source=cfg['source'],status='recovering the actual bounded trajectories',
             branches=[],qualified=False)
    out.mkdir(parents=True,exist_ok=True)
    def pay(label,fn):
        begin=time.monotonic_ns()
        try:return fn()
        finally:
            item=cost.setdefault(label,[0,0]);item[0]+=1;item[1]+=time.monotonic_ns()-begin
    def save():
        nonlocal io
        e=time.monotonic_ns()-start-io
        doc.update(exclusive_science_ns=e,costs={**cost,'other physical decisions':[1,e-sum(c[1] for c in cost.values())]})
        b=time.monotonic_ns()
        try:
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n');f.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-b
    def read_file(p):
        nonlocal io
        b=time.monotonic_ns()
        try:return json.loads(p.read_text())
        finally:io+=time.monotonic_ns()-b
    save()
    try:
        prev=read_file(path);old=read_file(origin);donor=read_file(donor_path)
        if not (prev['task']=='shape' and prev['fixed_metric_sha256']==old['fixed_metric_sha256']==cfg['original']['metric'] and
                prev['original_cost']==old['exclusive_science_ns']==cfg['original']['fee'] and
                prev['original_source_cost']==donor['exclusive_science_ns']==cfg['donor']['fee'] and
                prev['exclusive_science_ns']==cfg['source']['fee'] and
                [x['accepted'] for x in prev['branches']]==cfg['source']['updates'] and
                all('at_whole_D' in x for x in prev['branches'])):raise ValueError('different saved metric, history or fees')
        w=pay('restore the exact field lists and donor endpoint displacements',lambda:OcticWorld(old,donor))
        powers=[w.powers(i) for i in range(2)]
        j=len(w.fields)-1;nmode=len(w.modes)
        new,fit_report=pay('new all-three-component mixed 3/13 and pure 13/13 spatial fields',
                               lambda:fit(w.model,w.axis,w.fields[j],cfg['projection']))
        serial=lambda f:{str(k):[dict(alpha=v.alpha,co=v.coef.tolist()) for v in P] for k,P in f.items()}
        w.fields.extend(new);w.dimension+=18
        grids=[pay('all six traces on both conjugate charts '+str(rule),lambda rule=rule:w.chart(rule)) for rule in cfg['grids']]
        labels=dict(branches=list(old['branches'])+[returned_labels(b) for b in prev['branches']])
        named,requests=pay('all previous metric peaks, signed curvatures and both-order partners at their own native loads',
                           lambda:retrieve(w,grids[-1],labels,cfg['historical_grid_stride']))
        doc.update(descriptor=w.descriptor,fixed_metric_sha256=w.digest,original_fee=old['exclusive_science_ns'],
                   source_fee=prev['exclusive_science_ns'],donor_fee=donor['exclusive_science_ns'],
                   all_new_polar_fields=[serial(f) for f in new],projection=fit_report,
                   historical_labels=named[0].labels,historical_requests=requests);save()
        def observe(p,c,spec):
            vals=[pay('two full moving ends, both registrations, true fundamental forms and ball partners',
                      lambda g=g:read(g,p,c,spec,cfg['loads'],cfg)) for g in grids[:2]]
            vals.append(pay('named historical physical rows on the same candidate',lambda:history(named,requests,p,c,spec,cfg)))
            return vals
        def scores(vals,goal):
            x=[r['score'] for r in vals];ratio=min(r['metrics'][3] for r in vals)
            return max(x)+.2*np.mean(x)+cfg['retention']*max(0.,goal-ratio)
        for i,b in enumerate(prev['branches']):
            parent=b['parent'];p=expand(powers[parent],block(nmode,j+1))
            original=expand(np.asarray(b['free'],float),block(nmode,j+1));spec=b['high']
            keep=bool(b.get('retained_original_image_witness',False))
            alpha=float(p[1,0]+original[1,0])
            baseline=observe(p,original,spec)
            goal=min(.3,min(r['metrics'][3] for r in baseline))
            opt,table=pay('both-leg degree-eight strain energies and smooth clock proposals',
                          lambda:proposals(grids[0],p,original,spec,nmode,j,alpha,cfg['coupling']))
            options={};trials=[]
            for x in opt:
                v=tuple(x['clock'])
                if keep and v[0]!=0:continue
                if v not in options:options[v]=x
            best=scores(baseline,goal);cor=original.copy();obs=baseline;selected=None
            for v,x in options.items():
                y=assemble(original,nmode,j,alpha,v)
                try:
                    trial=observe(p,y,spec);s=scores(trial,goal)
                    trials.append(dict(clock=v,merit=s,metrics=[r['metrics'] for r in trial]))
                    if s<best:
                        best=s;cor=y;obs=trial;selected=x
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:trials.append(dict(clock=v,error=repr(e)))
            state=dict(source_branch=i,parent=parent,inherited_updates=b['accepted'],origin=b['origin'],high=spec,
                       old_free=b['free'],free=cor.tolist(),alpha=alpha,accepted=int(selected is not None),
                       selected_clock=selected,linked_trials=trials,energy=table,steps=[],
                       initial_metrics=[r['metrics'] for r in baseline])
            doc['branches'].append(state);save()
            for step,order in enumerate(cfg['orders']):
                if keep and order==1:continue
                count=grids[0][0].P.shape[2];idx=np.arange(count)
                special=np.arange(nmode+3*j,nmode+3*j+9)
                ix=np.array(list(dict.fromkeys([*special.tolist(),*np.roll(idx,-step*11).tolist()]))[:cfg['columns']])
                target=np.r_[0,np.asarray([1+3*k+a for k in ix for a in range(3)])]
                lr=[pay('same-position full physical Jacobians',lambda g=g:read(g,p,cor,spec,cfg['loads'],cfg,order,ix)) for g in grids[:2]]
                lr.append(pay('named old Gram/curvature/ordered-partner derivatives',lambda:history(named,requests,p,cor,spec,cfg,order,ix)))
                H=sum(v[1] for v in lr);rhs=sum(v[2] for v in lr);sc=np.maximum(.015,np.sqrt(np.maximum(0.,H.diagonal())))
                dx=solve(H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                dx*=min(1.,cfg['trust']/max(1.e-12,max(abs(dx))))
                rows=[];next_state=None
                for scale in cfg['scales']:
                    y=cor.copy();y[order,target]+=scale*dx
                    try:
                        trial=observe(p,y,spec);s=scores(trial,goal);rows.append(dict(scale=scale,merit=s,metrics=[v['metrics'] for v in trial]))
                        if s<best-1.e-9:
                            best=s;next_state=y,trial
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rows.append(dict(scale=scale,error=repr(e)))
                if next_state is not None:
                    cor,obs=next_state;state.update(free=cor.tolist(),accepted=state['accepted']+1)
                state['steps'].append(dict(order=order,trials=rows));save()
            C,B,R=grids[-1]
            ends=[Piece(c,p,cor,spec,1.,None,None).X[:,0] for c in (C,B)]
            reg=pay('two labelled endpoint hands',lambda:registration(*ends,rounds=cfg['rounds']))
            cert=pay('full initial diameter and directed finite labelled endpoint bound',
                     lambda:endpoint(Endpoint(w,p,cor,spec),C,reg,cfg))
            D=Fraction(cert['diameter_upper'])
            held=pay('independent grids and every saved load',lambda:read(grids[-1],p,cor,spec,cfg['held_loads'],cfg))
            whole=pay('at one tenth of the certified whole diameter on independent grids',lambda:read(grids[-1],p,cor,spec,cfg['held_loads'],cfg,whole=D))
            h=pay('old sites in both orders at the new full diameter',lambda:history(named,requests,p,cor,spec,cfg,whole=D))
            present=bool(keep and np.array_equal(cor[1],original[1]))
            state.update(status='returned',held=held,directed=cert,at_whole_D=whole,history_at_whole=h,
                         retained_original_image_witness=present)
            print('RETURNED_COUPLED_SECONDARY',i,parent,b['accepted'],state['accepted'],selected,
                  held['metrics'],cert['diameter_upper'],cert['lower_ratio'],whole['metrics'],h['metrics'],present,flush=True);save()
        doc['status']='all retained parents physically returned';save()
    except Exception as e:
        doc.update(status='interrupted with available states',error=repr(e));save();raise
    finally:save();print('COUPLED_SECONDARY_FINAL_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for key in ('config','source','origin','donor','out'):a.add_argument('--'+key,type=Path,required=True)
    v=a.parse_args();run(json.loads(v.config.read_text()),v.source,v.origin,v.donor,v.out)
