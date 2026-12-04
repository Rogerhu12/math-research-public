"""Use the actual 4096-angle first-radius equilibrium and continue in a strictly nested two-radius pressure space."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_H040_force_surface_signed_terminals_4f20805d import branch_archive
from contact_H060_pressure_nested_radii_4f20805d import patches,preserve_old_local


def source_frame(reg,folder):
    from contact_H060_pressure36_4096_terminal_4f20805d import received
    from contact_H060_pressure36_two_rule_correction_4f20805d import load_measured
    accepted=received(reg,folder)
    run,pack=archive(reg,folder)
    with pack as z:
        summary=json.loads(member(z,run,'footprint_angular_summary.json'))
        data=raw_arrays(z,run,summary['endpoint']);meta=json.loads(data['metadata'].item())
        gradients={k:raw_arrays(z,run,v['path'])['values'] for k,v in summary['terminal_arrays'].items()}
    oldx,oldd,oldresult,chart,base_contract,base,previous=load_measured(summary['parent'],folder)
    contract=meta['model_contract']
    check(contract['previous']==previous and contract['source_parent_state']==summary['parent']['state_sha256']
          and summary['original_2048']==oldresult['final'] and raw(oldx)==oldresult['final']['x_sha256'] and
          np.array_equal(oldd,data['d']) and summary['spectrum_head']==accepted['true_loaded_spectrum'],
          'Different 2048 to 4096 pressure-field ancestry')
    return data['x'],data['d'],summary,gradients,chart,contract,base_contract,base


def restore_stage(a,owner):
    if a.resume is None:return None,None
    check(digest(a.resume)==a.resume_sha256,'Different material-space continuation registration')
    q=json.loads(a.resume.read_bytes())
    run,pack=branch_archive(q,a.grid_dir/'later')
    with pack as z:
        stage=json.loads(member(z,run,'nested_reference.json'))
        check(stage['owner']==owner and run['script_sha256']==digest(__file__) and
              run['outputs']['nested_reference.json']['sha256']==q['reference_sha256'],'Different saved nested material map')
        matrices={}
        for name,shape in [('B',(72,72)),('C',(4113,72)),('shell_work',(72,))]:
            spec=stage['arrays'][name];v=raw_arrays(z,run,spec['path'])['values']
            check(v.shape==shape and raw(v)==spec['raw_sha256'] and run['outputs'][spec['path']]['sha256']==spec['npz_sha256'],
                  'Different saved material work or map '+name)
            matrices[name]=v
        if q.get('state_sha256') is None:return (stage,matrices),None
        ptr=json.loads(member(z,run,'progress.json'));arr=raw_arrays(z,run,ptr['file'])
        md=json.loads(arr['metadata'].item())
        check(ptr['state_sha256']==q['state_sha256']==run['outputs'][ptr['file']]['sha256'] and
              ptr['origin']==md['origin']==owner['parent'] and ptr['model_contract']==md['model_contract']
              and ptr['rule']==md['rule']=='g5t4096' and
              raw(arr['x'])==ptr['x_sha256']==md['x_sha256'] and raw(arr['d'])==ptr['d_sha256']==md['d_sha256'],
              'Different accepted pressure-space step')
        (a.out/'states').mkdir(exist_ok=True)
        (a.out/ptr['file']).write_bytes(member(z,run,ptr['file']))
        (a.out/'progress.json').write_bytes(member(z,run,'progress.json'))
        return (stage,matrices),(arr['x'],arr['d'],ptr['model_contract'])


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_source_higher_angular_terminal_4f20805d import native_archive,endpoint
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    check(digest(a.plan)==a.plan_sha256,'Different two-radius material plan')
    task=json.loads(a.plan.read_bytes())
    def original(name):
        path=BASE/task[name]
        check(digest(path)==task[name+'_sha256'],'Different original registration '+name)
        return json.loads(path.read_bytes())
    reg=original('parent');request=original('angular_plan')
    for name,h in task['implementation'].items():check(digest(BASE/'scripts'/name)==h,'Different material method '+name)
    old_plan=BASE/request['pressure_plan']
    check(digest(old_plan)==request['pressure_plan_sha256'],'Different first pressure-space registration')
    fp=json.loads(old_plan.read_bytes());anchor=fp['anchor']
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    folder=a.grid_dir/'signed'
    x,d,s,grad,small,old_contract,first_contract,first_result=source_frame(reg,folder)
    check(request['anchor']==s['parent'] and digest(BASE/task['angular_plan'])==s['plan_sha256'] and
          (first_contract['K'],first_contract['M'],first_contract['contact'])==(24,28,[96,3072,256.]) and
          raw(small['local_W'])==first_contract['local_W_sha256'] and raw(small['coupling'])==first_contract['local_coupling_sha256'],
          'Different original compact material chart')
    native,_,_,identity=native_archive(fp['original'],folder)
    original_ritz=endpoint(anchor,native,identity,folder)
    fr=original_ritz['frame'];data=original_ritz['physics']
    check(anchor==first_result['source'] and first_contract['parent_x']==raw(original_ritz['x']) and
          fr['W'].shape==(4119,4113) and original_ritz['control']==anchor['registered_control'] and
          (anchor['index'],anchor['direction'],anchor['theta_deg'])==(16,'increasing',80.),'Wrong physical history seed')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different canonical model')
    manifest=json.loads(mf.read_bytes())
    check(manifest['source_fields_sha256']==data['geometry'],'Different material geometry')
    for name,h in data['geometry'].items():check(digest(a.cache/name)==h,'Wrong geometry file '+name)
    p=argparse.Namespace(**data['parameters'])
    check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.gtol)==(.6,'fixed','free',16,128,12,8,2.e-5),
          'Different two-pad experiment')
    p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
    theta=np.deg2rad(80.);until=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>until:raise TimeoutError('Retain the active chart and latest accepted G5 state')
    owner=dict(parent=reg,x=raw(x),d=raw(d),plan_sha256=a.plan_sha256,producer_sha256=digest(__file__))
    summary=dict(schema='q151-h060-K24-M28-two-pressure-radii-v1',stage='verified 4096 physical parent',owner=owner,
                 old_spectrum=s['spectrum_head'],old_dimensions=[4155,4149],new_dimensions=[4191,4185],
                 source='g5t4096',contact=[96,3072,256.],old_force=s['final']['finger_N'])
    def flush():save(a.out/'pressure_radii_summary.json',summary)
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-held-compact-radii-') as temp:
        loaded=[Path(k).stem for k in data['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(temp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from contact_footprint_reference_metric_4f20805d import native_metric
        from contact_footprint_source_work_4f20805d import shell_terms
        from contact_footprint_source_tangent_4f20805d import FootprintStream
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_held_exterior_local_indentation_4f20805d import read_indentation
        check(loaded_sources(frozen,data['model'],(FreeShell,Experiment,Contact,Q151Geometry),loaded)['actual_files_match_signed'],
              'Unexpected live shell or pad model')
        geom=Q151Geometry.from_cache(a.cache);orig=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir)
        orig._geom=geom;orig._reference=fr['H0'];W0=fr['W']
        oldfoot=Footprints(first_contract['local_basis']);foot=patches(oldfoot.patches,s['hand'],task['radius_factor'])
        check(foot.patches[:2]==first_result['compact_shapes'] and foot.patches==task['patches'],'Changed patch center, width or metric')
        oldshell=augmented_shell(orig,oldfoot);shell=augmented_shell(orig,foot)
        cp=augmented_contact(Contact(orig,96,3072,10.),shell,foot)
        z0=np.r_[x,np.zeros(36)];ec,gc,gd,mo,_=cp.value(z0,theta,d,p.penalty)
        check(np.allclose(gc[:4155],grad['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gd,grad['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.isclose(ec/1000,s['final']['contact_J'],rtol=2.e-8,atol=2.e-11),
              'Changed original pressure action on zero extension')
        restored,continuation=restore_stage(a,owner)
        if restored is None:
            direction=np.random.default_rng(15187).normal(size=72);direction/=np.linalg.norm(direction)
            virtual,G,source_map,cal=shell_terms(oldshell,x,foot,RadialRule(geom,5,4096,32),4096,direction)
            check(np.allclose(virtual[:36],grad['shell_gradient'][-36:],rtol=2.e-7,atol=2.e-8),
                  'The overlap between old and measured virtual work does not replay')
            fd=cal['central_shell_action_Nmm'];work=cal['source_action_Nmm']
            check(abs(fd[-1]-work)<=5*abs(fd[1]-fd[0])+1.e-6*max(1.,abs(work)),'Independent compact directional derivative differs')
            Ball,Call,metric=native_metric(orig,foot,fr['H0'],W0,G,source_map)
            B,C,joining=preserve_old_local(Ball,Call,small['local_W'],small['coupling'],metric['joint_native_metric_resolved'])
            stage=dict(owner=owner,patches=foot.patches,natural=metric,joining=joining,source_work_check=cal)
        else:
            stage,arrays=restored;B,C,virtual=(arrays[k] for k in ('B','C','shell_work'))
            check(stage['patches']==foot.patches,'Changed compact support during continuation')
        check(np.array_equal(B[:36,:36],small['local_W']) and np.count_nonzero(B[36:,:36])==0 and
              np.array_equal(C[:,:36],small['coupling']),'The old allowed chart changed')
        stage['arrays']=preserve_arrays(a.out,dict(B=B,C=C,shell_work=virtual))
        save(a.out/'nested_reference.json',stage)
        W=np.zeros((4191,4185));W[:4119,:4113]=W0;W[4119:,4113:]=B
        # Use the original column count for the inherited product before appending the new border.
        W[:4119,4113:4149]=-W0@small['coupling'];W[:4119,4149:]=-W0@C[:,36:]
        check(raw(W[:4155,:4149])==old_contract['W_sha256'] and not np.count_nonzero(W[4155:,:4149]),
              'The 4149 stored parent directions failed exact embedding')
        A=np.column_stack([fr['A'],np.zeros((6,72))])
        check(raw(A[:,:4155])==old_contract['A_sha256'],'Different six held controls')
        def loaded_rows(rows):
            check(rows.shape==A.shape and np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10
                  and not np.count_nonzero(rows[:,4119:]),'Local basis changed the upper cap')
            return W
        shell.whitener=loaded_rows
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        contract=dict(parent=old_contract,origin=reg,A_sha256=raw(A),W_sha256=raw(W),local_B=raw(B),local_C=raw(C),
                      source='g5t4096',implementation=task['implementation'],producer=digest(__file__))
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        ctrl.refine_contact_switch=True
        def record(ev):
            with (a.out/'material_checks.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(ev,allow_nan=False)+'\n')
        def rule(ng,nt,cap,share):
            stream=FootprintStream(orig,foot,B,W0,C,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,ng,
                                   a.grid_dir,a.kernel_cache_mib*share,a.tile_rings,guard)
            return ShellRule(stream,f'g{ng}t{nt}')
        high=rule(5,4096,32,.84);predict=rule(5,512,32,.16)
        def keep(z,dd,ob):
            ptr=snapshot(a.out,z,dd,reg,contract,ob['source_rule'],ob)
            summary['last_field']={k:ptr[k] for k in ('state_sha256','x_sha256','d_sha256','file','rule')};flush()
            return ptr
        try:
            old=s['final'];detail={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(z0,1000*old['shell_J'],np.r_[grad['shell_gradient'],virtual[36:]],detail)
            initial=ctrl.read(high,z0,d)
            check(high.traversals==0 and np.allclose(initial[1][:4149],grad['projected_total'],rtol=2.e-7,atol=2.e-8)
                  and np.isclose(initial[2]['total_potential_J'],old['total_potential_J'],rtol=2.e-9,atol=2.e-11),
                  'Different original allowed gradient or pressure energy')
            summary.update(stage='complete enlarged virtual work',initial=initial[2],first_4149_inf=float(max(abs(initial[1][:4149]))),
                           added_36_inf=float(max(abs(initial[1][4149:]))),initial_full_shell_traversals=high.traversals,
                           reference_stage_sha256=digest(a.out/'nested_reference.json'),common_native_metric=stage['joining']['joint_native_metric_resolved'])
            flush();z,dd,cur=z0,d,initial
            if continuation is not None:
                z,dd,c=continuation
                check(c==contract and z.shape==(4191,) and np.array_equal(dd,d),'Wrong resumed geometry or control')
                cur=ctrl.read(high,z,dd)
            keep(z,dd,cur[2]);events=[]
            if not ctrl.allowed(cur[2]):
                z,dd,cur=relax(ctrl,high,predict,z,dd,cur,keep,guard,events)
            final=cur[2];ptr=keep(z,dd,final)
            summary.update(final=final,endpoint=ptr['file'],original_adjacent=compare_values(old,final))
            save(a.out/'iteration_events.json',events)
            if not ctrl.allowed(final) or final['total_potential_J']>old['total_potential_J']+2.e-11:
                summary['stage']='unresolved current equilibrium';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,dd,p.penalty);gs=high(z)[1];gp=W.T@(gs+gc)
            check(np.allclose(gp,cur[1],rtol=2.e-7,atol=2.e-9),'Wrong source endpoint gradient')
            summary['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,projected_total=gp))
            ex.iso.evaluate(z,theta,stats);summary['hand']=stats['fingers']
            summary['hand_adjacent']=difference(finger_quantities({'fingers':s['hand']},old['drive_torque_Nm']*1000,old['contact_J']*1000),
                                                 finger_quantities(stats,mo,ec))
            summary['independent']={}
            for label,order,nt,cap in [('angular',5,2048,32),('radial',3,4096,16)]:
                other=rule(order,nt,cap,0.)
                try:
                    trial=ctrl.read(other,z,dd)
                    summary['independent'][label]=dict(rule=other.name,observed=trial[2],stationary=ctrl.allowed(trial[2]),
                                                        physics=compare_values(trial[2],final))
                    if not ctrl.allowed(trial[2]):
                        summary['independent'][label]['derivatives']=preserve_arrays(a.out,{label+'_shell_gradient':other(z)[1],
                                                                                             label+'_allowed_gradient':trial[1]})
                finally:other.stream.close()
                flush()
            previous_peaks={k:v['fine'] for k,v in s['face_adjacent'].items()}
            if np.array_equal(z,z0):
                peak=previous_peaks;summary['peak_coordinates']=s['peak_coordinates']
            else:
                fields=[('loaded',16,{'fingers':stats['fingers']},z,dd)]
                rec=read_level(shell,fields,96,512)[0];peak=envelope(rec);summary['peak_coordinates']=rec['extrema']
            summary['face_grid']=[96,512];summary['face_adjacent']=difference(previous_peaks,peak)
            summary['peak_locations']=read_locations(shell,z,summary['peak_coordinates'],stats['fingers'],raw(z))
            try:
                dep=read_indentation(cp,z,theta,dd,p.penalty,stats);save(a.out/'actual_contact_indentation.json',dep)
                summary['local_indentation_sha256']=digest(a.out/'actual_contact_indentation.json')
            except (ArithmeticError,ValueError) as exc:summary['local_indentation_unavailable']=str(exc)
            summary['stage']='measured adjacent displacement fields';flush()
            spec,cal=ctrl.spectrum(high,z,dd,guard)
            check(len(spec['sorted_eigenvalues'])==spec['dimension']==4185,'Incomplete current loaded spectrum')
            save(a.out/'current_4185_spectrum.json',dict(spectrum=spec,material_calibration=cal,coordinate_metric=stage['joining']))
            summary['spectrum_head']={k:spec[k] for k in ('dimension','active_side_lowest','classification','tolerance','projected_inf')}
            summary['spectrum_sha256']=digest(a.out/'current_4185_spectrum.json')
            summary['stage']='complete';flush();return 0
        finally:high.stream.close();predict.stream.close()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','out','grid-dir'):p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--tile-rings',type=int,default=2)
    p.add_argument('--kernel-cache-mib',type=float,default=7500.);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256')
    a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete continuation registration')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]))
        raise


if __name__=='__main__':sys.exit(main())

