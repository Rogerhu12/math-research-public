"""Summarize one actual Run152 family folder without exporting coordinate or mesh arrays."""
import hashlib,gzip,json
from pathlib import Path


def select(d,keys):
    return {k:d[k] for k in keys if isinstance(d,dict) and k in d}


def identity(path,root):
    h=hashlib.sha256();size=0
    with path.open('rb') as file:
        for block in iter(lambda:file.read(1<<17),b''):
            h.update(block);size+=len(block)
    return dict(path=path.relative_to(root).as_posix(),bytes=size,sha256=h.hexdigest())


def read(path):
    try:return json.loads(path.read_bytes())
    except (OSError,ValueError,UnicodeError) as error:return dict(read_error=str(error))


def addr(x):
    if not isinstance(x,dict):return x
    return [x.get('chart'),x.get('a'),x.get('u'),x.get('vertex'),
            x.get('grid','closed_mesh'),x.get('probe_vertex'),x.get('t')]


def witness_rows(probes):
    return [[p['topology'].get('nodes'),p['topology'].get('material_address_sha256')]
            for p in probes]


def actual_witness(fields):
    station=fields.get('station')
    if station:
        station=dict(address=addr(station.get('address')),matrix=station.get('matrix'))
    return dict(fixed_packet_station=station,
                whole_initial_PL_witness=fields.get('whole_initial_PL_witness'),
                current_probe_identities=witness_rows(fields.get('probes',[])))


def measured(d):
    out={}
    for mode in ('native','doubled'):
        m=(d or {}).get(mode)
        if not m:continue
        e=m.get('extrema',{});pts={v['phase']:v for v in m.get('actual_extreme_addresses',[])}
        q=dict(n=m.get('completed'),D0=m.get('initial_mesh_D'))
        for k,path in [('fixed_gram','whole'),('principal_absmax','principal'),('ordered_inverse','ordered')]:
            h=e.get(k,{})
            t=h.get('maximum_phase');r=pts.get(t,{}).get(path)
            location=([addr(z) for z in r] if isinstance(r,list) else addr((r or {}).get('address')))
            q[k]=[h.get('maximum'),t,location]
        end=(m.get('phases') or [{}])[-1]
        q['last']=select(end,('phase','fixed_gram','principal_absmax','ordered_inverse','held_ratio','grip_ratio',
                             'grip_motion','marked_whole_PL_distance','required_radius_from_sampled_D','required_radius_from_design_D_upper','quotient_lower','area_min','face_orientation_errors','position_departure'))
        if end.get('phase') in pts:
            q['last_physical_witness']=actual_witness(pts[end['phase']])
        out[mode]=q
    return out


def stage(p,root):
    d=read(p)
    rec=select(d,('family','stage','level','id','seed','parent','status','score','requested_phases',
                  'optimization_returned','errors','read_error'))
    f=d.get('field') or {}
    if f:rec['field']=dict(word=(f.get('field_identity') or f).get('sha256'),archive=f.get('archive'))
    rec['measurements']=measured(d.get('measurements'))
    if 'history' in d:
        rows=d['history'];rec['solver']=dict(iterations=len(rows),accepted=sum(r['accepted_scale']>0 for r in rows),
            last=None if not rows else select(rows[-1],('objective_after','peak_gram','principal_absmax',
                                                        'ordered_training_inverse','lsmr_iterations','accepted_scale',
                                                        'position_departure','position_witness','geometry_relative_violation_before',
                                                        'geometry_relative_violation_after','finite_geometry_feasible',
                                                        'restoring_geometry','signed_ball_shortfall','signed_ball_worst','geometry_trials')))
    for k in ('vs_original','vs_preceding_refit'):
        if d.get(k):rec[k]=select(d[k],('phases','six_jet_max'))
    return dict(identity=identity(p,root),record=rec)


