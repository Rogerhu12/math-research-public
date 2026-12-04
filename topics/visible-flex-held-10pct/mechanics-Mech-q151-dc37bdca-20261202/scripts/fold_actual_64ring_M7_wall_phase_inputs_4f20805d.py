"""Recover both signed 0.005 mm roots and the original 64-ring M9 natural reference."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_common_h005_actual_K65_M5_to_M7_4f20805d as prior
import fold_measured_M7_wall_material_angles_4f20805d as measured
from fold_source_checkpoint_4f20805d import grid_identity, reference_probes, max_relative
from amplitude_multithickness_registered_sweeps_4f20805d import take_metric

branch,fold,cp,radial,require=prior.branch,prior.fold,prior.cp,prior.radial,prior.require
fetch=branch.inputs.fetch.fetch_members


def original_fields(a,p,oldplan,tmp):
    fields,manifest=measured.read_fields(a,oldplan,tmp)
    src=oldplan['actual_pair']
    root=tmp/(src['producer'].split('/')[0]+'-'+src['producer'].split('/')[2])
    table=json.loads((root/src['report']).read_bytes())
    names=set()
    for role in fields:
        for order in (3,5):
            part=p['parents'][role]['G'+str(order)]
            item=table['points'][role]['G'+str(order)]
            require(part['field']==item['state'] and part['field_sha256']==item['npz_sha256'] and
                    part['x_sha256']==item['x_sha256'] and part['progress_sha256']==item['progress_sha256'] and
                    item['h_mm']==p['h_mm'] and item['observation']['radial_type']==role and item['status']=='solved',
                    'Different measured reaction root')
            names.update(part[k] for k in ('field','progress','index'))
    folder,proof=fetch(a,src['producer'],sorted(names),tmp)
    require(proof['receipt_sha256']==manifest,'Different actual M7 archive')
    shards=set()
    for role,obj in fields.items():
        obj['levels']={}
        for order in (3,5):
            spec=p['parents'][role]['G'+str(order)]
            prog=json.loads((folder/spec['progress']).read_bytes())
            x,m,e=cp.load_state(folder/spec['field'],spec['field_sha256'],fold.SCHEMA,a.plan_sha)
            pointer=folder/spec['index']
            idx=json.loads(pointer.read_bytes())
            need=328 if order==3 else 556
            coverage=m['source_block_coverage']['full_section']
            require(all(proof['members'][spec[n]]==spec[n+'_sha256'] for n in ('field','progress','index')) and
                    m['x_sha256']==prog['x_sha256']==spec['x_sha256']==obj['m']['x_sha256'] and np.array_equal(x,obj['x'])
                    and m['C_mm']==obj['m']['C_mm'] and m['h_mm']==p['h_mm'] and m['mode']=='reaction_root'
                    and m['source_sha256']==a.source_kernels and m['latest_observation']['radial_type']==role
                    and (m['order'],m['K'],m['M'],m['angle_deg'])==(order,65,7,90)
                    and coverage['index_sha256']==spec['index_sha256'] and idx['phase']=='full_section'
                    and idx['completed']==idx['total']==need==coverage['completed_blocks']
                    and idx['contract_sha256']==coverage['contract_sha256'],'Incomplete signed M7 reaction root')
            fold.trusted_parent(m)
            for parts in (idx['members']['force'],):
                shards.update(str(Path(spec['index']).parent/t['file']) for t in parts)
            obj['levels'][order]=dict(x=x,m=m,e=e,index=pointer,receipt=dict(producer=src['producer'],
                field_sha256=spec['field_sha256'],full_H_index=spec['index_sha256'],x_sha256=m['x_sha256']))
    fetch(a,src['producer'],sorted(shards),tmp)
    for obj in fields.values():
        for v in obj['levels'].values():
            ir=json.loads(v['index'].read_bytes())
            g=np.zeros_like(v['x'])
            end=0
            for part in ir['members']['force']:
                path=v['index'].parent/part['file']
                require(part['start']==end and end<part['stop']<=g.size and path.name==part['sha256']+'.npz' and
                        radial.sha(path)==part['sha256'], 'Signed force shard layout or bytes changed')
                with np.load(path,allow_pickle=False) as z:
                    values=z['values']
                    require(values.dtype==g.dtype and values.shape==(part['stop']-end,) and np.isfinite(values).all(),
                            'Incomplete original M7 force')
                    g[end:part['stop']]=values
                end=part['stop']
            require(end==len(g),'Missing signed M7 physical force components')
            v['force']=g
    return fields


def measured_metric(a,spec,model,tmp):
    producer=spec['producer']
    run,att,case,_,_=producer.split('/')
    folder=a.base/'results'/'runs'/run/f'extension-{att}-{case}'
    f=folder/'run.json'
    m=json.loads(f.read_bytes())
    require(radial.sha(f)==spec['manifest_sha256'] and str(m['run_id'])==run and m['source_sha']==spec['source_sha']
            and m['case']==case and m['script_sha256']==spec['entry_sha256'] and m['solver_step']=='success',
            'Wrong registered M9 metric producer')
    prefix='reference_matrices/'+spec['identity']+'/'
    names=[n for n in m['outputs'] if n.startswith(prefix)]
    transfer='actual_M7_to_M9_transfer.json'
    local,proof=fetch(a,producer,names+[transfer],tmp)
    require(proof['members'][transfer]==spec['transfer_sha256'] and proof['members'][prefix+'index.json']==spec['index_sha256'],
            'Different M9 transfer or assembled matrix')
    t=json.loads((local/transfer).read_bytes())
    ref=t['shared_native_reference']
    matrices,audit=take_metric(local,spec['identity'],model.size)
    H=matrices.pop('direct')
    require(not matrices and ref['identity']==spec['identity'] and
            ref['reference_h_mm']==audit['reference_h_mm']==model.h==.024 and
            audit['raw_native_grid']==ref['raw_native_grid'] and audit['completed_native_rows']==len(model.grid.q)==616 and
            t['natural_metric_sha256']==ref['M9_reference_sha256']==radial.digest(H)==spec['matrix_sha256']
            and H.shape==(3720,3720) and np.array_equal(H,H.T) and np.isfinite(H).all(),'Changed M9 matrix or coordinates')
    probes=reference_probes(model.size)
    Hv=model.hessian_action(np.zeros(model.size))
    error=max_relative(H@probes,np.column_stack([Hv(v) for v in probes.T]))
    require(error<=1e-8,'Archived full native metric failed three physical Hessian actions')
    return H,dict(producer=producer,identity=spec['identity'],reference_h_mm=model.h,
                  matrix_sha256=radial.digest(H),native_three_action_relative=error,
                  native_grid_raw_equal=grid_identity(model)==audit['raw_native_grid'],new_natural_matrix_rows=0)


def models(a,p,oldplan,roots,tmp):
    fp=a.fold_plan
    base=fold.FreeShell(a.cache,*fp['original_grid'],fp['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5=fold.nested_shell(base,65)
    m5._geom=fold.Q151Geometry.from_cache(a.cache)
    angular=prior.angular_center.angular
    old,_=angular.build(m5,7)
    new,structure=angular.build(old,9)
    old._reference,source7=prior.actual_reference(a,old,oldplan['actual_M7_reference'],tmp)
    new._reference,source9=measured_metric(a,p['actual_M9_reference'],new,tmp)
    ids=new.angular_parent_indices
    v=reference_probes(old.size)
    eq=max_relative(new._reference[np.ix_(ids,ids)]@v,old._reference@v)
    jets=angular.audit_new_jets(new,7)
    require(len(ids)==old.size==2940 and new.size==3720 and jets['cartesian_coordinates']==780 and eq<=1e-8,
            'Changed axial basis or natural reference restriction')
    options=SimpleNamespace(maxiter=0,stationarity=radial.GATE)
    solver=fold.PathSolver(new,options)
    off,rows,_,_,_,lift,D,_=solver.control(90.,True)
    require(D.shape==(3720,3712),'Incorrect complete M9 fixed section')
    embeds,report,rules={},{},{}
    actions=old._reference@v
    for role,src in roots.items():
        y,transfer=angular.embed(old,new,src['x'],90.)
        require(np.array_equal(y[ids],src['x']) and np.count_nonzero(np.delete(y,ids))==0 and
                np.max(abs(off+rows@y-[src['m']['C_mm'],0.]))<=1e-8 and np.max(abs(new.gauge@y))<=1e-8,
                'Angular embedding changed the field, material harmonics or gauge')
        embeds[role]=y
        report[role]=dict(transfer=transfer,old_x_sha256=src['m']['x_sha256'],embedded_M9_sha256=radial.digest(y),rules={})
        for order,level in src['levels'].items():
            witness=branch.inputs.physical_witness(old,level['x'],level,actions)
            rule,gauss=branch.polynomial(radial.RadialRule(old._geom,order,128,16 if order==3 else 32),
                                          old._geom,level['m']['axes'])
            require(rule.meta==level['m']['axes'] and (order not in rules or rule.meta==rules[order].meta),
                    'The two original material rules do not coincide')
            rules[order]=rule
            report[role]['rules'][str(order)]=dict(witness=witness,material_coordinates=gauss)
    radial.save(a.out/'common_wall_M9_embedding.json',dict(retained=source7,new_reference=source9,
                new_angular_jets=jets,structure=structure,retained_native_action_relative=eq,states=report))
    return (old,new,off,rows,lift,D,grid_identity(new),rules),embeds

