"""Restore the two moving fingers and complete signed K12 shell coordinates on the 270-degree G5 source field."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def measured_parent(q,folder):
    run,pack=archive(q,folder)
    with pack as z:
        small=json.loads(member(z,run,q['summary_member']))
        detail=json.loads(member(z,run,q['detailed_member']))
        spectrum=json.loads(member(z,run,q['spectrum_member']))['spectrum']
        actual=raw_arrays(z,run,q['endpoint']);x,d=actual['x'],actual['d']
        meta=json.loads(actual['metadata'].item());contract=meta['model_contract'];final=small['final']
        check(q['kind']=='H080-compliant-source-K12' and q['theta_deg']==270 and q['index']==54 and
              meta['origin']['index']==54 and meta['origin']['theta_deg']==270 and
              meta['origin']['x_sha256']==q['registered_native_x_sha256'] and
              run['script_sha256']==q['worker_sha256']==small['producer_sha256']==contract['producer_sha256'],
              'Different measured compliant producer or selected history')
        check(small['stage']=='complete' and run['outputs'][q['summary_member']]['sha256']==q['summary_sha256'] and
              run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256']==small['detailed_sha256'] and
              run['outputs'][q['spectrum_member']]['sha256']==q['spectrum_sha256']==small['spectrum_sha256'] and
              run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256']==small['terminal']['state_sha256'] and
              q['endpoint']==small['terminal']['file'] and detail['final']==final==meta['observed'] and meta['rule']=='g5t512',
              'Different source field, spectrum or completed member')
        check((contract['K'],contract['M'],contract['h_mm'],contract['end'],contract['gap'],contract['contact'])==
              (12,8,.8,'free','compliant',[48,1536,128.,1.]) and x.shape==(627,) and d.shape==(2,) and
              np.array_equal(d,final['finger_travel_mm']) and min(d)>0 and raw(x)==q['x_sha256']==final['x_sha256']
              and raw(d)==q['d_sha256']==final['d_sha256'] and final['projected_inf']<=2.e-5
              and final['proper_pose'] and final['constraint_residual']<1.e-7,'Wrong field or finger load')
        head=small['spectrum_head']
        check(head==q['declared_source_spectrum'] and all(spectrum[k]==v for k,v in head.items()) and
              head['dimension']==623 and head['classification']=='resolved_positive' and head['active_side_lowest']>head['tolerance'],
              'Different true 623-dimensional parent spectrum')
        fr=small['frame'];check(fr==q['physical_frame'] and (fr['shell_allowed'],fr['independent_finger_coordinates'])==(621,2),
              'Wrong complete shell plus spring tangent')
        refs=small['reference_arrays'];terminal=small['terminal_arrays']
        check(terminal['x_sha256']==raw(x) and terminal['d_sha256']==raw(d),'Derivatives belong to a different state')
        def read(spec,shape):
            value=raw_arrays(z,run,spec['path'])['values']
            check(run['outputs'][spec['path']]['sha256']==spec['npz_sha256'] and raw(value)==spec['raw_sha256']
                  and list(shape)==spec['shape'] and value.shape==shape,'Different signed array '+spec['path'])
            return value
        frame={k:read(refs[k],shape) for k,shape in [('A',(6,627)),('W',(627,621)),('H0',(627,627))]}
        frame.update({k:read(terminal['files'][k],shape) for k,shape in [('shell_gradient',(627,)),('contact_gradient',(627,)),
                      ('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(623,))]})
        check(all(raw(frame[k])==fr[k+'_sha256']==contract[k+'_sha256'] for k in ('A','W','H0'))
              and np.array_equal(frame['spring_gradient'],d) and
              np.allclose(np.r_[frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),
                                frame['contact_travel_gradient']+d],frame['projected_total'],rtol=2.e-8,atol=2.e-9),
              'Signed reference chart or spring directions differ')
    native,pack=archive(contract['source'],folder)
    with pack as z:cycle=json.loads(member(z,native,'cycle.json'))
    check(cycle['model_source_sha256']==contract['model'] and native['source_fields_sha256']==contract['geometry']
          and cycle['states'][54]['theta_deg']==270,'The original native model does not match the measured source formulation')
    return dict(x=x,d=d,final=final,frame=frame,contract=contract,parameters=cycle['parameters'],spectrum=head,
                surface=small['fine_peaks'],surface_axes=small['fine_peak_axes'],peak_coordinates=small['current_peak_coordinates'],
                hand=small['indentation_and_shape'],original_source=contract['source'])
