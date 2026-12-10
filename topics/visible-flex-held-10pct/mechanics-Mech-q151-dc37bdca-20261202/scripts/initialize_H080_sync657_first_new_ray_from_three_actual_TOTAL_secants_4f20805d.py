"""One search-radius initialization from three accepted positive32 TOTAL pairs.

Only at the first as-yet-unstored direction of a registered new proposal
epoch. These tests select a starting radius, never acceptance or convergence.
The immutable journal supplies the numeric inputs. Reduction audit is separate.
"""
from hashlib import sha256
from io import BytesIO
import json
import math

import numpy as np


RULE = dict(schema='q151-H080-sync657-first-new-direction-recent-total-scale-v1',
            window=3, min_cosine=.999, maximum_curvature_ratio=1.05,
            longest_multiplier=2**12,
            cap='Geometric mean of incoming radius and shortest positive secant-predicted minimizing step norm',
            scope='First uncommitted direction of the registered epoch only; no change of physical gates')


def require(ok,message):
    if not ok:
        raise ValueError(message)


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def members(get,name):
    data = get(name)
    return [name,len(data),sha256(data).hexdigest()],data


def named(data):
    with np.load(BytesIO(data),allow_pickle=False) as f:
        m = json.loads(f['metadata'].item())
        arr = {k:f[k].copy() for k in f.files if k!='metadata'}
    require(m['payload']=={k:raw(v) for k,v in arr.items()} and
            all(np.isfinite(v).all() for v in arr.values()),'Different saved TOTAL source')
    return m,arr


def direction_cosine(a,b):
    # Fixed-order binary64 products and scalar fsum, independent of BLAS.
    def dot(u,v):
        return math.fsum(float(x)*float(y) for x,y in zip(u,v,strict=True))
    aa,bb = dot(a,a),dot(b,b)
    return dot(a,b)/(math.sqrt(aa)*math.sqrt(bb)) if aa>0 and bb>0 else None


def pair(get, i, plan):
    name = 'surface_search/'+str(i)+'/'
    r,body = members(get,'accepted_updates/'+str(i)+'.json')
    update = json.loads(body)
    alpha = float(update['alpha'])
    require(math.isfinite(alpha) and alpha>0 and update['i']==i and update['old_total_pairs_used']==0,
            'Different accepted positive32 update')
    rd,data = members(get,name+'direction.npz')
    meta,arr = named(data)
    md = meta['positive32_coupled_model']
    rc,data = members(get,name+'decision_'+alpha.hex()+'.json')
    decision = json.loads(data)
    rt,data = members(get,update['total_pair'][0])
    owner,values = named(data)
    who = owner['owner']
    s,y = values['s'],values['y']
    require(rt==update['total_pair'] and meta['plan']==plan and
            decision['model']==rd and decision['accepted'] is True and
            decision['epoch']==md['epoch']==who['epoch'] and who['source_order']==32 and
            who['i']==decision['i']==meta['i']==i and decision['alpha']==alpha and
            decision['parent']==who['parent']==update['parent']==[meta['x'],meta['d']] and
            decision['trial']==who['trial']==update['trial'] and
            md['delta']==decision['delta']==raw(arr['delta']) and
            decision['parent_g']==who['parent_g']==meta['g']==raw(values['parent_g']) and
            decision['trial_g']==who['trial_g']==raw(values['trial_g']) and
            md['slope_Nmm']==decision['slope_Nmm'] and
            md['radius']==decision['previous_radius']==meta['radius'] and
            decision['next_radius']==update['next_radius'] and
            s.shape==y.shape==(652,) and s.dtype==y.dtype==np.float64 and
            raw(alpha*arr['delta'])==raw(s) and raw(values['trial_g']-values['parent_g'])==raw(y),
            'Different actual parent/trial or signed TOTAL pair')
    length = alpha*md['norm']
    work = float(update['new_total_curvature'])
    slope = alpha*md['slope_Nmm']
    measured = work/length**2 if length>0 else None
    curvature = md['curvature_Nmm']
    model = curvature/md['norm']**2 if curvature is not None and md['norm']>0 else None
    optimum = -slope*length/work if slope<0 and work>0 else None
    return s,dict(i=i,accepted=r,direction=rd,decision=rc,total_pair=rt,alpha=alpha,
        s=raw(s),y=raw(y),parent_g=who['parent_g'],trial_g=who['trial_g'],step_norm=length,
        slope_Nmm=slope, sTy_Nmm=work, actual_secant_curvature=measured,
        directional_model_curvature=model, secant_minimum_norm=optimum,
        paired_ratio=decision['model_prediction']['ratio'],previous_radius=md['radius'],
        next_radius=update['next_radius'])


