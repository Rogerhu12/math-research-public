"""Continue the registered 4197-direction field after an actual rejected full material step."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
PROFILE = dict(OPENBLAS_CORETYPE='Zen', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               BLIS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_SPR')
if __name__ == '__main__' and any(os.environ.get(k) != v for k,v in PROFILE.items()):
    os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],dict(os.environ,**PROFILE))

import numpy as np
import read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d as reader
import contact_H060_fixed_free80_4197_from_its_complete_8192_gradient_and_4096_secants_4f20805d as physical

old,check = reader.old,reader.check
raw,digest = old.raw,old.digest
CURSOR = 'independent/g5t8192/current_source_partial.npz'


def save(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,separators=(',',':'),allow_nan=False)+'\n')
    tmp.replace(path)


def identity_file(path, record):
    if path.is_file():
        check(json.loads(path.read_bytes()) == record,'Different saved material search at '+str(path))
    else:
        save(path,record)


def saved_direction(path, owner, vector):
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    if path.exists():
        saved,_=unpack(path,owner)
        check(raw(saved['v']) == raw(vector),'Different actual 4197 search vector')
    else:
        packed(path,owner,dict(v=vector))


def descend(target,it,identity,ctrl,high,actual,x,d,base,v,material,guard,original):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    energy,g,ob=base
    root=dict(physical=identity,iteration=it,x=raw(x),d=raw(d),projected_g=raw(g),energy_Nmm=float(energy))
    initial=(it==0)
    if initial:
        check(root['x']==original['accepted_field']['x'] and raw(v)==original['proposals'][0]['direction'] and
              root['projected_g']==original['accepted_field']['projected_total'],'Different initial proposal')
    shell_gradient=high(x)[1]
    contact_gradient=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)[1]
    native_gradient=shell_gradient+contact_gradient
    check(raw(ctrl.W.T@native_gradient)==raw(g),'Different total projected 8192 gradient at accepted field')
    gradients={}
    seen={raw(x)}
    measured=[]
    def line(vector,kind,original_trials=()):
        norm=float(np.linalg.norm(vector))
        slope=float(g@vector)
        check(norm>0 and np.isfinite(norm) and np.isfinite(slope) and slope<0,'Direction must descend at current field')
        mapped=ctrl.W@vector
        unit_work=float(np.spacing(energy))
        kappa=None
        alpha=1.
        first_material=len(original_trials)
        for j in range(13):
            guard()
            if j < first_material:
                alpha=original_trials[j]['decision']['alpha'] if original_trials[j]['decision'] is not None else 2.**(-j)
            tx,td=ctrl.trial(x,d,alpha*vector)
            xid,did=raw(tx),raw(td)
            archived=j<first_material
            if xid in seen:
                check(not archived,'Repeated original material field')
                break
            seen.add(xid)
            if archived:
                tag=original_trials[j]
                check((xid,did)==(tag['x'],tag['d']) and tag['search_index']==j,'Different retained trial field')
                folder=target/('trial_%d_%d'%(it,j))
            else:
                folder=target/('material_%d_%s_%02d'%(it,kind,j))
            dx=tx-x
            source=dict(parent=root,rule=high.name,source_kernel=identity['source_kernel'],direction=raw(vector),
                        kind=kind,alpha=alpha,x=xid,d=did,actual_x_increment=raw(dx))
            if not archived:
                identity_file(folder/'material_search_identity.json',source)
            try:
                trial=actual(folder,tx,td)
            except ValueError as err:
                if str(err)!='Degenerate or nonfinite fine-rule field':raise
                trial=None
            step_work=float(g@(alpha*vector))
            ok=False
            trace=dict(source={k:value for k,value in source.items() if k!='parent'},parent_projected_inf=ob['projected_inf'],slope_at_zero_Nmm=slope,
                       applied_slope_Nmm=step_work,parent_energy_ulp_Nmm=unit_work,
                       direction_norm=norm,projected_gradient_norm=float(np.linalg.norm(g)),W_direction=raw(mapped),
                       W_direction_norm=float(np.linalg.norm(mapped)),physical_increment_norm=float(np.linalg.norm(dx)),
                       increment_roundoff_norm=float(np.linalg.norm(dx-alpha*mapped)),
                       actual_coefficient_slope_Nmm=float(np.longdouble(native_gradient)@np.longdouble(dx)),
                       descent_cosine=-slope/(norm*float(np.linalg.norm(g))),observed=None)
            if trial is not None:
                e,gt,field=trial
                check((field['x_sha256'],field['d_sha256'],field['operator_identity'],field['source_rule'])==
                      (xid,did,ctrl.operator_identity,'g5t8192'),'Different measured potential or gradient')
                work=float(e-energy)
                derivative=float(gt@vector)
                k_force=(derivative-slope)/alpha
                k_energy=2.*(work-alpha*slope)/(alpha*alpha)
                resolved=np.isfinite([k_force,k_energy]).all()
                check(resolved,'Nonfinite measured directional work')
                # Use the actual same-direction physical secant. An ULP is used only to select the next direction.
                estimates=[k_force] if k_force>0 else []
                if work!=0 and k_energy>0:estimates.append(k_energy)
                kappa=max(estimates) if estimates else None
                ok=bool(np.isfinite(gt).all() and field['proper_pose'] and field['constraint_residual']<1e-7 and
                        step_work<0 and work<=1e-4*step_work)
                trace.update(observed=dict(energy_Nmm=float(e),difference_Nmm=work,
                    shell_difference_Nmm=1000*(field['shell_J']-ob['shell_J']),
                    contact_difference_Nmm=1000*(field['contact_J']-ob['contact_J']),
                    armijo_work_Nmm=1e-4*step_work,directional_derivative_Nmm=derivative,
                    curvature_gradient_Nmm=k_force,curvature_energy_Nmm=k_energy,
                    projected_inf=field['projected_inf'],projected_gradient=raw(gt),pose=field['proper_pose'],
                    constraint=field['constraint_residual'],accepted=ok,energy_equal_at_saved_precision=(work==0)))
                if archived and tag['decision'] is not None:
                    oldrow=tag['decision']
                    check((oldrow['accepted'],oldrow['slope_Nmm'],oldrow['projected_inf'],oldrow['total_potential_J'])==
                          (ok,step_work,field['projected_inf'],field['total_potential_J']),'Changed previously measured full step')
                if k_force>0:
                    gradients[kind]=(alpha,vector.copy(),gt-g,xid,raw(gt))
            if archived and tag['decision'] is None:
                cache=dict(relative_path=str((folder/CURSOR).relative_to(target)),tiles=len(high.stream.schedule),x=xid)
                save(target/('trial_%d_%d.json'%(it,j)),dict(x=xid,d=did,alpha=alpha,slope_Nmm=step_work,
                     source_cache=cache,accepted=ok,field=trial[2] if trial else None))
            measured.append(trace)
            save(target/('measured_search_%d.json'%it),dict(parent=root,steps=measured))
            if ok:
                return tx,td,trial,alpha*vector
            if j+1<first_material:continue
            next_alpha=alpha*.5
            if kappa is not None:
                next_alpha=min(next_alpha,-slope/kappa)
                if abs(slope)*next_alpha<=unit_work:
                    trace['short_step_model_below_one_energy_ulp']=dict(alpha=next_alpha,
                        predicted_linear_work_Nmm=abs(slope)*next_alpha)
                    save(target/('measured_search_%d.json'%it),dict(parent=root,steps=measured))
                    break
            alpha=next_alpha
        return None

    # Read the completed full-step payload and continue the half-step at its exact next tile.
    retained=original['material_trials'] if initial else ()
    accepted=line(v,'saved',retained)
    if accepted is not None:return accepted
    guard()
    matrix,_,_,active=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=None,guard=guard)
    matrix+=material
    sources=[]
    def update(kind):
        row=gradients.get(kind)
        if row is None:return
        alpha,vector,y,xid,gid=row
        s=alpha*vector;bs=matrix@s
        sy=float(s@y);sb=float(s@bs)
        if sb>0 and sy>64*np.finfo(float).eps*np.linalg.norm(s)*np.linalg.norm(y):
            matrix[:]+=np.outer(y,y)/sy-np.outer(bs,bs)/sb
            sources.append(dict(trial_x=xid,trial_projected_gradient=gid,displacement=raw(s),
                                gradient_difference=raw(y),curvature_Nmm=sy))
    update('saved')
    if sources:
        new,shift=direction(matrix,g,2.)
        owner=dict(parent=root,method='measured_secant',source=list(sources),
                   active_set=active['active_set_sha256'],shift=float(shift))
        saved_direction(target/('measured_direction_%d_secant.npz'%it),owner,new)
        result=line(new,'secant')
        if result is not None:return result
        update('secant')
    # A projected-gradient direction in the same coordinates. Use its own curvature to scale the first trial.
    steep=-g.copy()
    k=float(steep@(matrix@steep))
    slope=float(g@steep)
    factor=2./np.linalg.norm(steep)
    if k>0:factor=min(factor,-slope/k)
    new=steep*factor
    owner=dict(parent=root,method='projected_gradient',source=list(sources),
               active_set=active['active_set_sha256'],initial_model_curvature_Nmm=k,scale=float(factor))
    saved_direction(target/('measured_direction_%d_gradient.npz'%it),owner,new)
    result=line(new,'gradient')
    if result is None:
        save(target/'unresolved_search.json',dict(parent=root,exhausted_measured_directions=True,
            projected_inf=ob['projected_inf'],accepted_new_field=False,source='g5t8192'))
    return result

def restore_inputs(a,plan):
    registration=reader.signed(plan['reader_plan'])
    manifest=reader.signed(plan['read_manifest'])
    record=reader.signed(plan['measured'])
    leaf=Path(plan['measured'][0]).name
    check(manifest['outputs'][leaf]==dict(bytes=14002,sha256=plan['measured'][1]) and
          manifest['source_sha']==plan['reader_commit'] and int(manifest['run_id'])==plan['reader_run'] and
          manifest['job']['script']==Path(reader.__file__).name and manifest['script_sha256']==digest(Path(reader.__file__)) and
          manifest['job']['args'][:4]==['--plan','{task}/'+plan['reader_plan'][0],'--plan-sha256',plan['reader_plan'][1]],
          'Different original published material receipt')
    p=reader.signed(registration['physical_plan'])
    worker=reader.signed(p['original_job']);q=reader.signed(p['original_request'])
    spec=q['completed_8192'];proof=reader.signed([spec['path'],spec['sha256']])
    check(record['verified_archive_read'] and registration['archive']==record['physical_archive'] and
          record['execution']==[registration['worker'],registration['physical_plan'],registration['job']] and
          digest(Path(old.__file__))==registration['worker'][1] and digest(Path(physical.__file__))==p['worker'][1] and
          registration['archive']['archive_name']=='q151-extension-'+str(registration['archive']['run_id'])+
          '-1-'+reader.signed(registration['job'])['name'] and worker['script']==Path(physical.__file__).name,
          'Different physical source, retained operator, or original correction')
    pack=a.grid_dir/'measured_8192_half_step.zip'
    reader.archive_download(registration['archive'],pack)
    with ZipFile(pack) as z:
        report=reader.inspect(z,dict(p,actual_archive=registration['archive']),worker,proof)
        stop,signature=reader.document(z,'stop_4197_8192_actual_correction.json')
        check(record['producer_stops'][signature['member']]==dict(record=stop,source=signature)
              and stop['type']=='TimeoutError','Different actual partial material calculation')
    expected=record['current']
    check(all(report[k]==expected[k] for k in report if k!='material_trials'),
          'Different accepted 8192 field, saved direction or true source members')
    trials=[{k:v for k,v in row.items() if k!='incoming_done'} for row in expected['material_trials']]
    check(report['material_trials']==trials and report['accepted_step']==0 and not report['accepted_field_stationary']
          and report['final_response'] is None and len(report['proposals'])==1 and len(trials)==2 and
          [(r['iteration'],r['search_index'],r['done'],r['total']) for r in trials]==[(0,0,4436,4436),(0,1,2373,4436)]
          and trials[0]['decision']['accepted'] is False and trials[1]['decision'] is None,
          'Different full-step rejection or incomplete half-step source')
    return registration,p,worker,report,pack


def run(a):
    check(digest(a.request)==a.request_sha,'Different H6/80 continuation request')
    plan=json.loads(a.request.read_bytes())
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    registration,p,job,original,pack=restore_inputs(a,plan)
    marker=dict(entry=digest(HERE),source=plan['measured'],archive=registration['archive'],
                original_request=p['original_request'],parent=original['accepted_field']['x'],
                fixed_d=original['accepted_field']['d'],direction=original['proposals'][0]['direction'],
                restored_members=original['verified_member_hashes'])
    # An interrupted attempt of this same continuation may supply its own signed output archive.
    later=None
    if 'later_archive' in plan:
        later=a.grid_dir/'later_8192_material_steps.zip'
        reader.archive_download(plan['later_archive'],later)
        with ZipFile(later) as z:
            check(json.loads(z.read('retained_8192_half_step_identity.json'))==marker,
                  'Different later source contract, correction entry or original field')
    save(a.out/'retained_8192_half_step_identity.json',marker)
    child=copy(a)
    arg=job['args']
    child.plan=old.BASE/arg[arg.index('--plan')+1].removeprefix('{task}/')
    child.plan_sha256=arg[arg.index('--plan-sha256')+1]
    child.resume=old.BASE/p['original_request'][0];child.resume_sha256=p['original_request'][1]
    child.tile_rings=int(arg[arg.index('--tile-rings')+1])
    child.kernel_cache_mib=float(arg[arg.index('--kernel-cache-mib')+1])
    child.checkpoint=child.checkpoint_sha256=None
    check(digest(child.plan)==child.plan_sha256,'Different physical control quantities')
    def restore(dest):
        check(dest is child,'Different 4197-field destination')
        with ZipFile(pack) as z:
            for key,sp in original['verified_member_hashes'].items():
                b=z.read(key)
                check(len(b)==sp['bytes'] and sha256(b).hexdigest()==sp['sha256'],'Different original '+key)
                path=dest.out/key;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
        if later is not None:
            with ZipFile(later) as z:
                names=z.namelist()
                check(len(names)==len(set(names)),'Duplicate later material checkpoint')
                for key in names:
                    v=Path(key)
                    if v.parts[:2]!=('field','correct_8192') or v.suffix not in ('.npz','.json'):continue
                    check(not v.is_absolute() and '..' not in v.parts and key==v.as_posix(),'Invalid material checkpoint')
                    path=dest.out/v;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(z.read(key))
    source=inspect.getsource(physical.solve)
    start='            ok=False\n            for j in range(13):'
    end='            if not ok:break'
    check(source.count(start)==1 and source.count(end)==1,'Different original 8192 correction loop')
    lo=source.index(start);hi=source.index(end,lo)+len(end)
    adapted=source[:lo]+"""            selection=take_step(target,it,identity,ctrl,high,actual,x,d,state,v,material,guard,original)
            if selection is None:break
            tx,td,trial,step_vector=selection
            delta=ctrl.W.T@(high(tx)[1]-old_shell_gradient)
            packed(target/('accepted_secant_%d.npz'%it),dict(root=identity,index=it),
                   dict(v=step_vector,shell_gradient_difference=delta),old_x=raw(x),new_x=raw(tx))
            add_secant(step_vector,delta)
            x,d,state=tx,td,trial;write_state(target,identity,x,d,state,it+1,high)"""+source[hi:]
    env=dict(physical.solve.__globals__,take_step=descend,original=original)
    exec(compile(adapted,str(HERE)+'::retained_8192_step','exec'),env)
    with patch.object(physical,'restore_checkpoint',restore),patch.object(physical,'solve',env['solve']):
        return physical.run(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('request','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as exc:
        save(args.out/'actual_8192_half_step_continuation_stop.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-4800:]))
        raise
