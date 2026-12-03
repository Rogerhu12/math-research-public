"""Continue the signed H060 L2 zero-amplitude and phase-only valley fields in the unchanged broad L3 space."""
import argparse
from copy import copy
import gc
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import eigh

import amplitude_broad_L3_basis_4f20805d as broad
import amplitude_broad_L3_registered_rules_4f20805d as reading
import amplitude_real_L1_L2_distribution_4f20805d as received
import amplitude_real_L1_to_L2_three_anchors_4f20805d as previous
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_full90_L2_L3_global_surface_peaks_4f20805d as peaks
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

mer=previous.mer
branches=previous.branches
metrics=previous.metrics
require=mer.require
G=radial.GATE
CASES=('well30','zero90')

class AnchorUnresolved(RuntimeError):
    """A signed physical anchor failed a known gate; independent anchors may proceed."""


def persist_G3_registration(progress,q):
    progress['G3_material_B_by_x']={**progress.get('G3_material_B_by_x',{}),**q.distances}


def old_subspace(Dold,liftold,rowshell,row,x,g):
    p=Dold.T@g[rowshell.parent_indices]
    off,J=rowshell.projected_equator(np.deg2rad(row['degree']))
    C,S=off+J@x
    if row['target_mm'] is None and C<=1e-7:
        p[0]=min(0.,p[0])
    return dict(retained_L2_reference_projected_inf=float(max(abs(p))),
        retained_L2_affine_lift_reactions_N=(liftold.T@g[rowshell.parent_indices]).tolist())



def save_field(a,progress,case,x,i,contract,status):
    part=a.out/'states'/case['name']
    part.mkdir(parents=True,exist_ok=True)
    field=radial.digest(x)
    name=part/(field+'.npz')
    if not name.is_file():
        nested.write_x(name,x,contract,i)
    rec=progress['cases'][case['name']]
    prev=rec.get('field',{}).get('member')
    rec.update(status=status,field=dict(member=str(name.relative_to(a.out)),x_sha256=field,
               npz_sha256=radial.sha(name),iteration=i,contract=contract))
    radial.save(a.out/'anchor_progress.json',progress)
    # Keep the initial proof and latest resumable field. Old iterates are reproducible.
    if prev and prev!=rec['field']['member']:
        (a.out/prev).unlink(missing_ok=True)



def assess(shell,solver,Dold,liftold,row,x,g,obs):
    r=branches.qualify(shell,solver,row,x,g,obs)
    r.update(old_subspace(Dold,liftold,shell,row,x,g))
    return r



