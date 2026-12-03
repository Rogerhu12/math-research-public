"""Recover two same-K physical reaction roots, their complete tangents, and the original measuring rings."""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import json
import numpy as np

import fold_a90_ring_pair_existing_arrays_4f20805d as ring_source
import fold_original_ring_fixed_wall_branches_4f20805d as branch

radial,fold,cp=branch.radial,branch.fold,branch.cp
require=fold.require


def matrix(index,x,m):
    record=json.loads(index.read_bytes())
    cover=m['source_block_coverage']['full_section']
    need=328 if m['order']==3 else 556
    require(radial.sha(index)==cover['index_sha256'] and record['phase']=='full_section' and
        record['contract_sha256']==cover['contract_sha256'] and cover['completed_blocks']==record['completed']==record['total']==need,
        'Incomplete stored physical root tangent')
    return branch.inputs.unpack(index,len(x))


def load_roots(a,p,tmp):
    spec=p['actual_pair']
    run,att,case,_,_=spec['producer'].split('/')
    path=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    raw=path.read_bytes()
    receipt=hashlib.sha256(raw).hexdigest()
    require(len(raw)==spec['manifest_bytes'] and
        hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==spec['manifest_git_blob_sha1'],
        'Different fixed-wall parent manifest')
    mf=json.loads(raw)
    require(str(mf['run_id'])==run and mf['case']==case and mf['source_sha']==spec['source_sha'] and
            mf['script_sha256']==spec['entry_sha256'] and mf['solver_step']=='success','Wrong common-wall producer')
    names=[spec['report']]
    for q in spec['states'].values():
        names.extend([q['field'],q['progress'],q['index'],q['G3_progress']])
    dest,proof=branch.inputs.fetch.fetch_members(a,spec['producer'],names,tmp)
    require(proof['receipt_sha256']==receipt and proof['members'][spec['report']]==spec['report_sha256'],'Changed physical wall table')
    table=json.loads((dest/spec['report']).read_bytes())
    require(table['common_wall_barrier']['real_pair_both_rules'] and table['actual_h_mm']==p['old_h_mm'] and
        table['target_K']==a.K and table['angle_deg']==90 and table['native_grid']==[64,128,25,5],
        'An actual same-K pair on the original 90-degree material rings is required')
    roots={}
    shards=[]
    for typ,q in spec['states'].items():
        logged=table['points'][typ]
        v=logged['G5']
        ident=q['x_sha256']
        require(v['state']==q['field'] and v['x_sha256']==ident and v['npz_sha256']==q['npz_sha256']==proof['members'][q['field']]
            and mf['outputs'][q['field']]['npy_raw_payload_sha256']['x.npy']==ident and
            v['progress_sha256']==proof['members'][q['progress']]==q['progress_sha256'] and
            logged['G3']['progress_sha256']==proof['members'][q['G3_progress']]==q['G3_progress_sha256'] and
            logged['G3']['status']==v['status']=='solved','Wrong genuine saddle or minimum')
        x,m,e=cp.load_state(dest/q['field'],q['npz_sha256'],fold.SCHEMA,a.plan_sha)
        progress=json.loads((dest/q['progress']).read_bytes())
        g3=json.loads((dest/q['G3_progress']).read_bytes())
        require(m['x_sha256']==progress['x_sha256']==ident and m['C_mm']==v['C_mm'] and
                m['h_mm']==g3['h_mm']==p['old_h_mm'] and g3['order']==3 and m['order']==5 and
                m['M']==g3['M']==5 and m['K']==g3['K']==a.K and m['mode']==g3['mode']=='reaction_root' and
                m['latest_observation']['radial_type']==g3['latest_observation']['radial_type']==typ and
                m['angle_deg']==g3['angle_deg']==90 and m['source_sha256']==g3['source_sha256']==a.source_kernels and
                m['source_block_coverage']['full_section']['index_sha256']==q['index_sha256']==proof['members'][q['index']],
                'Different signed physical state, source tangent or spatial basis')
        fold.trusted_parent(m);fold.trusted_parent(g3)
        idx=dest/q['index']
        bank=json.loads(idx.read_bytes())
        shards.extend(str(Path(q['index']).parent/part['file']) for pieces in bank['members'].values() for part in pieces)
        roots[typ]=dict(x=x,m=m,e=e,index=idx,g3=g3,source=dict(producer=spec['producer'],role=typ,field=q['field'],
                    x_sha256=ident,npz_sha256=q['npz_sha256'],full_H_index=q['index_sha256'],manifest_sha256=receipt))
    branch.inputs.fetch.fetch_members(a,spec['producer'],sorted(set(shards)),tmp)
    for root in roots.values():
        root['arrays']=matrix(root['index'],root['x'],root['m'])
    return roots


