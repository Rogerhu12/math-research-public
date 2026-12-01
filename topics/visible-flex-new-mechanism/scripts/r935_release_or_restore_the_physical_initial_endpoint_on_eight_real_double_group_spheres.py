"""Release or reset the measured physical initial surface and continue each returned two-leg curve on the same g."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path as File
from time import monotonic_ns

import numpy as np
from scipy.linalg import solve
from r935_two_kernel_groups_and_the_certified_initial_metric_at_the_eight_returned_octic_paths import (
    Path,SumEnd,contract,initial_witness)
from r935_continue_the_eight_affine_spherical_paths_with_coupled_dated_full_xyz_fields import (
    OcticWorld,Jacobi,native,read,history,all_time_gram,both_ends,named_grid,directions,update,reopen,improve)
from r935_load_each_certified_mixed_ray_from_its_own_metric_initial_octic import reference_diameter


def run(cfg,files,out,pair,anchored):
    start=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],pair=pair,anchor_reference=anchored,updated_parent=cfg['latest'][pair],
             status='restoring',branches=[],qualified=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(label,fn):
        t=monotonic_ns();old=excluded
        try:return fn()
        finally:
            r=cost.setdefault(label,[0,0]);r[0]+=1;r[1]+=monotonic_ns()-t-(excluded-old)
    def save():
        ns=monotonic_ns()-start-excluded
        doc.update(exclusive_science_ns=ns,costs={**cost,'other scientific work':[1,ns-sum(r[1] for r in cost.values())]})
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            p.replace(out/'summary.json')
        io(write)
    def log(*args):io(lambda:print(*args,flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True));save()
    try:
        parent,prev,clocks,old,donor=io(lambda:[json.loads(p.read_text()) for p in files])
        if (parent['exclusive_science_ns']!=cfg['latest'][pair]['fee']
                or sum(r[1] for r in parent['costs'].values())!=parent['exclusive_science_ns']
                or parent['pair']!=pair or parent['eight_parent']!=cfg['eight'][pair]
                or parent['source']!=cfg['source'] or parent['fixed_metric_sha256']!=cfg['original']['metric']
                or [(b['accepted'],b['status']) for b in parent['branches']]!=[(7,'returned')]*4):
            raise ValueError('the eight returned states, costs or reference differ')
        if ([d['exclusive_science_ns'] for d in (prev,clocks,old,donor)]!=
                [cfg[k]['fee'] for k in ('source','coupled','original','donor')]
                or any(d['fixed_metric_sha256']!=cfg['original']['metric'] for d in (prev,clocks,old))
                or prev['parent_cost_ns']!=clocks['exclusive_science_ns'] or clocks['original_fee']!=old['exclusive_science_ns']
                or clocks['donor_fee']!=donor['exclusive_science_ns']):
            raise ValueError('source octic representation or ancestry differs')
        w=pay('restore the same octic and two original material representations',lambda:OcticWorld(old,donor))
        w.fields.extend([{int(k):[Jacobi(r['alpha'],r['co']) for r in v] for k,v in f.items()}
                         for f in clocks['all_new_polar_fields']])
        w.dimension+=18
        if w.digest!=cfg['original']['metric']:raise ValueError('wrong frozen metric')
        grids=[pay('new spatial grids on both physical legs',lambda r=r:w.chart(r)) for r in cfg['grids']]
        nh,req=pay('restore all published dated pairs plus the new eight-state extrema',
                   lambda:named_grid(w,parent,grids[-1],cfg['history_stride'],cfg['neighborhood_angle']))
        for g in [nh,*grids]:
            for side,c in enumerate(g[:2]):c.patch_leg=side
        doc.update(fixed_metric_sha256=w.digest,previous_history_labels=nh[0].labels,previous_history_requests=req)
        mr=dict(a=w.model['a'],b=w.model['b'],d=w.model['secondary_bias'])
        cap=pay('complete reference diameter at the identical physical start',
                lambda:reference_diameter(mr,w.axis,cfg['diameter_tiles'])[0]) if anchored else None
        for index,b in enumerate(parent['branches']):
            keep=b['source_choice']['protect_original_first_velocity']
            path=pay('restore all seven updates and open a separate zero-coefficient kernel group',
                     lambda:Path(b,cfg))
            q=path.seed.copy()
            old0=next(r for r in b['whole']['phases'] if r['leg']==0 and r['load']==1.)
            st=dict(source_branch=b['source_branch'],source_choice=b['source_choice'],parent_updates=b['accepted'],
                parent_raw_initial=old0,old_sites=path.axes,new_sites=path.extra,source_velocity=path.slope,
                new_lambda=path.extra_lam,new_degree=path.extra_degree,old_width=path.old_width,
                anchor_reference=anchored,accepted=0,trials=[],endpoint_moves=[],status='restored',coefficients=q)
            doc['branches'].append(st);save()
            if not anchored:
                st['parent_directed_initial']=pay('directed physical-time-zero Gram obstruction at genuine material tangents',
                                                  lambda:initial_witness(w,path,q,old0))
                save();log('REAL_PARENT_INITIAL_METRIC',b['source_branch'],keep,old0['eta'],st['parent_directed_initial'])
            def obs(y,training_cap):
                return [read(g,None,y,keep,cfg['train_loads'],cfg,whole=training_cap,piece=path.piece) for g in grids[:2]]+[
                        history(nh,req,None,y,keep,cfg,whole=training_cap,piece=path.piece)]
            def merit(rows,goal):
                values=[o['score'] for o in rows]
                e0=max(next(r['eta'] for r in o['phases'] if r['leg']==0 and r['load']==1.) for o in rows[:2])
                return (max(values)+.16*np.mean(values)+cfg['initial_weight']*e0
                         +cfg['retention']*max(0.,goal-min(o['metrics'][3] for o in rows)))
            try:
                if anchored:
                    q=contract(q,1.)
                    data=pay('actual physical reference endpoint and all changed intermediate positions',lambda:obs(q,cap))
                    st['endpoint_moves'].append(dict(fraction=1.,selected=True,metrics=[r['metrics'] for r in data]))
                    goal=min(.3,min(r['metrics'][3] for r in data));score=merit(data,goal)
                else:
                    data=pay('actual retained path on the two enlarged spatial grids and historical observations',lambda:obs(q,None))
                    goal=min(.3,min(r['metrics'][3] for r in data));score=merit(data,goal)
                    chosen=None
                    for frac in cfg['endpoint_fractions']:
                        trial=contract(path.seed,frac)
                        rec=dict(fraction=frac);st['endpoint_moves'].append(rec)
                        try:
                            rr=pay('real finite initial-endpoint and intermediate-load retraction',lambda:obs(trial,None))
                            value=merit(rr,goal);rec.update(metrics=[r['metrics'] for r in rr],score=value)
                            if value<score and min(o['metrics'][3] for o in rr)>=cfg['material_retention']*goal:
                                chosen=(trial,rr,rec);score=value
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:rec['error']=repr(ex)
                    if chosen:
                        q,data,rec=chosen;rec['selected']=True
                st.update(coefficients=q,start_metrics=[r['metrics'] for r in data],score=score);save()
                for step in range(cfg['visits']):
                    n,fields=pay('whole enlarged material directions on both independent normalized groups',
                                 lambda:directions(path,grids[1],nh,req,data[-1],keep,step,cfg))
                    path.time[0][-1]=np.zeros(3) if anchored else np.array([1.,1.,0.])
                    st.update(latest_directions=dict(material=fields['material_columns'],time=path.time,
                                                     singular_values=fields['singular_values'],focus=fields['focus']))
                    def eq():
                        rows=[read(g,None,q,keep,cfg['train_loads'],cfg,step,None,piece=path.piece) for g in grids[:2]]
                        rows.append(history(nh,req,None,q,keep,cfg,step,None,piece=path.piece))
                        H,h=reopen(path,grids[0],nh,req,q,keep,step,None,cfg)
                        # Give the actually free initial endpoint metric its own full equation rows.
                        if not anchored:
                            from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
                            c=grids[0][0];y=path.piece(c,None,q,keep,1.,step,None)
                            _,rs,J,_=physical(y,None,.1*data[0]['anchor']['D'],cfg,True)
                            H+=cfg['initial_weight']*(J.T@J);h-=cfg['initial_weight']*(J.T@rs)
                        return H+sum(v[1] for v in rows),h+sum(v[2] for v in rows)
                    H,h=pay('coupled material and time controls; measured initial strain and singular tangents',eq)
                    sc=np.maximum(.015,np.sqrt(np.maximum(0,np.diag(H))))
                    v=solve(H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(h)),h/sc,assume_a='pos')/sc
                    v=v[1:];v*=min(1.,cfg['trust']/max(1.e-15,np.max(abs(v))))
                    choice=None
                    for scale in cfg['scales']:
                        trial=update(path,q,scale*v)
                        if anchored and np.any(trial[0,-1]):raise ArithmeticError('reference endpoint constraint lost')
                        rec=dict(visit=step,scale=scale);st['trials'].append(rec)
                        try:
                            rr=pay('actual finite two-group spatial and temporal motion',lambda:obs(trial,cap))
                            value=merit(rr,goal);rec.update(metrics=[r['metrics'] for r in rr],score=value)
                            if value<score and min(o['metrics'][3] for o in rr)>=cfg['material_retention']*goal:
                                score=value;choice=(trial,rr,rec)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:rec['error']=repr(ex)
                    if choice:
                        q,data,rec=choice;rec['accepted']=True;st.update(accepted=st['accepted']+1)
                    st.update(coefficients=q,score=score);save()
                ends=[SumEnd(w,path,s,q[s,-1]) for s in (0,1)]
                z=[path.piece(c,None,q,keep,1.,None,None) for c in grids[-1][:2]]
                cert=pay('complete actual endpoint positions and two independent handedness bounds',
                         lambda:both_ends(*ends,*z,cfg))
                if anchored:
                    initial=Q(cert['diameter_upper']);D=min(initial,cap)
                    cert.update(diameter_upper=str(D),lower_ratio=str(Q(cert['lower_ratio'])*initial/D),
                                image_gap=str(max(Q(0),(Q(cert['terminal_chord_lower'])-D)/2)))
                cert=pay('shrinking product cells of this actual initial geometry',
                         lambda:improve(ends[0],cert,data[0]['anchor']['diameter_material'],cfg))
                D=Q(cert['diameter_upper'])
                held=pay('separate finer material and temporal grid at the complete initial diameter',
                         lambda:read(grids[-1],None,q,keep,cfg['held_loads'],cfg,whole=D,piece=path.piece))
                dated=pay('all previous signed partner orders and additional genuine neighbors after final movement',
                          lambda:history(nh,req,None,q,keep,cfg,whole=D,piece=path.piece))
                hull=pay('whole continuous native times on independent finite material labels',
                         lambda:[all_time_gram(path,c,q,keep,cfg['time_bisections']) for c in grids[-1][:2]])
                phase=next(r for r in held['phases'] if r['leg']==0 and r['load']==1.)
                e0=pay('directed final physical initial Gram error on the actual two-group endpoint',
                       lambda:initial_witness(w,path,q,phase))
                image=(bool(keep and prev['branches'][b['source_branch']]['protected_first_velocity']) or Q(cert['image_gap'])>0)
                st.update(status='returned',endpoint=cert,whole=held,history=dated,finite_tag_time_hulls=hull,
                          final_directed_initial=e0,actual_initial=phase,image_witness=image)
                save();log('ENRICHED_OCTIC_ENDPOINT_RETURN',b['source_branch'],keep,anchored,st['accepted'],
                           held['metrics'],dated['metrics'],cert['lower_ratio'],cert['diameter_upper'],e0['lower'],image)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                st.update(status='current physical states retained after unresolved evaluation',error=repr(ex));save()
        doc['status']='all four updated branches visited'
    except Exception as ex:
        doc.update(status='interrupted with completed branch work retained',error=repr(ex));raise
    finally:
        save();log('ENRICHED_OCTIC_ENDPOINT_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','returned','source','coupled','original','donor','out'):p.add_argument('--'+k,type=File,required=True)
    p.add_argument('--pair',type=int,choices=(0,1),required=True);p.add_argument('--anchor',type=int,choices=(0,1),required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),[v.returned,v.source,v.coupled,v.original,v.donor],
                         v.out,v.pair,bool(v.anchor))
