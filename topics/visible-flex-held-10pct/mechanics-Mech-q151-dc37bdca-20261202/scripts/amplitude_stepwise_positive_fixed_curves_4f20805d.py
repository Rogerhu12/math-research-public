"""Continue actual positive-amplitude histories across the five angles, publishing each accepted source step."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
import numpy as np

import amplitude_multithickness_fixed_paths_4f20805d as previous
import amplitude_curve_controls_and_source_fields_4f20805d as fields
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

inputs,shared,paths,corrector=previous.inputs,previous.shared,previous.paths,previous.corrector
radial,geom,sweeps,nested=previous.radial,previous.geom,previous.sweeps,previous.nested
require=geom.require


def restore(a,contract,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong positive-curve producer')
    names=[n for n in mf['outputs'] if n in ('source.json','path_summary.json') or
           n.endswith(('/cursor.json','/first_block_validation.json','/progress.json','/point_result.json'))]
    folder,proof=previous.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==contract,'Different incoming positive curves')
    more=set()
    for n in names:
        if n.endswith('/progress.json'):
            d=json.loads((folder/n).read_bytes())
            more.update((d['field']['member'],d['sample_witness']['file']))
        elif n.endswith('/cursor.json'):
            d=json.loads((folder/n).read_bytes())
            more.add(str(Path(n).parent/d['file']))
    if more:
        folder,_=previous.spectrum.fetch_members(a,a.resume,sorted(more),tmp)
    for n in set(names)|more:
        out=a.out/n
        out.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,out)
    radial.save(a.out/'restoration.json',dict(contract=contract,receipt_sha256=proof['receipt_sha256'],member_count=len(set(names)|more)))


def origin(a,p,c,deg,model,tmp):
    first=p['indices'][0]
    if deg==0 and first==1:
        x=np.zeros(model.size)
        off,A=model.projected_equator(0.)
        require(abs(off[0]-model.natural_C)<1e-10 and abs(off[1])<1e-10 and model.size==2985,
                'Analytic undeformed A does not carry the signed two-harmonic full control')
        return dict(x=x,own_case=c['case_label']+'-a0-i00',field=dict(x_sha256=radial.digest(x),
            analytic_undeformed_A=True,h_mm=c['h_mm'],size=c['size'],natural_energy_J=0.))
    return inputs.incoming(a,p,c,dict(degree=deg,indices=p['indices']),tmp,model)


def work(a,p,tmp):
    indices=p['indices']
    degs=p['degrees']
    require(indices and indices==list(range(indices[0],indices[-1]+1)) and 1<=indices[0]<=indices[-1]<=23 and
            degs==sorted(set(degs)) and set(degs)<=set((0,30,45,60,90)) and degs,'Wrong physical control request')
    anchor=geom.load_signed(a.base,p['original_anchor_plan'],p['original_anchor_plan_sha256'])
    _,_,model0,basis=geom.hierarchy(a,anchor)
    pool=sorted(anchor['cases'],key=lambda q:q['h_mm'])
    hs=[r['h_mm'] for r in pool]
    active_cases=[c for c in pool if c['case_label'] in p['case_labels']]
    require(len(active_cases)==len(set(p['case_labels']))>0 and len(set(hs))==len(hs) and
            all(c['size']!='H150' or c['h_mm']!=.6 for c in active_cases),'Wrong case group or repeated H150/.6')
    r3,r5=[radial.RadialRule(model0._geom,*r) for r in radial.RULES]
    numeric,outline=previous.axes(model0,basis,[r3,r5])
    targets,sources,parents={},{},{}
    for c in active_cases:
        nm=c['case_label']
        d=tmp/nm
        d.mkdir()
        targets[nm],sources[nm]=fields.controls(a,c,p,model0,d)
        for deg in degs:
            parents[nm,deg]=origin(a,p,c,deg,model0,tmp)
    geometry=sweeps.bank.layout(model0)
    modules=[previous,fields,corrector,corrector.base,paths,inputs,shared,geom,sweeps,sweeps.bank,sweeps.registration,shared.local,shared.local.deeper,shared.local.mer,radial,nested]
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),sources=sources,physical_rules=outline,
        signed_parents={f'{name}/{deg}':v['field']['x_sha256'] for (name,deg),v in parents.items()},
        operators={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in modules}))
    restore(a,sig,tmp)
    prior=a.out/'path_summary.json'
    if prior.exists():
        state=json.loads(prior.read_bytes())
        require(state['contract']==sig,'Different previous control trajectory')
        if state['complete']:
            for item in state['states'].values():
                point=a.out/item['result']
                require(radial.sha(point)==item['result_sha256'] and radial.sha(a.out/item['field']['member'])==item['field']['npz_sha256'],
                        'Signed equilibrium or control receipt changed')
            return
    radial.save(a.out/'source.json',dict(contract=sig,parameter_sha256=a.plan_sha,registered_bodies=sources,
        native_grid=[48,128],positive_amplitudes_only=True,no_new_H150_h060_or_natural_A_solution=True,
        original_native_targets_used=True,unchanged_native_fields_not_reintegrated=True,physical_rules=outline,
        source_layout=geometry,source_grid_numeric_axes=numeric))
    status={}
    def record(final=False):
        radial.save(a.out/'path_summary.json',dict(contract=sig,requested=len(indices)*len(degs)*len(active_cases),
            states=status,complete=bool(final and len(status)==len(indices)*len(degs)*len(active_cases) and
                all(v['chain_source_qualified'] for v in status.values())),source_rule_stationarity_and_observables_reported_separately=True,
            source_displacement_space_or_stability_assumed=False))
    coarse=radial.SplitQuadrature(model0,r3,not a.stream)
    cm,cb,metric=inputs.saved_metric(a,p,p['original_anchor_plan_sha256'],model0,coarse,numeric,outline,hs,tmp)
    radial.save(a.out/'natural_metric_reuse.json',metric)
    a.current_G3_layout=numeric[0]
    # Reuse each body's natural metric and native preconditioner throughout the requested control window.
    sol={}
    for c in active_cases:
        model,solver,old=shared.make_solvers(model0,c['h_mm'],cm,cb)
        sol[c['case_label']]=dict(m=model,new=solver,old=old,q=sweeps.MaterialRule(coarse,model),native=None)
    for i in indices:
        stage={}
        for c in active_cases:
            name=c['case_label']
            h=c['h_mm']
            ctx=sol[name]
            for deg in degs:
                b=parents.get((name,deg))
                if b is None:
                    continue
                label=f'{name}-a{deg}-i{i:02d}'
                folder=a.out/'points'/label
                folder.mkdir(parents=True,exist_ok=True)
                data=targets[name][deg,i]
                row=dict(degree=float(deg),target_mm=data['target_mm'])
                node=nested.signature(dict(origin=sig,case=name,degree=deg,index=i,previous=b['field']['x_sha256'],
                    original_ordinal=data['source_ordinal'],target=row['target_mm']))
                existing=folder/'point_result.json'
                if existing.is_file():
                    d=json.loads(existing.read_bytes())
                    require(d['contract']==sig and d['node_contract']==node and d['actual_previous_parent']['field']==b['field'],
                            'Different source history at a previously saved control')
                    if d['G3_status']!='G3_iteration_budget':
                        v=d['field']
                        require(radial.sha(a.out/v['member'])==v['npz_sha256'],'Changed saved physical field')
                        xx=nested.checked_x(a.out/v['member'],v['x_sha256'],node)
                        parents[name,deg]=dict(x=xx,own_case=label,field=v) if d['chain_source_qualified'] else None
                        status[label]=brief(d,existing,a.out)
                        continue
                y=corrector.seed(ctx['m'],ctx['new'],row,b['x'])
                stage[label]=dict(x=y,h=h,row=row,c=c,nm=name,deg=deg,node=node,parent=b,ctrl=data,folder=folder,ctx=ctx)
        initial={k:v for k,v in stage.items() if not (v['folder']/'progress.json').is_file()}
        initial=fields.physical(a,a.out/'G3_predictors',model0,r3,sig,initial,prepared=coarse)
        calculated={}
        for label,v in stage.items():
            cc=v['ctx']
            start=v['x']
            old=v['parent']
            rec=dict(contract=v['node'],original=v['ctrl'],actual_previous_parent=dict(
                kind='previous_same_material_equilibrium',field=old['field'],own_case=old['own_case']),
                initial_projected_start_sha256=radial.digest(start),history=[])
            pre=initial.get(label)
            initial_valid=False
            if pre is not None:
                candidate,initial_valid=shared.row_status(cc['m'],cc['old'],cc['new'],v,start,pre)
                rec.update(projected_predictor_G3=candidate,projected_predictor_G3_valid=initial_valid)
            if cc['native'] is None and not initial_valid:
                cc['native']=cartesian_tangent(cc['m'],np.zeros(cc['m'].size))
                cc['native']=(cc['native']+cc['native'].T)/2
            x,r=corrector.correct(a,v['folder'],rec,start,v['row'],cc['new'],cc['old'],cc['q'],cc['native'],pre)
            if 'B_registered_rms_mm' not in r['G3']:
                if pre is not None and radial.digest(x)==pre['identity']:
                    binfo=pre['observables']
                else:
                    if not cc['q'].good_registration or cc['q'].good_registration[0]!=radial.digest(x):
                        cc['q'].evaluate(x)
                    binfo=cc['q'].good_registration[1]
                r['G3'].update({k:u for k,u in binfo.items() if k.startswith('B_')})
                radial.save(v['folder']/'progress.json',r)
            v.update(x=x,rec=r)
            calculated[label]=v
        fine=fields.physical(a,a.out/'G5_corrected',model0,r5,sig,calculated)
        for label,v in calculated.items():
            ctx=v['ctx']
            r=v['rec']
            high,fg=shared.row_status(ctx['m'],ctx['old'],ctx['new'],v,v['x'],fine[label])
            d=dict(schema='q151-stepwise-positive-curve-v1',contract=sig,node_contract=v['node'],label=label,
                   size=v['c']['size'],h_mm=v['h'],scale=v['c']['scale'],degree=v['deg'],index=i,control=v['row'],
                   n_coeff=ctx['m'].size,material_ring_q=ctx['m'].grid.q[ctx['m'].rings].tolist(),
                   C0_mm=ctx['m'].natural_C,original_control=v['ctrl'],actual_previous_parent=r['actual_previous_parent'],
                   field=r['field'],source_stationarity_both=bool(r['G3_valid'] and fg),G3_status=r['status'],
                   G3=r['G3'],G5=high,quadrature=paths.separate(r['G3'],high,v['row']),
                   accepted_correction_steps=sum('accepted_step' in z for z in r['history']),adjacent_displacement_space_verified=False,
                   full_section_stability_measured=False,G5_source_blocks=fine[label]['blocks'])
            d['chain_source_qualified']=d['source_stationarity_both']
            dest=v['folder']/'point_result.json'
            radial.save(dest,d)
            parents[v['nm'],v['deg']]=dict(x=v['x'],own_case=label,field=r['field']) if d['chain_source_qualified'] else None
            status[label]=brief(d,dest,a.out)
            record()
        record()
    record(True)


def brief(d,path,root):
    return dict(result=str(path.relative_to(root)),result_sha256=radial.sha(path),field=d['field'],
        chain_source_qualified=d['chain_source_qualified'],G3_status=d['G3_status'],rule_2pct=d['quadrature']['energy_force_amplitude_2pct'],
        mid_and_both_2pct=d['quadrature']['membrane_and_cross_surface_peak_2pct'],each_surface_2pct=d['quadrature']['each_physical_face_2pct'])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--resume')
    p.add_argument('--stream',action='store_true')
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Invalid curve stage')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            work(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