def local_relax(a,case,oldsolver,solver,q,progress,native_at_zero,contract):
    row=case['row']
    rec=progress['cases'][case['name']]
    fixed=row['target_mm'] is not None
    _,_,_,_,_,liftold,Dold,_=oldsolver.control(row['degree'],fixed)
    off,A,_,_,_,_,D,_=solver.control(row['degree'],fixed)
    shell=solver.s
    y,transfer=mer.embed(shell,case['x'],row['degree'])
    if 'field' in rec:
        f=rec['field']
        require(radial.sha(a.out/f['member'])==f['npz_sha256'] and f['contract']==contract,'Different local field')
        x=nested.checked_x(a.out/f['member'],f['x_sha256'],contract)
        if rec['status']=='G3_assessed':
            known=progress.get('G3_material_B_by_x',{})
            if radial.digest(x) not in known or radial.digest(y) not in known:
                # Recover only a missing readback at the saved physical field, never re-equilibrate it.
                q.evaluate(x)
                persist_G3_registration(progress,q)
                rec['restored_B_readback_only']=True
                save_field(a,progress,case,x,f['iteration'],contract,'G3_assessed')
            return x
        if rec['status']=='G3_unresolved':
            raise AnchorUnresolved(rec.get('unresolved_reason','The retained actual source field remains unresolved'))
        first=f['iteration']
    else:
        x=y
        first=0
    if 'embedding' not in rec:
        obs,g,_=q.evaluate(y)
        oldcheck=old_subspace(Dold,liftold,shell,row,y,g)
        cmp,_=metrics.compare_metrics(case['original']['coarse'],obs)
        require(oldcheck['retained_L2_reference_projected_inf']<=G and
                all(v['absolute_difference']<=1e-7*max(abs(v['coarse']),1e-12) for v in cmp.values()),
                'L2 source equilibrium did not reproduce on its complete old displacement space')
        rec.update(embedding=transfer,retained_L2_G3_replay=cmp,
                   embedded_G3=assess(shell,solver,Dold,liftold,row,y,g,obs),history=[])
        persist_G3_registration(progress,q)
        save_field(a,progress,case,x,first,contract,'initial')
    inv=None
    E,g=q.energy_gradient(x)
    for i in range(first,first+a.max_steps+1):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget at a signed G3 iterate')
        m=radial.assess(shell,solver,row,x,g)
        sub=old_subspace(Dold,liftold,shell,row,x,g)
        if not (m['constraint_pose_pass'] and shell.strains(x)['registration_min_eigen_mm2']>0):
            rec['unresolved_reason']='Invalid material control or pose at this actual field'
            save_field(a,progress,case,x,i,contract,'G3_unresolved')
            raise AnchorUnresolved(rec['unresolved_reason'])
        history=rec['history']
        if not history or history[-1]['iteration']!=i:
            history.append(dict(iteration=i,energy_J=E/1000,source_metric_projected_inf=m['projected_inf'],**sub))
        save_field(a,progress,case,x,i,contract,'correcting_G3')
        resid=max(m['projected_inf'],sub['retained_L2_reference_projected_inf'])
        if resid<=G/10 or (i==0 and resid<=G):
            break
        if i==first+a.max_steps:
            if resid>G:
                save_field(a,progress,case,x,i,contract,'G3_step_budget')
                raise TimeoutError('Saved the actual anchor at the step budget; resume continues from it')
            break
        p=D.T@g
        if inv is None:
            # Local trial functions may be unresolved on the compact native quadrature.
            # Use the accurate complete source reference and only the native *change*
            # of the physical tangent as preconditioner. The physical residual is always the true source gradient.
            curr=cartesian_tangent(shell,x)
            P=shell._reference+(curr+curr.T)/2-native_at_zero
            reduced=D.T@P@D
            lam,V=eigh((reduced+reduced.T)/2)
            inv=(V/np.maximum(abs(lam),1e-4))@V.T
            rec['preconditioner_eigen_range_only']=[float(lam[0]),float(lam[-1])]
            del curr,P,reduced,lam,V
        dz=-inv@p
        if m['active_C_nonnegative'] and dz[0]<0:
            dz-=inv[:,0]*(dz[0]/inv[0,0])
        dx=D@dz
        slope=p@dz
        if not (slope<0 and np.isfinite(slope)):
            rec['unresolved_reason']='No feasible descent from the current local preconditioner'
            save_field(a,progress,case,x,i,contract,'G3_unresolved')
            raise AnchorUnresolved(rec['unresolved_reason'])
        dC=float(A[0]@dx)
        cap=min(1.,max(0.,float(off[0]+A[0]@x))/-dC) if not fixed and dC<0 else 1.
        accepted=False
        for t in cap*.5**np.arange(18):
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Time budget during local line search')
            z=x+t*dx
            Ez,gz=q.energy_gradient(z)
            if not np.isfinite(Ez):
                continue
            if Ez<E and Ez<=E+1e-4*t*slope:
                accepted=True
            elif abs(Ez-E)<=5e-12*max(1.,abs(E)):
                trial=radial.assess(shell,solver,row,z,gz)
                o=old_subspace(Dold,liftold,shell,row,z,gz)
                accepted=max(trial['projected_inf'],o['retained_L2_reference_projected_inf'])<resid
            if accepted:
                break
        if not accepted:
            history[-1]['stop']='source line search exhausted'
            break
        step=t*dz
        dp=D.T@gz-p
        sy=step@dp
        if sy>1e-10*np.linalg.norm(step)*np.linalg.norm(dp):
            v=inv@dp
            inv+=(1+dp@v/sy)*np.outer(step,step)/sy-(np.outer(step,v)+np.outer(v,step))/sy
            inv=(inv+inv.T)/2
        history[-1]['accepted_step']=float(t)
        x,E,g=z,Ez,gz
    obs,g,_=q.evaluate(x)
    rec['G3']=assess(shell,solver,Dold,liftold,row,x,g,obs)
    ready=rec['G3']['stationarity_pass'] and rec['G3']['retained_L2_reference_projected_inf']<=G
    persist_G3_registration(progress,q)
    if not ready:
        rec['unresolved_reason']='Actual source line search ended above the original gate; the signed field is retained'
    save_field(a,progress,case,x,i,contract,'G3_assessed' if ready else 'G3_unresolved')
    if not ready:
        raise AnchorUnresolved(rec['unresolved_reason'])
    return x




