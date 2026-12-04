"""Read one real 48-ring K65/M9 fold and construct its material-direction normalization."""
from copy import copy
import json
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_local_angular_order_4f20805d as angular
import amplitude_nested_spectrum_4f20805d as fetch
import fold_a60_original48_actual_M7_to_M9_center_4f20805d as center
import fold_actual_wall_angular_first_variation_4f20805d as signed
import fold_original48_K81_M9_double_subspace_reference_4f20805d as reference
import fold_true_material_phase_directions_4f20805d as material
import fold_wall_complete_material_virtual_work_4f20805d as work

fold, cp, radial, require = center.fold, center.cp, center.radial, center.require


def read_center(a, p, tmp):
    source = p['actual']
    mf, digest = signed.header(a, source)
    names = p['members']
    root, proof = fetch.fetch_members(a, source['producer'], list(names), tmp)
    require(proof['receipt_sha256'] == digest and all(proof['members'][k] == v for k,v in names.items()),
            'Incorrect source state or gradient member')
    pair = json.loads((root/'rule_pair.json').read_bytes())
    plan = json.loads((a.base/p['fold_plan']).read_bytes())
    degree = p['degree']
    require(pair['angle_deg'] == degree == plan['angle_deg'] and pair['native_grid'] == plan['original_grid'] == [48,128,21,5]
            and pair['reference_seed_h_mm'] == plan['seed_h_mm'] and pair['both_center_equations_solved'],
            'Incorrect control or source-center family')
    levels = {}
    for order in (3,5):
        label = 'G'+str(order)
        item = pair['centers'][label]
        path = item['checkpoint_file']
        x, m, e = cp.load_state(root/path, item['checkpoint_sha256'], fold.SCHEMA, p['fold_plan_sha256'])
        progress = json.loads((root/label/'progress.json').read_bytes())
        fold.trusted_parent(m)
        require(progress['checkpoint_sha256'] == item['checkpoint_sha256'] and m['status'] == item['status'] == 'solved'
                and m['angle_deg'] == degree and m['K'] == 65 and m['M'] == 9 and m['order'] == order
                and m['angular_extension_contract'] == pair['contract'] and
                all(m[k] == item[k] == p[k] for k in ('x_sha256','h_mm','C_mm'))
                and mf['outputs'][path]['npy_raw_payload_sha256']['x.npy'] == m['x_sha256'],
                'Wrong signed fold checkpoint')
        index = label+'/states/blocks/full_section/index.json'
        ix = json.loads((root/index).read_bytes())
        cov = m['source_block_coverage']['full_section']
        require(names[index] == cov['index_sha256'] and ix['contract_sha256'] == cov['contract_sha256']
                and ix['completed'] == ix['total'] == cov['completed_blocks'] == (328 if order == 3 else 556),
                'Incomplete signed source gradient')
        part, = ix['members']['force']
        filename = str(Path(index).parent/part['file'])
        require((part['start'],part['stop']) == (0,len(x)) and names[filename] == part['sha256'],
                'Incomplete gradient member')
        with np.load(root/filename, allow_pickle=False) as z:
            g = z['values'].copy()
        require(g.shape == (3720,) and g.dtype == np.float64 and np.isfinite(g).all(),'Invalid measured gradient')
        levels[order] = (x,m,e,g)
    require(np.array_equal(levels[3][0],levels[5][0]),'Two rule centers have different physical fields')
    return plan, levels, digest


def old_model(a,p,plan,levels,tmp):
    spec = p['native_components']
    parts, audit, _ = reference.load_metric(a,spec['source'],spec,3720,tmp)
    require(audit['source_K'] == 65 and audit['source_M'] == 9 and audit['done'] == 464
            and set(parts) == set(spec['component_sha256']) == {'membrane_per_h','bending_per_h3'}
            and all(radial.digest(v) == spec['component_sha256'][k] for k,v in parts.items()),
            'Different original 48-ring M9 natural components')
    base = fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5 = fold.nested_shell(base,65)
    m5._geom = fold.Q151Geometry.from_cache(a.cache)
    m7,_ = angular.build(m5,7)
    old,_ = angular.build(m7,9)
    H = old.h*parts['membrane_per_h'] + old.h**3*parts['bending_per_h3']
    old._reference = H
    solver = fold.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_ = solver.control(p['degree'],True)
    require(D.shape == (3720,3712),'Different fixed section')
    rules, records = {}, {}
    raw = cp.grid_identity(old)
    for order,(x,m,e,g) in levels.items():
        evidence = center.evidence(old,x,off,rows,e,m,raw,plan)
        residual = D.T@g
        require(np.max(abs(residual)) <= m['solver_tolerances']['inner'] and
                abs(lift[:,0]@g-m['latest_observation']['force_N']) < 1e-9,
                'Old reaction or fixed-section projected residual failed')
        rule = radial.RadialRule(old._geom,order,128,16 if order == 3 else 32)
        rules[order], evidence['source_axes'] = center.original.polynomial(rule,old._geom,m['axes'])
        records[order] = dict(evidence=evidence,stored_gradient_sha256=radial.digest(g),
                              projected_inf=float(np.max(abs(residual))),projected_l2=float(np.linalg.norm(residual)))
    return old,D,parts,rules,records


