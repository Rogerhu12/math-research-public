"""Check the odd source orbit of two actual angularly enriched reaction roots at the same wall."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import fold_actual_wall_angular_first_variation_4f20805d as original
import fold_common_h005_actual_K65_M5_to_M7_4f20805d as production
from fold_K65_angular_deformed_border_4f20805d import bound

fold,radial,half,cp = original.fold,original.radial,original.half,original.cp
branch,require,header = original.branch,original.require,original.header
measured,difference = original.measured,original.difference


def read_fields(a,p,tmp):
    s=p['actual_pair']
    mf,manifest=header(a,s)
    names=[s['report']]
    for q in s['states'].values():
        names.extend(q[k] for k in ('field','progress','index'))
    root,proof=half.archive.fetch_members(a,s['producer'],names,tmp)
    require(proof['receipt_sha256']==manifest and proof['members'][s['report']]==s['report_sha256'],'Wrong paired source report')
    report=json.loads((root/s['report']).read_bytes())
    require(report['common_wall_barrier']['real_pair_both_rules'] and report['angle_deg']==p['degree'] and
            report['actual_h_mm']==p['h_mm'] and report['target_K']==p['K'] and report['M']==p['M'] and
            report['native_grid']==a.fold_plan['original_grid'],'Wrong wall, model or measuring rings')
    fields={}
    shapes={'force':(3*(2*p['M']+1)*p['K']+15,), 'force_bend':(3*(2*p['M']+1)*p['K']+15,), 'totals':(4,), 'strain':(3,)}
    names=set()
    for role,q in s['states'].items():
        v=report['points'][role]['G5']
        require(v['state']==q['field'] and v['npz_sha256']==q['npz_sha256']==proof['members'][q['field']] and
            v['x_sha256']==q['x_sha256']==mf['outputs'][q['field']]['npy_raw_payload_sha256']['x.npy'] and
            proof['members'][q['progress']]==q['progress_sha256']==v['progress_sha256'],'Wrong signed physical root')
        x,m,e=cp.load_state(root/q['field'],q['npz_sha256'],fold.SCHEMA,a.plan_sha)
        d=json.loads((root/q['progress']).read_bytes())
        require(m['x_sha256']==d['x_sha256']==q['x_sha256'] and m['source_sha256']==a.source_kernels and
                m['mode']=='reaction_root' and m['latest_observation']['radial_type']==role and
                m['order']==5 and m['K']==p['K'] and m['M']==p['M'] and m['angle_deg']==p['degree'] and
                m['h_mm']==p['h_mm'] and m['C_mm']==v['C_mm'] and len(x)==shapes['force'][0],
                'Different target order, root, material wall or state')
        fold.trusted_parent(m)
        index=root/q['index'];ir=json.loads(index.read_bytes());cov=m['source_block_coverage']['full_section']
        require(ir['phase']=='full_section' and ir['completed']==ir['total']==cov['completed_blocks']==556 and
                ir['contract_sha256']==cov['contract_sha256'] and proof['members'][q['index']]==q['index_sha256']==cov['index_sha256'],
                'Incomplete or different actual G5 even-orbit first variation')
        for k in shapes:
            names.update(str(Path(q['index']).parent/i['file']) for i in ir['members'][k])
        fields[role]=dict(x=x,m=m,e=e,index=index,ir=ir,q=q)
    half.archive.fetch_members(a,s['producer'],sorted(names),tmp)
    for field in fields.values():
        arrays={}
        for k,shape in shapes.items():
            flat=np.zeros(int(np.prod(shape)))
            done=0
            for part in field['ir']['members'][k]:
                path=field['index'].parent/part['file']
                require(path.name==part['sha256']+'.npz' and radial.sha(path)==part['sha256'] and
                        part['start']==done and done<part['stop']<=len(flat),'Changed signed first-variation part')
                with np.load(path,allow_pickle=False) as z:
                    v=z['values'];require(v.dtype==flat.dtype and v.shape==(part['stop']-done,) and np.isfinite(v).all(),
                            'Wrong stored physical vector')
                    flat[done:part['stop']]=v
                done=part['stop']
            require(done==len(flat),'Incomplete force, energy or peak')
            arrays[k]=flat.reshape(shape)
        e,b,area,_=arrays['totals']
        raw=dict(energy_J=e/1000,membrane_J=(e-b)/1000,bending_J=b/1000,min_area_ratio=float(area))
        raw.update(dict(zip(half.PEAKS,arrays['strain'].tolist(),strict=True)))
        o=field['m']['latest_observation']
        for k,v in raw.items():
            require(abs(v-o[k])<=max(2e-18,1e-12*abs(o[k])),'Different original observed '+k)
        field['even']=dict(gradient=arrays['force'],gradient_bend=arrays['force_bend'],observables=raw)
    return fields,manifest


def run(a,p,tmp):
    a.plan_sha=p['model_plan_sha256']
    f=a.base/p['model_plan']
    require(radial.sha(f)==a.plan_sha and all(radial.sha(a.base/k)==s for k,s in p['operators'].items()),
            'Different material plan or physical operators')
    a.fold_plan=json.loads(f.read_bytes())
    grid=a.fold_plan['original_grid']
    require(a.fold_plan['angle_deg']==p['degree'] and p['K']>=grid[2] and p['h_mm']>0 and grid[3]==5,
            'Wrong original C/S material controls')
    a.source_kernels=(fold if grid[0]==64 else branch.enhanced).source_id(a,a.fold_plan)
    fields,manifest=read_fields(a,p,tmp)
    base=fold.FreeShell(a.cache,*grid,a.fold_plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    model=fold.nested_shell(base,p['K']);model._geom=fold.Q151Geometry.from_cache(a.cache)
    require(p['K']==65 and p['M']==7 and grid==[64,128,25,5] and p['degree']==90,
            'Different 64-ring angular continuation')
    model,structure=production.angular_center.angular.build(model,p['M'])
    require(structure['old_size']==2160 and structure['new_size']==model.size==2940 and
            structure['new_cartesian_coordinates']==780,'Changed angular physical space')
    H,provenance=production.actual_reference(a,model,p['actual_M7_reference'],tmp)
    model._reference=H
    actions=H@cp.reference_probes(model.size)
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,rows,_,_,_,lift,D,_=solver.control(p['degree'],True)
    require(D.shape==(model.size,model.size-8),'Wrong original full fixed section')
    fold.wall(model,p['h_mm'])
    points={}
    for role,src in fields.items():
        x,m=src['x'],src['m']
        witness=branch.inputs.physical_witness(model,x,src,actions)
        rule=radial.RadialRule(model._geom,5,128,32)
        even,axes=branch.polynomial(rule,model._geom,m['axes'])
        gate=m['solver_tolerances']
        left=measured(src['even'],D,lift,gate,src)
        obs=m['latest_observation']
        require(left['fixed_section_and_released_C_first_order'] and abs(left['signed_C_force_N']-obs['force_N'])<=1.e-9
            and abs(left['section_l2']-obs['projected_l2'])<=max(1.e-9,1.e-6*abs(obs['projected_l2'])),
            'Signed 128-point first variation did not replay')
        folder=a.out/role
        half.restore_half(a,folder,a.resume,tmp)
        identity=dict(request_sha256=a.request_sha,source_manifest=manifest,registered_field=m['x_sha256'],
            state_file_sha256=src['q']['npz_sha256'],complete_even_index_sha256=src['q']['index_sha256'])
        right=half.read_half(a,folder,model,x,even,identity,include_bend_gradient=True)
        merged=half.combine(src['even'],right)
        final=measured(merged,D,lift,gate,src)
        left['surface_abs']=max(left['exterior_abs'],left['interior_abs'])
        diffs={k:difference(left[k],final[k]) for k in (*half.ENERGIES,*half.PEAKS,'surface_abs','torque_Nm')}
        points[role]=dict(actual_x_sha256=m['x_sha256'],source_section_status_128=m['status'],
            held_shape_reference=witness,exact_angular_pair=axes,even128=left,
            odd128=right['observables'],composite256=final,observable_changes=diffs,
            physical_gradient_change_l2=float(np.linalg.norm(merged['gradient']-src['even']['gradient'])),
            signed_control_force_change_N=float(final['signed_C_force_N']-left['signed_C_force_N']),
            odd_numerical_receipt=right['block_receipt'])
        B=.168745121242193*(p['h_mm']/.6)**3
        barrier=None
        if all(k in points for k in ('saddle','minimum')):
            lo=points['saddle']['even128']['energy_J']-points['minimum']['even128']['energy_J']
            hi=points['saddle']['composite256']['energy_J']-points['minimum']['composite256']['energy_J']
            barrier=dict(energy_difference_J=difference(lo,hi),ratio_to_prescribed=difference(lo/B,hi/B),
                both_registered_fields_first_order_256=all(v['composite256']['fixed_section_and_released_C_first_order'] for v in points.values()))
        radial.save(a.out/'common_wall_angular_readback.json',dict(request_sha256=a.request_sha,source_manifest=manifest,
            original=p['actual_pair']['producer'],angle_deg=p['degree'],K=p['K'],M=p['M'],h_mm=p['h_mm'],original_grid=grid,
            stored_natural_metric=provenance,points=points,held_pair_difference=barrier,new_equilibria=0,
            new_spectra=0,composite256_radial_stability_or_fold_rank_measured=False))


if __name__=='__main__':
    bound(original.main,__file__=__file__,run=run)()