def setup(a,p,roots,tmp):
    base=fold.FreeShell(a.cache,*a.fold_plan['original_grid'],a.fold_plan['seed_h_mm'],grid_dir=a.grid_dir/'native64')
    model=fold.nested_shell(base,a.K)
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    H,provenance=ring_source.metric(a,p['existing_H0'],tmp,model)
    model._reference=H
    witness={}
    actions=H@cp.reference_probes(model.size)
    for typ,src in roots.items():
        witness[typ]=branch.inputs.physical_witness(model,src['x'],src,actions)
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,A,_,_,_,L,D,_=solver.control(90.,True)
    rules={}
    nr=cp.grid_identity(model)
    axes={}
    for rule in (3,5):
        key='g3' if rule==3 else 'm'
        ms=[roots[typ][key] for typ in ('saddle','minimum')]
        require(ms[0]['axes']==ms[1]['axes'],'The paired original integrations used different material layouts')
        current=radial.RadialRule(model._geom,rule,128,16 if rule==3 else 32)
        rules[rule],axes[rule]=branch.polynomial(current,model._geom,ms[0]['axes'])
    radial.save(a.out/'source_restore.json',dict(actual_roots={k:r['source'] for k,r in roots.items()},
        actual_root_witnesses=witness,metric=provenance,reference_thickness_mm=a.fold_plan['seed_h_mm'],
        native_reference_sha256=radial.digest(H),source_axes=axes,parent_equilibria_or_source_H_recomputed=False))
    return (model,model,off,A,L,D,nr,rules),solver,provenance


def prediction(a,src,setup,target):
    _,model,off,A,L,D,_,_=setup
    original=src['m']
    w,vh,audit=branch.inputs.sensitivities(src,D,L[:,0])
    o=original['latest_observation']
    k=o['k_N_per_mm']
    require(k*o['direct_schur_N_per_mm']>0 and abs(k)>abs(k-o['direct_schur_N_per_mm']),'The signed radial derivative is unresolved')
    dC=-o['dr_dh_N_per_mm']/k
    dh=target-original['h_mm']
    C=original['C_mm']+dh*dC
    y=src['x']+dh*(vh+dC*w)
    valid=bool(np.isfinite(y).all() and .38<=C/model.natural_C<=1.03)
    if not valid:
        C=original['C_mm']
        y=src['x'].copy()
    before=y.copy()
    pose=float(max(abs(model.gauge@y)))
    if pose>1e-10:
        G=model.gauge/np.linalg.norm(model.gauge,axis=1)[:,None]
        y-=G.T@np.linalg.solve(G@G.T,G@y)
    y+=L@([C,0.]-off-A@y)
    require(max(abs(model.gauge@y))<1e-8 and max(abs(off+A@y-[C,0.]))<1e-8,'The thickness predictor left the material chart')
    return C,y,dict(actual_parent=src['source'],old_h_mm=original['h_mm'],new_h_mm=target,
        dC_dh_mm_per_mm=dC,linearized_C_mm=original['C_mm']+dh*dC,used_thickness_tangent=valid,predictor_C_mm=C,
        actual_start_sha256=radial.digest(y),affine_projection_mm_in_coordinates=float(np.linalg.norm(y-before)),
        source_tangent=audit,initial_state_only=True)