def signed(a,path,sha):
    f=a.base/path
    require(radial.sha(f)==sha,'Different signed input '+path)
    return json.loads(f.read_bytes())


def restore(a,tmp,contract):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results/runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different two-anchor solver')
    names=[name for name in mf['outputs'] if name.startswith(('states/','readbacks/','reference/','peaks/')) or
           name in ('anchor_progress.json','anchor_summary.json','two_anchor_peak_comparison.json') or
           name.endswith('_L3_result.json')]
    root,proof=spectra.fetch_members(a,a.resume,names,tmp)
    progress=json.loads((root/'anchor_progress.json').read_bytes())
    require(progress['contract']==contract,'Different actual L2 parents, L3 space or source rules')
    for name in names:
        require(radial.sha(root/name)==proof['members'][name],'Different recovered anchor member')
        target=a.out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,target)


def combined(*tables):
    return {k:max((t[k] for t in tables),key=lambda x:x['value']).copy() for k in peaks.METRICS}


def all_pass(table):
    return all(v['passes_2pct'] for v in table.values())


def trace_peaks(model,x,nt):
    u=np.arange(nt)*2*np.pi/nt
    out={}
    for side in (1,-1):
        ids=model.rings[model.grid.side[model.rings]==side]
        require(len(ids)==1,'Different material control ring')
        q=np.array([0.,model.grid.q[ids[0]]])
        values,_=peaks.sample(model,[x],'shoulder',q,u,side)[0]
        peaks.update(out,values,side,'shoulder',q,u,'exact_equator_and_original_ring')
    return out


def point_peaks(a,model,x,rule,record,signature,tag):
    sub=copy(a)
    sub.out=a.out/'peaks'/tag
    sub.out.mkdir(parents=True,exist_ok=True)
    initial=peaks.original(dict(G5=record))
    first=combined(initial,trace_peaks(model,x,128))
    global256=odd_peak(sub,model,x,rule,initial,256,signature)
    second=combined(global256,trace_peaks(model,x,256))
    comparison=peaks.compare(first,second)
    used=256
    if not all_pass(comparison):
        global512=odd_peak(sub,model,x,rule,global256,512,signature)
        last=combined(global512,trace_peaks(model,x,512))
        comparison=peaks.compare(second,last)
        second=last
        used=512
    return dict(x_sha256=radial.digest(x),angular_points=used,peaks=second,
                angular_adjacent=comparison,angular_pass=all_pass(comparison),
                new_energy_or_gradient_integrations=0)


