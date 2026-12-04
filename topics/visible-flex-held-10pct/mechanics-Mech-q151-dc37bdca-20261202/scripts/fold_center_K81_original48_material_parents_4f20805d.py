"""Restore the actual 30-degree K81/M9 center, its full tangents and measured 35-column border."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_original48_K81_M9_material_work_inputs_4f20805d as screen
import fold_K81_48ring_registered_material_space_4f20805d as material
import fold_center_K81_48ring_material_border_4f20805d as border
import fold_actual_wall_angular_first_variation_4f20805d as source

branch, radial, fold, cp = source.branch, source.radial, source.fold, source.cp
require=fold.require
archive=SimpleNamespace(spectrum=screen.fetch)


def prepare(a,p,tmp):
    path=a.base/p['screen_plan']
    require(radial.sha(path)==p['screen_plan_sha256'],'Changed original material work registration')
    survey=json.loads(path.read_bytes())
    require(survey['actual']['producer']==p['center']['producer'] and survey['x_sha256']==p['center']['x_sha256']
            and survey['h_mm']==p['center']['h_mm'] and survey['C_mm']==p['center']['C_mm']
            and survey['degree']==a.angle==30 and survey['K']==81 and survey['M']==9
            and survey['fold_plan_sha256']==a.plan_sha,'Different old source field or control')
    plan,levels,digest=screen.read_center(a,survey,tmp)
    mf,old_digest=source.header(a,survey['actual'])
    require(digest==old_digest and plan==a.fold_plan,'Different original 30-degree form')
    parents={}
    all_files=[]
    indexes={}
    for order in (3,5):
        label='G'+str(order)
        x,m,e,g=levels[order]
        idx=label+'/states/blocks/full_section/index.json'
        indexes[order]=idx
        all_files.extend(n for n in mf['outputs'] if n.startswith(str(Path(idx).parent)+'/'))
        require(m['source_sha256']==branch.enhanced.source_id(a,plan) and
                m['angular_extension_contract']==p['center']['contract'] and
                m['latest_observation']['all_fixed_coefficients']==4624 and m['x_sha256']==radial.digest(x),
                'Original source operators or fixed section changed')
    root,proof=screen.fetch.fetch_members(a,survey['actual']['producer'],sorted(set(all_files)),tmp)
    require(proof['receipt_sha256']==digest, 'Wrong complete physical parent')
    for order,idx in indexes.items():
        label='G'+str(order)
        x,m,e,g=levels[order]
        index=root/idx
        data=json.loads(index.read_bytes())
        require(survey['members'][idx]==radial.sha(index) and
                data['contract_sha256']==m['source_block_coverage']['full_section']['contract_sha256'] and
                data['completed']==data['total']==(328 if order==3 else 556) and
                all(proof['members'][str(Path(idx).parent/shard['file'])]==shard['sha256']
                    for series in data['members'].values() for shard in series),
                'A saved physical accumulator no longer matches its original source block chain')
        state_files=[n for n in survey['members'] if n.startswith(label+'/states/') and 'blocks/' not in n]
        require(len(state_files)==1,'Ambiguous original state')
        parents[order]=dict(x=x,m=m,e=e,index=index,receipt=dict(producer=survey['actual']['producer'],
            manifest_sha256=digest,full_H_index=survey['members'][idx],progress_sha256=survey['members'][label+'/progress.json'],
            npz_sha256=survey['members'][state_files[0]]))
    # Keep the one PathSolver already constructed to recover the original two physical lifts.
    # The previous K65/35-column arrays have already been validated and combined in the K81 archive.
    solvers=[]
    def remember_solver(*args):
        solver=screen.fold.PathSolver(*args)
        solvers.append(solver)
        return solver
    old_model=border.bound(screen.old_model,fold=SimpleNamespace(**dict(vars(screen.fold),PathSolver=remember_solver)),
                           prior_material_borders=lambda a,p,tmp:None)
    old,D,_,rules,records=old_model(a,survey,plan,levels,tmp)
    require(len(solvers)==1 and old.size==4632,'The original natural section was not restored')
    oldlift=solvers.pop().control(a.angle,True)[5]
    signed=p['material_coordinates']
    saved_root,sha=screen.fetch.fetch_members(a,signed['producer'],list(signed['members']),tmp)
    require(sha['receipt_sha256']==signed['manifest_sha256'] and sha['members']==signed['members'],
            'Different measured material border')
    pair=json.loads((saved_root/'measured_material_work_pair.json').read_bytes())
    chart=json.loads((saved_root/'material_coordinate_replay.json').read_bytes())
    reg=chart['measured_native_borders']
    require(pair['actual']==survey['actual'] and pair['original_x_sha256']==survey['x_sha256'] and
            pair['h_mm']==survey['h_mm'] and pair['C_mm']==survey['C_mm'] and
            pair['independently_rejected_both_sources']==p['independent_phase_labels'] and
            pair['native_resolved_directions']==24 and pair['retained_physical_dimension']==4632 and
            chart['source_snapshot_sha256']==survey['material_source'] and
            reg['direct_K81_metric_sha256']==survey['native_reference']['matrix_sha256']==radial.digest(old._reference)
            and chart['native_reference_h_mm']==reg['reference_h_mm']==old.h==.05 and
            reg['completed']==35 and reg['new_K81_rows']==912 and reg['prior_overlap_used'] and
            reg['physical_HVP_relative_with_shared_rows']<2e-8 and
            signed['members'][reg['index_file']]==reg['index_sha256'],
            'Changed measured K81 rank, units or natural source columns')
    resolution=None
    for order in (3,5):
        obs=json.loads((saved_root/f'G{order}_measured_material_work.json').read_bytes())
        require(obs['center_x_sha256']==survey['x_sha256'] and
                [v['angle'] for v in obs['actual_work']]==list(material.phase.DEGREES) and
                [v['angle'] for v in obs['actual_work'] if v['engineering_stationarity_excluded']]==p['independent_phase_labels'],
                'Different source first variations')
        flags=np.array([v['natural_normalized'] for v in obs['actual_work']],bool)
        require(resolution is None or np.array_equal(flags,resolution),'The two source phase subsets differ')
        resolution=flags
    with np.load(saved_root/reg['index_file'],allow_pickle=False) as z:
        B=z['columns'].copy()
        require(B.shape==(4667,35) and np.isfinite(B).all() and int(z['done'])==35 and
                str(z['contract'])==reg['contract'] and radial.digest(B)==reg['columns_sha256'],
                'Different saved full reference columns')
    native,geometry=material.phase.extend(old)
    saved=dict(units=np.asarray(chart['geometry']['coordinate_units']),resolved=resolution,native_border=B)
    rank=dict(columns=[dict(native_reference_resolved=bool(v)) for v in resolution])
    model,off,rows,lift,allowed,_,report=material.full_space(old,native,D,oldlift,saved,rank,a.angle)
    x=parents[3]['x']
    y=np.r_[x,np.zeros(24)]
    jets=[cp.max_relative(v,u) for v,u in zip(cp.sampled_jets(old,x),cp.sampled_jets(model,y),strict=True)]
    require(max(jets)<=1e-9 and np.array_equal(y[:4632],x) and np.all(y[4632:]==0.) and
            max(abs(off+rows@y-[survey['C_mm'],0.]))<1e-8 and max(abs(model.gauge@y))<1e-8,
            'Original field changed under physical inclusion')
    report.update(original_center=p['center'],direct_K81_reference=survey['native_reference'],
                  measured_material_coordinates=signed,source_witnesses=records,embedded_six_jets=jets,
                  true_35_source_jet_replay=geometry['true_snapshot_replay_max_by_jet'],
                  source_reference_columns_reassembled=0)
    radial.save(a.out/'material_registration.json',report)
    return (model,off,rows,lift,allowed,y,cp.grid_identity(old),rules),parents