def initialize(get,i,plan,original,prior_radius,step,quality):
    """Select a local radius from signed prior updates and saved current reductions."""
    require(type(i) is int and i>=53 and original.shape==(652,) and original.dtype==np.float64 and
            raw(original)==step['original_delta'] and step['original_norm']>0 and
            step['original_slope_Nmm']<0 and math.isfinite(prior_radius) and prior_radius>0,
            'Different first proposed direction or input radius')
    recent=[pair(get,j,plan) for j in range(i-3,i)]
    rows=[record for _,record in recent]
    require(all(a['trial_g']==b['parent_g'] and a['next_radius']==b['previous_radius']
                for a,b in zip(rows,rows[1:])) and rows[-1]['trial_g']==step['gradient'] and
            rows[-1]['next_radius']==prior_radius,'Discontinuous positive32 history at initialization')
    vectors=[s for s,_ in recent]+[original]
    angles=[dict(a=i-3+a,b=i-3+b,cosine=direction_cosine(vectors[a],vectors[b]))
            for b in range(1,4) for a in range(b)]
    current=step['original_curvature_Nmm']
    current=current/step['original_norm']**2 if current is not None else None
    kappas=[v for row in rows for v in (row['actual_secant_curvature'],row['directional_model_curvature'])]+[current]
    positive=all(k is not None and math.isfinite(k) and k>0 for k in kappas)
    ratio=max(kappas)/min(kappas) if positive else None
    optima=[r['secant_minimum_norm'] for r in rows]
    shortest=min(optima) if all(v is not None and math.isfinite(v) and v>0 for v in optima) else None
    conditions=dict(
        accepted_full_good=all(r['alpha']==1. and r['paired_ratio'] is not None and
                               r['paired_ratio']>quality['good_model_ratio'] for r in rows),
        interior_stalled=all(r['previous_radius']==r['next_radius']==prior_radius and
                             r['step_norm']<quality['boundary_fraction']*prior_radius for r in rows),
        current_interior=step['original_norm']<quality['boundary_fraction']*prior_radius,
        all_six_cosines_forward=all(a['cosine'] is not None and a['cosine']>=RULE['min_cosine']
                                   for a in angles),
        positive_curvature_consistent=positive and ratio<=RULE['maximum_curvature_ratio'],
        all_secant_minima_outside=shortest is not None and shortest>prior_radius)
    candidate=prior_radius
    if all(conditions.values()):
        candidate=min(quality['maximum_radius'],RULE['longest_multiplier']*prior_radius,
                      math.sqrt(prior_radius*shortest))
    return dict(rule=RULE,i=i,first_new_direction_only=True, preceding_updates=rows,
        current_base_delta=raw(original),current_base_curvature=current,pairwise_direction_cosines=angles,
        curvature_ratio=ratio,smallest_recent_secant_minimum_norm=shortest,conditions=conditions,
        previous_radius=prior_radius,selected_radius=candidate,enlarged=candidate>prior_radius,
        paired_work_acceptance_unchanged=True,scientific_thresholds_unchanged=True)
