"""Join the H060 fixed 300 degree mechanical endpoint to the matching archived material samples."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def checked_array(z,r,ref,prefix=''):
    name=prefix+ref['path']
    check(r['outputs'][name]['sha256']==ref['npz_sha256'],'Changed array member '+name)
    a=raw_arrays(z,r,name)['values']
    check(raw(a)==ref['raw_sha256'] and list(a.shape)==ref['shape'] and
          ('dtype' not in ref or a.dtype.str==ref['dtype']),'Changed physical array '+name)
    return a


def parent(q,folder):
    reg=q['parent'];r,archive=branch_archive(reg,folder/'field')
    prefix='fields/h060-fixed-sync-60/'
    with archive as z:
        for name,h in reg['members'].items():
            check(r['outputs'][name]['sha256']==h,'Changed measured field member '+name)
        def document(name):return json.loads(member(z,r,name))
        frame=document('frame.json');summary=document('phase_work_summary.json')['fields']['h060-fixed-sync-60']
        progress=document(prefix+'progress.json');term=document(prefix+'terminal.json');spectrum=document(prefix+'spectrum.json')
        op=progress['model_contract'];final=term['final']
        xfile=raw_arrays(z,r,prefix+term['endpoint']);x,d=xfile['x'],xfile['d'];meta=json.loads(xfile['metadata'].item())
        check(r['script_sha256']==reg['producer_sha256'] and op['producer']==reg['producer_sha256'] and
              op['frame_sha256']==reg['members']['frame.json'] and op['grid']==meta['rule']==progress['rule']=='g5t512' and
              op==meta['model_contract'] and term['origin']==progress['origin']==meta['origin'] and
              term['stage']==summary['stage']=='complete' and term['origin']['direction']=='increasing' and
              (op['fixture'],op['index'],op['theta_deg'],op['gap'],op['end'],op['contact'])==
              ('h060-fixed-sync',60,300.,'fixed','sync',[48,1536,128.,1.]) and
              summary['terminal_sha256']==reg['members'][prefix+'terminal.json'] and
              reg['members'][prefix+term['endpoint']]==term['endpoint_sha256']==progress['state_sha256'] and
              term['endpoint']==progress['file'] and x.shape==(639,) and d.shape==(2,) and not np.any(d) and
              raw(x)==reg['x_sha256']==final['x_sha256']==meta['x_sha256'] and
              raw(d)==reg['d_sha256']==final['d_sha256']==meta['d_sha256'] and
              final==meta['observed']==progress['observed'] and final['projected_inf']<=2e-5 and
              final['proper_pose'] and final['constraint_residual']<1e-7,'Changed fixed synchronous source identity')
        spec=spectrum['spectrum']
        check(term['spectrum_sha256']==reg['members'][prefix+'spectrum.json'] and
              spectrum['owner']==[raw(x),raw(d),term['operator']] and term['operator']==final['operator_identity'] and
              spec['classification']==term['spectrum_head']['classification']=='resolved_positive' and
              len(spec['sorted_eigenvalues'])==spec['dimension']==term['full_allowed']==632 and
              spec['sorted_eigenvalues'][0]==term['spectrum_head']['active_side_lowest'] and
              term['face']['grid']==[48,512],'Changed source spectrum or surface samples')
        F={k:checked_array(z,r,frame['arrays'][k]) for k in ('A_sync','W_sync','H0')}
        g={k:checked_array(z,r,v,prefix) for k,v in term['gradient_arrays'].items()}
        A,W,H=F['A_sync'],F['W_sync'],F['H0']
        check(A.shape==(7,639) and W.shape==(639,632) and H.shape==(639,639) and
              raw(A)==op['A'] and raw(W)==op['W'] and frame['normalized_phase_source']['passed'] and
              set(g)=={'contact_gradient','shell_gradient','projected_total','fixed_gap_travel','contact_travel_gradient'} and
              np.array_equal(g['fixed_gap_travel'],d) and
              np.allclose(W.T@(g['shell_gradient']+g['contact_gradient']),g['projected_total'],atol=2e-9,rtol=2e-8),
              'Different source reference, seven controls, or physical/allowed forces')
    donor=q['native_capture'];dr,dz=branch_archive(donor,folder/'geometry')
    with dz as z:
        key='captured_native/capture.json'
        check(dr['outputs'][key]['sha256']==donor['capture_sha256'],'Changed material sample manifest')
        cap=json.loads(member(z,dr,key));o=cap['owner'];orig=frame['owner']
        check(o['source_geometry']==orig['geometry']==dr['source_fields_sha256']==r['source_fields_sha256'] and
              o['coordinates']==orig['old_grid'] and len(o['coordinates'])==5 and
              len(orig['new_chart'])==12 and all(o['phase']['native_coefficients'][k]==v for k,v in orig['new_chart'].items()) and
              len(cap['arrays'])==84,'Different physical material grid or direct phase coefficients')
        values={k:checked_array(z,dr,ref) for k,ref in cap['arrays'].items()}
    return dict(native=cap,arrays=values,frame=F,gradients=g,term=term,contract=op,x=x,d=d,
                geometry=r['source_fields_sha256'],material_source=donor['capture_sha256'])
def sample_check(p,shell,reg):
    """Replay signed upper constraints and normalized six-jet columns at paired native locations."""
    from q151_ritz import D
    g=shell.grid;F=p['frame']
    upper,lower=[shell.frame(((g.d<=.1*D)&(g.side==side))[:,None]) for side in (1,-1)]
    a=np.vstack((upper,lower[-1]))
    relative=np.linalg.norm(a-F['A_sync'],axis=1)/np.linalg.norm(a,axis=1)
    aw=float(np.max(abs((a/np.linalg.norm(a,axis=1)[:,None])@F['W_sync'])))
    check(max(relative)<2e-10 and aw<1e-7,'Different physical control rows')
    out=dict(parent=reg['zip_sha256'],native_capture=p['material_source'],
             native_array_count=len(p['arrays']),shell_size=shell.size,allowed=F['W_sync'].shape[1],
             native_coordinate_hashes={k:raw(getattr(g,k)) for k in ('q','u','side','w','y0')},
             x=raw(p['x']),d=raw(p['d']),seven_row_relative=relative.tolist(),seven_rows_times_W_inf=aw,
             independent_native_jet_samples=[])
    for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            rows=np.flatnonzero(mask&(g.side==side))[[1,-2]]
            angles=np.array([3,39,64,94,123])
            sample=shell.sample(chart,g.q[rows],g.u[angles],side)
            errors=[]
            for j,v in enumerate(sample.basis.extra):
                original=shell.basis.extra[j][:,rows][:,:,angles]
                errors.append(float(np.linalg.norm(v-original)/max(1e-30,np.linalg.norm(original))))
            out['independent_native_jet_samples'].append(dict(chart=chart,side=side,q=g.q[rows].tolist(),
                indices_u=angles.tolist(),normalized_27_relative_L2=errors))
    return out
