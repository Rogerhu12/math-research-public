"""Recover the actual M28 pressure field and independently authenticate the M28 phase border."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_H060_80_two_radii_source_terminal_4f20805d import read
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def phase_border(q,folder,geometry):
    run,pack=branch_archive(q,folder)
    with pack as archive:
        record=json.loads(member(archive,run,'phase_frame.json'))
        owner=record['owner'];spec=record['arrays']['phase_reference_border']
        check(run['case']==q['case'] and run['source_fields_sha256']==owner['material_geometry']==geometry
              and run['outputs']['phase_frame.json']['sha256']==q['phase_frame_sha256']
              and owner['producer']==run['script_sha256'] and spec['shape']==[4131,12],
              'Different K24/M28 phase reference')
        columns=raw_arrays(archive,run,spec['path'])['values']
        check(raw(columns)==spec['raw_sha256'] and spec['npz_sha256']==run['outputs'][spec['path']]['sha256'],
              'Different twelve natural actions')
        return owner,columns


def physical_parent(q,folder,replay_dir):
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    def signed(path,sha):
        f=BASE/path;check(digest(f)==sha,'Different original experiment '+path)
        return json.loads(f.read_bytes())
    run,pack=branch_archive(q,folder)
    with pack as z:saved=read(run,z,q)
    task=signed(q['producer_plan'],q['producer_plan_sha256'])['actual']
    earlier=signed(task['original_plan'],task['original_plan_sha256'])
    declared=signed(earlier['parent'],earlier['parent_sha256'])
    ap=signed(earlier['angular_plan'],earlier['angular_plan_sha256'])
    pp=signed(ap['pressure_plan'],ap['pressure_plan_sha256'])
    reg=pp['anchor'];c=saved['contract'];stage=saved['stage']
    check(c['origin']==stage['owner']['parent']==declared and stage['patches']==earlier['patches'] and
          reg['index']==16 and reg['theta_deg']==80 and reg['direction']=='increasing',
          'Different pressure supports or fixture')
    native,_,_,ident=native_archive(pp['original'],folder)
    orig=endpoint(reg,native,ident,folder);fr=orig['frame']
    root=c['parent']
    while 'previous' in root:root=root['previous']
    W0=fr['W'];B,C=saved['old_local_L'],saved['old_local_C']
    check(fr['H0'].shape==(4119,4119) and W0.shape==(4119,4113) and raw(orig['x'])==root['parent_x'] and
          raw(W0)==root['old_W_sha256'] and raw(B[:36,:36])==root['local_W_sha256'] and
          raw(C[:,:36])==root['local_coupling_sha256'] and stage['patches'][:2]==root['local_basis'],
          'Different 80-degree bulk frame or first pressure pair')
    A=np.column_stack((fr['A'],np.zeros((6,72))))
    W=np.zeros((4191,4185));W[:4119,:4113]=W0
    W[:4119,4113:4149]=-W0@np.ascontiguousarray(C[:,:36]);W[:4119,4149:]=-W0@C[:,36:];W[4119:,4113:]=B
    check(raw(A)==c['A_sha256'],'Different original six pose rows')
    fields=saved['fields'];ag=saved['axes']['g5t2048']
    forces=[fields['shell_gradient']+fields['contact_gradient'],ag['shell_gradient']+fields['contact_gradient']]
    saved_proj=[fields['projected_total'],ag['allowed_gradient']]
    source_hash=raw(W)
    record=replay_dir/'retained_pressure.json';replay_dir.mkdir(parents=True,exist_ok=True)
    owner=dict(state=q['endpoint_sha256'],signed_W=c['W_sha256'],A=c['A_sha256'],W0=raw(W0),C=raw(C),B=raw(B),H0=raw(fr['H0']))
    cross=None
    if record.exists():
        prior=json.loads(record.read_bytes());spec=prior['stored_cross']
        check(prior['owner']==owner and digest(replay_dir/spec['path'])==spec['npz_sha256'],'Different previously registered map')
        with np.load(replay_dir/spec['path'],allow_pickle=False) as f:cross=f['values'].copy()
        check(cross.shape==(4119,72) and raw(cross)==spec['raw_sha256'],'Changed previous materialized cross block')
    if cross is not None or source_hash!=c['W_sha256']:
        from contact_H060_signed_72_pressure_coordinates_4f20805d import checked_blocks
        def blocks(matrix):
            return lambda: ((i,matrix[i:i+128]) for i in range(0,len(matrix),128))
        cross,results,proof=checked_blocks(blocks(W0),blocks(fr['H0']),B,C,A,forces,check,cross)
        W[:4119,4113:]=cross
        check(proof['signed_W0']==root['old_W_sha256'] and proof['assembled_W']==raw(W) and
              all(np.allclose(v,e,atol=2e-8,rtol=2e-7) for v,e in zip(results,saved_proj)),
              'Measured factor map changed the retained source residual')
    else:
        cross=W[:4119,4113:].copy();proof=dict(assembled_W=source_hash,strict_archive_match=True)
    work_hash=raw(W)
    check(all(np.allclose(W.T@g,e,atol=2e-8,rtol=2e-7) for g,e in zip(forces,saved_proj)),
          'Original 4096 or lower-side 2048 actual workspace did not replay')
    if not record.exists():
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        from contact_F15_30deg_fine_4f20805d import save
        loc=preserve_arrays(replay_dir,{'materialized_pressure_cross':cross})['materialized_pressure_cross']
        save(record,dict(owner=owner,current_combined=work_hash,original_combined=c['W_sha256'],working_raw_equal=work_hash==c['W_sha256'],
                         assembled_before_replay=source_hash,proof=proof,stored_cross=loc))
    else:check(prior['current_combined']==work_hash,'Previously retained coordinate product changed')
    return saved,orig,A,W
