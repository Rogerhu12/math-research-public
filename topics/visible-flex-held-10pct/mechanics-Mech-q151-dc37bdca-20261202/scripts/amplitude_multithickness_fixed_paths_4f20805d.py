"""Continue signed nonzero fixed amplitudes for four H150 thicknesses or the separate D150 shell."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_H060_signed_L2_path_segments_4f20805d as paths
import amplitude_multithickness_fixed_path_inputs_4f20805d as inputs
import amplitude_multithickness_L2_anchors_4f20805d as shared
import amplitude_multithickness_source_corrector_4f20805d as corrector
import amplitude_multithickness_source_geometry_4f20805d as geom
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=geom.require


def restore(a,contract,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different fixed-path reader')
    names=[n for n in mf['outputs'] if n in ('source.json','path_summary.json') or
        n.endswith(('/cursor.json','/first_block_validation.json','/progress.json','/point_result.json'))]
    root,proof=spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((root/'source.json').read_bytes())['contract']==contract,'Different physical path history')
    more=set()
    for n in names:
        obj=json.loads((root/n).read_bytes())
        if n.endswith('/cursor.json'):
            more.add(str(Path(n).parent/obj['file']))
        if n.endswith('/progress.json'):
            more.update([obj['field']['member'],obj['sample_witness']['file']])
    if more:
        root,_=spectrum.fetch_members(a,a.resume,sorted(more),tmp)
    for n in set(names)|more:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/n,dest)
    radial.save(a.out/'restore.json',dict(contract=contract,source_receipt=proof['receipt_sha256'],
        restored_members=len(more)+len(names)))


def axes(model,basis,rules):
    # Same exact numerical-layout definition as the signed natural-matrix producer.
    structure={k:basis[k] for k in ('original_globally_free_radial_K','retained_meridian_columns',
        'new_meridian_columns','retained_local_splines','inserted_shoulder_knot_indices','appended_complement_indices')}
    structure['parent_coefficient_indices']=model.parent_indices.tolist()
    outline=[dict(order=r.meta['order'],nt=r.meta['nt'],cap_panels=r.meta['cap_panels'],
        original_knots=r.meta['original_shoulder_knots_sha256'],
        edges={k:v['edges_sha256'] for k,v in r.meta['axes'].items()}) for r in rules]
    layout=sweeps.bank.layout(model)
    return [nested.signature(dict(layout=layout,physical_rule=r.meta,structure=structure)) for r in rules],outline


def work(a,p,tmp):
    anchor=geom.load_signed(a.base,p['original_anchor_plan'],p['original_anchor_plan_sha256'])
    old,_,prototype,basis=geom.hierarchy(a,anchor)
    hs=sorted({c['h_mm'] for c in anchor['cases']})
    require(len(hs)==len(anchor['cases']) and
        all(c['size']!='H150' or c['h_mm']!=.6 for c in anchor['cases']),
        'A previously completed H060 field overlaps this group')
    rules=[radial.RadialRule(old._geom,*r) for r in radial.RULES]
    numeric,outline=axes(prototype,basis,rules)
    routes=p['routes']
    require(len({r['degree'] for r in routes})==len(routes),'The same angle appears twice')
    pts={}
    origins={}
    for c in anchor['cases']:
        root=tmp/c['case_label']
        root.mkdir()
        pts.update(inputs.original(a,c,old,prototype,routes,root))
        for route in routes:
            key=(c['case_label'],route['degree'])
            origins[key]=inputs.incoming(a,p,c,route,tmp,prototype)
    modules=(inputs,shared,corrector,corrector.base,geom,sweeps,sweeps.bank,sweeps.registration,paths,
        shared.local,shared.local.deeper,shared.local.mer,radial,nested)
    dependencies={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in modules}
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),dependencies=dependencies,
        actual_originals={k:v['source'] for k,v in pts.items()},physical_rule=outline))
    restore(a,sig,tmp)
    dest=a.out/'path_summary.json'
    if dest.is_file():
        prior=json.loads(dest.read_bytes())
        require(prior['contract']==sig,'Different fixed-path checkpoint')
        if prior.get('all_requested_states_source_qualified'):
            return
    radial.save(a.out/'source.json',dict(contract=sig,plan_sha256=a.plan_sha,sources=dependencies,
        material_ring_q=prototype.grid.q[prototype.rings].tolist(),numeric_axes=numeric,rule=outline,
        original={k:dict(source=v['source'],field_transfer=v['transfer']) for k,v in pts.items()}))
    coarse=radial.SplitQuadrature(prototype,rules[0],not a.stream)
    cm,cb,metric=inputs.saved_metric(a,p,p['original_anchor_plan_sha256'],prototype,coarse,numeric,outline,hs,tmp)
    radial.save(a.out/'natural_metric_reuse.json',metric)
    a.current_G3_layout=numeric[0]
    initial_sig=nested.signature(dict(source=sig,axis=numeric[0],x={k:radial.digest(v['x']) for k,v in pts.items()}))
    initial=sweeps.raw_read(a.out/'G3_signed_native'/initial_sig,initial_sig,coarse,pts,a.deadline)
    evaluated={}
    for c in sorted(anchor['cases'],key=lambda t:t['h_mm']):
        h=c['h_mm']
        model,solver,lower=shared.make_solvers(prototype,h,cm,cb)
        q=sweeps.MaterialRule(coarse,model)
        native=cartesian_tangent(model,np.zeros(model.size))
        native=(native+native.T)/2
        for route in routes:
            prev=origins[c['case_label'],route['degree']]
            for i in route['indices']:
                label=f"{c['case_label']}-a{route['degree']}-i{i:02d}"
                item=pts[label]
                row=item['row']
                if prev is None:
                    require(i==0,'An interior of the path has no true previous field')
                    parent=dict(kind='own_actual_from_full_native',field=item['source'])
                    start=item['x']
                else:
                    parent=dict(kind='previous_same_material_equilibrium',
                        field=prev['field'],own_case=prev['own_case'])
                    start=prev['x']
                y=corrector.seed(model,solver,row,start)
                node_sig=nested.signature(dict(contract=sig,label=label,parent=parent,
                    original=item['source'],embedded=radial.digest(item['x']),row=row))
                raw,raw_valid=shared.row_status(model,lower,solver,item,item['x'],initial[label])
                rec=dict(contract=node_sig,original=item['source'],actual_previous_parent=parent,history=[],
                    initial_G3=raw,initial_source_stationarity=raw_valid,G3_numeric_layout=numeric[0],
                    initial_projected_start_sha256=radial.digest(y))
                folder=a.out/'points'/label
                folder.mkdir(parents=True,exist_ok=True)
                z,rec=corrector.correct(a,folder,rec,y,row,solver,lower,q,native,initial[label])
                if 'B_registered_rms_mm' not in rec['G3']:
                    if radial.digest(z)==initial[label]['identity']:
                        reg={k:v for k,v in raw.items() if k.startswith('B_')}
                    else:
                        if not q.good_registration or q.good_registration[0]!=radial.digest(z):
                            q.evaluate(z)
                        reg=q.good_registration[1]
                    rec['G3'].update(reg)
                    radial.save(folder/'progress.json',rec)
                evaluated[label]=dict(x=z,h=h,row=row,rec=rec,item=item)
                if not rec['G3_valid']:
                    break
                prev=dict(x=z,field=rec['field'],own_case=label)
        del native,q,model,solver,lower
        gc.collect()
    del coarse
    gc.collect()
    pending={}
    existing={}
    for label,v in evaluated.items():
        f=a.out/'points'/label/'point_result.json'
        if f.is_file():
            prev=json.loads(f.read_bytes())
            require(prev['contract']==sig and prev['node_contract']==v['rec']['contract'],
                    'Different fixed-path source at the same label')
            if (prev['field']==v['rec']['field'] and prev['G3']==v['rec']['G3'] and
                    prev['G5_numeric_layout']==numeric[1]):
                existing[label]=prev
                continue
        pending[label]=v
    fine_sig=nested.signature(dict(contract=sig,rule=numeric[1],x={k:radial.digest(v['x']) for k,v in pending.items()}))
    fine=sweeps.raw_read(a.out/'G5_corrected'/fine_sig,fine_sig,
        radial.SplitQuadrature(prototype,rules[1],False),pending,a.deadline) if pending else {}
    points={}
    by_case={}
    for c in sorted(anchor['cases'],key=lambda t:t['h_mm']):
        model,solver,lower=shared.make_solvers(prototype,c['h_mm'],cm,cb)
        for route in routes:
            chain=True
            for i in route['indices']:
                label=f"{c['case_label']}-a{route['degree']}-i{i:02d}"
                if label not in evaluated:
                    break
                v=evaluated[label]
                rec=v['rec']
                f=a.out/'points'/label/'point_result.json'
                if label in existing:
                    out=existing[label]
                else:
                    hi,valid=shared.row_status(model,lower,solver,v,v['x'],fine[label])
                    lo=rec['G3']
                    comp=paths.separate(lo,hi,v['row'])
                    out=dict(schema='q151-fixed-source-path-point-v1',contract=sig,node_contract=rec['contract'],
                        h_mm=c['h_mm'],size=c['size'],scale=c['scale'],degree=route['degree'],index=i,label=label,
                        control=v['row'],original=rec['original'],actual_previous_parent=rec['actual_previous_parent'],
                        n_coeff=model.size,material_ring_q=model.grid.q[model.rings].tolist(),C0_mm=model.natural_C,
                        field=rec['field'],G3_status=rec['status'],G3_numeric_layout=rec['G3_numeric_layout'],
                        G5_numeric_layout=numeric[1],embedded_K17=rec['initial_G3'],G3=lo,G5=hi,quadrature=comp,
                        source_stationarity_both=bool(rec['G3_valid'] and valid),
                        accepted_correction_steps=sum('accepted_step' in j for j in rec['history']),
                        full_section_stability_measured=False,adjacent_displacement_space_verified=False)
                chain=bool(chain and out['source_stationarity_both'])
                out['chain_source_qualified']=chain
                radial.save(f,out)
                points[label]=dict(result=str(f.relative_to(a.out)),result_sha256=radial.sha(f),
                    field=out['field'],G3_status=out['G3_status'],source_stationarity_both=out['source_stationarity_both'],
                    chain_source_qualified=chain,rule_2pct=out['quadrature']['energy_force_amplitude_2pct'],
                    mid_and_both_2pct=out['quadrature']['membrane_and_cross_surface_peak_2pct'],
                    each_surface_2pct=out['quadrature']['each_physical_face_2pct'])
                if i==0:
                    by_case.setdefault(c['case_label'],{})[str(route['degree'])]=dict(
                        actual_full_amplitude_mm=out['G5']['C_mm'],G3_reaction_N=out['G3']['C_reaction_N'],
                        G5_reaction_N=out['G5']['C_reaction_N'],G5_U_J=out['G5']['total_J'],
                        stationary_both=out['source_stationarity_both'])
        del model,solver,lower
        gc.collect()
    done=len(points)==len(pts) and all(v['chain_source_qualified'] for v in points.values())
    radial.save(dest,dict(schema='q151-signed-multithickness-fixed-path-v1',contract=sig,points=points,
        full_amplitude_observations=by_case,requested=len(pts),actual_assessed=len(points),
        budget_states=[k for k,v in points.items() if v['G3_status']=='G3_iteration_budget'],
        unresolved=[k for k,v in points.items() if not v['source_stationarity_both']],
        all_requested_states_source_qualified=bool(done),new_equilibria_at_H150_h060_or_alpha0=0,
        complete_five_curves_or_displacement_space_verified=False))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--max-steps',type=int,default=65)
    ap.add_argument('--resume')
    ap.add_argument('--stream',action='store_true')
    a=ap.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong signed source request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
            work(a,json.loads(a.plan.read_bytes()),Path(scratch))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
