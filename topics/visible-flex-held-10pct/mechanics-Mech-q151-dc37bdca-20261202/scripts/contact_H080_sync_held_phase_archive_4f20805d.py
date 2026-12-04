"""Load six native synchronous histories and the distinct source equilibrium that generated the 45-degree releases."""
import json
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def actual_fields(plan,folder):
    path=BASE/plan['original_selection']
    check(digest(path)==plan['selection_sha256'],'Different original measured six controls')
    fixture='h080-compliant-sync'
    sel=json.loads(path.read_bytes())['cases'][fixture]
    native=sel['native_source'];rr,pack=archive(native,folder/'native')
    with pack as z:
        cycle=json.loads(member(z,rr,'cycle.json'));arr=raw_arrays(z,rr,'states.npz')
        check(rr['outputs']['cycle.json']['sha256']==sel['actual_cycle_sha256'] and
              rr['outputs']['states.npz']['sha256']==sel['actual_npz_sha256'] and cycle==json.loads(arr['metadata'].item()) and
              arr['x'].shape==(145,627) and arr['d'].shape==(145,2),'Different original synchronous shell cycle')
    p=cycle['parameters'];check((p['h'],p['gap'],p['end'],p['K'],p['M'],p['nr'],p['nt'],p['contact_radial'],
              p['contact_angular'],p['penalty'],p['radius'],p['finger_stiffness'],p['gtol'])==
              (.8,'compliant','sync',12,8,16,128,48,1536,128.,10.,1.,2.e-5),'Different finger, pose or shell model')
    reg=plan['source_result'];run,pack=archive(reg,folder/'previous-source')
    parents={fixture:dict(parameters=p,model=cycle['model_source_sha256'],geometry=rr['source_fields_sha256'],archive=native)}
    fields={}
    with pack as z:
        def item(key):return json.loads(member(z,run,key))
        def values(prefix,ref):
            name=prefix+ref['path'];v=raw_arrays(z,run,name)['values']
            check(raw(v)==ref['raw_sha256'] and list(v.shape)==ref['shape'] and
                  run['outputs'][name]['sha256']==ref['npz_sha256'],'Different registered numerical array '+name)
            return v
        s=item('compliant_sync_release_summary.json');d='branches/release45/'
        t=item(d+'branch_summary.json');ptr=item(d+'progress.json');spec=item(d+'spectrum.json')
        check(s['original']==native and s['stage']=='complete' and
              run['outputs']['compliant_sync_release_summary.json']['sha256']==reg['summary_sha256'] and
              run['script_sha256']==s['producer_sha256']==plan['prior_driver_sha256'] and
              run['outputs'][d+'branch_summary.json']['sha256']==s['branches']['release45']['summary_sha256']==reg['branch_sha256'] and
              run['outputs'][d+'progress.json']['sha256']==reg['pointer_sha256'] and
              s['plan_sha256']==reg['prior_plan_sha256'],'Different original held correction and release archive')
        c=ptr['model_contract'];frame=s['frame'];banks={k:values('',v) for k,v in s['reference_arrays'].items()}
        check(c['source']==native and c['model']==parents[fixture]['model'] and c['geometry']==parents[fixture]['geometry']==run['source_fields_sha256'] and
              (c['K'],c['M'],c['h_mm'],c['gap'],c['end'],c['contact'])==(12,8,.8,'compliant','sync',[48,1536,128.,1.]) and
              all(raw(v)==c[k+'_sha256']==frame[k+'_sha256'] for k,v in banks.items()) and
              all(banks[k].shape==n for k,n in [('A',(7,627)),('W',(627,620)),('H0',(627,627)),('W_polar',(627,621))]),
              'Different original natural matrix or actual polar controls')
        F=dict(H0=banks['H0'],A_sync=banks['A'],W_sync=banks['W'],A_free=banks['A'][:6],W_free=banks['W_polar'])
        parents_by_index={int(h['origin']['index']):(name,h) for name,h in s['histories'].items()}
        check(set(parents_by_index)=={9,18,54,86,126} and sel['first_targeted_read_indices']==[9,18,54,86,94,126],
              'Missing registered historical source')
        for o in sel['selected']:
            i=o['index'];row=cycle['states'][i];x=arr['x'][i];travel=arr['d'][i]
            check(row['index']==i and o['direction']==row['direction'] and arr['theta_deg'][i]==row['theta_deg']==o['theta_deg'] and
                  raw(x)==o['x_sha256'] and raw(travel)==o['d_sha256'] and np.array_equal(travel,o['finger_travel_mm']),
                  'Different native shell or actuator coordinates')
            g=None;ob=None;anch=dict(native_record=native['receipt_sha256'],native_x=raw(x),native_d=raw(travel))
            if i in parents_by_index:
                name,old=parents_by_index[i];ref=old['signed_source_fields'];base=ref['directory']+'/'
                xv,dv,g=(values(base,ref['files'][k]) for k in ('x','d','shell_gradient'))
                ob=old['same_original_field_on_G5']
                check(np.array_equal(x,xv) and np.array_equal(travel,dv) and raw(x)==old['origin']['x_sha256']==ob['x_sha256']
                      and ob['d_sha256']==raw(travel) and ob['source_rule']=='g5t512' and g.shape==(627,)
                      and ref['shell_fields']['shell_J']==ob['shell_J'] and abs(ref['shell_energy_Nmm']-1000.*ob['shell_J'])<2e-10,
                      'Retained G5 derivative belongs to a different state')
                anch.update(previous_source=name,material_gradient=raw(g))
            else:check(i==94,'The only missing original G5 field is the lower pole moment at return 250 degrees')
            fields['native-'+str(i)]=dict(fixture=fixture,x=x,d=travel,shell_gradient=g,
                    shell_J=None if ob is None else ob['shell_J'],observed=ob,origin=o,prior_face=None,
                    native=row,source_anchor=anch,original_status='first native cycle held field')
        last=t['last_field'];fn=d+last['file'];ep=raw_arrays(z,run,fn);md=json.loads(ep['metadata'].item())
        x,travel=ep['x'],ep['d'];ob=t['final'];orig=t['origin']
        check(t['stage']=='complete' and orig['index']==9 and orig['x_sha256']==sel['selected'][0]['x_sha256'] and
              last['state_sha256']==ptr['state_sha256']==run['outputs'][fn]['sha256']==reg['endpoint_sha256'] and
              md['origin']==ptr['origin']==orig and md['model_contract']==c and md['rule']==ptr['rule']=='g5t512' and
              md['observed']==ptr['observed']==ob and raw(x)==last['x_sha256']==ob['x_sha256']==reg['x_sha256'] and
              raw(travel)==last['d_sha256']==ob['d_sha256']==reg['d_sha256'] and raw(x)!=orig['x_sha256'] and
              np.array_equal(travel,ob['finger_travel_mm']) and ob['proper_pose'] and ob['projected_inf']<p['gtol'] and
              ob['constraint_residual']<1e-7,'Different actual equilibrium before the two 45-degree releases')
        vals={k:values(d,ref) for k,ref in t['terminal_arrays']['files'].items()}
        g=vals['shell_gradient'];mg=vals['contact_gradient'];dg=vals['contact_travel_gradient'];sg=vals['spring_gradient']
        r=np.r_[banks['W'].T@(g+mg),dg+sg]
        check(np.array_equal(sg,p['finger_stiffness']*travel) and np.allclose(r,vals['projected_total'],atol=2e-8,rtol=2e-7) and
              abs(max(abs(r))-ob['projected_inf'])<2e-8 and t['terminal_arrays']['x_sha256']==raw(x) and t['terminal_arrays']['d_sha256']==raw(travel) and
              spec['owner']['x_sha256']==raw(x) and spec['owner']['d_sha256']==raw(travel) and spec['owner']['operator']==ob['operator_identity'] and
              spec['owner']['contract_id']==t['contract_id'] and spec['spectrum']['dimension']==t['spectrum_head']['dimension']==622 and
              run['outputs'][d+'spectrum.json']['sha256']==t['spectrum_sha256']==reg['spectrum_sha256'],'Different actual 622-coordinate held endpoint')
        origin=dict(index=9,theta_deg=45.,direction='increasing',x_sha256=raw(x),d_sha256=raw(travel),
                    held_source_parent=orig['x_sha256'],prior_held_endpoint=last['state_sha256'])
        fields['source-45']=dict(fixture=fixture,x=x,d=travel,shell_gradient=g,shell_J=ob['shell_J'],observed=ob,origin=origin,
                    native=None,source_anchor=dict(endpoint=last['state_sha256'],material_gradient=raw(g),spectrum=t['spectrum_sha256']),
                    original_status='actual corrected held parent before both archived releases',
                    prior_face=dict(grid=[48,512],envelope=t['surface'],coordinates=t['peak_coordinates'],**t['face_sampling']))
    return parents,fields,F
