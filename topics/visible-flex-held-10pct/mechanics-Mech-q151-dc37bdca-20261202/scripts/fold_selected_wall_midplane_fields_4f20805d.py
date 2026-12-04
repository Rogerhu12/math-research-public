"""Recover selected measured well or saddle fields for odd-angle midsurface peak evaluation."""
import numpy as np

import fold_actual_wall_angular_first_variation_4f20805d as previous
from fold_actual_wall_midplane_angular_peaks_4f20805d import signed

radial,fold,cp,half,require=previous.radial,previous.fold,previous.cp,previous.half,previous.require


def fields(a,p,tmp):
    request=signed(a.base/p['first_variation_plan'],p['first_variation_plan_sha256'])
    output=signed(a.base/p['angular_result'],p['angular_result_sha256'])
    require(request['degree']==output['angle_deg']==90 and request['K']==output['K'] and output['M']==5 and
        request['h_mm']==output['h_mm'] and output['request_sha256']==p['first_variation_plan_sha256'] and
        output['held_pair_difference']['both_registered_fields_first_order_256'],'Different preceding actual angular union')
    physical=signed(a.base/request['model_plan'],request['model_plan_sha256'])
    grid=physical['original_grid']
    require(grid==output['original_grid']==[64,128,25,5],'Different registered physical material ring')
    spec=request['actual_pair']
    mf,manifest=previous.header(a,spec)
    require(output['source_manifest']==manifest,'Physical root manifest changed')
    roles={role for role,v in output['points'].items() if v['composite256']['fixed_section_and_released_C_first_order']
           and not v['observable_changes']['mid_abs']['adjacent_2pct']}
    require(roles and {role:spec['states'][role]['x_sha256'] for role in roles}==p['measured_failing_fields'],
            'Different measured unresolved midsurface peaks')
    data={}
    names=[spec['report']]
    for role in sorted(roles):
        spec0=spec['states'][role]
        names+= [spec0['field'],spec0['progress']]
    root,proof=half.archive.fetch_members(a,spec['producer'],names,tmp)
    report=signed(root/spec['report'],spec['report_sha256'])
    base=fold.FreeShell(a.cache,*grid,physical['seed_h_mm'],grid_dir=a.grid_dir/'native')
    model=fold.nested_shell(base,request['K'])
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    fold.wall(model,request['h_mm'])
    theta=np.deg2rad(90.)
    off,rows=model.projected_equator(theta)
    rules=[]
    for role in sorted(roles):
        s0=spec['states'][role]
        target=report['points'][role]['G5']
        require(target['npz_sha256']==s0['npz_sha256']==proof['members'][s0['field']] and
            target['state']==s0['field'] and target['x_sha256']==s0['x_sha256']==mf['outputs'][s0['field']]['npy_raw_payload_sha256']['x.npy'],
            'Wrong physical root payload')
        x,m,e=cp.load_state(root/s0['field'],s0['npz_sha256'],fold.SCHEMA,request['model_plan_sha256'])
        doc=signed(root/s0['progress'],s0['progress_sha256'])
        require(m['x_sha256']==doc['x_sha256']==s0['x_sha256']==output['points'][role]['actual_x_sha256'] and
            m['K']==request['K'] and m['M']==5 and m['h_mm']==request['h_mm'] and
            m['angle_deg']==90 and m['order']==5 and m['latest_observation']['radial_type']==role and
            np.max(abs(np.asarray(m['original_ring_q'])-model.grid.q[model.rings]))<1e-13 and
            max(abs(off+rows@x-[m['C_mm'],0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,'Wrong ring, phase, amplitude or body frame')
        fold.trusted_parent(m)
        values=cp.sampled_jets(model,x)
        jet_error=[cp.max_relative(a,b) for a,b in zip(values,e['jets'],strict=True)]
        require(max(jet_error)<1e-9 and cp.max_relative(rows,e['control_rows'])<=1e-10 and cp.max_relative(model.gauge,e['gauge'])<=1e-9,
                'The signed source material jets or physical control map differ')
        point=output['points'][role]
        change=point['observable_changes']['mid_abs']
        require(point['composite256']['fixed_section_and_released_C_first_order'] and change['adjacent_2pct'] is False and
            change['relative_to_abs_256']>.02 and change['composite_256']==point['composite256']['mid_abs'],
            'Requested physical point did not have an unresolved membrane peak')
        data[role]=dict(x=x,field=dict(role=role,x_sha256=s0['x_sha256'],npz_sha256=s0['npz_sha256'],jet_relative=jet_error),
            doc=dict(h_mm=m['h_mm']),coarse=change['composite_256'],observed_128_256_relative=change['relative_to_abs_256'])
        r,_=previous.branch.polynomial(radial.RadialRule(model._geom,5,128,32),model._geom,m['axes'])
        rules.append(r)
    require(len(rules)==len(roles) and all(r.meta==rules[0].meta for r in rules),'Different physical source coordinates')
    return model,rules[0],data,p['angular_result_sha256']
