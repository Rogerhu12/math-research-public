"""Read and release a measured H8 field on its own fine first-return history."""
import argparse
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as chronology

HERE = Path(__file__).resolve()
check,digest = chronology.previous.check,chronology.previous.digest


def resume_releases(a, plan):
    if a.release_resume is None:
        return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    check(digest(a.release_resume) == a.release_resume_sha256, 'Different release restart registration')
    reg=json.loads(a.release_resume.read_bytes())
    run,packet=branch_archive(reg,a.grid_dir/'released_checkpoints')
    with packet as archive:
        recorded=json.loads(member(archive,run,'measured_releases.json'))
        check(run['script_sha256'] == digest(HERE) and recorded['parent_plan'] == a.release_plan_sha256 and
              recorded['index'] == plan['index'] and recorded['x'] == plan['x'] and recorded['d'] == plan['d']
              and recorded['held_operator'] == plan['operator'], 'Different fine-grid release parent')
        for name in run['outputs']:
            path=Path(name)
            wanted=(len(path.parts)>=3 and path.parts[:2] in tuple(('release_source','%03d-%s'%(plan['index'],kind)) for kind in ('waist','polar')))
            if name=='polar_direction.npz' or (wanted and path.suffix in ('.npz','.json')):
                check(not path.is_absolute() and '..' not in path.parts, 'Invalid release checkpoint path')
                dest=a.out/path
                dest.parent.mkdir(exist_ok=True,parents=True)
                dest.write_bytes(member(archive,run,name))


def release(a,hist,shell,ex,cp,param,identity,model,frame,low,high,rule,bind,guard,plan):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw,save
    from contact_source_predict_correct_4f20805d import LoadedControl
    from contact_source_release_measured_control_4f20805d import ReleaseControl
    from contact_source_releases_measured_4f20805d import sample_parent
    from contact_H080_soft_sync45_release_actual634_4f20805d import polar_frame
    i=plan['index']
    pointer=hist.doc
    x,d,record=hist.restore(i)
    check(pointer['request_sha256'] == a.registration_sha256 and pointer['physical_model'] == model and
          model['fixture']=='H080-compliant-sync' and model['pad']==[96,3072,128.,1.] and
          model['source_rule']==high.name=='g5t512' and raw(ex.W)==model['W'] and
          raw(ex.constraint_rows)==model['A'] and raw(frame['H0'])==model['H0'] and
          raw(cp.rest_centers)==model['centers'] and [raw(b.weights) for b in cp.bands]==model['reference_weights'] and
          record['index']==i and record['theta_deg']==plan['theta_deg'] and
          record['stationary_on_fine_rule'] and record['selected_spectrum_classification']==plan['held_stability'] and
          pointer['nodes'][str(i)]==plan['node'] and record['endpoint']==plan['endpoint'] and
          (raw(x),raw(d))==(plan['x'],plan['d']) and record['operator_identity']==plan['operator'],
          'Different chronological state, source rule, gauge or finger quadrature')
    for name,checksum in plan['source_members'].items():
        check(digest(a.out/name)==checksum,'Different recovered physical member '+name)
    bind(x)
    calls=high.traversals
    u,g,parts=high(x)
    theta=np.deg2rad(plan['theta_deg'])
    held=LoadedControl(shell,ex,cp,ex.W,param,theta,identity)
    state=held.read(high,x,d)
    prior=record['actual']
    keys=('finger_N','finger_travel_mm','membrane_J','bending_J','shell_J','total_potential_J',
          'projected_inf','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')
    check(held.operator_identity==plan['operator'] and held.allowed(state[2]) and
          raw(g)==plan['raw_material_g'] and abs(u/1000.-prior['shell_J'])<2.e-12 and
          all(np.allclose(state[2][key],prior[key],rtol=2.e-7,atol=2.e-8) for key in keys) and
          high.traversals==calls,'Different original held shell, two finger springs or split moments')
    ex.Wrel=polar_frame(a.out,ex.constraint_rows,ex.W,frame['H0'])
    control=dict(history=identity,request=a.registration_sha256,parent=record['endpoint'],
                 x=raw(x),d=raw(d),held_operator=held.operator_identity,source=high.name)
    doc=dict(index=i,degree=plan['theta_deg'],x=raw(x),d=raw(d),held_operator=held.operator_identity,
             parent_plan=a.release_plan_sha256,physical_history=identity,held=state[2],
             held_stability=record['selected_spectrum_classification'],release={})
    def publish():
        save(a.out/'measured_releases.json',doc)
    def probe(which):
        return rule(*{'radial_probe':(3,512,16,0.),'angular_probe':(5,256,32,0.)}[which])
    for kind,W,A in (('waist',ex.W,ex.constraint_rows),('polar',ex.Wrel,ex.constraint_rows[:6])):
        ctrl=ReleaseControl(shell,ex,cp,param,theta,control,kind,W,A)
        extra=ctrl.initial(d)
        energy,gradient,ob=ctrl.read(high,x,extra)
        check(len(gradient)==(632 if kind=='waist' else 641) and np.isfinite(gradient).all() and
              high.traversals==calls,'Different released coordinates or repeated held source')
        doc['release'][kind]=dict(initial=ob,initial_extra=extra.tolist(),initial_gradient=raw(gradient),
                                  initial_gradient_inf=float(np.max(abs(gradient))),dimension=len(gradient))
    publish()
    for kind in ('waist','polar'):
        bind(x)
        measured=sample_parent(hist,i,kind,shell,ex,cp,param,control,low,high,probe,guard)
        slot=doc['release'][kind]
        slot.update(stage=measured['stage'],complete=bool(measured.get('complete')))
        folder=a.out/'release_source'/('%03d-%s'%(i,kind))
        slot['progress_sha256']=digest(folder/'progress.json')
        if slot['complete']:
            chosen=measured['attempts'][measured['chosen']]
            for key in ('state','lowest_mode'):
                path=Path(chosen[key])
                check(path.name==chosen[key] and path.suffix=='.npz' and digest(folder/path)==path.stem,
                      'Different released endpoint or mode')
            slot.update(observed=measured['observed'],stationary=measured['stationary'],
                        spectrum_classification=measured['spectrum_classification'],
                        lowest=chosen['spectrum']['smallest'],state=chosen['state'],lowest_mode=chosen['lowest_mode'],
                        source_axes=measured['source_axes'],fine_faces=measured['fine_faces'],shape=measured['shape'])
        publish()
    return 0 if all(r['complete'] for r in doc['release'].values()) else 2


