"""Load the genuinely corrected return-310 phase field and restore both natural borders without assembling them again."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_measured_finer_pad_field_4f20805d import load_field
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def read_parent(q,folder):
    file=BASE/q['producer_plan']
    check(digest(file)==q['producer_plan_sha256'],'Different M20 phase producer plan')
    phase_plan=json.loads(file.read_bytes())
    base,origin,root,prior,phys,base_x,base_d,frm,_,_=load_field(phase_plan,folder)
    run,pack=archive(q,folder)
    with pack as z:
        def read(key):return json.loads(member(z,run,key))
        for key,value in q['members'].items():
            check(run['outputs'][key]['sha256']==value,'Different registered phase member '+key)
        rep=read('phase_work_summary.json');t=read('field/terminal.json')
        ptr=read('field/progress.json');sf=read('same_field.json');sp=read('field/spectrum.json')
        fr=read('phase_frame.json');ep=raw_arrays(z,run,q['endpoint']);x,d=ep['x'],ep['d']
        meta=json.loads(ep['metadata'].item());c=meta['model_contract'];end=t['final']
        check(phase_plan['anchor']==origin==rep['parent']==ptr['origin']==meta['origin']==t['origin']==sf['origin']
              and sf['original']==base['final'] and sf['augmented']==t['initial'] and raw(base_x)==origin['x_sha256']
              and rep['producer']==q['producer_sha256']==run['script_sha256'] and rep['plan']==q['producer_plan_sha256']
              and run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==rep['plan'] and
              c==ptr['model_contract']==sf['model'] and c['parent_contract']==prior and c['parent_endpoint']==origin['endpoint_sha256']
              and c['geometry']==root['geometry']==run['source_fields_sha256'] and
              (c['theta_deg'],c['end'],c['gap'],c['contact_radial'],c['contact_angular'],c['penalty'])==(310.,'sync','fixed',96,3072,256.)
              and (q['index'],q['theta_deg'],q['direction'])==(82,310.,'decreasing'),'Different physical fixture, material or history')
        check(rep['stage']==t['stage']=='complete' and q['endpoint']=='field/'+t['endpoint']=='field/'+ptr['file'] and
              q['endpoint_sha256']==ptr['state_sha256']==t['endpoint_sha256']==run['outputs'][q['endpoint']]['sha256'] and
              rep['terminal_sha256']==run['outputs']['field/terminal.json']['sha256'] and rep['initial_sha256']==run['outputs']['same_field.json']['sha256']
              and rep['frame_sha256']==c['frame_sha256']==run['outputs']['phase_frame.json']['sha256'] and
              ptr['observed']==meta['observed']==end==rep['final'] and end['proper_pose'] and end['constraint_residual']<1e-7
              and end['projected_inf']<=2e-5 and meta['rule']==ptr['rule']==end['source_rule']=='g5t512'
              and raw(x)==q['x_sha256']==end['x_sha256']==meta['x_sha256'] and x.shape==(2979,) and
              raw(d)==q['d_sha256']==end['d_sha256']==raw(base_d) and np.array_equal(d,np.zeros(2)),'Different true M20 source equilibrium')
        spec=sp['spectrum']
        check(sp['owner']==[raw(x),raw(d),t['operator']] and t['operator']==end['operator_identity']
              and t['spectrum_sha256']==run['outputs']['field/spectrum.json']['sha256'] and
              t['spectrum_head']==rep['spectrum_head']=={k:spec[k] for k in t['spectrum_head']} and
              len(spec['sorted_eigenvalues'])==spec['dimension']==2972 and spec['classification']=='resolved_positive'
              and spec['active_side_lowest']==spec['sorted_eigenvalues'][0]>spec['tolerance'] and
              all(t['source_axes'][k]['stationary'] for k in ('g3t512','g5t256')) and t['face']['grid']==[96,512],
              'Different actual spectrum, source residual or measured peak grid')
        def arr(ref,shape,prefix=''):
            key=prefix+ref['path'];v=raw_arrays(z,run,key)['values']
            check(run['outputs'][key]['sha256']==ref['npz_sha256'] and raw(v)==ref['raw_sha256'] and
                  v.shape==shape==tuple(ref['shape']),'Different physical reference or derivative '+key)
            return v
        border=arr(fr['arrays']['phase_reference_border'],(2979,12))
        modes=arr(fr['arrays']['phase_allowed_columns'],(2979,12))
        fields={name:arr(t['gradient_arrays'][name],shape,'field/') for name,shape in (
            ('shell_gradient',(2979,)),('contact_gradient',(2979,)),('contact_travel_gradient',(2,)),('fixed_gap_travel',(2,)),('projected_total',(2972,)))}
    check((fr['owner']['A'],fr['owner']['W'],fr['owner']['H0'])==(raw(frm['A']),raw(frm['W']),raw(frm['H0'])) and
          fr['owner']['original_endpoint']==origin['endpoint_sha256'] and fr['owner']['producer']==rep['producer'] and
          fr['owner']['material_geometry']==root['geometry'] and fr['owner']['plan']==rep['plan'],'Different original physical frame')
    H=np.empty((2979,2979));H[:2967,:2967]=frm['H0'];H[:,2967:]=border;H[2967:,:2967]=border[:2967].T
    W=np.zeros((2979,2972));W[:2967,:2960]=frm['W'];W[:,2960:]=modes
    check(raw(H)==c['H0']==fr['H0'] and raw(W)==c['W']==fr['W'] and c['A']==fr['A'] and
          np.allclose(W.T@(fields['shell_gradient']+fields['contact_gradient']),fields['projected_total'],rtol=2e-7,atol=2e-8)
          and np.array_equal(fields['fixed_gap_travel'],d),'Different restored allowed directions or complete source force')
    return dict(physical=phys,root=root,x=x,d=d,H=H,W=W,A0=frm['A'],phase_frame=fr,source_contract=c,terminal=t,fields=fields)
