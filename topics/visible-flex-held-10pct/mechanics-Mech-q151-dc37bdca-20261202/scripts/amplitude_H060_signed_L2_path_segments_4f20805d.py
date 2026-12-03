"""Continue selected H060 fixed-amplitude or phase-only histories in the genuine 48-ring L2 space."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H060_original_to_L2_path_inputs_4f20805d as source
import amplitude_H060_L2_path_corrector_4f20805d as corrector
import amplitude_source_field_bank_4f20805d as field_bank
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=local.require


def restore(a,p,signature,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different producing path solver')
    existing=mf['outputs']
    small=[k for k in existing if k.startswith('points/') and k.endswith('/progress.json')]
    for folder in ('G3_originals','G5_corrected'):
        small.extend(k for k in (folder+'/first_block_validation.json',folder+'/bank.json') if k in existing)
    small.append('path_source.json')
    part,_=spectrum.fetch_members(a,a.resume,small,tmp)
    require(json.loads((part/'path_source.json').read_bytes())['contract']==signature,'Different numerical route or sources')
    names=set(small)
    for k in small:
        doc=json.loads((part/k).read_bytes())
        if k.endswith('/progress.json'):
            names.add(doc['field']['member'])
        elif k.endswith('/bank.json'):
            names.update(str(Path(k).parent/f['file']) for f in doc['shards'])
    part,_=spectrum.fetch_members(a,a.resume,sorted(names),tmp)
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(part/name,dest)


def batch(a,label,shell,solver,rule,pts):
    out=a.out/label
    rows=[dict(name=k,h_mm=.6,degree=v['row']['degree'],target_mm=v['row']['target_mm'],
               identity=radial.digest(v['x'])) for k,v in pts.items()]
    values={radial.digest(v['x']):v['x'] for v in pts.values()}
    keys=sorted((key,.6) for key in values)
    def provide(spec,solvers,model):
        require(shell is model and solvers[.6].s is model,'Wrong material for shared source sweep')
        return values,rows,keys
    record=field_bank.read_bank(shell,{.6:solver},rule,rows,out,a.deadline,8,state_reader=provide,write_rows=False)
    if not record['complete']:
        raise TimeoutError('Shared field read saved '+label+' at a radial block boundary')
    receipt=json.loads((out/'bank.json').read_bytes())
    gs={}
    for chunk in receipt['shards']:
        f=out/chunk['file']
        require(radial.sha(f)==chunk['sha256'],'Changed actual source gradients')
        with np.load(f,allow_pickle=False) as z:
            for (key,_),g in zip(keys[chunk['start']:chunk['stop']],z['gradient'],strict=True):
                gs[key]=g.copy()
    return {r['name']:dict(identity=r['identity'],observables=r,gradient=gs[r['identity']])
            for r in record['rows']}


def external(a,anchors,plan,tmp,model):
    for c in plan.get('additional_signed_parents',[]):
        require(c['name'] not in anchors,'Ambiguous incoming path label')
        outputs=[c['node_document'],c['field_member']]
        base,proof=spectrum.fetch_members(a,c['producer'],outputs,tmp)
        require(proof['receipt_sha256']==c['receipt_sha256'] and
                proof['members']==dict(zip(outputs,[c['document_sha256'],c['npz_sha256']],strict=True)),
                'Different signed incoming continuation')
        d=json.loads((base/c['node_document']).read_bytes())
        require(d['L2_source_qualified'] and d['h_mm']==.6 and d['L2_dimension']==model.size and
                d['material_ring_q']==model.grid.q[model.rings].tolist() and
                d['field']['x_sha256']==c['x_sha256'] and d['field']['member']==c['field_member'] and
                d['field']['npz_sha256']==c['npz_sha256'],'Rejected external branch state')
        xx=nested.checked_x(base/c['field_member'],c['x_sha256'],d['node_contract'])
        anchors[c['name']]=dict(x=xx,record=d['field'],G3=d['G3'],G5=d['G5'])


def separate(lo,hi,row):
    comp=local.compares(lo,hi,row)['values']
    fixed=row['target_mm'] is not None
    therm=('total_J','membrane_J','bending_J','C_reaction_N') if fixed else (
        'total_J','membrane_J','bending_J','C_mm','torque_Nm','S_constraint_reaction_N')
    strain=('quadrature_mid_abs','maximum_surface_abs')
    return dict(all_observables=comp,energy_force_amplitude_2pct=all(bool(comp[k]['passes_fine_2pct']) for k in therm),
        membrane_and_cross_surface_peak_2pct=all(bool(comp[k]['passes_fine_2pct']) for k in strain),
        each_physical_face_2pct={k:comp[k]['passes_fine_2pct'] for k in ('quadrature_exterior_abs','quadrature_interior_abs')})


def main_run(a,p,tmp):
    shell,lower,nodes,anchors,proof=source.capture(a,p,tmp)
    external(a,anchors,p,tmp,shell)
    rules=[radial.RadialRule(shell._geom,*r) for r in radial.RULES]
    sources={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in (source,corrector,field_bank,local,local.deeper,local.mer)}
    sig=nested.signature(dict(request=a.plan_sha,entry=radial.sha(Path(__file__)),operators=sources,geometry=proof,
        rules=[r.meta for r in rules],seeds={n:v['source'] for n,v in nodes.items()}))
    restore(a,p,sig,tmp)
    radial.save(a.out/'path_source.json',dict(contract=sig,source=proof,operators=sources,real_native_histories=True))
    q=radial.SplitQuadrature(shell,rules[0],not a.stream)
    shell._reference,metric=local.natural_reference(q,shell,a.grid_dir,sig)
    lower._reference=shell._reference[np.ix_(shell.parent_indices,shell.parent_indices)].copy()
    opts=SimpleNamespace(maxiter=0,stationarity=radial.GATE)
    solver=radial.PathSolver(shell,opts)
    old=radial.PathSolver(lower,opts)
    initial=batch(a,'G3_originals',shell,solver,rules[0],{n:dict(x=v['seed'],row=v['row']) for n,v in nodes.items()})
    native_zero=cartesian_tangent(shell,np.zeros(shell.size))
    native_zero=(native_zero+native_zero.T)/2
    calculated={}
    route_status={}
    for route in p['routes']:
        name=route['name']
        last=anchors.get(route['initial'])
        require(last is not None or route['initial']=='own_original_K17','No actual starting field')
        status=dict(original_history=route['original_history'],initial=route['initial'],points=[],complete=False)
        route_status[name]=status
        for i,spec in enumerate(route['points']):
            label=spec['label']
            item=nodes[label]
            row=item['row']
            direct=item['seed']
            if last is None:
                origin=dict(kind='own_signed_original',x_sha256=radial.digest(direct))
                x=direct
            else:
                origin=dict(kind='previous_state',x_sha256=radial.digest(last['x']),record=last['record'])
                x=last['x']
            y=corrector.seed(shell,solver,row,x)
            node_sig=nested.signature(dict(route=sig,label=label,origin=origin,embedded=radial.digest(direct),
                                          start=radial.digest(y),row=row))
            folder=a.out/'points'/label
            folder.mkdir(parents=True,exist_ok=True)
            rec=dict(contract=node_sig,actual_previous_parent=origin,original=item['source'],history=[],
                embedded_K17=item['transfer'],projected_start_x_sha256=radial.digest(y),
                G3_embedded_original={k:v for k,v in initial[label]['observables'].items() if k not in ('name','identity')})
            z,rec=corrector.correct(a,folder,rec,y,row,solver,old,q,native_zero,initial[label])
            calculated[label]=dict(x=z,row=row,rec=rec)
            status['points'].append(label)
            if not rec['G3_valid']:
                status['unresolved_point']=label
                break
            last=dict(x=z,record=rec['field'])
        status['complete']=len(status['points'])==len(route['points']) and 'unresolved_point' not in status
        radial.save(a.out/'routes.json',route_status)
    del q,native_zero
    gc.collect()
    hi=batch(a,'G5_corrected',shell,solver,rules[1],calculated)
    outputs={}
    for label,item in calculated.items():
        z,row,rec=item['x'],item['row'],item['rec']
        g=hi[label]['gradient']
        observation=hi[label]['observables']
        _,_,_,_,_,lift,D,_=old.control(row['degree'],row['target_mm'] is not None)
        observation.update(local.old_subspace(D,lift,shell,row,z,g))
        valid=bool(rec['G3_valid'] and observation['stationarity_pass'] and observation['constraint_pose_pass'] and
            observation['old_L1_reference_projected_inf']<=radial.GATE and observation['registration_min_eigen_mm2']>0
            and observation['min_area_ratio']>0)
        separated=separate(rec['G3'],observation,row)
        node=dict(schema='q151-H060-L2-path-point-source-v1',h_mm=.6,L2_dimension=shell.size,
            material_ring_q=proof['material_ring'],degree=row['degree'],target_mm=row['target_mm'],original=rec['original'],
            actual_previous_parent=rec['actual_previous_parent'],node_contract=rec['contract'],field=rec['field'],
            source_quadrature=separated,L2_source_qualified=valid,
            G3=rec['G3'],G5=observation,complete_fixed_section_spectrum_checked=False,
            adjacent_displacement_space_verified=False,accepted_correction_steps=sum('accepted_step' in v for v in rec['history']))
        destination=a.out/'points'/label/'source_result.json'
        radial.save(destination,node)
        outputs[label]=dict(result=str(destination.relative_to(a.out)),sha256=radial.sha(destination),state=rec['field'],
            source_stationarity=valid,energy_and_force_2pct=separated['energy_force_amplitude_2pct'],
            strain_2pct=separated['membrane_and_cross_surface_peak_2pct'])
    intervals=[]
    for r in p['routes']:
        if r['kind']!='amplitude':
            continue
        pre=anchors.get(r['initial'])
        prec=(shell.natural_C if r['initial'] in ('full90','natural0') else None)
        for label in route_status[r['name']]['points']:
            e=calculated[label]
            now=dict(G3=e['rec']['G3'],G5=hi[label]['observables'])
            c=e['row']['target_mm']
            if pre is not None and prec is not None and prec!=c:
                dr=(c-prec)
                force_sets=[[v[level]['C_reaction_N'] for v in (pre,now)] for level in ('G3','G5')]
                secants=[1000*(now[level]['total_J']-pre[level]['total_J'])/dr for level in ('G3','G5')]
                lower=min(*secants,*force_sets[0],*force_sets[1])
                intervals.append(dict(route=r['name'],degree=e['row']['degree'],C_mm=[prec,c],
                    G3_endpoint_forces_N=force_sets[0],G5_endpoint_forces_N=force_sets[1],energy_secants_N=secants,
                    minimum_observed_endpoints_and_secants_N=lower,all_observed_positive=bool(lower>0),
                    full_interval_force_positive_certified=False,complete_section_spectrum_checked=False))
            pre,prec=now,c
    radial.save(a.out/'path_segment_summary.json',dict(schema='q151-H060-L2-path-segments-v1',contract=sig,
        natural_metric=metric,routes=route_status,points=outputs,sampled_force_intervals=intervals,
        full_five_curves_complete=False,full_phase_cycle_complete=False,
        complete_angular_or_displacement_space_verified=False))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','plan'):
        ap.add_argument('--'+n,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--minutes',type=float,default=245.)
    ap.add_argument('--max-steps',type=int,default=55)
    ap.add_argument('--resume')
    ap.add_argument('--stream',action='store_true')
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=ap.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Different route plan or budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            main_run(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
