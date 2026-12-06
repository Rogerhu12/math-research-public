"""Compare the H060 soft synchronous 85-to-90 degree step to two successive 2.5 degree steps."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
from pathlib import Path
from shutil import copyfile
from unittest.mock import patch

import contact_H060_soft_sync_H080_fixed_free_from_244_measured_grip_fields_4f20805d as incoming
import contact_H080_soft_sync_actual70_to90_step2p5_4f20805d as angles

HERE = Path(__file__).resolve()
FOLDER = 'held_85_to_90_step_2p5'
soft = incoming.soft_sync
require = incoming.require


def hash_file(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def restore_local(a):
    with patch.object(angles, 'FOLDER', FOLDER), patch.object(angles, 'HERE', HERE):
        angles.restored_segment(a)


def measure(a, p, coarse, sh, ex, cp, param, owner, model, W, F, low, high, bind_old,
            original_read, advance, correct, guard, emit):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw, save
    from contact_source_path_history_4f20805d import History
    from contact_source_predict_correct_4f20805d import LoadedControl, source_comparison
    from contact_measured_force_phase_continue_4f20805d import save_gradient
    from contact_639_chronological_chord_and_halfturn_4f20805d import bind_material
    from contact_639_save_selected_materials_for_the_original_history_4f20805d import independent_reads

    report = json.loads((a.out/'actual_original_chronological_prefix_from_archive.json').read_bytes())
    expected = report['nodes']
    require(report['archive_sha256'] == p['physical_archive']['archive_sha256'] and
            report['pointer_sha256'] == p['original_pointer_sha256'] and report['physical_owner'] == owner and
            len(expected) == 23 and coarse.doc['physical_model'] == model and
            (model['fixture'], param.h, param.gap, param.end, param.finger_stiffness) ==
            ('H060-compliant-sync', .6, 'compliant', 'sync', 1.) and
            model['source_rule'] == high.name == 'g5t512' and model['pad'] == [96,3072,128.,1.] and
            model['reference_weights'] == [raw(b.weights) for b in cp.bands] and raw(cp.rest_centers) == model['centers'] and
            raw(W) == model['W'] and raw(ex.constraint_rows) == model['A'] and raw(F['H0']) == model['H0'] and
            W.shape == (639,632), 'Different measured H060 grip, material frame or contact grid')
    for i in (16,17,18):
        x, d, row = coarse.restore(i)
        archived = expected[i]
        require(abs(row['theta_deg'] - 5*i) < 1e-10 and row['endpoint'] == p['coarse_endpoints'][str(i)] ==
                archived['endpoint'] and row['source_predecessor'] == expected[i-1]['endpoint'] and
                (raw(x),raw(d)) == (archived['x_sha256'],archived['d_sha256']) and row['stationary_on_fine_rule'],
                'Different actual coarse predecessor, field or control')

    dest = a.out/FOLDER
    dest.mkdir(parents=True, exist_ok=True)
    restore_local(a)
    hist = History(dest, model, a.segment_sha256)
    mats = dest/'materials'
    mats.mkdir(exist_ok=True)

    def load(x):
        if not bind_material(hist,owner,high,x):
            bind_old(x)

    def persist(x):
        energy, gradient, details = high(x)
        path = save_gradient(mats,x,energy,gradient,details,owner)
        return dict(file=str(path.relative_to(dest)),npz_sha256=hash_file(path),raw_sha256=raw(gradient))

    def control(degree):
        return LoadedControl(sh,ex,cp,W,param,np.deg2rad(degree),owner)

    for i in (16,17):
        angles.copy_anchor(coarse,hist,i)
        x,d,row = hist.restore(i)
        before = high.traversals
        load(x)
        require(raw(high(x)[1]) == expected[i]['G5_gradient_sha256'] and
                high.traversals == before, 'Changed original material field')
        persist(x)
    x,d,root = hist.restore(17)
    ctrl = control(85.)
    before = high.traversals
    now = ctrl.read(high,x,d)[2]
    require(ctrl.operator_identity == root['operator_identity'] and ctrl.allowed(now) and
            high.traversals == before and all(np.allclose(now[k],root['actual'][k],atol=2e-8,rtol=2e-7) for k in
            ('finger_N','finger_travel_mm','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
             'projected_inf','membrane_J','bending_J','total_potential_J')), 'Different real 85 degree equilibrium')

    local = copy(a)
    local.out = dest
    local.through_index = 19
    read = angles.clone_closure(original_read,a=local,hist=hist,bind=load,keep_shell=persist)
    read = independent_reads(read,hist,owner,model,param)
    known = {}
    result = dict(contract=a.segment_sha256,archive=p['physical_archive'],original_pointer=p['original_pointer_sha256'],
                  physical_model=owner,root=expected[17],coarse_90=expected[18],fine_controls={})
    def save_status(status):
        result['status'] = status
        save(dest/'angle_step_comparison.json',result)

    def save_accepted(i):
        x,d,row = hist.restore(i)
        parent = hist.restore(i-1)[2]
        load(x)
        require(row['source_predecessor'] == parent['endpoint'] and
                row['theta_deg'] == (87.5 if i == 18 else 90.) and row['stationary_on_fine_rule'],
                'Disconnected refined equilibrium')
        result['fine_controls'][str(i)] = dict(index=i,theta_deg=row['theta_deg'],endpoint=row['endpoint'],
            source_predecessor=parent['endpoint'],selected_seed=row['selected_seed'],
            material_gradient=persist(x),x=raw(x),d=raw(d),operator=row['operator_identity'],
            actual=row['actual'],stability=row.get('selected_spectrum_classification'))
        save_status('accepted fine equilibrium')
        return row

    save_status('root verified')
    for i,degree in ((18,87.5),(19,90.)):
        guard()
        if str(i) in hist.doc['nodes']:
            row = save_accepted(i)
            if row['selected_seed'] != 'source_predecessor':
                save_status('alternate equilibrium selected')
                return 2
            continue
        px,pd,prior = hist.restore(i-1)
        load(px)
        ctrl = control(degree)

        def solve(pred,fine,x,d,record,deadline):
            load(x)
            start = ctrl.read(fine,x,d)
            logs = []
            def note(item):
                emit(dict(path_index=i,**item))
                logs.append({k:item[k] for k in ('kind','iteration','elapsed_s') if k in item})
            xx,dd,last = correct(ctrl,fine,x,d,start,record,note,deadline)
            mixed = ctrl.read(pred,xx,dd)[2]
            return xx,dd,dict(initial_fine=start[2],final_fine=last[2],optimizations=logs,
                mixed_same_final_field=dict(stationary=ctrl.allowed(mixed),physics=source_comparison(mixed,last[2])))
        ctrl.solve_candidate = solve

        def record(idx,name,sx,sd,x,d,ob):
            if ob['source_rule'] == high.name:
                persist(x)
            hist.record(idx,name,sx,sd,x,d,ob)

        saved = hist.candidates(i)
        for xx,dd,_ in saved.values():
            load(xx)
        alternate = (px,pd,dict(kind='same predecessor',theta_deg=degree))
        if degree == 90.:
            cx,cd,coarse90 = coarse.restore(18)
            before = high.traversals
            load(px)
            bind_old(cx)
            u0 = ctrl.read(high,px,pd)[0]
            _,gs,_ = high(px)
            _,gc,gd,_,_ = cp.value(px,ctrl.theta,pd,param.penalty)
            uc,gc_trial,oc = ctrl.read(high,cx,cd)
            slope = float((gs+gc)@(cx-px)+(gd+param.finger_stiffness*pd)@(cd-pd))
            require(high.traversals == before and ctrl.operator_identity == coarse90['operator_identity'] and
                    ctrl.allowed(oc) and raw(high(cx)[1]) == expected[18]['G5_gradient_sha256'],
                    'Changed same-control coarse field or gradient')
            permitted = bool(slope < 0 and uc < u0 and uc <= u0 + 1e-4*slope and np.isfinite(gc_trial).all() and
                             oc['proper_pose'] and oc['constraint_residual'] < 1e-7)
            details = dict(fine_parent=prior['endpoint'],coarse_candidate=coarse90['endpoint'],slope_Nmm=slope,
                           true_initial_J=u0/1000.,true_candidate_J=uc/1000.,armijo=permitted)
            save(dest/'same_control_candidate_019.json',details)
            if permitted:
                alternate = (cx,cd,dict(kind='same-control original field after actual Armijo descent',**details))

        def events(index,name,parent,x,d,ob,flags):
            before = np.asarray(parent[2]['actual']['finger_area_mm2']) > 0.
            after = np.asarray(ob['finger_area_mm2']) > 0.
            return ['observed change of positive finger area'] if not np.array_equal(before,after) else []

        xx,dd,row = advance(ctrl,low,high,(px,pd,prior),alternate,degree,i,[],known,record,guard,
                            restored=saved,finish=hist.finish,stability_events=events,gradient_trials=8)
        if not row['stationary_on_fine_rule']:
            save(dest/'unresolved.json',row)
            save_status('unfinished equilibrium')
            return 2
        persist(xx)
        hist.node(row)
        row = save_accepted(i)
        if row['selected_seed'] != 'source_predecessor':
            save_status('alternate equilibrium selected')
            return 2

    x,d,fine90 = hist.restore(19)
    cx,cd,coarse90 = coarse.restore(18)
    result['common_90'] = dict(coarse_endpoint=coarse90['endpoint'],fine_endpoint=fine90['endpoint'],
        preceding_87p5=hist.restore(18)[2]['endpoint'],quantities=angles.comparisons(fine90['actual'],coarse90['actual']),
        coefficient_l2_mm=float(np.linalg.norm(x-cx)),travel_difference_mm=(d-cd).tolist())
    save_status('two stationary half steps; independent read pending')
    coarse_face_path = coarse.out/'physical_018.json'
    cf = json.loads(coarse_face_path.read_bytes())
    require(hash_file(coarse_face_path) == p['coarse90_physical_sha256'] and
            cf['endpoint'] == coarse90['endpoint'] and cf['model'] == owner, 'Changed original 90 degree face or source')
    path = dest/'physical_019.json'
    same_state = (raw(x),raw(d),fine90['operator_identity']) == (raw(cx),raw(cd),coarse90['operator_identity'])
    if same_state and not path.exists():
        save(path,dict(cf,index=19,endpoint=fine90['endpoint'],actual=fine90['actual'],shell_gradient=persist(x),
                       same_field_source=dict(member=coarse_face_path.name,sha256=hash_file(coarse_face_path))))
    else:
        for rule in ('g3t512','g5t256'):
            member = Path('independent_material')/rule/(raw(x)+'.npz')
            if (coarse.out/member).is_file() and not (dest/member).exists():
                (dest/member).parent.mkdir(exist_ok=True,parents=True)
                copyfile(coarse.out/member,dest/member)
        read(19)
    ff = json.loads(path.read_bytes())
    require(ff['endpoint'] == fine90['endpoint'] and ff['model'] == owner, 'Different actual refined readback')
    a0,b0 = ff['face']['fine_envelope'], cf['face']['fine_envelope']
    faces = {}
    for label in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'):
        fine, coarse_value = a0[label], b0[label]
        faces[label] = dict(coarse=coarse_value,fine=fine,absolute_difference=abs(fine-coarse_value),
                            relative_to_fine=abs((fine-coarse_value)/fine) if fine else None)
    result['common_90'].update(
        same_state_and_contact_operator=same_state,face_comparison=faces,
        original_physical_sha256=hash_file(coarse_face_path),fine_physical_sha256=hash_file(path),
        original_grid=cf['face']['grid'],fine_grid=ff['face']['grid'],
        original_face=b0,fine_face=a0,coarse_shape=cf['shape'],fine_shape=ff['shape'],
        coarse_axes=cf['source_axes'],fine_axes=ff['source_axes'])
    save_status('two true half steps with both same-control material and face reads')
    return 0


def run(a):
    require(hash_file(a.segment) == a.segment_sha256 and bool(a.segment_resume) == bool(a.segment_resume_sha256),
            'Different refined-control registration')
    p = json.loads(a.segment.read_bytes())
    require(a.registration_sha256 == p['original_registration'] and a.resume_sha256 == p['original_resume'] and
            all(hash_file(HERE.with_name(n)) == s for n,s in p['operators'].items()),
            'Different original grip, material, or correction operator')
    original = soft.shared.measured_owner
    code = inspect.getsource(original)
    before = '    environment=dict(owner.execute.__globals__,'
    require(code.count(before) == 1, 'Changed original synchronous physical owner')
    inject = ("    change('            declared=np.zeros(639);travel=np.zeros(2)',"
              "'            return local_cell(a,hist,sh,ex,cp,param,identity,model_id,W,F,low,high,bind,"
              "read_physics,advance,correct,guard,event)')\n")
    scope = dict(original.__globals__,local_cell=lambda args,*v:measure(args,p,*v))
    exec(compile(code.replace(before,inject+before+'local_cell=local_cell,'),str(HERE)+'::source_owner','exec'),scope)
    with patch.object(incoming,'HERE',HERE), patch.object(soft,'measured_owner',scope['measured_owner']):
        return incoming.run(a)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','resume','segment','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume','segment'):
        parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--segment-resume',type=Path)
    parser.add_argument('--segment-resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=(144,))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        soft.shared.save(args.out/'failure_held_angle_refinement.json',dict(
            type=type(error).__name__,message=str(error),trace=traceback.format_exc()[-5000:]))
        raise