def odd_peak(a,model,x,rule,initial,N,sig):
    path=a.out/f'odd_to_{N}.json'
    u=np.arange(N)*2*np.pi/N
    previous_u=np.arange(N//2)*2*np.pi/(N//2)
    require(np.array_equal(u[::2],previous_u),'The target odd-angle sweep changed retained azimuths')
    odd=u[1::2]
    if path.is_file():
        part=json.loads(path.read_bytes())
        require(part['contract']==sig and part['field']==radial.digest(x) and part['target']==N,
                'Different partial anchor target peak read')
    else:
        part=dict(contract=sig,field=radial.digest(x),target=N,done=0,peaks={},complete=False,
                  odd_angle_sha256=radial.digest(odd))
    total=0
    stride=max(1,2048//len(odd))
    for side in (1,-1):
        for chart,(allq,_) in rule.axes.items():
            for i in range(0,len(allq),stride):
                total+=1
                if total<=part['done']:continue
                if time.monotonic()>=a.deadline:
                    radial.save(path,part)
                    raise TimeoutError('anchor target peak read saved before the next material tile')
                q=allq[i:i+stride]
                values,_=peaks.sample(model,[x],chart,q,odd,side)[0]
                peaks.update(part['peaks'],values,side,chart,q,odd,f'new_odd_to_{N}')
                part['done']=total
                if total%16==0:radial.save(path,part)
    require(part['done']==total and total>0,'Incomplete anchor full-surface peak sweep')
    part.update(total=total,complete=True,combined=combined(initial,part['peaks']))
    radial.save(path,part)
    return part['combined']



def run(a,tmp,r):
    require(r['stationarity_gate']==G and r['physical_relative_gate']==.02 and
            r['source_rules']==[list(t) for t in radial.RULES],
            'Changed source rules or engineering gates')
    source_request=signed(a,r['L2_diagnostic_plan'],r['L2_diagnostic_plan_sha256'])
    broad_request=signed(a,r['broad_plan'],r['broad_plan_sha256'])
    original_L3=signed(a,r['original_broad_progress'],r['original_broad_progress_sha256'])
    old,allcases,_,proof=received.fields(a,source_request,tmp)
    actual={v['name']:v for v in allcases}
    require(old.size==2985 and set(CASES)==set(v['name'] for v in r['cases']) and
            broad_request['target_source_q']==r['target_source_q'],'Different actual parent or broad space')
    model,basis=broad.build(old,np.asarray(r['target_source_q']))
    signed_basis=original_L3['broad_basis']
    structure=('added_physical_coordinates','new_dimension','retained_meridional_columns','source_knot_indices',
               'positive_actual_knots','physical_parent_index_sha256','old_and_new_material_ring_q')
    require(all(basis[k]==signed_basis[k] for k in structure) and model.size==3447,
            'The already checked broad L3 material basis changed')
    cases=[]
    for entry in r['cases']:
        name=entry['name']
        doc=signed(a,entry['parent_result'],entry['parent_result_sha256'])
        trace=signed(a,entry['parent_trace'],entry['parent_trace_sha256'])
        field=actual[name]
        require(doc['field']==entry['parent_field']==field['source_L2'] and
                doc['G5']==field['new_record'] and doc['G3_G5']['all_required_adjacent_2pct'] and
                doc['two_complete_space_gradient_gates'] and
                radial.digest(field['x2'])==entry['parent_field']['x_sha256'],
                'Different actual signed L2 equilibrium')
        row=dict(degree=entry['degree'],target_mm=entry['target_mm'])
        require((name=='well30' and row==dict(degree=30,target_mm=None)) or
                (name=='zero90' and row==dict(degree=90,target_mm=0)),'Different original control section')
        cases.append(dict(name=name,row=row,x=field['x2'],source=entry,
                          original=dict(coarse=doc['G3'],fine=doc['G5']),
                          original_trace=trace))
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in
               (broad,reading,reading.registration,received,previous,mer,previous.deeper,peaks)}
    rules=[radial.RadialRule(model._geom,*t) for t in radial.RULES]
    source_operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in
                      (broad,reading,reading.registration,received,previous,mer,previous.deeper)}
    def literal(z):
        y=np.zeros(model.size)
        y[model.parent_indices]=z
        return y
    original_fields={'full_L2':actual['full90']['new_x'],
                     'zero_L1':actual['zero90']['parent_x'],'zero_L2':actual['zero90']['new_x']}
    old_embedded={'full_L2':radial.digest(literal(actual['full90']['x2'])),
                  'zero_L1':radial.digest(literal(actual['zero90']['x1'])),
                  'zero_L2':radial.digest(literal(actual['zero90']['x2']))}
    old_signature=nested.signature(dict(request=r['broad_plan_sha256'],script=r['original_broad_driver_sha256'],
        operators=source_operators,actual_parent=actual['full90']['source_L2'],axes=[v.meta for v in rules],
        basis=signed_basis,original_physical_fields=original_fields,embedded=old_embedded))
    require(old_signature==r['original_broad_source_contract']==original_L3['contract'],
            'Original broad L3 operator, control, material or accepted basis audit changed')
    shape={k:basis[k] for k in structure}
    signature=nested.signature(dict(request=a.plan_sha,script=radial.sha(Path(__file__)),
        operators=operators,basis=shape,parents=[c['source']['parent_field'] for c in cases],
        rules=[list(t) for t in radial.RULES]))
    restore(a,tmp,signature)
    progress_file=a.out/'anchor_progress.json'
    if progress_file.is_file():
        progress=json.loads(progress_file.read_bytes())
        require(progress['contract']==signature,'Different local two-anchor checkpoint')
        if progress.get('complete'):return
    else:
        progress=dict(schema='q151-actual-two-L2-anchors-to-broad-L3-progress-v1',contract=signature,
            request_sha256=a.plan_sha,broad_basis=basis,reused_original_basis_audit=original_L3['all_new_jet_audit'],
            complete=False,cases={c['name']:dict(source=c['source'],status='verified_input') for c in cases})
        radial.save(progress_file,progress)
    embedded={c['name']:mer.embed(model,c['x'],c['row']['degree'])[0] for c in cases}
    ancillary={radial.digest(x):x for x in embedded.values()}
    rules=[radial.RadialRule(model._geom,*t) for t in radial.RULES]
    q=reading.RegisteredG3(model,rules[0],not a.stream,ancillary)
    reference=a.out/'reference'
    reference.mkdir(exist_ok=True)
    metric_signature=nested.signature(dict(parent_basis=shape,source_rules=rules[0].meta,
        source_operators=operators,h_mm=.6,physical_input_plan_sha256=source_request['L2_plan_sha256'],
        original_natural_matrix_sha256=r['original_natural_matrix_sha256'],
        role='same physical broad L3 natural metric, independent of amplitude and orientation controls'))
    model._reference,metric=previous.natural_reference(q,model,reference,metric_signature)
    require(radial.digest(model._reference)==metric['physical_matrix_sha256'],'Cached natural matrix changed')
    metric_path=reference/(metric_signature+'-source-natural.npz')
    progress['source_natural_metric']=dict(**metric,field=str(metric_path.relative_to(a.out)),
        npz_sha256=radial.sha(metric_path),original_matrix_sha256=r['original_natural_matrix_sha256'],
        original_raw_matrix_hash_matches=metric['physical_matrix_sha256']==r['original_natural_matrix_sha256'],
        original_binary_unavailable=r['original_natural_matrix_not_in_output_archive'],
        regenerated_once_and_shared_by_cases=True)
    ix=model.parent_indices
    old._reference=model._reference[np.ix_(ix,ix)].copy()
    opts=SimpleNamespace(maxiter=0,stationarity=G)
    oldsolver,solver=radial.PathSolver(old,opts),radial.PathSolver(model,opts)
    progress['natural_reference_conditioning']=model.local_reference_audit
    radial.save(progress_file,progress)
    native=cartesian_tangent(model,np.zeros(model.size))
    native=(native+native.T)/2
    solved={}
    for case in cases:
        if progress['cases'][case['name']].get('complete'):
            f=progress['cases'][case['name']]['field']
            solved[case['name']]=nested.checked_x(a.out/f['member'],f['x_sha256'],signature)
            continue
        try:
            solved[case['name']]=local_relax(a,case,oldsolver,solver,q,progress,native,signature)
        except TimeoutError as exc:
            progress['cases'][case['name']]['paused_reason']=str(exc)
            radial.save(progress_file,progress)
            if time.monotonic()>=a.deadline:raise
        except AnchorUnresolved as exc:
            progress['cases'][case['name']]['unresolved_reason']=str(exc)
            persist_G3_registration(progress,q)
            radial.save(progress_file,progress)
    persist_G3_registration(progress,q)
    radial.save(progress_file,progress)
    del q,native
    gc.collect()
    for case in cases:
        name=case['name']
        if name not in solved:continue
        rec=progress['cases'][name]
        if rec.get('complete'):continue
        row=case['row']
        x=solved[name]
        sub=copy(a)
        sub.out=a.out/'readbacks'/name
        (sub.out/'states').mkdir(parents=True,exist_ok=True)
        y=embedded[name]
        obs,g,B5=reading.fine(sub,model,rules[1],x,{radial.digest(y):y},signature+'/'+name)
        _,_,_,_,_,L,D,_=oldsolver.control(row['degree'],row['target_mm'] is not None)
        high=assess(model,solver,D,L,row,x,g,obs)
        order=previous.compares(rec['G3'],high,row)
        adjacent=previous.compares(case['original']['fine'],high,row)
        source_ok=all(v['stationarity_pass'] and v['constraint_pose_pass'] and
            v['registration_min_eigen_mm2']>0 and v['min_area_ratio']>0 and
            v['retained_L2_reference_projected_inf']<=G for v in (rec['G3'],high))
        faces={k:order['values'][k] for k in ('quadrature_exterior_abs','quadrature_interior_abs')}
        parent_trace=case['original_trace']['new']
        new_trace=[z for nt in (128,256) for z in mer.physical_trace(model,x,nt)]
        def add_trace(d,trace):
            value=d.copy()
            for m,key in [('mid','quadrature_mid_abs'),('exterior','quadrature_exterior_abs'),('interior','quadrature_interior_abs')]:
                value[key]=max(value[key],*[z['peaks'][m]['value'] for z in trace])
            return value
        require(all(k in progress['G3_material_B_by_x'] for k in B5),
                'A signed G3 material registration is missing; do not mark this field complete')
        result=dict(schema='q151-H060-actual-L2-anchor-to-broad-L3-v1',name=name,source_contract=signature,
            source_parent=case['source']['parent_field'],field=rec['field'],embedding=rec['embedding'],
            G3=rec['G3'],G5=high,G3_G5=order,L2_L3_G5=adjacent,
            source_gradient_and_body_control_pass=bool(source_ok),
            separate_face_source_comparison=faces,
            L2_L3_with_q0_and_original_ring=previous.compares(add_trace(case['original']['fine'],parent_trace),add_trace(high,new_trace),row),
            exact_equator_and_original_ring_traces=new_trace,physical_size=model.size,all_original_L2_coordinates_retained=True,
            material_B_registration={k:dict(G3=progress['G3_material_B_by_x'][k],G5=v) for k,v in B5.items()},
            actual_deformed_source_spectrum_computed=False,local_minimum_classification_not_assumed=True,
            new_original_full90_equilibria=0,source_matrix_shared_by_two_cases=True,
            state_complete=False,status='source_assessed')
        output=a.out/(name+'_L3_result.json')
        radial.save(output,result)
        if source_ok and order['all_required_adjacent_2pct']:
            prior=point_peaks(a,model,y,rules[1],case['original']['fine'],signature,name+'-L2')
            current=point_peaks(a,model,x,rules[1],high,signature,name+'-L3')
            detail=dict(parent=prior,target=current,displacement=peaks.compare(prior['peaks'],current['peaks']))
            peak_file=a.out/'peaks'/(name+'_pair.json')
            radial.save(peak_file,detail)
            result.update(sampled_peak_pair=dict(file=str(peak_file.relative_to(a.out)),sha256=radial.sha(peak_file)),
                sampled_peak_displacement=detail['displacement'],
                peak_reading_axes_pass=bool(prior['angular_pass'] and current['angular_pass']),
                per_quantity_spatial_comparison_available=True,
                all_listed_source_and_space_physics_pass=bool(adjacent['all_required_adjacent_2pct'] and
                    all(v['passes_fine_2pct'] for v in faces.values()) and all_pass(detail['displacement']) and
                    prior['angular_pass'] and current['angular_pass']))
        else:
            result.update(all_listed_source_and_space_physics_pass=False,peak_reading_skipped_because_source_unresolved=True)
        result.update(state_complete=True,status='evaluated')
        radial.save(output,result)
        rec.update(complete=True,result_file=output.name,result_sha256=radial.sha(output))
        radial.save(progress_file,progress)
    summary={name:{k:v for k,v in rec.items() if k in ('complete','status','field','result_file','result_sha256','paused_reason','unresolved_reason')}
             for name,rec in progress['cases'].items()}
    progress.update(complete=all(bool(v.get('complete')) for v in progress['cases'].values()),
        actual_deformed_stability_not_yet_computed=True,
        scope='Only the two original actual L2 zero/valley states are re-equilibrated in the already checked L3 space. Source and spatial quantities retain separate decisions; a stationary state is not called a minimum without its deformed tangent.')
    radial.save(progress_file,progress)
    radial.save(a.out/'anchor_summary.json',dict(contract=signature,states=summary,
        complete=progress['complete'],all_six_user_questions_complete=False))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--minutes',type=float,default=280.)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,
            'Different actual anchor plan or invalid budget')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
            run(a,Path(folder),json.loads(a.plan.read_bytes()))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc),actual_fields_retained=True))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc)))
        raise
    finally:
        try:
            aux=json.loads(a.plan.read_bytes())['independent_H080_compliant_free_archive']
            worker=a.base/aux['script']
            param=a.base/aux['plan']
            require(radial.sha(worker)==aux['script_sha256'] and radial.sha(param)==aux['plan_sha256'],
                    'Different independently signed H080 archive request')
            subprocess.run([sys.executable,str(worker),'--out',str(a.out/aux['output_subdir']),
                '--grid-dir',str(a.grid_dir),'--plan',str(param),'--plan-sha256',aux['plan_sha256'],
                '--include-original-compact'],check=True,timeout=aux['timeout_seconds'])
        except Exception as exc:
            try:
                radial.save(a.out/'H080_archive_failure.json',dict(status='independent_archive_incomplete',
                    type=type(exc).__name__,reason=str(exc)[:600],primary_field_or_gate_changed=False))
            except Exception:
                print('Independent H080 archive receipt unavailable',file=sys.stderr)


if __name__=='__main__':
    main()
