"""Read 11 original H.6 fields on the same source quadrature and correct their actual held equilibria."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_H060_three_fixture_native_parents_4f20805d import FIXTURES,load_fixture
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_multiple_source_tiles_4f20805d import evaluate_many


def resume(a,plan_sha,producer):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different partial input descriptor')
    q=json.loads(a.resume.read_bytes());rr,pack=branch_archive(q,a.grid_dir/'source-checkpoints')
    with pack as z:
        outer=json.loads(member(z,rr,'three_fixture_summary.json'))
        check(outer['plan_sha256']==plan_sha and outer['producer_sha256']==rr['script_sha256']==producer,
              'Incompatible saved source pass')
        for name in rr['outputs']:
            f=Path(name)
            if f.is_absolute() or '..' in f.parts:continue
            allowed=(name in ('three_fixture_summary.json','source_tiles.npz','frames.json','native_replays.json') or
                     (len(f.parts)>1 and f.parts[0] in ('reference_arrays','fields') and f.suffix in ('.json','.npz')))
            if allowed:
                dst=a.out/f;dst.parent.mkdir(exist_ok=True,parents=True)
                dst.write_bytes(member(z,rr,name))


def read_frame(folder,info):
    out={}
    for k,it in info.items():
        f=folder/it['path'];check(digest(f)==it['npz_sha256'],'Different physical frame member '+k)
        with np.load(f,allow_pickle=False) as a:out[k]=a['values'].copy()
        check(list(out[k].shape)==it['shape'] and raw(out[k])==it['raw_sha256'],'Different physical frame values '+k)
    return out


def collect(plan,cache):
    original={};states={}
    for fixture in FIXTURES:
        spec=plan['fixtures'][fixture];rr,cycle,arr=load_fixture(spec,cache);original[fixture]=(rr,cycle)
        for ix,origin in spec['fields'].items():
            i=int(ix);name=fixture+'-'+ix
            states[name]=(arr['x'][i].copy(),arr['d'][i].copy(),cycle['states'][i],origin,fixture)
    check(len(states)==11 and len({(row[4],row[2]['index']) for row in states.values()})==len(states),
          'Selected historical identities differ from the signed source set')
    return original,states


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different H.6 source selection');plan=json.loads(a.plan.read_bytes())
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    producer=digest(__file__);resume(a,a.plan_sha256,producer)
    original,states=collect(plan,a.grid_dir/'parents')
    receipt=dict(schema='q151-H060-actual-independent-histories-source-v1',stage='11 signed chronological fields',
                 producer_sha256=producer,plan_sha256=a.plan_sha256,fields={},
                 phase_scope='Original F15 space only. Additional material phase directions have not been tested for these histories.')
    summary=a.out/'three_fixture_summary.json'
    if summary.is_file():
        seen=json.loads(summary.read_bytes())
        check(seen['plan_sha256']==a.plan_sha256 and seen['producer_sha256']==producer,'Different local output')
        receipt=seen
    def flush():save(summary,receipt)
    flush()
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Geometry definition changed');manifest=json.loads(mf.read_bytes())
    rs,first=original[FIXTURES[0]];model=first['model_source_sha256'];geo=rs['source_fields_sha256']
    for rr,cycle in original.values():
        check(rr['source_fields_sha256']==geo==manifest['source_fields_sha256'] and cycle['model_source_sha256']==model,
              'Different physical material or native implementation')
    for f,h in geo.items():check(digest(a.cache/f)==h,'Different geometry input '+f)
    stop=time.monotonic()+a.minutes*60.
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('Actual source and individual historical state checkpoints retained')
    from contact_resume_4f20805d import freeze
    with tempfile.TemporaryDirectory(prefix='three-H060-native-') as tmp:
        before=[Path(n).stem for n in model if Path(n).stem in sys.modules];folder,_=freeze(Path(tmp),manifest)
        sys.path.insert(0,str(folder.resolve()))
        from q151_geometry import Q151Geometry
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        model_read=loaded_sources(folder,model,(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(model_read['actual_files_match_signed'],'A same-named, different physical model was loaded')
        geom=Q151Geometry.from_cache(a.cache);shell=FreeShell(a.cache,16,128,12,8,.6,grid_dir=a.grid_dir);shell._geom=geom
        cp=Contact(shell,48,1536,10.);experiments={};params={};frames_path=a.out/'frames.json'
        frames=read_frame(a.out,json.loads(frames_path.read_bytes())) if frames_path.is_file() else {}
        if frames:shell._reference=frames['H0']
        for fixture in ('h060-compliant-free','h060-fixed-sync','h060-compliant-sync'):
            cycle=original[fixture][1];p=argparse.Namespace(**cycle['parameters']);params[fixture]=p
            check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness,p.radius,p.gtol)==
                  (.6,16,128,12,8,*fixture.split('-')[1:],48,1536,128.,1.,10.,2.e-5),'Different registered controls')
            # The original solver uses the upper mean-pose six rows or those rows with one lower yaw.
            # Reuse each literal chart whenever its rows have already been evaluated or restored.
            original_method=shell.whitener
            def whiten(rows):
                end='free' if rows.shape[0]==6 else 'sync'
                check(rows.shape==((6 if end=='free' else 7),627),'Unexpected pose rows')
                if 'A_'+end in frames:
                    saved=frames['A_'+end];W=frames['W_'+end]
                    check(np.max(np.linalg.norm(rows-saved,axis=1)/np.linalg.norm(saved,axis=1))<2.e-10 and
                          W.shape==(627,627-len(saved)) and np.max(abs(saved@W/np.linalg.norm(saved,axis=1)[:,None]))<1.e-7,
                          'Published displacement chart differs');return W
                W=original_method(rows);frames['A_'+end]=rows.copy();frames['W_'+end]=W;return W
            shell.whitener=whiten
            try:ex=Experiment(shell,cp,p)
            finally:del shell.whitener
            ex.constraint_rows=frames['A_'+p.end];experiments[fixture]=ex
            check(np.allclose(cp.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9) and
                  np.isclose(shell.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Wrong physical shell or pad locations')
        frames['H0']=shell.reference_stiffness()
        if not frames_path.exists():save(frames_path,preserve_arrays(a.out,frames))
        identity=dict(geometry=geo,model=model,frame_sha256={k:raw(v) for k,v in frames.items()},source_grid='g5t512',
                      shell_space=[16,128,12,8],upper_patch_controls='original natural-domain band',source_plan=a.plan_sha256)
        identities={};controls={};native_file=a.out/'native_replays.json'
        baseline=json.loads(native_file.read_bytes()) if native_file.is_file() else {}
        for name,(x,d,row,origin,fixture) in states.items():
            p=params[fixture];ex=experiments[fixture]
            contract=dict(shared=identity,fixture=fixture,h_mm=p.h,gap=p.gap,end=p.end,theta_deg=row['theta_deg'],
                          original_x_sha256=raw(x),original_d_sha256=raw(d),original_archive=plan['fixtures'][fixture]['archive'],
                          original_history=origin,model=producer,contact=[48,1536,128.,1.])
            cid=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            ctrl=LoadedControl(shell,ex,cp,ex.W,p,np.deg2rad(row['theta_deg']),cid)
            if p.gap=='fixed':ctrl.refine_contact_switch=True
            controls[name]=ctrl;identities[name]=contract
            if name in baseline:
                ob=baseline[name];check(ob['operator_identity']==ctrl.operator_identity and ob['x_sha256']==raw(x) and ob['d_sha256']==raw(d),'Different saved native state')
                continue
            e,g=shell.energy_gradient(x);st=shell.strains(x)
            data=dict(membrane_J=st['membrane_J'],bending_J=st['bending_J'],shell_J=st['total_J'],
                      min_area_ratio=st['min_area_ratio'],quadrature_strain_extrema={f+'_'+v:st[('mid' if f=='middle' else f)+'_'+v]
                       for f in ('middle','exterior','interior') for v in ('min','max')})
            n=ShellRule(None,'native16x128');n.bind_signed(x,e,g,data);_,grad,ob=ctrl.read(n,x,d)
            check(ctrl.allowed(ob) and len(grad)==ex.W.shape[1]+(2 if p.gap=='compliant' else 0) and
                  np.allclose(ob['finger_N'],origin['finger_N'],rtol=3.e-7,atol=2.e-7) and
                  all(np.isclose(ob[k],row[k],rtol=3.e-7,atol=3.e-9) for k in
                      ('total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','membrane_J','bending_J')),
                  'Different original numerical field '+name)
            baseline[name]=ob;save(native_file,baseline)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.));events=[]
        def calibration(event):
            events.append(event);save(a.out/'material_matrix_checks.json',dict(events=events))
        def build(order,nt,cap,part):
            return StreamedShell(shell,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,budget*part,4,guard)
        st=build(5,512,32,.7);high=ShellRule(st,'g5t512')
        try:
            tile=a.out/'source_tiles.npz'
            data,diag=evaluate_many(st,{n:row[0] for n,row in states.items()},identity,checkpoint=tile,
                                    restore=tile if tile.is_file() else None,save_every=64)
            receipt['shared_source']=dict(new_geometry_tiles=diag['new_geometry_tiles'],restored_tiles=diag['restored_tiles'],
                   elapsed_seconds=diag['elapsed_seconds'],physical_fields=diag['source_states'],rule='g5t512')
            for name,(x,d,row,origin,fixture) in states.items():
                ctrl=controls[name];u,g,terms=data[name];high.bind_signed(x,u,g,terms);nf=ctrl.read(high,x,d)
                root=a.out/'fields'/name;root.mkdir(parents=True,exist_ok=True)
                marker=root/'source_at_original.json'
                if not marker.exists():
                    loc=root/'original';loc.mkdir(exist_ok=True)
                    _,gc,gd,_,stats=cp.value(x,ctrl.theta,d,ctrl.p.penalty)
                    saved=preserve_arrays(loc,dict(x=x,d=d,shell_gradient=g,contact_gradient=gc,
                                          contact_travel_gradient=gd,projected_total=nf[1]))
                    save(marker,dict(origin=origin,operator=ctrl.operator_identity,source=nf[2],native=baseline[name],
                                     records=saved,records_relative_to='original',finger_geometry=stats['fingers']))
                receipt['fields'].setdefault(name,{}).update(native_status='stationary',source_projected_inf=nf[2]['projected_inf'],
                         source_stationary=ctrl.allowed(nf[2]),source_observations=str(marker.relative_to(a.out)),
                         source_observations_sha256=digest(marker),allowed_dimension=len(nf[1]))
            receipt['stage']='all signed native fields read on common G5';flush()
            high.stream=ShoulderMomentTangent(st,calibration);mixed=ShellRule(ShoulderMomentTangent(build(3,256,16,.3),calibration),'g3t256')
            try:
                chosen=[k+'-'+str(plan['primary'][k]) for k in FIXTURES]
                chosen+= [n for n in states if n not in chosen]
                if a.targets:
                    target_set=set(a.targets.split(','));check(target_set<=set(states),'Unknown historical target')
                    chosen=[n for n in chosen if n in target_set]
                for name in chosen:
                    x,d,_,origin,fixture=states[name];ctrl=controls[name];root=a.out/'fields'/name
                    high.bind_signed(x,*data[name])
                    result=correct(root,ctrl,high,mixed,x,d,origin,identities[name],baseline[name],guard,build)
                    receipt['fields'][name].update(final=result['stage'],final_summary_sha256=digest(root/'terminal.json'),
                           final_projected_inf=result['final']['projected_inf'],final_N=result['final']['finger_N'],
                           final_torque_Nm=result['final']['drive_torque_Nm'])
                    flush()
                receipt['stage']='requested source fields processed';flush()
                return 0 if all(receipt['fields'][n]['final']=='complete measured source field' for n in chosen) else 2
            finally:mixed.stream.close()
        finally:st.close()



def held_differences(coarse,fine):
    values={}
    for key in ('amplitude_ratio','C_over_C0','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
                'membrane_J','bending_J','shell_J','total_potential_J','finger_J','contact_J','finger_N','finger_travel_mm'):
        vals=zip(np.atleast_1d(coarse[key]),np.atleast_1d(fine[key]))
        for i,(left,right) in enumerate(vals):
            label=key+'_'+str(i+1) if isinstance(fine[key],list) else key
            diff=abs(float(right)-float(left))
            values[label]=dict(coarse=float(left),fine=float(right),absolute_difference=diff,
                               relative_to_fine=diff/abs(float(right)) if right else None)
    return values


def correct(root,ctrl,high,mixed,x,d,origin,contract,native,guard,build):
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_source_predict_correct_4f20805d import ShellRule,relax,source_comparison
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
    n=ctrl.W.shape[1]+(2 if ctrl.soft else 0)
    ptrfile=root/'progress.json';terminal=root/'terminal.json'
    result=json.loads(terminal.read_bytes()) if terminal.is_file() else {}
    z,dd=x,d
    if ptrfile.is_file():
        ptr=json.loads(ptrfile.read_bytes());field=root/ptr['file']
        check(digest(field)==ptr['state_sha256'] and ptr['origin']==origin and ptr['model_contract']==contract
              and ptr['rule']=='g5t512','Different accepted state for this historical fixture')
        with np.load(field,allow_pickle=False) as ar:
            z=ar['x'].copy();dd=ar['d'].copy();meta=json.loads(ar['metadata'].item())
        check(raw(z)==ptr['x_sha256']==meta['x_sha256'] and raw(dd)==ptr['d_sha256']==meta['d_sha256']
              and meta['origin']==origin and meta['model_contract']==contract and meta['observed']==ptr['observed']
              and z.shape==(627,) and dd.shape==(2,) and (ctrl.soft or np.array_equal(dd,np.zeros(2))),
              'Different saved coefficients or travels')
        if result.get('stage') in ('accepted source and physical outputs','complete measured source field'):
            check(result['final']==ptr['observed'] and result['state_sha256']==ptr['state_sha256']
                  and result['operator']==ctrl.operator_identity,'Wrong owner of the accepted equilibrium')
            fr=read_frame(root,result['gradient_files']);obs=result['final']
            high.bind_signed(z,1000.*obs['shell_J'],fr['shell_gradient'],{k:obs[k] for k in
                     ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            if result['stage']=='complete measured source field':
                sp=root/'spectrum.json';check(digest(sp)==result['spectrum_sha256'] and
                     json.loads(sp.read_bytes())['owner']==[ctrl.operator_identity,raw(z),raw(dd)],
                     'Different completed source spectrum')
                return result
    def keep(a,b,value):
        check(value['operator_identity']==ctrl.operator_identity and value['proper_pose'] and
              value['constraint_residual']<1.e-7 and value['source_rule']=='g5t512','Different branch or source rule')
        return snapshot(root,a,b,origin,contract,'g5t512',value)
    initial=ctrl.read(high,x,d)
    if result.get('stage')!='accepted source and physical outputs':
        start=initial if np.array_equal(z,x) and np.array_equal(dd,d) else ctrl.read(high,z,dd)
        if not ptrfile.is_file():keep(z,dd,start[2])
        log=[];z,dd,current=relax(ctrl,high,mixed,z,dd,start,keep,guard,log)
        ob=current[2];ptr=keep(z,dd,ob)
        save(root/'iterations.json',log)
        check(ob['total_potential_J']<=initial[2]['total_potential_J']+2.e-11,'Potential increased above this actual origin')
        result=dict(stage='source equilibrium unfinished',operator=ctrl.operator_identity,origin=origin,
                    final=ob,state_sha256=ptr['state_sha256'],endpoint=ptr['file'],
                    stationary=ctrl.allowed(ob),total_allowed=n,initial_G5=initial[2],
                    native_to_current=held_differences(native,ob))
        save(terminal,result)
        if not ctrl.allowed(ob):return result
        gs=high(z)[1];_,gc,gd,_,stats=ctrl.cp.value(z,ctrl.theta,dd,ctrl.p.penalty)
        projected=ctrl.W.T@(gs+gc)
        derivatives=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd)
        if ctrl.soft:
            projected=np.r_[projected,gd+ctrl.stiffness*dd];derivatives['spring_gradient']=ctrl.stiffness*dd
        else:derivatives['fixed_gap_travel']=dd
        check(len(projected)==n and np.allclose(projected,current[1],rtol=3.e-7,atol=2.e-9),'Different full held gradient')
        derivatives['projected_total']=projected
        result['gradient_files']=preserve_arrays(root,derivatives)
        result['source_axes']={}
        for order,nt,cap in ((3,512,16),(5,256,32)):
            other=ShellRule(build(order,nt,cap,0.),'g%dt%d'%(order,nt))
            try:v=ctrl.read(other,z,dd)[2]
            finally:other.stream.close()
            result['source_axes'][other.name]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),
                    upper_drive_torque_Nm=v['upper_drive_torque_Nm'],lower_drive_torque_Nm=v['lower_drive_torque_Nm'],
                    amplitude_ratio=v['amplitude_ratio'],finger_N=v['finger_N'],physics=source_comparison(v,ob),
                    held=held_differences(v,ob))
        fields=[('loaded',origin['index'],{'fingers':stats['fingers']},z,dd)]
        peaks={ij:read_level(ctrl.shell,fields,*ij)[0] for ij in ((24,512),(48,256),(48,512))}
        result.update(stage='accepted source and physical outputs',hand=dict(fingers=stats['fingers'],fit=ctrl.ex.iso.evaluate(z,ctrl.theta,stats)),
                      face_grid=[48,512],surface=envelope(peaks[48,512]),peak_coordinates=peaks[48,512]['extrema'],
                      face_sampling=dict(radial=compare_envelopes(peaks[24,512],peaks[48,512]),
                                         angular=compare_envelopes(peaks[48,256],peaks[48,512])))
        save(terminal,result)
    spec,cal=ctrl.spectrum(high,z,dd,guard)
    check(len(spec['sorted_eigenvalues'])==spec['dimension']==n and
          np.isclose(spec['projected_inf'],result['final']['projected_inf'],rtol=2.e-4,atol=2.e-8),
          'Incomplete terminal spectrum of this shape and finger fixture')
    save(root/'spectrum.json',dict(owner=[ctrl.operator_identity,raw(z),raw(dd)],spectrum=spec,calibration=cal))
    result['spectrum_sha256']=digest(root/'spectrum.json')
    result['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
    result['stage']='complete measured source field';save(terminal,result)
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('cache','grid-dir','out','plan'):ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--kernel-cache-mib',type=float,default=6500.)
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--targets')
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Cross-run restart requires both signed arguments')
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:]));raise
