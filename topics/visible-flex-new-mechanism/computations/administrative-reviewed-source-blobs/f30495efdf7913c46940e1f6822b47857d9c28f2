"""Continue the four actual coupled states on their own fixed sphere using paired open physical patches."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import solve
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_coupled_threefold_and_thirteenfold_position_clocks_on_two_physical_legs import block,expand
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import history
from r935_paired_open_material_patches_from_a_single_rigidly_placed_reference_sphere import placement,field
from r935_all_returned_octic_curvatures_and_ordered_partners_at_their_original_material_times import historical_grid,groups
from r935_independent_octic_endpoint_bounds_after_paired_open_reference_patches import PatchedEnd,directed


def run(cfg,src,orig,don,out):
    start=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],source=cfg['source'],status='restoring coupled positions',branches=[],qualified=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(label,fn):
        now=monotonic_ns();b=excluded
        try:return fn()
        finally:
            x=cost.setdefault(label,[0,0]);x[0]+=1;x[1]+=monotonic_ns()-now-(excluded-b)
    def save():
        v=monotonic_ns()-start-excluded;doc['exclusive_science_ns']=v
        doc['costs']={**cost,'other active physical calculations':[1,v-sum(c[1] for c in cost.values())]}
        def write():
            a=out/'summary.tmp';a.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            a.replace(out/'summary.json')
        io(write)
    def say(*m):io(lambda:print(*m,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True));save()
    try:
        prev,old,donor=io(lambda:[json.loads(p.read_text()) for p in (src,orig,don)])
        if (prev['fixed_metric_sha256']!=old['fixed_metric_sha256'] or old['fixed_metric_sha256']!=cfg['original']['metric'] or
            prev['exclusive_science_ns']!=cfg['source']['fee'] or prev['original_fee']!=old['exclusive_science_ns'] or
            prev['donor_fee']!=donor['exclusive_science_ns'] or [v['accepted'] for v in prev['branches']]!=cfg['source']['updates']):
            raise ValueError('different returned finite trajectories, original metric or cost')
        w=pay('restore the two original spatial field families and donor geometry',lambda:OcticWorld(old,donor))
        j=len(w.fields);powers=[expand(w.powers(i),block(len(w.modes),j)) for i in range(2)]
        w.fields.extend([{int(k):[Jacobi(r['alpha'],r['co']) for r in v] for k,v in f.items()}
                         for f in prev['all_new_polar_fields']])
        w.dimension+=18
        grids=[pay('full paired position/tangent/Hessian charts',lambda rule=rule:w.chart(rule)) for rule in cfg['grids']]
        named,req=pay('all inherited and newly returned true peak and partner material labels',
                      lambda:historical_grid(w,prev,grids[-1],cfg['history_stride']))
        for gr in [*grids,named]:
            for s,c in enumerate(gr[:2]):c.patch_leg=s
        doc.update(fixed_metric_sha256=w.digest,parent_cost_ns=prev['exclusive_science_ns'],historical_labels=named[0].labels,
                   historical_requests=req,source_projection_is_archived=True)
        save()
        for i,b in enumerate(prev['branches']):
            p=powers[b['parent']];spec=b['high'];original=np.asarray(b['free'])
            controls=np.stack((original,original));patches=[[],[]];cache={};local_grid=grids[0]
            # The global additions go inside each patch. Both legs can vary independently, starting at load order two.
            def factory(keys,lookup=None):
                return lambda c,p,y,s,t,o,ix:field(c,p,y,s,t,o,ix,keys,lookup)
            def eval_named(y,keys,lookup=None,whole=None):
                return history(named,req,p,y,spec,cfg,whole=whole,piece=factory(keys,lookup))
            def observe(y,keys,lookup=None):
                make=factory(keys,lookup)
                vals=[read(g,p,y,spec,cfg['train_loads'],cfg,piece=make) for g in grids[:2]]
                return vals+[eval_named(y,keys,lookup)]
            def merit(vals,goal):
                return max(v['score'] for v in vals)+.2*sum(v['score'] for v in vals)/len(vals)+cfg['retention']*max(
                    0.,goal-min(v['metrics'][3] for v in vals))
            obs=pay('new working meshes and each exact old peak on the recovered position',lambda:observe(controls,patches,cache))
            goal=min(.3,min(v['metrics'][3] for v in obs));floor=cfg['relative_material_floor']*goal;best=merit(obs,goal)
            st=dict(parent=i,inherited_updates=b['accepted'],origin=b['origin'],accepted=0,
                    original_metrics=[v['metrics'] for v in obs],patches=patches,free=controls.tolist(),
                    patch_trials=[],Cartesian_trials=[],protected_first_velocity=b['retained_original_image_witness'])
            doc['branches'].append(st);save()
            for it in range(cfg['patch_rounds']):
                z=obs[-1];choices=groups(z,req,i);tests=[]
                for kind,idx,leg,t,ids in choices:
                    c=named[leg];before=field(c,p,controls,spec,t,None,None,patches,cache).X
                    for wid,dur in cfg['patch_windows']:
                        window=min(float(dur),float(t)*.8)
                        h=placement(c,before,ids,c.labels[ids],t,wid,window)
                        keys=[list(x) for x in patches];keys[leg].append(h)
                        row=dict(iteration=it,kind=kind,request=idx,leg=leg,patch=h)
                        st['patch_trials'].append(row)
                        try:
                            hs=pay('retained real contacts and signed curvatures after placing open reference patches',
                                   lambda:eval_named(controls,keys,cache))
                            row.update(history=hs['metrics'],actual_group=next(r for r in hs['rows'] if r['request']==idx))
                            tests.append((hs['score']+cfg['retention']*max(0.,goal-hs['metrics'][3]),keys,row))
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['error']=repr(e)
                selected=None
                for _,keys,row in sorted(tests,key=lambda z:z[0])[:cfg['reconsider']]:
                    try:
                        val=pay('all working physical rows including patch seams and independent material rows',
                                lambda:observe(controls,keys,cache))
                        score=merit(val,goal);row.update(working=[r['metrics'] for r in val],score=score)
                        if score<best and min(r['metrics'][3] for r in val)>=floor:
                            selected=keys,val,row;best=score
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['error']=repr(e)
                if selected is None:save();break
                patches,obs,row=selected;row['accepted']=True;st.update(patches=patches,accepted=st['accepted']+1);save()
            for k,order in enumerate(cfg['orders']):
                count=local_grid[0].P.shape[2]
                labels=np.arange(count);nsec=len(w.modes)+3*(j-1)
                ix=np.array(list(dict.fromkeys([*range(nsec,nsec+9),*np.roll(labels,-13*k).tolist()]))[:cfg['columns']])
                make=factory(patches)
                def system():
                    terms=[read(g,p,controls,spec,cfg['train_loads'],cfg,order,ix,piece=make) for g in grids[:2]]
                    terms.append(history(named,req,p,controls,spec,cfg,order,ix,piece=make))
                    return sum(u[1] for u in terms),sum(u[2] for u in terms)
                H,rhs=pay('global XYZ two-jet updates with the physical derivative of every compact cutoff',system)
                scale=np.maximum(.02,np.sqrt(np.maximum(0.,np.diag(H))))
                d=solve(H/scale[:,None]/scale[None,:]+cfg['ridge']**2*np.eye(len(scale)),rhs/scale,assume_a='pos')/scale
                d*=min(1.,cfg['trust']/max(1.e-12,np.max(abs(d))))
                target=np.array([1+3*v+h for v in ix for h in range(3)])
                choice=None
                for gain in cfg['scales']:
                    trial=controls.copy();trial[:,order,0]+=gain*d[0]
                    for side,slope in enumerate(d[1:].reshape(2,-1)):
                        trial[side,order,target]+=gain*slope
                    row=dict(order=order,scale=gain);st['Cartesian_trials'].append(row)
                    try:
                        val=pay('actual two-ended material and full-field physical line trial',lambda:observe(trial,patches))
                        score=merit(val,goal);row.update(score=score,metrics=[r['metrics'] for r in val])
                        if score<best and min(r['metrics'][3] for r in val)>=floor:
                            choice=trial,val,row;best=score
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['error']=repr(e)
                if choice is not None:
                    controls,obs,row=choice;row['accepted']=True
                    st.update(free=controls.tolist(),accepted=st['accepted']+1)
                save()
            end=[PatchedEnd(w,p,controls[s],spec,patches[s]) for s in (0,1)]
            make=factory(patches,{})
            a,b1=[make(c,p,controls,spec,1.,None,None) for c in grids[-1][:2]]
            cert=pay('two new physical endpoints with full diameter, both labelled handednesses and a terminal chord',
                     lambda:directed(*end,a,b1,cfg))
            D=Q(cert['diameter_upper'])
            vals=pay('independent held-out loads and labels at the actual initial diameter upper bound',
                     lambda:read(grids[-1],p,controls,spec,cfg['held_loads'],cfg,whole=D,piece=make))
            named_final=pay('all earlier signed curvatures and ordered pairs at the new whole diameter',
                            lambda:history(named,req,p,controls,spec,cfg,whole=D,piece=make))
            st.update(status='returned',endpoint=cert,whole=vals,history=named_final,score=best,
                      image_positive=bool(st['protected_first_velocity'] or Q(cert['image_gap'])>0))
            save();say('RETURNED_PAIRED_OPEN_PATCHES',i,st['inherited_updates'],st['accepted'],len(patches[0]),len(patches[1]),
                       vals['metrics'],named_final['metrics'],cert['diameter_upper'],cert['lower_ratio'],st['image_positive'])
        doc['status']='all four true coupled states returned'
    except Exception as e:
        doc.update(status='interrupted with every completed candidate retained',error=repr(e));raise
    finally:save();say('PAIRED_OPEN_PATCH_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ('config','source','original','donor','out'):a.add_argument('--'+k,type=Path,required=True)
    v=a.parse_args();run(json.loads(v.config.read_text()),v.source,v.original,v.donor,v.out)
