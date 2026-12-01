"""Recover every previously named physical peak and both partners at its native leg and original load."""
import numpy as np
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import native_charts
from r935_oblique_threefold_cartesian_positions_and_directed_endpoint_coefficients import add_phase


def historical_grid(w,parent,held,stride):
    # These original indices were saved together; copy them before adding the latest held-out peaks.
    raw=[np.asarray(z,float) for z in parent['historical_labels']]
    cache={tuple(z):i for i,z in enumerate(raw)}
    requests=[dict(r,origin='prior') for r in parent['historical_requests']]
    R=np.diag([-1.,-1.,1.]);weights=[0.]*len(raw)
    def put(z,side,weight=0.):
        z=np.asarray(z,float)@R if side else np.asarray(z,float)
        key=tuple(z)
        if key not in cache:
            cache[key]=len(raw);raw.append(z);weights.append(0.)
        j=cache[key];weights[j]+=weight
        return j
    for z,a in zip(held[0].labels[::stride],held[0].weights[::stride]):put(z,0,a)
    for idx,branch in enumerate(parent['branches']):
        for scope in ('held','at_whole_D'):
            obs=branch[scope]
            for label in obs['anchor']['diameter_material']:put(label,0)
            for label in obs['anchor']['explicit_pair']['material_labels']:put(label,0)
            for r in obs['phases']:
                side=r['leg'];sign,z,v=r['ball_pair']
                requests.append(dict(origin='coupled',parent=idx,scope=scope,side=side,load=r['load'],old_tau=obs['tau'],
                    grams=[(put(x['label'],side),x['spectrum']) for x in r['worst_grams']],
                    curvature=put(r['curvature_label'],side),old_curvature_ratio=r['curvature_ratio'],
                    sign=int(sign),source=put(z,side),target=put(v,side),old_gap=r['ball_gap']))
    n=np.asarray(raw);wt=np.asarray(weights)
    C,B,R=native_charts(w.model,w.axis,w.modes,w.fields,n,wt)
    donor=w.transfer
    d,e,_=native_charts(donor.model,donor.axis,donor.modes,donor.first,n,wt)
    for c,g in ((C,d),(B,e)):
        add_phase(g,donor.model,donor.axis,donor.oblique,donor.bearing)
        c.P=np.concatenate([c.P,*[g.six(p)-g.X for p in donor.end]],axis=2);c.dim+=9*donor.n
    return (C,B,R),requests


def groups(history,requests,index):
    observations={r['request']:r for r in history['rows']}
    ids=[j for j,r in enumerate(requests) if r.get('origin')=='coupled' and r['parent']==index and r['load']>0]
    def actual(j):
        r=observations[j];q=requests[j]
        return max(abs(np.asarray(r['current_signed_curvatures'])))*history['radius'],max(
            float(np.max(abs(np.asarray(spec)-1))) for spec in r['current_gram_spectra']),min(r['both_orders_and_signs'])
    chosen=[max(ids,key=lambda j:actual(j)[0]),max(ids,key=lambda j:actual(j)[1]),min(ids,key=lambda j:actual(j)[2])]
    result=[]
    for kind,idx in zip(('curvature','gram','ball'),chosen):
        q=requests[idx]
        if kind=='curvature':tags=[q['curvature']]
        elif kind=='gram':
            ix=max(range(len(q['grams'])),key=lambda a:np.max(abs(np.asarray(observations[idx]['current_gram_spectra'][a])-1)))
            tags=[q['grams'][ix][0]]
        else:tags=list(dict.fromkeys([q['source'],q['target']]))
        result.append((kind,idx,q['side'],q['load'],tags))
    return result
