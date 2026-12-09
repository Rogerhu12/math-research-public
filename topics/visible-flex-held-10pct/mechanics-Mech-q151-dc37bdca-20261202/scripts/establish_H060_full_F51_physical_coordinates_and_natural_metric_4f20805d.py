"""Register the complete physical F51 basis, the preserved 108 allowed columns and a new base chart."""
from argparse import Namespace
from hashlib import sha256
from io import BytesIO
import json
import inspect
import H060_pose_row_evidence_and_reference_blocks_4f20805d as pose
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from scipy.linalg import null_space
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
from contact_F15_30deg_fine_4f20805d import raw


def rows(folder,name,owner,calculate):
    """Commit a whole matrix by its final index; interrupted row copies are replaceable."""
    folder.mkdir(parents=True,exist_ok=True)
    block_rows=128 if name=='target_M28_H0' else 96
    index=folder/(name+'.json')
    if index.exists():
        meta=json.loads(index.read_bytes())
        io.require(meta['owner']==owner,'Changed matrix inputs '+name)
        values=[]
        for j,r in enumerate(meta['parts']):
            leaf,offset,n,h,rs,shape=r
            path=folder/io.safe(leaf)
            io.require(leaf==('%s_%03d.npz'%(name,j)) and offset==block_rows*j and path.stat().st_size==n
                       and n<5000000 and io.digest(path)==h,'Different stored matrix rows')
            with np.load(path,allow_pickle=False) as f:
                part=f['values'].copy()
            io.require(list(part.shape)==shape and raw(part)==rs,'Different matrix row payload')
            values.append(part)
        value=np.concatenate(values)
        io.require(raw(value)==meta['raw'] and list(value.shape)==meta['shape'],'Different matrix '+name)
        return value
    value=np.ascontiguousarray(calculate())
    io.require(value.ndim==2 and np.isfinite(value).all(),'Nonfinite coordinate matrix '+name)
    parts=[]
    for start in range(0,len(value),block_rows):
        part=value[start:start+block_rows]
        leaf='%s_%03d.npz'%(name,start//block_rows)
        buf=BytesIO()
        np.savez_compressed(buf,values=part)
        data=buf.getvalue()
        io.require(len(data)<5000000,'Oversized matrix rows')
        io.write(folder/leaf,data)
        parts.append([leaf,start,len(data),sha256(data).hexdigest(),raw(part),list(part.shape)])
    io.save(index,dict(owner=owner,raw=raw(value),shape=list(value.shape),parts=parts))
    return value


def scientific_chart(original, out):
    # Restore the registered auxiliary rows separately from the physical phase jets.
    # Both the physical bulk sample and the 72 pressure columns still use the original constructor.
    from contact_footprint_shell_embedding_4f20805d import augmented_shell
    def restore_rows(rows, fine):
        comparisons={}
        for name in ('gauge','observables'):
            stored=rows[name]
            old=getattr(fine,name)
            fresh=old[:,4131:]
            io.require(fresh.shape==stored.shape and np.isfinite(stored).all() and np.isfinite(fresh).all(),
                       'Different registered F51 row shape')
            comparisons[name]=dict(saved=raw(stored),assembled=raw(fresh),
                    max_abs=float(np.max(np.abs(stored-fresh))))
            full=old.copy()
            full[:,4131:]=stored
            setattr(fine,name,full)
        io.save(out/'coordinates'/'restored_F51_auxiliary_rows.json',comparisons)

    def use_original_restriction(old, shell):
        prefix=shell.observables[:,:old.size]
        io.require(prefix.shape==old.observables.shape and np.isfinite(prefix).all(),
                   'Different pressure-extended observable shape')
        shell.observables[:,:old.size]=old.observables

    def translate(fn, edits, additions):
        body=inspect.getsource(fn)
        for before,after in edits:
            io.require(body.count(before)==1,'Different registered chart or observation constructor')
            body=body.replace(before,after)
        scope=dict(fn.__globals__,**additions)
        exec(compile(body,fn.__code__.co_filename+'::registered_physical_chart','exec'),scope)
        return scope[fn.__name__]
    merged=translate(augmented_shell,[("    if not np.array_equal(original.observables,shell.observables[:,:original.size]):\n        raise ValueError('Embedding changed the old material equator observables')",
         '    use_original_restriction(original,shell)')],dict(use_original_restriction=use_original_restriction))
    check="    check(np.array_equal(newrows['gauge'],fine.gauge[:,4131:]) and\n          np.array_equal(newrows['observables'],fine.observables[:,4131:]),'Different recorded F51 geometric rows')"
    chart=translate(original.chart,[(check,'    restore_rows(newrows,fine)'),
                                  ('    shell=augmented_shell(fine,foot)','    shell=registered_augmented(fine,foot)')],
                    dict(restore_rows=restore_rows,registered_augmented=merged))
    return SimpleNamespace(**dict(vars(original),chart=chart)),merged

def originals(p,paths,a,original,stage,driver):
    """Use the actual 545 work after its original pure reader verified its archive."""
    receipt=io.doc(p['current'])
    arc=receipt['archive']
    q=original.request(p['original_request'])
    io.require(receipt['verified_archive_read'] and receipt['historical_52_members_accounted_for'] and
               receipt['original_F27_chart']['complete'] and receipt['producer']['request']==p['original_request'] and
               io.spec(arc)==p['archives']['field'],'Different completed embedded-point source')
    temporary=a.grid_dir/'registered_embedded_point'
    temporary.mkdir(parents=True,exist_ok=True)
    old_args=SimpleNamespace(out=temporary,grid_dir=a.grid_dir,cache=a.cache)
    prior=dict(request=p['original_request'],archive=arc,readback=p['current'],inventory=receipt['saved_inventory'])
    physical=dict(q,continued=prior)
    with ZipFile(paths['field']) as pack:
        mark=json.loads(pack.read(original.MARK))
        io.require(mark==receipt['producer']==original.producer(p['original_request'],arc['run_id'],
                   arc['source_commit'],mark['attempt']),'Different original physical execution')
        r=receipt['saved_inventory']
        docs=json.loads(io.signed_member(pack,[r['member'],r['bytes'],r['sha256']]))
        for row in docs:
            name=io.safe(row['member'])
            io.require(name.parts[0] in ('F51','point_inputs','point_measurements') and
                       name.suffix in ('.npz','.json') and row['bytes']<5000000,'Unexpected 545 inventory')
            path=temporary/name
            if path.exists() and path.stat().st_size==row['bytes'] and io.digest(path)==row['sha256']:
                continue
            io.write(path,io.signed_member(pack,[row['member'],row['bytes'],row['sha256']]))
        r=receipt['measured_member']
        report=json.loads(io.signed_member(pack,[r['member'],r['bytes'],r['sha256']]))
        io.require(receipt['report']==report and report['producer']==mark and report['accepted_displacement_updates']==0,
                   'Changed original 545 measurement')
    primary=report['sources']['g5t8192']
    mat=primary['material']
    io.require(mat['restored']==4192 and mat['done']==mat['owner']['schedule']==4436 and
               primary['retained_total_action_verified'] and primary['physical_response_verified'] and
               primary['stationary'] is False,'Different measured nonstationary embedded point')
    # Each input was delivered from the already verified 545 ZIP. The original archive loader is
    # allowed to read only those files, so a missing capture cannot start a historical download.
    from types import FunctionType
    def unexpected(*args):
        raise ValueError('Missing source in the complete 545 retained input inventory')
    obtain=FunctionType(original.obtain_inputs.__code__,dict(original.obtain_inputs.__globals__,registered_zip=unexpected))
    oldpack,arrays,anchors,earlier,old=obtain(physical,old_args,driver)
    proxy,augmented=scientific_chart(original,a.out)
    gate,reg,base,retained,foot,v24=proxy.chart(old_args,physical,stage,oldpack,arrays,earlier,old)
    reg['augmented_shell']=augmented
    force_row=primary['forces']
    path=temporary/io.safe(force_row['member'])
    io.require(path.stat().st_size==force_row['bytes'] and io.digest(path)==force_row['sha256'],'Different 545 force file')
    with np.load(path,allow_pickle=False) as f:
        shell_g,contact_g,added=(f[k].copy() for k in ('full_shell','full_contact','added_projected'))
    io.require([raw(shell_g),raw(contact_g),raw(added),raw(shell_g+contact_g),raw(v24)]==
               [primary[k] for k in ('raw_full_shell','raw_full_contact','raw_added','raw_total','raw_V24')],
               'Different complete 545 TOTAL and added directions')
    with ZipFile(oldpack) as pack:
        member=old['accepted']['member']
        fields=io.fields(pack,['source434/accepted.npz',member['bytes'],member['sha256']])
        meta=json.loads(fields['metadata'].item())
    io.require(raw(fields['x'])==primary['retained_x'] and raw(shell_g[stage.I])==raw(fields['gradient'])
               and primary['signed_field_observables']==meta['field'],'Different retained material state')
    return (prior,primary,gate,reg,base,retained,foot,v24,anchors,old,physical,
            (reg['x'],reg['d'],shell_g,meta['shell_Nmm'],{k:meta['field'][k] for k in p['material_fields']}))


def archived_array(pack,rec,prefix=''):
    value=io.array(pack,[prefix+rec['path'],None,rec['npz_sha256']])
    io.require(raw(value)==rec['raw_sha256'] and list(value.shape)==rec['shape'],'Different historical array')
    return value


def physical_frame(a,p,paths,stage,reg,base,retained,foot,v24,guard):
    from contact_source_predict_correct_4f20805d import LoadedControl
    from contact_cycle_4f20805d import Contact, Experiment
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    folder=a.out/'coordinates'
    old_frame=io.doc(p['old_frame'])
    archived=io.doc(p['registered_4197'])
    with ZipFile(paths['phases']) as z:
        def document(name):
            return json.loads(io.signed_member(z,[name,None,archived['members'][name]]))
        sr=document('reference/frame.json')
        io.require(sr==old_frame,'Different 4203 phase-mode registration')
        pres=document('reference/retained_pressure.json')
        top=archived_array(z,pres['stored_cross'],'reference/')
        phase=archived_array(z,sr['arrays']['phase_modes'],'reference/')
    with ZipFile(paths['pressure']) as z:
        nested=json.loads(z.read('nested_reference.json'))
        B=archived_array(z,nested['arrays']['B'])
    io.require(B.shape==(72,72) and top.shape==(4119,72) and phase.shape==(4203,12) and
               raw(B)==pres['owner']['B'] and raw(v24)==reg['registration']['frame']['new_allowed_modes']['payload']['modes'],
               'Different original allowed columns')
    known=np.zeros((4227,108))
    known[:4119,:72]=top
    known[4155:,:72]=B
    known[stage.I,72:84]=phase
    known[:,84:]=v24
    source=dict(original=p['current'],bulk=p['M28_summary'],top=raw(top),B=raw(B),phase=raw(phase),V24=raw(v24))
    params=Namespace(**io.doc(p['seed_model'])['original_parameters'])
    params.contact_radial,params.contact_angular,params.penalty=96,3072,256.
    io.require((params.h,params.gap,params.end,params.gtol,params.radius)==(.6,'fixed','free',2e-5,10),
               'Different H060 fixture')
    folder.mkdir(parents=True,exist_ok=True)
    shell=reg['shell']
    selected,weights,forces=pose.pose_fields(shell)
    A=rows(folder,'pose_rows',source,lambda:shell.frame(selected))
    A0=np.ascontiguousarray(A[:,:4119])
    old_target=reg['registration']['frame']['A']
    first_rows=np.column_stack((A0,np.zeros((6,72))))
    old_rows=A[:,stage.I]
    A20=pose.signed_M20(a,p,folder)
    summary=io.doc(p['M28_summary'])
    io.require(base.h==.6 and base.size==4119 and base.s.size==4121 and base.K==24 and base.M==28,
               'Different full 0.6 mm natural material chart')
    H0=rows(folder,'target_M28_H0',dict(source=source,bulk=raw(A0),thickness_mm=.6),base.reference_stiffness)
    Hmeta=pose.H0_comparison(H0,summary)
    io.save(folder/'M28_natural_matrix_comparison.json',Hmeta)
    try:
        evidence=pose.row_evidence(base,A0,A20,p)
    except (ArithmeticError,AttributeError,ValueError,KeyError,RuntimeError) as err:
        exact=raw(A0)==summary['target_frame_identity']['A_sha256']
        evidence=dict(original_high_columns_recovered=exact,M20=p['copied_M20'],source_558=p['comparison_558'],
                      normalized_row_difference_operator_upper=0. if exact else None,rows=[],
                      unsupported_reason=type(err).__name__+': '+str(err))
    evidence_file=folder/'angular_pose_evidence.json'
    io.save(evidence_file,evidence)
    pose_rows=dict(base_M28=raw(A0),bulk_and_pressure=dict(actual=raw(first_rows),expected=pres['owner']['A']),
         phase_4203=dict(actual=raw(old_rows),expected=sr['checks']['joint_A_sha256']),
         F51_4227=dict(actual=raw(A),expected=old_target),matched=(raw(A)==old_target),
         new_search_coordinates=True,original_extensions=p['pose_extensions'],evidence_sha256=io.digest(evidence_file))
    io.save(folder/'original_sequential_pose_rows.json',pose_rows)
    io.require(A0.shape==(6,4119) and H0.shape==(4119,4119),'Different M28 matrix dimensions')
    io.require(np.linalg.matrix_rank(A0)==6,'Six independent control rows required')
    Z=rows(folder,'base_allowed',dict(A0=raw(A0),source=source),
           lambda:null_space(A0/np.linalg.norm(A0,axis=1)[:,None]))
    io.require(Z.shape==(4119,4113),'Different base dimension')
    known=rows(folder,'original_allowed_108',source,lambda:known)
    normalized=A/np.linalg.norm(A,axis=1)[:,None]
    def search_tail():
        observed=normalized@known
        if np.max(abs(observed))<1e-7:
            return known
        base_rows=normalized[:,:4119]
        correction=base_rows.T@np.linalg.solve(base_rows@base_rows.T,observed)
        result=known.copy()
        result[:4119]-=correction
        return result
    tail=rows(folder,'search_allowed_108',dict(A=raw(A),known=raw(known)),search_tail)
    io.require(np.array_equal(tail[4119:],known[4119:]),'Different non-bulk physical coordinates')
    Q=np.zeros((4227,4221))
    Q[:4119,:4113]=Z
    Q[:,4113:]=tail
    def allowed(measured):
        io.require(np.max(np.linalg.norm(measured-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                   'Different physical upper pose')
        return Q
    shell.whitener=allowed
    try:
        ex=Experiment(shell,None,params)
    finally:
        del shell.whitener
    ex.constraint_rows=A
    ex.W=ex.Wrel=Q
    previous=base._geom
    try:
        base._geom=previous.source
        native_contact=Contact(reg['bulk'],96,3072,10.)
    finally:
        base._geom=previous
    cp=augmented_contact(native_contact,shell,foot)
    reference=reg['registration']['frame']
    root=dict(source=source,A=raw(A),Q=raw(Q),Z=raw(Z),H0=raw(H0),known108=raw(known),
              base_plus_pressure_rows=dict(actual=raw(first_rows),original=pres['owner']['A']),
              phase_pose_rows=dict(actual=raw(old_rows),original=sr['checks']['joint_A_sha256']),
              optimizer_tail=raw(tail),optimizer_tail_equals_original=(raw(tail)==raw(known)),
              original_A=reference['A'],original_allowed_frame=reference['W'],full_pose_rows_match=(raw(A)==reference['A']),
              highest_normalized_constraint=float(np.max(np.abs(normalized@Q))),
              original_allowed_order=['bulk4113','pressure72','phase12','added_F51_24'])
    stable=dict(source=source,schema=p['schema'],A=root['A'],Q=root['Q'],Z=root['Z'],H0=root['H0'],
                known108=root['known108'],original_A=reference['A'],original_W=reference['W'])
    token=sha256(json.dumps(stable,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    ctrl=LoadedControl(shell,ex,cp,Q,params,np.deg2rad(80.),token)
    ctrl.original_pose_rows=bool(root['full_pose_rows_match'])
    ctrl.direct_pose=lambda x:pose.direct_pose(shell,x,forces,np.linalg.norm(A,axis=1))
    root.update(pose_evidence_sha256=io.digest(evidence_file),
                H0_comparison_sha256=io.digest(folder/'M28_natural_matrix_comparison.json'),
                H0_matched_original=Hmeta['matched'],H0_matching_original_blocks=Hmeta['matching_blocks'],
                original_control='Direct six original physical moments at each candidate',
                chart_coordinates='Current physical rows; exact 108 original allowed columns; new full bulk null space')
    # This positive-block seed is only an optimizer model. Material secants correct its shell work.
    K=Z.T@(H0@Z)
    ctrl.optimizer_material=np.eye(4221)
    ctrl.optimizer_material[:4113,:4113]=(K+K.T)*.5
    del K
    summary=io.doc(p['M28_summary'])
    oracle=io.module(p['original_residual']).OriginalScale(A0,H0,Z,known,dict(summary=summary,
                          source_ref=p['M28_summary_registration'],map_ref=p['M28_mapping_registration'],pose_evidence=evidence))
    root.update(operator=ctrl.operator_identity,source_bounds_supported=bool(oracle.supported),
                support=oracle.diagnostics,model='fresh natural bulk with unit seed on the 108 original columns')
    io.save(folder/'coordinate_registration.json',root)
    guard()
    return ctrl,oracle,root