def summarize(out,family=None,terminal=False):
    root=Path(out);folder=root/'terminal'/'closed-body-mesh'
    res=dict(schema='run152-r1193-whole-fixed-metric-receipt-v1',family=family,stage=[],frozen=[],refit=[],terminal=None)
    res['address_columns']=['chart','a','u','vertex','grid','probe_vertex','material_clock_t']
    res['probe_columns']=['nodes','material_address_sha256']
    res['probe_order']=['current_packet']
    for k,pattern in [('stage','stage-*-return.json'),('frozen','frozen-level-*-return.json'),
                      ('refit','fixed-metric-refit-*-return.json')]:
        res[k]=[stage(p,root) for p in sorted(root.glob(pattern))]
        if family is None and res[k]:res['family']=res[k][0]['record'].get('family')
    for k,name in [('frozen_target','original-metric.json'),('family_end','family-return.json')]:
        p=root/name
        if p.is_file():
            d=read(p);rec=select(d,('family','source_stage','status','terminal_choice','terminal_errors',
                                   'requested_phases','requested_meshes','current_carrier','grip_transition','clock','feature','geometry_scope','volume_objective','finite_geometry_method','read_error'))
            target=d.get('original_target') or d.get('target') or {}
            rec['target_sha256']=target.get('sha256') if isinstance(target,dict) else target
            if isinstance(target,dict):
                rec['target_definition']=target.get('definition')
                rec['target_topology']=select(target.get('witness_grid'),('vertices','faces','edges','euler','components','wrong_edge_incidence','wrong_edge_orientation','face_i32_sha256'))
            f=d.get('terminal_field') or d.get('immutable_word') or {}
            rec['field']=select(f,('archive','field_identity'))
            res[k]=dict(identity=identity(p,root),record=rec)
    if not folder.is_dir():return res
    idx=folder/'closed-geometry-index.json';d=read(idx) if idx.is_file() else {}
    files=sorted(folder.glob('phase-*-geometry.json'));meshes=sorted(folder.glob('phase-*.ply.gz'))
    rows=[read(p) for p in files];q=dict(index_returned=idx.is_file(),geometry_reports=len(files),meshes=[])
    if idx.is_file():
        q.update(identity=identity(idx,root),**select(d,('completed_phases','requested_phases','requested_meshes',
                   'initial_mesh_D','extrema','errors','sampling_scope','read_error')))
    elif rows:
        q['latest']={k:select((rows[-1].get(k) or {}).get('whole',{}),('phase','fixed_gram','principal_absmax',
                      'held_ratio','ordered_inverse','quotient_lower','possible_contacts')) for k in ('native','doubled')}
    if terminal or idx.is_file():
        q['detail_files']=[dict(phase=a.get('phase'),**identity(p,root)) for p,a in zip(files,rows)]
        q['phase_errors']=[select(a,('phase','errors','read_error')) for a in rows if a.get('errors') or a.get('read_error')]
        q['worst_addresses']={}
        q['current_probe_nodes_sha256_by_phase']={}
        q['measured_terminal_evidence']={}
        for mode in ('native','doubled'):
            valid=[a for a in rows if mode in a]
            if not valid:continue
            out={}
            for key,where in [('fixed_gram','original_initial_relative_gram'),('principal_absmax','principal_absmax'),
                              ('ordered_inverse','ordered_witness')]:
                rr=[a for a in valid if isinstance(a[mode]['whole'].get(key),(float,int))]
                if not rr:continue
                a=max(rr,key=lambda z:z[mode]['whole'][key]);p=a[mode]
                place=p['geometry'].get(where) if key=='ordered_inverse' else (p['forms'].get(where) or {}).get('address')
                out[key]=[p['whole'][key],a['phase'],[addr(u) for u in place] if isinstance(place,list) else addr(place)]
            q['worst_addresses'][mode]=out
            q['current_probe_nodes_sha256_by_phase'][mode]=[
                [a['phase'],*witness_rows(a[mode]['forms'].get('probe_reports',[]))] for a in valid]
            selected={valid[0].get('phase'),valid[-1].get('phase'),*(v[1] for v in out.values())}
            notes=[]
            for a in valid:
                if a.get('phase') not in selected:continue
                f,g=a[mode]['forms'],a[mode]['geometry']
                rows3={k:[r.get('value'),addr(r.get('address'))] for k,r in f.get('all_three_fixed_rows',{}).items()}
                item=actual_witness(dict(station=f.get('fixed_packet_station'),probes=f.get('probe_reports',[]),
                                         whole_initial_PL_witness=g.get('whole_initial_PL_witness')))
                item.update(phase=a['phase'],all_three_fixed_rows=rows3,geometry_design=g.get('geometry_design'),
                            design_normal_balls=g.get('normal_balls_design_D_upper'))
                notes.append(item)
            q['measured_terminal_evidence'][mode]=notes
    declared={Path(a['path']).name:a for a in d.get('meshes',[])}
    for p in meshes:
        row=identity(p,root);a=declared.get(p.name,{})
        if a:row.update(select(a,('phase','ply_bytes','ply_sha256','vertex_le_f64_sha256')))
        if terminal or idx.is_file():
            h=hashlib.sha256();sz=0
            try:
                vh=hashlib.sha256()
                with gzip.open(p,'rb') as f:
                    count=None
                    while True:
                        line=f.readline(4096)
                        if not line or not line.endswith(b'\n'):
                            raise ValueError('incomplete original PLY header')
                        h.update(line);sz+=len(line)
                        if line.startswith(b'element vertex '):
                            count=int(line.split()[2])
                        if line==b'end_header\n':
                            break
                    if count is None or count<0 or 24*count>=5_000_000:
                        raise ValueError('invalid original PLY vertex count')
                    remaining=count*24
                    while remaining:
                        block=f.read(min(1<<17,remaining))
                        if not block:raise ValueError('short original PLY vertex payload')
                        remaining-=len(block);vh.update(block);h.update(block);sz+=len(block)
                    for block in iter(lambda:f.read(1<<17),b''):
                        h.update(block);sz+=len(block)
                row['actual_ply_sha256']=h.hexdigest();row['actual_ply_bytes']=sz
                row['actual_vertex_le_f64_sha256']=vh.hexdigest()
                if a:row['agrees_with_index']=(row['bytes']==a['bytes'] and row['sha256']==a['sha256']
                                                    and sz==a['ply_bytes'] and h.hexdigest()==a['ply_sha256']
                                                    and vh.hexdigest()==a['vertex_le_f64_sha256'])
            except (OSError,EOFError,ValueError) as error:row['read_error']=str(error)
        q['meshes'].append(row)
    res['terminal']=q
    return res

