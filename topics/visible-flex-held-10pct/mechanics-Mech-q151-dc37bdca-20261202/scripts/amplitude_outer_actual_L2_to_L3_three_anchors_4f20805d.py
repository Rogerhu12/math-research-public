"""Test fifteen signed non-H060 amplitude anchors in broad L3 on each original material scale."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
import numpy as np
import amplitude_outer_actual_L2_to_L3_source_inputs_4f20805d as original
import amplitude_outer_actual_L2_to_L3_radial_border_4f20805d as border
from fold_source_checkpoint_4f20805d import atomic_json

paths,geom,local,radial,nested,require=original.paths,original.geom,original.local,original.radial,original.nested,original.require
sweeps,corrector=paths.sweeps,paths.corrector
QUANTITIES=('membrane_J','bending_J','total_J','C_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
            'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','B_registered_rms_mm')

def write(file,o):
    def native(v):
        if isinstance(v,np.generic):return v.item()
        raise TypeError(str(type(v)))
    atomic_json(file,json.loads(json.dumps(o,default=native,allow_nan=False)))

def compare(low,high):
    table={}
    for name in QUANTITIES:
        x,y=low.get(name),high.get(name)
        if x is None or y is None:
            table[name]=dict(coarse=x,fine=y,absolute=None,fine_relative=None,pass_2pct=None)
        else:
            d=float(abs(y-x))
            table[name]=dict(coarse=x,fine=y,absolute=d,fine_relative=d/abs(y) if y else None,
                             pass_2pct=bool(d<=.02*abs(y)) if y else None)
    return table

def restore(a,sig,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong continuation program')
    members=mf['outputs']
    names=[n for n in members if n=='source.json' or n.endswith(('/cursor.json','/progress.json','/rosters.json','/G3_B_registration.json'))]
    folder,proof=original.spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,'Incompatible physics request')
    more=set()
    for n in names:
        v=json.loads((folder/n).read_bytes())
        if n.endswith('/cursor.json'):more.add(str(Path(n).parent/v['file']))
        if n.endswith('/progress.json'):more.update((v['field']['member'],v['sample_witness']['file']))
    if any(k.startswith('reference_matrices/') and k.endswith('/index.json') for k in members):
        more.update(k for k in members if k.startswith('reference_matrices/'))
    if more:original.spectra.fetch_members(a,a.resume,sorted(more),tmp)
    for n in set(names)|more:
        dest=a.out/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(folder/n,dest)

def assess(model,solver,lower,item,x,raw):
    obs,ok=paths.shared.row_status(model,lower,solver,item,x,raw)
    obs['retained_L2_reference_projected_inf']=obs.pop('old_L1_reference_projected_inf')
    obs['retained_L2_affine_lift_reactions_N']=obs.pop('old_L1_affine_lift_reactions_N')
    obs['maximum_surface_abs']=max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
    return obs,ok

def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Wrong measured source code')
    old,prototype,basis,structure,points,docs,rules,hs,pathplan=original.prepare(a,p,tmp)
    sc= {n:dict(source=v['source'],h=v['h'],row=v['row'],embedded=radial.digest(v['x'])) for n,v in points.items()}
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),parents=sc))
    restore(a,sig,tmp)
    write(a.out/'source.json',dict(contract=sig,material_size=p['size'],source_scale=prototype.scale,actual_parents=sc,
        material_ring_q=prototype.grid.q[prototype.rings].tolist(),rule=[r.meta for r in rules],explicit_L3_structure=structure))
    numeric,outline=paths.axes(old,basis,rules)
    retained_bank=radial.SplitQuadrature(old,rules[0],False)
    cm,cb,proof=paths.inputs.saved_metric(a,pathplan,pathplan['original_anchor_plan_sha256'],old,retained_bank,numeric,outline,hs,tmp)
    metric_id=nested.signature(dict(request=sig,source=pathplan['actual_natural_metric'],physical_rule=rules[0].meta,
                                    lower_numeric=numeric[0],retained=radial.digest(prototype.parent_indices)))
    bank=radial.SplitQuadrature(prototype,rules[0],not a.stream)
    components,metric=border.enlarged(a,bank,prototype,cm,cb,metric_id)
    del cm,cb
    write(a.out/'physical_metric.json',dict(reference=metric_id,prior=proof,extended=metric,used_as_coordinate_metric_only=True))
    a.current_G3_layout=nested.signature(dict(rule=rules[0].meta,geometry=structure['structure']['physical_parent_index_sha256']))
    grouped={n:dict(x=e['x'],h=e['h']) for n,e in points.items()}
    init=sweeps.raw_read(a.out/'G3_embedded'/a.current_G3_layout,nested.signature(dict(axis=a.current_G3_layout,contract=sig)),
                         bank,grouped,a.deadline)
    statuses={};summaries={}
    (a.out/'results').mkdir(exist_ok=True)
    for h in hs:
        mat=components.get('direct',components.get('membrane'))
        bend=components.get('bending')
        model,solver,lower=paths.shared.make_solvers(prototype,h,mat,bend)
        coarse=sweeps.MaterialRule(bank,model)
        hkey='h'+str(round(h*100)).zfill(3)
        start={};good={};native0=None
        for n,item in points.items():
            if item['h']!=h:continue
            x=item['x'];v,ok=assess(model,solver,lower,item,x,init[n])
            orig=docs[n]['G3']
            for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'):
                require(abs(v[k]-orig[k])<=1e-13+1e-7*abs(orig[k]),'Retained signed G3 response does not replay '+n+' '+k)
            require(max(abs(v['C_mm']-orig['C_mm']),abs(v['S_mm']-orig['S_mm']))<1e-8,'Different material control')
            start[n]=dict(full_and_retained_pass=ok,actual=v,source=orig,sixjet=item['transfer'])
            write(a.out/('initial_G3_'+hkey+'.json'),start)
            folder=a.out/'points'/n;folder.mkdir(parents=True,exist_ok=True)
            c=nested.signature(dict(source=sig,label=n,origin=item['source']))
            rec=dict(contract=c,original=item['source'],actual_previous_parent=item['source']['previous_field'],history=[])
            pointer=folder/'progress.json'
            prior=json.loads(pointer.read_bytes()) if pointer.exists() else {}
            terminal=prior.get('status') in ('G3_assessed','G3_line_search_stalled','G3_physical_check_failed')
            if not terminal and (not ok or bool(prior)) and native0 is None:
                H=corrector.cartesian_tangent(model,np.zeros(model.size))
                native0=(H+H.T)*.5
                del H
            z,rec=corrector.correct(a,folder,rec,x,item['row'],solver,lower,coarse,native0,init[n])
            bfile=folder/'G3_B_registration.json'
            zx=radial.digest(z)
            b_record=None
            if zx==init[n]['identity']:
                b_record={k:v for k,v in init[n]['observables'].items() if k.startswith('B_')}
            elif coarse.good_registration and coarse.good_registration[0]==zx:
                b_record=coarse.good_registration[1]
            if b_record:
                write(bfile,dict(x_sha256=zx,observables=b_record))
            elif bfile.exists():
                previous_B=json.loads(bfile.read_bytes())
                require(previous_B['x_sha256']==zx,'Different G3 physical registration')
                b_record=previous_B['observables']
            if b_record:rec['G3'].update(b_record)
            statuses[n]=dict(status=rec['status'],field=rec['field'],source_G3_valid=rec['G3_valid'],
                             embedded_pass=ok,retained_L2_parent=docs[n]['field'])
            if rec['G3_valid']:good[n]=dict(x=z,h=h,rec=rec)
        del native0
        g5=a.out/'G5_final'/hkey;g5.mkdir(parents=True,exist_ok=True)
        pth=g5/'rosters.json';groups=json.loads(pth.read_bytes()) if pth.is_file() else []
        have={n:d for group in groups for n,d in group.items()}
        require(all(n in good and radial.digest(good[n]['x'])==v for n,v in have.items()),'Previously qualified true field changed')
        extra={n:radial.digest(v['x']) for n,v in good.items() if n not in have}
        if extra:groups.append(extra);atomic_json(pth,groups)
        for i,roster in enumerate(groups):
            group_sig=nested.signature(dict(contract=sig,h=h,rule=rules[1].meta,fields=roster))
            fp=g5/f'group-{i}'/group_sig
            fine=radial.SplitQuadrature(model,rules[1],False)
            ms=sweeps.raw_read(fp,group_sig,fine,{n:good[n] for n in roster},a.deadline)
            for n,z in ms.items():
                rec=good[n]['rec']
                hi,ok=assess(model,solver,lower,points[n],good[n]['x'],z)
                low=rec['G3'].copy()
                low['maximum_surface_abs']=max(low['quadrature_exterior_abs'],low['quadrature_interior_abs'])
                low['retained_L2_reference_projected_inf']=low.pop('old_L1_reference_projected_inf')
                parent=docs[n]['G5'].copy()
                parent['maximum_surface_abs']=max(parent['quadrature_exterior_abs'],parent['quadrature_interior_abs'])
                f=a.out/'results'/(n+'.json')
                write(f,dict(contract=rec['contract'],label=n,h_mm=h,scale=model.scale,material_ring_q=model.grid.q[model.rings].tolist(),
                    row=points[n]['row'],actual_L2_parent=points[n]['source'],field=rec['field'],initial_L3_G3=start[n],
                    source_stationary_both=bool(ok and rec['G3_valid']),L3_G3=low,L3_G5=hi,
                    material_axis_G3_G5=compare(low,hi),space_axis_L2_L3_at_G5=compare(parent,hi),
                    signed_G5_raw_prefix=dict(directory=str(fp.relative_to(a.out)),cursor_sha256=radial.sha(fp/'cursor.json')),
                    post_recovery_steps=rec['field']['iteration'],deformed_spectrum=False,independent_angular_source=False,
                    phase_dictionary='original F15 only'))
                summaries[n]=dict(path=str(f.relative_to(a.out)),sha256=radial.sha(f),source_both=bool(ok and rec['G3_valid']))
        del model,solver,lower,coarse
        write(a.out/'anchor_results.json',dict(contract=sig,requested=len(points),source_assessments=summaries,
            G3_states=statuses,reference=metric_id,independent_angular_source_or_phase_convergence_assumed=False))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('out','grid-dir','cache','plan'):ap.add_argument('--'+n,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--max-steps',type=int,default=75)
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--stream',action='store_true');ap.add_argument('--resume')
    a=ap.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and 0<a.minutes<float('inf'),'Changed source plan or budget')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:run(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as e:write(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        write(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)));raise

if __name__=='__main__':
    main()
