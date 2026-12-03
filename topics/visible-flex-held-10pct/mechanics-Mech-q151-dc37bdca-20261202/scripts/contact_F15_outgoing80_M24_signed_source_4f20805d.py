"""Recover the measured 80-degree K24/M24 equilibrium and its signed whole-surface readings."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_held_signed_terminal_4f20805d import stability


def terminal(q,folder):
    run,pack=archive(q,folder)
    with pack as z:
        summary=json.loads(member(z,run,q['summary_member']))
        detail=json.loads(member(z,run,q['detailed_member']))
        a=raw_arrays(z,run,q['endpoint']);x,d=a['x'],a['d'];meta=json.loads(a['metadata'].item())
        final=summary['final'];model=meta['model_contract']
        check(q['kind']=='K24-M24-terminal-80' and q['index']==16 and q['direction']=='increasing' and
              summary['stage']=='complete' and summary['schema']=='q151-held-fixed-radial-order-azimuthal-comparison-v1' and
              (summary['fixed_K'],summary['coarse_M'],summary['target_M'])==(24,20,24) and
              meta['rule']=='g5t512' and summary['parent']==meta['origin'] and
              summary['parent']['kind']=='K24-M20-terminal-80' and summary['parent']['x_sha256']==q['registered_parent_x_sha256'] and
              summary['parent']['direction']==q['direction'] and summary['parent']['index']==q['index'],
              'Different measured M24 field chronology')
        check(q['producer_sha256']==run['script_sha256']==summary['producer_sha256']==model['producer_sha256'] and
              run['outputs'][q['summary_member']]['sha256']==q['summary_sha256'] and
              detail['final']==summary['final']==meta['observed'] and summary['endpoint']==q['endpoint'] and
              run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256']==summary['detailed_sha256'] and
              run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256'],'Different signed M24 endpoint')
        check(x.shape==(3543,) and np.array_equal(d,np.zeros(2)) and
              raw(x)==q['x_sha256']==meta['x_sha256']==final['x_sha256'] and raw(d)==meta['d_sha256']==final['d_sha256'] and
              final['proper_pose'] and final['constraint_residual']<1.e-7 and final['projected_inf']<=2.e-5,
              'Original full-field stationarity or geometric pose differs')
        surface=summary['face_comparison_sampling']
        check(surface['old']==surface['fine']==[96,512] and surface['old_source']==summary['parent']['summary_sha256'] and
              summary['current_peak_locations']['x_sha256']==q['x_sha256'],'Different measured surface or contact locations')
        control=dict(K=model['K'],M=model['M'],theta_deg=model['theta_deg'],radial=model['contact_radial'],
                     angular=model['contact_angular'],penalty=model['penalty'],W_sha256=model['W_sha256'],A_sha256=model['A_sha256'])
        check(q['registered_control']==control and (model['K'],model['M'],model['theta_deg'],model['contact_radial'],
              model['contact_angular'],model['penalty'],model['source_rule'])==(24,24,80.,96,3072,256.,'g5t512'),
              'Different actual finger quadrature, penalty or shell space')
        prev=model['parent_contract']
        for order in (20,16,12):
            check((prev['K'],prev['M'],prev['theta_deg'],prev['contact_radial'],prev['contact_angular'],prev['penalty'])==
                  (24,order,80.,96,3072,256.),'Different retained angular control')
            if order!=12:prev=prev['parent_contract']
        for k in (24,20,16):
            prev=prev['parent_contract']
            check((prev['K'],prev['M'],prev['theta_deg'],prev['contact_radial'],prev['contact_angular'],prev['penalty'])==
                  (k,8,80.,96,3072,256.),'Different preceding radial chain')
        higher=prev['parent_contract'];fine=higher['parent_contract'];older=fine['parent_contract']
        check((higher['penalty'],fine['penalty'],older['original_phase_step_deg'])==(256.,128.,15) and
              older['theta_deg']==80. and older['rule']=='g5t512','Different signed penalty or original chart')
        original=older['original_source']
        head=summary['spectrum_head'];refined=summary.get('spectrum_refinement')
        check(head==detail['spectrum_head'] and head['dimension']==3537 and
              head['classification']==q['spectrum_classification'] and head['active_side_lowest']==q['lowest_active_side'] and
              head['tolerance']==q['spectrum_tolerance'],'Different measured complete spectrum')
        spectrum=detail['spectrum'];eigen=np.asarray(spectrum['sorted_eigenvalues'])
        check(eigen.shape==(3537,) and np.isfinite(eigen).all() and (np.diff(eigen)>=0.).all() and
              eigen[0]==head['active_side_lowest'] and all(spectrum[k]==v for k,v in head.items()),
              'Different full signed 3537-dimensional parent spectrum')
        data=summary['terminal_arrays'];refs=data['files']
        def read(key,shape):
            spec=refs[key]
            check(spec['path']=='reference_arrays/'+key+'.npz' and run['outputs'][spec['path']]['sha256']==spec['npz_sha256'],
                  'Different parent array member '+key)
            value=raw_arrays(z,run,spec['path'])['values']
            check(value.shape==shape and list(shape)==spec['shape'] and raw(value)==spec['raw_sha256'],'Different array '+key)
            return value
        frame={k:read(k,shape) for k,shape in [('A',(6,3543)),('shell_gradient',(3543,)),('contact_gradient',(3543,)),
                                               ('projected_total',(3537,))]}
        for key,width in [('W',3537),('H0',3543)]:
            starts=range(0,3543,128)
            names=[key+'_rows_'+str(i) for i in starts]
            check(set(names)=={k for k in refs if k.startswith(key+'_rows_')},'Incomplete signed matrix '+key)
            frame[key]=np.empty((3543,width))
            for i,name in zip(starts,names):frame[key][i:i+128]=read(name,(min(128,3543-i),width))
        check(data['x_sha256']==raw(x) and data['d_sha256']==raw(d) and raw(frame['A'])==model['A_sha256'] and
              raw(frame['W'])==data['W_sha256']==model['W_sha256'] and raw(frame['H0'])==data['H0_sha256'] and
              np.allclose(frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['projected_total'],rtol=2.e-8,atol=2.e-9),
              'Different signed natural metric, physical controls or total gradient')
    return dict(x=x,d=d,final=final,original_spectrum=head,refinement=refined,control=control,frame=frame,
                physics=dict(model=original['model'],geometry=original['physical_geometry'],parameters=original['parameters']),
                contract=model,face={k:v['fine'] for k,v in summary['face_adjacent'].items()},face_sampling=summary['face_sampling'],
                hand={k:v['fine'] for k,v in summary['hand_adjacent'].items()},saved_principal_extrema=detail['current_peak_coordinates'],
                saved_fingers=detail['current_hand']['fingers'])