def run(a):
    import contact_H080_actual_path_resume_original_band_values_4f20805d as bands
    check(bool(a.release_resume)==bool(a.release_resume_sha256) and digest(a.release_plan)==a.release_plan_sha256,
          'Different release registration')
    p=json.loads(a.release_plan.read_bytes())
    check(p['index'] in (9,18) and p['theta_deg']==5.*p['index'] and
          p['chronological_archive']==a.resume_sha256 and p['registration']==a.registration_sha256 and
          all(digest(HERE.with_name(name))==value for name,value in p['implementations'].items()),
          'Different material history, actual parent or release implementation')
    a.out.mkdir(parents=True,exist_ok=True)
    resume_releases(a,p)
    old=bands.changed
    def prepare(fn,edits,scope):
        if fn.__name__!='execute' or edits is not bands.REPLACEMENTS:
            return old(fn,edits,scope)
        anchor='            declared=np.zeros(639);travel=np.zeros(2)'
        call='            return release_from_history(a,hist,sh,ex,cp,param,identity,model_id,F,low,high,rule,bind,guard)'
        return old(fn,[*edits,(anchor,call)],dict(scope,release_from_history=lambda *args:release(*args,p)))
    with patch.object(bands,'changed',prepare):
        return chronology.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration','resume','release-plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume','release-plan'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--release-resume',type=Path)
    parser.add_argument('--release-resume-sha256')
    parser.add_argument('--through-index',type=int,choices=(144,),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        chronology.previous.shared.save(args.out/'failure_release_from_measured_field.json',
                 dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