def native_borders(a,p,old,new,parts):
    n,m = old.size,len(material.DEGREES)
    eye = np.eye(m)
    probes = cp.reference_probes(new.size)
    borders = {}
    audit = {}
    for key,cm,cb in [('membrane_per_h',new.Cm/new.h,0.),('bending_per_h3',0.,new.Cb/new.h**3)]:
        proxy = copy(new)
        proxy.Cm,proxy.Cb = cm,cb
        action = proxy.hessian_action(np.zeros(new.size))
        sig = center.nested.signature([p['native_components']['component_sha256'][key],cp.grid_identity(old),
              radial.digest(new.phase_units),radial.digest(new.gauge),radial.digest(new.observables),p['material_source'],key])
        path = a.out/'native_material_borders'/sig/'columns.npz'
        path.parent.mkdir(parents=True,exist_ok=True)
        block = np.zeros((new.size,m))
        start = 0
        if path.exists():
            with np.load(path,allow_pickle=False) as z:
                require(str(z['contract']) == sig and z['columns'].shape == block.shape,'Different saved native border')
                start=int(z['done']); block[:]=z['columns']
            require(0 <= start <= m and np.isfinite(block).all(),'Invalid native border prefix')
        for j in range(start,m):
            if time.monotonic() >= a.deadline:
                raise TimeoutError('Retained measured native material columns')
            block[:,j]=action(np.r_[np.zeros(n),eye[j]])
            work.checkpoint(path,contract=sig,done=j+1,columns=block)
        actual=np.column_stack([action(v) for v in probes.T])
        test=np.vstack((parts[key]@probes[:n]+block[:n]@probes[n:],block[:n].T@probes[:n]+block[n:]@probes[n:]))
        err=cp.max_relative(test,actual)
        require(err < 1e-8 and np.isfinite(block).all(),'Native physical probe differs from measured border')
        borders[key]=block
        audit[key]=dict(contract=sig,index_file=str(path.relative_to(a.out)),index_sha256=radial.sha(path),
                        columns_sha256=radial.digest(block),HVP_relative=err,completed=m,restored=start)
    return old.h*borders['membrane_per_h']+old.h**3*borders['bending_per_h3'],audit


def directions(old,new,D,border,geometry,degree):
    """Remove all eight row variations, then the entire retained fixed-section component."""
    n,m=old.size,len(material.DEGREES)
    H=old.reference_stiffness()
    A=np.vstack((new.gauge,new.projected_equator(np.deg2rad(degree))[1]))
    sc=np.linalg.norm(A[:,:n],axis=1)
    v,_,rank,_=np.linalg.lstsq(A[:,:n]/sc[:,None],-A[:,n:]/sc[:,None],rcond=None)
    require(rank==8,'Cannot enforce six gauges and both material harmonics')
    gram=D.T@(H@D)
    factor=cho_factor((gram+gram.T)*.5,lower=True)
    v-=D@cho_solve(factor,D.T@(H@v+border[:n]))
    V=np.vstack((v,np.eye(m)))
    hz=np.vstack((H@v+border[:n],border[:n].T@v+border[n:]))
    action=new.hessian_action(np.zeros(new.size))
    measured=np.column_stack([action(col) for col in V.T])
    work0=np.sum(V*measured,axis=0)
    spill=D.T@measured[:n]
    leak=cho_solve(factor,spill)
    err=(abs(work0-np.sum(V*hz,axis=0))+np.maximum(0,np.sum(spill*leak,axis=0))+
         128*np.finfo(float).eps*np.maximum(1.,np.linalg.norm(V,axis=0)*np.linalg.norm(measured,axis=0)))
    sampler=np.maximum(np.max(geometry['normalized_marker_check_by_jet'],axis=1),
                       np.max(geometry['normalized_native_replay_by_jet'],axis=1))
    ok=(work0>32*err)&(sampler<1e-7)
    norm=np.ones(m);norm[ok]=np.sqrt(work0[ok]);V/=norm
    constraint=np.max(abs(A@V),axis=0)
    ok&=constraint<1e-8
    reports=[dict(angle=angle,natural_normalized=bool(ok[j]),reference_action=float(work0[j]),
                  reference_resolution_error=float(err[j]),native_and_source_sampler_error=float(sampler[j]),
                  constraint_inf=float(constraint[j]),old_section_leakage_weight=float(np.linalg.norm(leak[:,j])/norm[j]))
             for j,angle in enumerate(material.DEGREES)]
    return V,ok,reports