base_stage=stage

def stage(path,root):
    result=base_stage(path,root)
    history=read(path).get("history")
    if not isinstance(history,list):return result
    solver=result["record"].setdefault("solver",{})
    linear=("iteration","lsmr_iterations","lsmr_stop","lsmr_augmented_residual",
        "lsmr_augmented_normal_residual","lsmr_operator_norm","lsmr_condition_estimate","accepted_scale")
    solver["linear_history_columns"]=list(linear)
    solver["actual_linear_history"]=[[row.get(key) for key in linear] for row in history]
    solver["geometry_history_columns"]=["iteration","accepted_direction","number_of_bundle_attempts",
        "best_reported_full_model_gap","original_gauss_newton_position_trial",
        "last_direction_position_trial","actual_position_departure"]
    returned=[]
    for row in history:
        bundles=row.get("geometry_bundle",[])
        gaps=[b["full_model_gap"] for b in bundles if b.get("full_model_gap") is not None]
        returned.append([row.get("iteration"),row.get("accepted_direction"),len(bundles),
            min(gaps) if gaps else None,row.get("original_gauss_newton_position_trial"),
            row.get("position_trial"),row.get("position_departure")])
    solver["actual_geometry_history"]=returned
    if history:
        solver["last_temporal_blocks"]=history[-1].get("temporal_preconditioner")
        bundles=history[-1].get("geometry_bundle",[])
        columns=("scaled_proximal_parameter","value_at_preferred","affine_model_value",
            "full_model_primal","full_model_dual","full_model_gap","simplex_gap",
            "bundle_converged","bundle_size","oracle_calls","dual_iterations",
            "curvature_material_phase_points","signed_ball_rows","position_envelope",
            "declared_multiplier","stall_multiplier","zero_gradient","no_extra_direction")
        solver["last_geometry_bundle_columns"]=list(columns)
        solver["last_geometry_bundles"]=[[b.get(key) for key in columns] for b in bundles]
        solver["last_geometry_bundle_witnesses"]=[b.get("witness") for b in bundles]
    return result
