"""Recover signed original-ring fold branches and construct distinct predictions on a prescribed physical wall."""
import json
import hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve

import amplitude_nested_spectrum_4f20805d as fetch
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_theta256_saved_arrays_4f20805d import unpack

require=fold.require


def original(a,p,tmp):
    run,att,case,_,_=p['producer'].split('/')
    official=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    raw=official.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if p.get('receipt_sha256'):
        require(digest==p['receipt_sha256'],'Changed original physical source run')
    else:
        git=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        require(len(raw)==p['receipt_bytes'] and git==p['receipt_git_blob_sha1'],'Original source Git object differs')
    manifest=json.loads(raw)
    require(str(manifest['run_id'])==run and manifest['case']==case and manifest['solver_step']=='success','Original producer event differs')
    state=p['field']
    storage=Path(state).parent.parent
    ptr=str(storage/'progress.json')
    docs=[p['report'],ptr,state]
    index=storage/'states/blocks/full_section/index.json'
    if p.get('full_section_index_sha256'):
        docs.append(str(index))
    root,proof=fetch.fetch_members(a,p['producer'],docs,tmp)
    require(proof['members'][ptr]==p['progress_sha256'] and proof['members'][p['report']]==p['report_sha256']
        and proof['members'][state]==p['npz_sha256'] and manifest['outputs'][state]['npy_raw_payload_sha256']['x.npy']==p['x_sha256'],
        'Wrong original branch, field or source progress')
    d=json.loads((root/ptr).read_bytes())
    rp=json.loads((root/p['report']).read_bytes())
    label=p['label']
    r=rp['centers']['G5'] if label=='center' else rp['points'][label]['G5']
    require((r.get('state') or r.get('checkpoint_file'))==state and r['x_sha256']==d['x_sha256']==p['x_sha256'] and
        (r.get('npz_sha256') or r.get('checkpoint_sha256'))==d['checkpoint_sha256']==p['npz_sha256'] and
        storage/d['checkpoint_file']==Path(state),'Original small result disagrees with the official field')
    x,m,e=cp.load_state(root/state,p['npz_sha256'],fold.SCHEMA,a.plan_sha)
    require(m['K']==65 and m['M']==5 and m['angle_deg']==a.angle and m['order']==5 and m['h_mm']==r['h_mm'] and
        m['C_mm']==r['C_mm'] and m['status']==d['status']=='solved' and m['source_sha256']==a.source_kernels,
        'Different signed K65 state or source equations')
    fold.trusted_parent(m)
    if label=='center':
        require(m['mode']=='fold' and m['latest_observation']['all_fixed_coefficients']==2152,'Wrong center section')
    else:
        require(m['mode']=='reaction_root' and m['latest_observation']['radial_type']==label and
                rp['checks']['both_rules_side_qualified'],'The supposed signed saddle or well is unresolved')
    arrays=None
    if str(index) in docs:
        bank=json.loads((root/index).read_bytes())
        cv=m['source_block_coverage']['full_section']
        require(proof['members'][str(index)]==p['full_section_index_sha256']==cv['index_sha256'] and
            bank['contract_sha256']==cv['contract_sha256'] and bank['completed']==bank['total']==cv['completed_blocks']==556,
            'The saved deformed source section is incomplete')
        names=sorted({str(index.parent/part['file']) for series in bank['members'].values() for part in series})
        fetch.fetch_members(a,p['producer'],names,tmp)
        arrays=unpack(root/index,len(x))
    return dict(x=x,m=m,e=e,source=dict(p,verified_receipt_sha256=digest),arrays=arrays)


def physical_witness(model,x,r,ref_action):
    m,e=r['m'],r['e']
    off,rows=model.projected_equator(np.deg2rad(m['angle_deg']))
    j=cp.sampled_jets(model,x)
    six=[cp.max_relative(v,w) for v,w in zip(j,e['jets'],strict=True)]
    native=cp.grid_identity(model)
    orig=m['native_grid']
    require(set(orig)==set(native) and all(native[k]['shape']==orig[k]['shape'] and native[k]['dtype']==orig[k]['dtype'] for k in native) and
        native['u']==orig['u'] and native['side']==orig['side'],'Different native grid or orbital ordering')
    ref=cp.max_relative(ref_action,e['reference_actions'])
    ct=float(max(abs(off+rows@x-[m['C_mm'],0.])))
    pose=float(max(abs(model.gauge@x)))
    require(max(six)<=1e-9 and cp.max_relative(model.gauge,e['gauge'])<=1e-9 and
        cp.max_relative(rows,e['control_rows'])<=1e-10 and max(abs(off-e['offset']))<=1e-9 and
        ref<=1e-9 and ct<1e-8 and pose<1e-8 and abs(model.natural_C-m['natural_C_mm'])<=1e-10 and
        max(abs(model.grid.q[model.rings]-m['original_ring_q']))<1e-13,'Different material field, control or metric')
    return dict(x_sha256=m['x_sha256'],reference_actions_relative=ref,six_jet_relative=six,
        original_grid_raw_equal=native==orig,changed_native_keys=[k for k in native if orig[k]!=native[k]],
        control_error_mm=ct,pose_inf=pose)


