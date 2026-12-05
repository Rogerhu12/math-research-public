"""Read 24 fixed-control material variations at the measured sixty-degree single-chord field."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import fold_a60_preserve_actual_chord_frame_4f20805d as frame

bridge, original, radial, require = frame.bridge, frame.original, frame.radial, frame.require
virtual, STEPS = bridge.virtual, bridge.STEPS


def initial_sums():
    return dict(gradient=np.zeros(3745), energies=np.zeros(2), peaks=np.zeros(3),
                area=np.ones(1)*np.finfo(float).max, jets=np.zeros(6), chord=np.zeros(6),
                old_label_errors=np.zeros((11,6)), direct=np.zeros(1), absolute=np.zeros(1),
                shifts=np.zeros(4), trial_area=np.full(4,np.finfo(float).max))


def integrate(a, state, model, y, rule, direction, contract):
    order = rule.meta['order']
    filename = a.out/f'G{order}_exact_field.npz'
    sums = initial_sums()
    start = 0
    spans = virtual.blocks.spans(rule)
    require(len(rule.u) == 128 and len(spans) == {3:328, 5:556}[order], 'Unregistered source layout')
    if filename.exists():
        with np.load(filename, allow_pickle=False) as source:
            require(set(source.files) == {'contract','done',*sums} and str(source['contract']) == contract,
                    'Different material-field accumulator')
            start = int(source['done'])
            require(0 < start <= len(spans), 'Invalid source cursor')
            for key, empty in sums.items():
                arr = source[key]
                require(arr.shape == empty.shape and arr.dtype == empty.dtype and np.isfinite(arr).all(),
                        'Invalid accumulator ' + key)
                sums[key] = arr.copy()
    for i, (chart, side, part) in enumerate(spans[start:], start+1):
        if time.monotonic() >= a.deadline:
            raise TimeoutError('Partial fixed-control source blocks preserved')
        tile = original.prior.pieces.ChartBlock(rule, chart, side, part)
        (block, j0, sign), = radial.SplitQuadrature(model,tile,False).blocks()
        q, _, u, _ = tile.integration(chart,side)
        old = state['model'].sample(chart,q,u,side)
        actual, force, em, eb, jac = virtual.forces(block,y)
        sums['jets'] = np.maximum(sums['jets'], frame.six_errors(actual,old.jets(state['x'])))
        sums['chord'] = np.maximum(sums['chord'], frame.six_errors(block.basis.extra[-1],old.basis.extra[-1]))
        require(max(np.max(sums['jets']),np.max(sums['chord'])) < 1.e-7,
                'Original chord or measured field changed on a source tile')
        sums['old_label_errors'] = np.maximum(sums['old_label_errors'],model.common.old_label_error_upper)
        sums['gradient'] += block.basis.adj(force)
        sums['energies'] += [em.sum(),eb.sum()]
        sums['peaks'] = np.maximum(sums['peaks'],bridge.surface_peaks(block,actual,sign))
        sums['area'][0] = min(sums['area'][0],np.min(jac/j0))
        if direction is not None:
            delta = block.basis.apply(direction)
            sums['direct'][0] += np.vdot(force,delta[1:]).real
            sums['absolute'][0] += np.sum(abs(force*delta[1:]))
            for k, step in enumerate(STEPS):
                _, jt, et, kt = block.forms_at(actual+step*delta)
                mt, bt = block.s.invariant(et,block.Cm)[0], block.s.invariant(kt,block.Cb)[0]
                sums['shifts'][k] += np.sum(mt-em)+np.sum(bt-eb)
                sums['trial_area'][k] = min(sums['trial_area'][k],np.min(jt/j0))
        if i % 8 == 0 or i == len(spans) or time.monotonic() >= a.deadline:
            virtual.checkpoint(filename,contract=contract,done=i,**sums)
    return sums,dict(rule=rule.meta,member=filename.name,sha256=radial.sha(filename),
                     completed=len(spans),restored=start)


def measured(tag, state, sums, lift, allowed):
    g = sums['gradient']
    old = np.r_[g[:3720],g[-1]]
    archived = state['gradients'][tag]
    obs = state['obs'][tag]
    energies = sums['energies']/1000
    prior = np.array([obs['membrane_J'],obs['bending_J']])
    peaks = np.array([obs[key] for key in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')])
    error = float(np.max(abs(old-archived)))
    proj_old = state['D'].T @ old
    original_reactions = state['L'].T @ old
    require(error<=1.e-9+1.e-7*np.max(abs(archived))
            and np.max(abs(proj_old))<=1.e-8
            and np.max(abs(original_reactions-state['L'].T@archived))<1.e-9
            and np.all(abs(energies-prior)<=1.e-18+1.e-7*abs(prior))
            and abs(sums['area'][0]-obs['min_area_ratio'])<1.e-10
            and np.all(abs(sums['peaks']-peaks)<=1.e-15+1.e-7*peaks),
            'Original gradient, fixed section, reactions, energy, area or strains failed source replay')
    work = allowed.T@g[:-1]
    return dict(gradient_sha256=radial.digest(g), archived_single_chord_gradient_sha256=radial.digest(archived),
                archived_gradient_replay_max_abs=error, retained_single_chord_projected_inf=float(np.max(abs(proj_old))),
                retained_single_chord_projected_l2=float(np.linalg.norm(proj_old)),
                retained_single_chord_C_S_reactions_N=original_reactions.tolist(),
                common_C_S_lift_work_N=(lift.T@g[:-1]).tolist(), common_section_inf=float(np.max(abs(work))),
                common_section_l2=float(np.linalg.norm(work)), retained_3712_inf=float(np.max(abs(work[:3712]))),
                common_24_fixed_section_work=work[-24:].tolist(), actual_energy_J=energies.tolist(),
                actual_total_J=float(sum(energies)), source_peaks=sums['peaks'].tolist(),
                area_ratio=float(sums['area'][0]), entire_source_six_jet_relative=sums['jets'].tolist(),
                entire_source_chord_relative=sums['chord'].tolist(), original_11_source_jet_error=sums['old_label_errors'].tolist())


def run(a,p,tmp):
    for path, digest in p['source_sha256'].items():
        require(radial.sha(a.base/path)==digest, 'Changed registered source '+path)
    plan = original.signed(a.base,*p['measured_parent_request'])
    require(all(radial.sha(a.base/k)==v for k,v in plan['sources'].items()), 'Changed parent operator')
    section = original.signed(a.base,*plan['original_request'])
    parent = original.signed(a.base,*section['actual_section_receipt'])
    require(parent['producer']['producer']==plan['producer'] and parent['state']['x_sha256']==plan['original_x']==p['registered_original_field'],
            'Different actual fixed-section parent')
    state = original.original_frame(a,section,parent,tmp)
    model,y,lift,D,audit = frame.prepare(a,plan['archived_unit_borders'],state,tmp)
    coordinates = original.signature(dict(rows=radial.digest(model.observables), gauge=radial.digest(model.gauge),
                                         extras=[radial.digest(v) for v in model.basis.extra],
                                         parent=state['coordinates'], chart=radial.digest(D),
                                         natural_border=audit['natural_border_sha256']))
    contract = original.signature([a.plan_sha,plan['original_x'],radial.digest(y),coordinates,state['h'],state['C']])
    resume = {}
    if a.resume:
        run_id, att, case, _, _ = a.resume.split('/')
        r = json.loads((a.base/'results/runs'/run_id/('extension-'+att+'-'+case)/'run.json').read_bytes())
        require(r['script_sha256']==radial.sha(Path(__file__)), 'Different resume program')
        names = [name for name in ('G3_exact_field.npz','G5_exact_field.npz','trial.npz') if name in r['outputs']]
        if names:
            directory,resume = original.prior.fetch.fetch_members(a,a.resume,names,tmp)
            for name in names:
                shutil.copyfile(directory/name,a.out/name)
    original.fold.wall(model,state['h'])
    virtual.checkpoint(a.out/'actual_field.npz',contract=contract,x=y,original=state['x'])
    report = dict(plan_sha256=a.plan_sha,contract=contract,physical_reference=audit,source=parent['producer'],
                  field=dict(member='actual_field.npz',sha256=radial.sha(a.out/'actual_field.npz')),
                  control=dict(h_mm=state['h'],C_mm=state['C'],S_mm=0.,angle_deg=60),
                  complete_3745_rank_or_spectrum_evaluated=False,new_equilibrium_solved=False,
                  new_critical_thickness_measured=False,restore=resume,levels={})
    original.cp.atomic_json(a.out/'exact_field_source.json',report)
    direction=None
    for order in (3,5):
        tag = 'G'+str(order)
        rule=state['rules'][order]
        sig=original.signature([contract,rule.meta,None if direction is None else radial.digest(direction)])
        sums,progress=integrate(a,state,model,y,rule,direction,sig)
        row=measured(tag,state,sums,lift,D)
        row['source']=progress
        if order==3:
            selected=3712+int(np.argmax(abs(row['common_24_fixed_section_work'])))
            direction=np.r_[D[:,selected],0.]
            path=a.out/'trial.npz'
            if path.exists():
                with np.load(path,allow_pickle=False) as z:
                    require(str(z['contract'])==contract and str(z['gradient'])==row['gradient_sha256']
                            and int(z['index'])==selected and np.array_equal(z['direction'],direction),
                            'Saved trial differs from the physical G3 selection')
            else:
                virtual.checkpoint(path,contract=contract,index=selected,gradient=row['gradient_sha256'],direction=direction)
            gauge=float(np.max(abs(model.gauge@direction)))
            controls=float(np.max(abs(model.projected_equator(np.pi/3)[1]@direction)))
            norm2=float(direction@(model._reference@direction))
            require(max(gauge,controls)<1.e-8 and abs(norm2-1.)<1.e-5,
                    'The selected material direction changed fixed pose, control or reference unit')
            g3_work=float(direction@sums['gradient'])
            row['selected_trial']=dict(common_index=selected,unit_energy=norm2,gauge=gauge,
                                       controls=controls,work=g3_work,sha256=radial.sha(path))
        else:
            shifts=sums['shifts']
            fd=np.array([(shifts[k]-shifts[k+1])/(2*STEPS[k]) for k in (0,2)])
            slope=float(direction@sums['gradient'])
            direct=float(sums['direct'][0])
            unc=float(max(abs(direct-slope),abs(direct-(4*fd[1]-fd[0])/3),abs(fd[0]-fd[1]),
                          64*np.finfo(float).eps*sums['absolute'][0]))
            roundoff=64*np.finfo(float).eps*np.sum(sums['energies'])
            row['same_physical_trial']=dict(common_index=selected,physical_sha256=radial.digest(direction),
                G3_work=g3_work,G5_direct_work=direct,G5_adjoint_work=slope,finite_difference=fd.tolist(),
                measured_error_allowance=unc,steps=STEPS.tolist(),delta_energy_J=(shifts/1000).tolist(),
                trial_minimum_area=sums['trial_area'].tolist(),
                measured_feasible_step_decreased=bool(np.any((sums['trial_area']>0)&(shifts < -roundoff))),
                shared_signed_work_resolves_engineering_gate=bool(g3_work*direct>0 and
                    min(abs(g3_work),abs(direct))-max(unc,abs(g3_work-direct))>radial.GATE))
        report['levels'][tag]=row
        original.cp.atomic_json(a.out/'exact_field_material_work.json',report)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=267.)
    parser.add_argument('--resume')
    a=parser.parse_args()
    a.inner_target=1.e-8
    a.deadline=time.monotonic()+60*a.minutes
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            run(a,original.signed(a.base,a.plan,a.plan_sha),Path(t))
    except TimeoutError as exc:
        radial.save(a.out/'budget.json',dict(reason=str(exc),plan_sha256=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
