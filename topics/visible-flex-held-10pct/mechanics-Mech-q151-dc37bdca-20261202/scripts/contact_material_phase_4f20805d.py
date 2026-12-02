"""Independent material-sliding variations of an actual polar-released field.

The laboratory image of Y_beta(q,u)=Y(q,u-beta) is unchanged. Change the
integration variable to v=u-beta: retain the saved field and its contact gaps
at v, and evaluate the natural reference forms at v+beta. This prevents the
contact quadrature points from moving across the small pressure footprint.
No equilibrium solver or projection into the original trial space is used.
"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import time

import numpy as np
from scipy.spatial.transform import Rotation

from contact_readback_4f20805d import inputs, quadrature, sha
from contact_waist_4f20805d import SIGNS, rotate_z, skin
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles, sampler_audit
from q151_ritz import L, R, NU, forms


def constitutive(a0, jac, tensor, coefficient):
    """The same principal-coordinate plane-stress quadratic as the reader."""
    a, c, b = a0
    t11 = np.sqrt(b)/jac
    t21 = -c/(np.sqrt(b)*jac)
    t22 = 1/np.sqrt(b)
    p, s, t = tensor
    e11 = t11*t11*p + 2*t11*t21*s + t21*t21*t
    e12 = t22*(t11*s+t21*t)
    e22 = t22*t22*t
    return coefficient*((1-NU)*(e11*e11+2*e12*e12+e22*e22)
                        + NU*(e11+e22)**2)/1000


def contact_density(shell, jets, state, centers, radius, penalty):
    _, _, row, _, _ = state
    rv = np.asarray(row['pose_increment_rotvec_rad'])
    shift = np.asarray(row['pose_translation_mm'])
    rotation = Rotation.from_rotvec(rv).as_matrix() @ rotate_z(np.eye(3),
                  np.deg2rad(row['theta_deg'])).T
    # Exterior offset is supplied by the caller for this oriented chart.
    lab = jets @ rotation.T + shift
    gaps = radius-np.linalg.norm(lab[..., None, :]-centers, axis=-1)
    return .5*penalty*np.sum(np.maximum(gaps, 0.)**2, axis=-1)/1000


def levels(shell, states, beta, nr, nt, order, contact_nr, contact_nt, penalty,
           radius, finger_stiffness, source_knots=False, stored_fields=None,
           checkpoint=None, source_signature=None):
    geom = shell._geom
    scale = shell.scale*150/geom.height
    rows = [dict(energy=np.zeros((len(beta), 4)),
                 delta=np.zeros((len(beta), 4)),
                 sampled_reference_jacobian_relative_change=np.zeros(len(beta)))
            for _ in states]
    probe = shell.sample('shoulder', [0.], [np.pi/2, 3*np.pi/2], 1)
    rest = skin(probe.grid.y0, -1, shell.h)[0][0].copy()
    rest[:, 1] += SIGNS*radius
    centers = []
    for j, (_, _, _, _, d) in enumerate(states):
        center = rest.copy()
        center[:, 1] += SIGNS*d
        centers.append(center)
        rows[j]['energy'][:, 3] = .5*finger_stiffness*float(d@d)/1000
    info = dict(nr=nr, nt=nt, order=order, source_knots=source_knots, contact_radial_panels=contact_nr,
                contact_angular_nodes=contact_nt, natural_area_mm2=0.)
    identity=hashlib.sha256(json.dumps([source_signature,beta,info],sort_keys=True).encode()).hexdigest()
    restored=0
    if checkpoint is not None and checkpoint.exists():
        previous=json.loads(checkpoint.read_text())
        if previous['signature']!=identity:
            raise ValueError('Independent integration checkpoint has a different source or quadrature')
        restored=previous['completed_blocks']
        info=previous['quadrature']
        rows=[{k:np.asarray(v,dtype=float) for k,v in r.items()} for r in previous['rows']]
        if len(rows)!=len(states) or any(r['energy'].shape!=(len(beta),4) or
                r['delta'].shape!=(len(beta),4) for r in rows):
            raise ValueError('Invalid saved integration accumulators')
        print('restoring integration blocks',restored,flush=True)
    block=0
    last_save=time.monotonic()
    def save_progress(status='running'):
        if checkpoint is None:return
        record=dict(signature=identity,status=status,completed_blocks=block,quadrature=info,
            peak_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            rows=[{k:v.tolist() for k,v in r.items()} for r in rows])
        temporary=checkpoint.with_suffix('.tmp')
        with temporary.open('w') as stream:
            json.dump(record,stream,indent=2,allow_nan=False)
            stream.write('\n');stream.flush();os.fsync(stream.fileno())
        temporary.replace(checkpoint)
    if restored==0:save_progress()
    for mode in ('shell', 'contact'):
        angular = nt if mode=='shell' else contact_nt
        u = np.arange(angular)*2*np.pi/angular
        for chart, extent in (('shoulder', L), ('cap', R)):
            count = nr if chart=='shoulder' else max(2, round(nr*R/L))
            knots = geom.data['knots'] if chart=='shoulder' and source_knots else None
            if mode=='contact' and chart=='shoulder':
                qmax = min(L, np.ceil(.30*shell.grid.nr/L)*L/shell.grid.nr)
                regular = np.linspace(0., extent, count+1)
                knots = np.unique(np.r_[regular[regular>qmax], [] if knots is None else knots,
                                      np.linspace(0., qmax, contact_nr+1)])
                q, w, _ = quadrature(extent, 1, order, knots)
            else:
                q, w, _ = quadrature(extent, count, order, knots)
            for side in (1, -1):
                sign = -side if chart=='shoulder' else side
                for first in range(0, len(q), 4):
                    if block<restored:
                        block+=1
                        continue
                    qs, ws = q[first:first+4], w[first:first+4]
                    if stored_fields is None:
                        field = shell.sample(chart, qs, u, side)
                        reference0 = field.grid.y0
                    else:
                        from stored_field_4f20805d import StoredChart
                        field = StoredChart(shell, chart, qs, u, side)
                        reference0 = field.reference
                    ref0 = forms(reference0)
                    jac0 = ref0[3]
                    measure = ws[:, None]*(2*np.pi/angular)
                    if mode=='shell':
                        info['natural_area_mm2'] += float(np.sum(jac0*measure))
                    current = []
                    for j, state in enumerate(states):
                        jets = field.jets(state[3] if stored_fields is None else stored_fields[j])
                        if mode=='shell':
                            a, b, _, _ = forms(jets)
                            current.append((np.asarray(a), np.asarray(b)))
                        else:
                            exterior = skin(jets, sign, shell.h)[0]
                            current.append(contact_density(shell, exterior, state, centers[j], radius, penalty))
                    baseline = []
                    for j in range(len(states)):
                        if mode=='shell':
                            a, b = current[j]
                            baseline.append(np.asarray([
                                constitutive(ref0[0], jac0, (a-np.asarray(ref0[0]))/2, shell.Cm),
                                constitutive(ref0[0], jac0, b-np.asarray(ref0[1]), shell.Cb)])*jac0)
                        else:
                            baseline.append(current[j]*jac0)
                    angles = np.concatenate([u+np.deg2rad(degree) for degree in beta])
                    reference_bank = np.asarray(geom.jets(chart, qs, angles, side=side))*scale
                    for k, degree in enumerate(beta):
                        reference = reference0 if degree==0 else reference_bank[:,:,k*angular:(k+1)*angular,:]
                        a0, b0, _, jac = forms(reference)
                        a0, b0 = np.asarray(a0), np.asarray(b0)
                        ratio = float(np.max(abs(jac/jac0-1)))
                        for j in range(len(states)):
                            rows[j]['sampled_reference_jacobian_relative_change'][k] = max(
                                rows[j]['sampled_reference_jacobian_relative_change'][k], ratio)
                            if mode=='shell':
                                a, b = current[j]
                                density = np.asarray([
                                    constitutive(a0, jac, (a-a0)/2, shell.Cm),
                                    constitutive(a0, jac, b-b0, shell.Cb)])*jac
                                rows[j]['energy'][k, :2] += np.sum(density*measure, axis=(1, 2))
                                rows[j]['delta'][k, :2] += np.sum((density-baseline[j])*measure, axis=(1, 2))
                            else:
                                density = current[j]*jac
                                rows[j]['energy'][k, 2] += float(np.sum(density*measure))
                                rows[j]['delta'][k, 2] += float(np.sum((density-baseline[j])*measure))
                    block+=1
                    if block%16==0 or time.monotonic()-last_save>15:
                        save_progress()
                        print('integration checkpoint',block,'mode',mode,'chart',chart,flush=True)
                        last_save=time.monotonic()
            print('read',mode,chart,'nr',nr,'angular',angular,'source_knots',source_knots,flush=True)
    save_progress('complete')
    info['resumed_blocks']=restored
    info['total_blocks']=block
    keys = ('membrane_J', 'bending_J', 'contact_J', 'finger_J')
    for row in rows:
        raw, change = row.pop('energy'), row.pop('delta')
        row['path'] = [dict(beta_deg=float(b), **dict(zip(keys, map(float, e))),
                           total_potential_J=float(e.sum()),
                           delta_J=dict(zip(keys, map(float, d))), delta_total_J=float(d.sum()))
                       for b, e, d in zip(beta, raw, change)]
        row['sampled_reference_jacobian_relative_change'] = row['sampled_reference_jacobian_relative_change'].tolist()
        row['derivatives'] = []
        for b in sorted(v for v in beta if v>0):
            step = np.deg2rad(b)
            plus, minus = change[beta.index(b)], change[beta.index(-b)]
            gradient, curvature = (plus-minus)/(2*step), (plus+minus)/(step*step)
            row['derivatives'].append(dict(halfwidth_deg=b,
                slope_Nm=dict(zip(('membrane','bending','contact','finger'), map(float, gradient))), slope_total_Nm=float(gradient.sum()),
                curvature_Nm_per_rad=dict(zip(('membrane','bending','contact','finger'), map(float, curvature))),
                curvature_total_Nm_per_rad=float(curvature.sum())))
    return info, rows


def comparison(first, second):
    metrics = {}
    for key, floor in (('slope_total_Nm', 1e-8), ('curvature_total_Nm_per_rad', 1e-7)):
        a, b = first[key], second[key]
        change, scale = abs(a-b), max(abs(a), abs(b))
        metrics[key] = dict(coarse=a, fine=b, absolute_difference=change,
                            relative_difference=change/scale if scale>floor else None,
                            quiet_floor=floor, passes=bool(change<=(.02*scale if scale>floor else floor)))
    return metrics


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle', type=Path, required=True)
    p.add_argument('--states', type=Path, required=True)
    p.add_argument('--cache', type=Path, required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--frozen-free-shell', type=Path,
                   help='Exact producing free_shell source, checked against the cycle SHA256')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--release-indices', default='1,3')
    p.add_argument('--halfwidths-deg', default='2,1,.5,.25')
    p.add_argument('--nr', type=int, default=24)
    p.add_argument('--nt', type=int, default=256)
    p.add_argument('--order', type=int, default=4)
    p.add_argument('--fine-order', type=int, help='optional second-level Gauss order')
    p.add_argument('--source-knots', action='store_true', help='split at every original meridional polynomial span')
    p.add_argument('--compressed-fields',action='store_true',help='verified fixed-field interpolation with original-sampler fallback')
    p.add_argument('--contact-radial', type=int, default=24)
    p.add_argument('--contact-angular', type=int, default=768)
    p.add_argument('--levels', type=int, default=2)
    args = p.parse_args()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    lock_stream=args.out.with_suffix(args.out.suffix+'.lock').open('a')
    try:
        fcntl.flock(lock_stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        raise RuntimeError('Another reader is already writing this independent integration')
    cycle = json.loads(args.cycle.read_text())
    selected, missing = inputs(args.states, cycle, 'none', args.release_indices)
    if missing or any(s[2]['release']!='polar' for s in selected):
        raise ValueError('Only actual saved polar-release coefficients are admissible')
    values = list(map(float, args.halfwidths_deg.split(',')))
    if min(values)<=0 or min(args.nr,args.nt,args.order,args.contact_radial,args.contact_angular,args.levels)<1:
        raise ValueError('Positive independent quadrature and phase steps required')
    beta = sorted(set([0.]+values+[-v for v in values]))
    here = Path(__file__).resolve().parent
    scripts = [Path(__file__).name, 'contact_readback_4f20805d.py', 'contact_waist_4f20805d.py',
               'free_shell_4f20805d.py', 'phase_enrichment_4f20805d.py', 'q151_geometry.py', 'q151_ritz.py']
    sources = {f:sha(here/f) for f in scripts}
    shell_class = FreeShell
    if args.frozen_free_shell:
        frozen_sha = sha(args.frozen_free_shell)
        if frozen_sha!=cycle['model_source_sha256']['free_shell_4f20805d.py']:
            raise ValueError('The supplied original shell source does not match the producing cycle')
        spec = importlib.util.spec_from_file_location('q151_original_shell', args.frozen_free_shell)
        original_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(original_module)
        shell_class = original_module.FreeShell
        sources['free_shell_4f20805d.py'] = frozen_sha
    for file in ('free_shell_4f20805d.py','q151_geometry.py','q151_ritz.py'):
        if sources[file]!=cycle['model_source_sha256'][file]:
            raise ValueError('Original affine map source changed: '+file)
    par = cycle['parameters']
    shell = shell_class(args.cache, par['nr'], par['nt'], par['K'], par['M'], par['h'],
                      angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=args.grid_dir)
    phase_map = sampler_audit(shell)
    shell.sample('shoulder',[0.],[0.],1)
    if shell.size!=cycle['n_shell_dofs']:
        raise ValueError('Original saved dimension differs')
    stored, checks = None, None
    if args.compressed_fields:
        from stored_field_4f20805d import prepare_fields
        sources['stored_field_4f20805d.py'] = sha(here/'stored_field_4f20805d.py')
        stored, checks = prepare_fields(shell,[state[3] for state in selected])
    result = dict(schema='q151-material-phase-release-v1', cycle_sha256=sha(args.cycle),
        states_sha256=sha(args.states), script_sha256=sources, physical_parameters=par,
        source_model_sha256=cycle['model_source_sha256'], phase_map=phase_map,
        geometry_input_sha256={f:sha(args.cache/f) for f in
            ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')},
        variation='Laboratory Y_beta(q,u)=Y(q,u-beta); fixed spatial skin, pad centers and finger travel. Reference forms at v+beta; current field and contact quadrature fixed at v.',
        scope='Independent admissible direction for saved polar-release fields. No equilibrium solve; no projection into the original Ritz space. A positive value tests only this direction.',
        beta_deg=beta, compressed_fields_requested=args.compressed_fields,
        fixed_field_transfer_checks=checks, levels=[], states=[])
    signature=hashlib.sha256(json.dumps([result['cycle_sha256'],result['states_sha256'],sources,
                result['geometry_input_sha256'],par,np.__version__],sort_keys=True).encode()).hexdigest()
    result['integration_signature']=signature
    for kind,index,row,x,d in selected:
        result['states'].append(dict(release_index=index, from_index=row['from_index'],
            theta_deg=row['theta_deg'], x_sha256=hashlib.sha256(x.tobytes()).hexdigest(),
            native_membrane_J=row['membrane_J'], native_bending_J=row['bending_J'],
            native_contact_J=row['contact_J'], native_finger_J=row['finger_J'],
            native_total_potential_J=row['total_potential_J'], native_stationary=row['stationary']))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    for i in range(args.levels):
        factor = 2**i
        order = args.fine_order if i>0 and args.fine_order else args.order
        info, rows = levels(shell, selected, beta, args.nr*factor, args.nt*factor,
            order, args.contact_radial*factor, args.contact_angular*factor,
            par['penalty'],par['radius'],par['finger_stiffness'] if par['gap']=='compliant' else 0.,args.source_knots,stored,
            args.out.with_name(args.out.stem+'-level'+str(i)+'-progress.json'),signature)
        result['levels'].append(dict(quadrature=info, states=rows))
        args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print('completed fixed-field integration level',i+1,flush=True)
    for j, state in enumerate(result['states']):
        fine = result['levels'][-1]['states'][j]['derivatives']
        state['phase_step_comparisons'] = [comparison(a,b) for a,b in zip(fine[::-1],fine[-2::-1])]
        state['quadrature_comparisons'] = [dict(halfwidth_deg=a['halfwidth_deg'],metrics=comparison(a,b))
            for left,right in zip(result['levels'],result['levels'][1:])
            for a,b in zip(left['states'][j]['derivatives'],right['states'][j]['derivatives'])]
        state['engineering_release_endpoint_accepted'] = False
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