def sensitivities(center,D,lift):
    data=center['arrays']
    H=(data['H']+data['H'].T)/2
    x=center['x'];m=center['m'];h=m['h_mm']
    g,b=data['force'],data['force_bend']
    K=D.T@H@D
    factor=cho_factor((K+K.T)/2,lower=True)
    w=lift-D@cho_solve(factor,D.T@H@lift)
    gh=(g+2*b)/h
    vh=-D@cho_solve(factor,D.T@gh)
    calc=dict(k_N_per_mm=float(w@H@w),force_N=float(lift@g),relaxed_radial_force_N=float(w@g),
              dr_dh_N_per_mm=float(w@gh),projected_inf=float(np.max(abs(D.T@g))),
              energy_J=data['totals'][0]/1000.)
    for k,v in calc.items():
        signed=m['latest_observation'][k]
        tol=(1e-9 if k in ('k_N_per_mm','force_N','relaxed_radial_force_N','projected_inf') else max(1e-18,1e-7*abs(signed)))
        require(abs(v-signed)<=tol,'Saved full Hessian or radial sensitivity failed original replay: '+k)
    return w,vh,dict(replay=calc,H_sha256=radial.digest(data['H']),radial_tangent_sha256=radial.digest(w),
                   wall_tangent_sha256=radial.digest(vh),original_full_tangent_reassembled=False)


def predictions(a,p,source,model,old,off,A,lift,D):
    center=source['center']
    m=center['m']
    C,h=m['C_mm'],m['h_mm']
    if p['kind']=='bracket':
        require(a.K==65 and p['side'] in ('upper','lower') and p['relative_wall_step']==.01,'Wrong source side contract')
        side=p['side'];target=h+(1 if side=='upper' else -1)*.01*h
        w,vh,audit=sensitivities(center,D,lift[:,0])
        kc,kh=m['latest_observation']['directional_hessian_derivatives']['richardson']
        dh=target-h
        rh=m['latest_observation']['dr_dh_N_per_mm']
        require(kc>0 and rh>0,'Unsupported physical orientation of the fold')
        width=np.sqrt(2*rh*abs(dh)/kc);mid=C-dh*kh/kc
        cases=[('force_minimum','reaction_minimum',mid)]
        cases+=([('saddle','reaction_root',mid-width),('minimum','reaction_root',mid+width)]
                if side=='lower' else [('left_probe','section',mid-1.5*width),('right_probe','section',mid+1.5*width)])
        for name,mode,c in cases:
            y=center['x']+dh*vh+(c-C)*w
            yield name,mode,target,c,y,dict(original_center=center['source'],source_sensitivity=audit,
                                            predictor_halfwidth_mm=width)
    else:
        require(p['kind']=='common_thin_wall' and p['side']=='lower' and 'saddle' in source and 'minimum' in source,
                'A true pair of roots and its center are required at a common physical thickness')
        saddle,well=source['saddle'],source['minimum']
        h0=saddle['m']['h_mm']
        target=p['target_h_mm']
        require(h0==well['m']['h_mm'] and .001<=target<h0<h and saddle['m']['C_mm']<well['m']['C_mm'],
                'Invalid continuation from the actual low/high roots')
        # Mean motion starts linearly in wall offset and the root separation in its square root.
        # These are initial conditions; the two force roots and *unshifted* Schur signs are solved independently.
        ratio=(h-target)/(h-h0)
        mid=(saddle['x']+well['x'])/2
        half=(well['x']-saddle['x'])/2
        off65,A65=old.projected_equator(np.deg2rad(a.angle))
        keep=cp.indices_for_parent(old,a.K)
        for name,sgn in (('saddle',-1),('minimum',1)):
            full=center['x']+ratio*(mid-center['x'])+sgn*np.sqrt(ratio)*half
            c=float((off65+A65@full)[0])
            y=full[keep].copy()
            original=cp.sampled_jets(old,full)
            trunc=cp.sampled_jets(model,y)
            yield name,'reaction_root',target,c,y,dict(K65_true_center=center['source'],K65_true_saddle=saddle['source'],
                K65_true_minimum=well['source'],old_lower_h_mm=h0,absolute_new_h_mm=target,
                square_root_scale=float(np.sqrt(ratio)),initial_K65_field_sha256=radial.digest(full),
                target_K=a.K,coordinate_restriction_relative_six_jet=[cp.max_relative(u,v) for u,v in zip(original,trunc,strict=True)],
                lower_space_restriction_is_exact=False if a.K<65 else True)
