"""Read a measured K12 fixed-finger synchronous equilibrium, all seven original controls and its complete tangent data."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_source_path_signed_terminal_4f20805d import stability

def measured_parent(q,folder):
    run,packed=archive(q,folder)
    name=q['branch'];prefix='branches/'+name+'/';i={'out310':62,'return310':82}[name]
    with packed as z:
        sm=json.loads(member(z,run,'fixed_sync_history_summary.json'))
        b=json.loads(member(z,run,prefix+'branch_summary.json'));detail=json.loads(member(z,run,prefix+'branch_details.json'))
        prog=json.loads(member(z,run,prefix+'progress.json'));whole=json.loads(member(z,run,prefix+'spectrum.json'))
        state=raw_arrays(z,run,q['endpoint']);x,d=state['x'],state['d'];meta=json.loads(state['metadata'].item())
        f=b['final'];c=meta['model_contract'];last=b['last_field'];fr=sm['frame'];bh=sm['branches'][name]
        check(q['kind']=='measured-synchronous-K12-source' and q['h_mm']==.8 and q['index']==i and
              q['theta_deg']==310. and q['direction']==('increasing' if name=='out310' else 'decreasing') and
              q['producer_sha256']==run['script_sha256']==sm['producer_sha256']==b['producer_sha256']==c['producer_sha256']
              and q['summary_sha256']==run['outputs']['fixed_sync_history_summary.json']['sha256'] and
              sm['stage']==b['stage']=='complete' and bh['stage']=='complete' and
              bh['summary_sha256']==q['branch_summary_sha256']==run['outputs'][prefix+'branch_summary.json']['sha256']
              and bh['detailed_sha256']==b['detailed_sha256']==run['outputs'][prefix+'branch_details.json']['sha256'],
              'Different two-control equilibrium or historical branch')
        check(meta['origin']==prog['origin']==b['origin']==sm['histories'][name]['origin'] and b['origin']['index']==i
              and b['origin']['x_sha256']==q['native_x_sha256'] and prog['model_contract']==c
              and prog['observed']==meta['observed']==detail['final']==f and prog['rule']==meta['rule']=='g5t512'
              and c['source']==sm['original'] and (c['K'],c['M'],c['h_mm'],c['gap'],c['end'],c['contact'])==
              (12,8,.8,'fixed','sync',[48,1536,128.,1.])
              and raw(x)==f['x_sha256']==q['x_sha256'] and raw(d)==f['d_sha256']==q['d_sha256']
              and x.shape==(627,) and d.shape==(2,) and np.array_equal(d,np.zeros(2))
              and q['endpoint']==prefix+last['file'] and q['endpoint_sha256']==last['state_sha256']==run['outputs'][q['endpoint']]['sha256']
              and f['proper_pose'] and f['constraint_residual']<1.e-7 and f['projected_inf']<=2.e-5,'Different actual fixed-gap field')
        spec=whole['spectrum'];head=b['spectrum_head'];v=np.asarray(spec['sorted_eigenvalues'])
        check(b['spectrum_sha256']==q['spectrum_sha256']==run['outputs'][prefix+'spectrum.json']['sha256'] and
              head==q['declared_spectrum'] and all(spec[k]==val for k,val in head.items()) and head['dimension']==620
              and v.shape==(620,) and np.isfinite(v).all() and (np.diff(v)>=0).all() and v[0]==head['active_side_lowest']
              and whole['owner']==dict(x_sha256=raw(x),d_sha256=raw(d),contract_id=b['contract_id'],
                operator=f['operator_identity'],producer_sha256=run['script_sha256'],rule='g5t512'),'Different complete spectrum')
        label=stability(head,b.get('same_field_switch_refinement'))
        check(label==q['effective_classification'] and (fr['shell_allowed'],fr['free_fingers'],fr['complete_allowed'])==(620,0,620),
              'Different allowed shell coordinates or actual stability role')
        def extract(item,dims,base):
            member_name=base+item['path'];v=raw_arrays(z,run,member_name)['values']
            check(list(dims)==item['shape'] and v.shape==dims and raw(v)==item['raw_sha256']
                  and run['outputs'][member_name]['sha256']==item['npz_sha256'],'Wrong physical array '+member_name)
            return v
        frame={k:extract(sm['reference_arrays'][k],shape,'') for k,shape in [('A',(7,627)),('W',(627,620)),('H0',(627,627))]}
        check(all(raw(value)==c[key+'_sha256']==fr[key+'_sha256'] for key,value in frame.items()),'Different signed synchronous chart')
        t=b['terminal_arrays'];check(t['x_sha256']==raw(x) and t['d_sha256']==raw(d),'Another signed gradient owner')
        for key,size in [('shell_gradient',627),('contact_gradient',627),('contact_travel_gradient',2),('projected_total',620)]:
            frame[key]=extract(t['files'][key],(size,),prefix)
        frame['fixed_gap_travel']=d.copy()
        check(np.allclose(frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['projected_total'],rtol=2.e-7,atol=2.e-9)
              and np.allclose(-frame['contact_travel_gradient'],f['finger_N'],rtol=2.e-7,atol=2.e-8),
              'Wrong constrained derivative or fixed-finger reaction')
    r,pack=archive(c['source'],folder)
    with pack as z:cycle=json.loads(member(z,r,'cycle.json'))
    row=cycle['states'][i]
    check(cycle['model_source_sha256']==c['model'] and r['source_fields_sha256']==c['geometry'] and row['direction']==q['direction']
          and row['theta_deg']==310. and cycle['parameters']['h']==.8 and cycle['parameters']['end']=='sync','Wrong original history')
    return dict(x=x,d=d,final=f,contract=c,frame=frame,parameters=cycle['parameters'],spectrum=head,
                stability_role='resolved_positive_parent' if label.startswith('resolved_positive') else 'stationary_seed_with_classification',
                effective_classification=label,surface=b['surface'],surface_axes=b['face_sampling'],peak_coordinates=b['peak_coordinates'],
                hand=b['hand'],original_source=c['source'])
