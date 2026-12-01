"""Continue all four returned bicycle bodies using directly evaluated closed material tangent fields."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_replay_both_closed_tangent_measures_with_all_material_and_physical_rows import Grid
from r935_enclose_the_actual_centered_tangent_integrals_at_named_endpoint_labels import pair,transferable


def run(cfg,mode,parent,out):
    start=time.monotonic_ns();io_ns=0;costs={}
    def io(f):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(name,fn):
        t=time.monotonic_ns()
        try:return fn()
        finally:
            v=costs.setdefault(name,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-t
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],mode=mode,status='restoring',branches=[],continuous_qualification=False)
    def save():
        elapsed=time.monotonic_ns()-start-io_ns
        rem='all remaining numeric choices and assembly'
        costs[rem]=[1,max(0,elapsed-sum(v[1] for k,v in costs.items() if k!=rem))]
        doc.update(costs=costs,exclusive_science_ns=elapsed)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        opt=cfg['modes'][mode];old=io(lambda:json.loads(parent.read_text()));src=opt['source']
        digest=hashlib.sha256(json.dumps(old['descriptor'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if digest!=src['metric'] or old['fixed_metric_sha256']!=digest or old['mode']!=mode:
            raise ValueError('wrong retained material or job')
        if [s['accepted'] for s in old['branches']]!=src['branch_updates']:
            raise ValueError('wrong finite bicycle sources')
        doc.update(descriptor=old['descriptor'],fixed_metric_sha256=digest,source=src,
                   restored_separate_parent_science_ns=old['exclusive_science_ns'],circle_nodes=cfg['circle_nodes'],
                   balance_steps=cfg['balance_steps'],control_order=cfg['control_order'])
        for i,state in enumerate(old['branches']):
            result=dict(parent_label=state['parent_label'],older_updates=state['restored_branch_updates'],
                        parent_new_updates=state['accepted'],restored_power_controls=state['power_controls'],
                        restored_fields=state['fields'],parent_held=state['held'],parent_directed=state['directed_endpoint'],
                        accepted=0,trials=[],status='building direct material ring integrals')
            doc['branches'].append(result);save()
            grids=[pay('construct real Cartesian material and original angular collocation frames',
                    lambda spec=spec:Grid(old,state,spec,cfg)) for spec in cfg['grids']]
            def read(c,cap,which,ts,ag=False,upper=None):
                return [pay('real closed spatial rings, all three Gram components and complete finite physical rows',
                    lambda j=j:grids[j].observe(c,cap,ts,upper,ag)) for j in which]
            def merit(o):
                return max(x['score'] for x in o)+.15*np.mean([x['score'] for x in o])
            c=np.zeros(13);cap=cfg['budgets'][0]
            baseline=read(c,cap,(0,1),cfg['loads'])
            best=merit(baseline);current=baseline
            result.update(initial=baseline,current_controls=c,current_budget=cap);save()
            def trial(x,budget,name,full=False):
                nonlocal c,cap,best,current
                try:obs=read(x,budget,(0,1),cfg['loads'],full)
                except (ValueError,np.linalg.LinAlgError) as ex:
                    result['trials'].append(dict(name=name,error=repr(ex),controls=x.tolist(),budget=budget));return
                score=merit(obs)
                row=dict(name=name,controls=x.tolist(),budget=budget,merit=score,metrics=[o['metrics'] for o in obs])
                if full:
                    row['all_angle']= [[v for v in o['angular']] for o in obs]
                    row['balancing']= [o['balance'] for o in obs]
                result['trials'].append(row)
                if score<best-1e-9:
                    best=score;c=x.copy();cap=budget;current=obs;result['accepted']+=1
                result.update(current_controls=c.tolist(),current_budget=cap,current_merit=best,design=current)
            for budget in cfg['budgets']:
                for h in cfg['blends']:
                    x=np.zeros(13);x[0]=h;trial(x,budget,'material angular-speed correction',h==1)
                save()
            # Search the full nonlinear angular map on each trial, including genuinely new center and bearing motions.
            rng=np.random.default_rng(cfg['seed']+37*i+(mode=='new3'))
            scales=np.asarray(cfg['control_scales'])
            for j in range(cfg['iterations']):
                if (time.monotonic_ns()-start)/1e9>(i+1)*(cfg['seconds']-cfg['reserve'])/len(old['branches']):break
                v=rng.normal(size=13);v[0]*=.25
                v=v/np.linalg.norm(v)*scales*(.58**(j//12))
                if j<12:
                    v*=.35;v[j+1]+=scales[j+1]
                base=c.copy()
                if base[0]<.02:base[0]=.55
                for sg in (-1,1):
                    x=base+sg*v;x[0]=np.clip(x[0],0.,1.)
                    trial(x,cap,'joint finite tangent, latitude pose and physical center')
                save()
            held=read(c,cap,(2,),cfg['held_loads'],True)[0]
            upper,inherit=pay('exact parent support and angular Parseval displacement transfer',
                              lambda:transferable(old,state,c,cap))
            result.update(held=held,whole_initial_D_upper=str(upper),transferred_material_lower=str(inherit));save()
            try:witness=pay('direct rational-material endpoint integration and two-legged chord enclosure',
                            lambda:pair(old,state,c,cap,grids[2].C,held,cfg))
            except Exception as err:
                witness=dict(completed=False,error=repr(err))
            lower=max(inherit,Q(witness.get('lower','0')))
            full=read(c,cap,(2,),cfg['held_loads'],False,upper)[0]
            result.update(witness=witness,whole_D_material_ratio_lower=str(lower/upper),at_whole_upper=full,
                          unchanged_middle_first_velocity=True,parent_image_witness=state['partial_image_change_certified'],
                          checked_discrete_angular_primitive=True,whole_reach_enclosed=False,whole_Gram_enclosed=False,
                          status='returned and independently measured');save()
            print('CENTERED_TANGENT_RETURN',mode,i,result['accepted'],held['metrics'],float(upper),float(lower/upper),
                  full['metrics'],max(a['fourier_l1_upper_in_floating_arithmetic'] for a in held['angular']),
                  witness.get('error','completed'),doc['exclusive_science_ns'],flush=True)
        doc['status']='both independent physical continuations returned';save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','new3'),required=True)
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.mode,a.parent,a.output)
