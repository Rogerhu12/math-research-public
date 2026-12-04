"""Join the actual two-finger force, controlling surface and minimum-amplitude fields of the still-unread fixtures."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,raw_arrays,member


def actual_native(plan,folder):
    path=BASE/plan['measured_selection'];check(digest(path)==plan['selection_sha256'],'Different registered physical extrema')
    selected=json.loads(path.read_bytes())['cases']
    parents={};states={}
    for key,items in plan['fixtures'].items():
        q=selected[key]
        check(sorted(items['indices'])==q['first_targeted_read_indices'] and items['primary_index'] in items['indices']
              and q['actual_loaded_fields_read']==145,'Different measured first source fields')
        reg=q['native_source'];r,pack=archive(reg,folder)
        with pack as z:
            a=raw_arrays(z,r,'states.npz');cycle=json.loads(member(z,r,'cycle.json'))
            check(a['x'].shape==(145,627) and a['d'].shape==(145,2) and cycle==json.loads(a['metadata'].item())
                  and r['outputs']['states.npz']['sha256']==q['actual_npz_sha256']
                  and r['outputs']['cycle.json']['sha256']==q['actual_cycle_sha256'],'Different complete original first turn')
        h,g,e=key.split('-')
        p=cycle['parameters'];check((p['h'],p['gap'],p['end'],p['nr'],p['nt'],p['K'],p['M'])==
                                   (plan['thickness_mm'],g,e,16,128,12,8),'Different original shell or controls')
        check((p['radius'],p['contact_radial'],p['contact_angular'],p['penalty'],p['finger_stiffness'],p['gtol'])==
              (10.,48,1536,128.,1.,2.e-5),'Different native contact or convergence rule')
        chosen={o['index']:o for o in q['selected'] if o['first_targeted_read']}
        for i in items['indices']:
            o=chosen[i];row=cycle['states'][i];x=a['x'][i];d=a['d'][i];name=key+'-'+str(i)
            check(raw(x)==o['x_sha256'] and raw(d)==o['d_sha256'] and np.array_equal(d,o['finger_travel_mm'])
                  and (g=='compliant' or np.array_equal(d,np.zeros(2))) and a['theta_deg'][i]==row['theta_deg']==o['theta_deg']
                  and row['direction']==o['direction'] and row['index']==i,'Different actual source field '+name)
            states[name]=dict(x=x.copy(),d=d.copy(),origin=o,fixture=key,original=row)
        parents[key]=dict(parameters=p,model=cycle['model_source_sha256'],geometry=r['source_fields_sha256'],registration=reg)
    refpath=BASE/plan['reference_registration'];check(digest(refpath)==plan['reference_registration_sha256'],
                                                      'Different retained natural-frame donor registration')
    donor=json.loads(refpath.read_bytes())['anchor'];dr,pack=archive(donor,folder)
    with pack as z:
        ep=raw_arrays(z,dr,donor['endpoint']);owner=json.loads(ep['metadata'].item())['model_contract']
        check(dr['outputs'][donor['endpoint']]['sha256']==donor['endpoint_sha256'] and
              (owner['h_mm'],owner['K'],owner['M'])==(plan['thickness_mm'],12,8) and
              raw(ep['x'])==donor['x_sha256'] and raw(ep['d'])==donor['d_sha256'],'Wrong reference donor field')
        frame={k:raw_arrays(z,dr,'reference_arrays/'+k+'.npz')['values'] for k in ('A','W','H0')}
        check(all(raw(v)==donor['physical_frame'][k+'_sha256']==owner[k+'_sha256'] for k,v in frame.items()) and frame['A'].shape==(6,627)
              and frame['W'].shape==(627,621) and frame['H0'].shape==(627,627)
              and all(f['geometry']==dr['source_fields_sha256']==owner['geometry'] and f['model']==owner['model'] for f in parents.values()),'Wrong natural matrix donor')
    return parents,states,frame
