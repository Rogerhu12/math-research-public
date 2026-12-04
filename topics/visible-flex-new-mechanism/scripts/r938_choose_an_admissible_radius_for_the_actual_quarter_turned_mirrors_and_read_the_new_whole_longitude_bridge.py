"""Continue the archived quarter-turn mirror pair through full-span constraints and a new physical longitude graph."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
import numpy as np
import r938_fit_independent_mirror_meridians_and_evaluate_a_complete_quarter_turned_wide_sphere as prior
import r938_lock_the_two_returned_wide_mirrors_and_enforce_every_signed_radius_and_quarter_chord_constraint as hard
import r938_lift_the_admissible_two_mirror_radius_in_a_positive_longitude_chart_and_restore_all_three_rim_traces as physical


def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['model'];out=args.out
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='entered',previous_least_squares_stages_repeated=0,previous_PDEs_repeated=0,
           radial_constraints=[],new_complete_maps=[])
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;tmp=out/'partial-summary.tmp'
        tmp.write_text(json.dumps(d,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def file(group,key):
        return prior.old.checked(args.input/group,cfg[group][key])
    save()
    try:
        paid=json.loads(file('winner','summary').read_bytes());base=json.loads(file('parent','summary').read_bytes())
        if (paid['status']!='complete' or paid['field']!=cfg['winner']['field'] or
            paid['old_registered_state']!=base['parent_state'] or paid['rational_curve_radius']['passed'] or
            paid['rational_curve_radius']['positive_full_circle_sign_spans']!=cfg['winner']['old_signs']):
            raise ValueError('Different returned mirror/radius parent')
        with np.load(file('winner','field'),allow_pickle=False) as z:
            w=z['w'].copy();K=z['knots'].copy();C=json.loads(str(z['certificate']));native=z['starting_native_u'].copy()
            if not bool(z['quarter_turn']):raise ValueError('The chosen donor must be quarter-turned')
        with np.load(file('parent','rims'),allow_pickle=False) as z:
            u=z['u'].copy();left=z['left_six'].copy();right=z['right_six'].copy();E=z['radius_two_jets'].copy()
        if not np.array_equal(u,native):raise ValueError('Changed material labels')
        M=prior.axes.Axes(u,left,right,E,op,True,op['held_order'])
        L,H,f,z=M.decode(w)
        if (str(Q.from_float(float(L)))!=C['exact_length'] or C['height_shift']!=float(H) or
            C['rational_f']!=[[str(Q.from_float(float(v))) for v in ff] for ff in f] or
            M.A!=paid['physical_left'] or M.C!=paid['physical_right_rotated']):
            raise ValueError('The exact original turn functions or physical frames changed')
        data=dict(C,knots=K.tolist(),radius_jets=E.tolist(),left=M.A)
        d.update(parent=cfg['winner']['field'],physical_length=L,cap_height_shift=H,
                 inherited_six_heading_and_displacement_errors=paid['independent_endpoint_residual'][:6],
                 hard_rim_budget=paid['hard_mirror_budget'],waist_diameter_strict_lower=2.7536,
                 fixed_poles_diameter_lower=2*(op['height']+H),
                 inherited_fixed_disk_sample_chord=paid['complete'][-1]['whole_disk_without_its_pole']['centered_diameter_lower'][0],
                 inherited_fixed_shoulder_sample_chord=paid['complete'][-1]['waist_and_original_prefix']['centered_diameter_lower'][0]);save()
        cert=None
        for setup in cfg['hard_z']['layouts']:
            S=hard.System(data,*setup,cfg['hard_z'])
            cert,record=S.solve();d['radial_constraints'].append(record);save()
            if cert is not None:break
            del S
        if cert is None:
            d.update(status='completed fixed-turn hard-radius search without a certified target',
                scope='Each unsuccessful test concerns its finite-dimensional, coefficient-constrained subspace. The previous incompatible radius was never passed to the spatial map.')
            save();return
        d['new_reference']=prior.old.record(out/'hard-radius-at-the-original-two-turning-curves.npz',certificate=json.dumps(cert),
                          hard_left=left,hard_right_rotated=prior.axes.reoriented(right,True,H),original_turn_state=w)
        save()
        with np.load(file('prefix','field'),allow_pickle=False) as z:
            pt=z['t'][:69].copy();pu=z['u'].copy();P=z['jets'][:69].transpose(1,0,2,3).copy()
        if not np.array_equal(pu,u) or not np.array_equal(P[:,-1],left):raise ValueError('Changed negative prefix')
        with np.load(file('disk','field'),allow_pickle=False) as z:
            zm={k:z[k].copy() for k in ('arc','coefficients','rim','ext_linear','clip_start','series','c','P','W')}
        diff=np.linalg.norm(prior.parent.original_disk(zm,op['B'],u,op['T'])-right,axis=-1).max(axis=1)
        if diff.max()>3.e-11:raise ValueError('Changed unrotated complete positive donor')
        H0=prior.parent.prof.HardData(zm,op);anchor=prior.axes.reoriented(right,True,H)
        model=SimpleNamespace(s=SimpleNamespace(x=np.unique([float(Q(t)) for t in cert['z_knots']])))
        def assess(W,j,grid):
            outrow=prior.full(op,model,cert,w,W,pt,pu,P,zm,H0,grid,out,j)
            s=np.unique(np.r_[W.knots,np.linspace(0,L,grid[1]),W.cut,L-W.cut])
            q=2*np.pi*np.arange(grid[0])/grid[0]
            # The raw-chart test before rim correction is independent of the final clamped surface.
            raw,diag=W.chart(s,q)
            phi,polar=diag
            az=phi.derivative(0,1);rho=polar[0].derivative(0,0)
            D=[y.derivative(1,0)-y.derivative(0,1)*phi.derivative(1,0)/az for y in polar]
            lower=rho*az*np.hypot(*D)
            outrow['unclamped_chart']=dict(minimum_azimuth_speed=float(az.min()),minimum_radius=float(rho.min()),
                       minimum_fixed_azimuth_speed=float(np.hypot(*D).min()),minimum_area_lower=float(lower.min()))
            outrow['angular_chart_envelope_float']=W.chart_certificate
            outrow['actual_boundary_spectral_differences']=W.fft_errors
            return outrow
        choices=[]
        for j,(order,collar) in enumerate(cfg['graph']['charts']):
            opt=dict(op,axis_localization_order=order,seam_length=collar)
            W=physical.PhysicalGraph(M,cert,w,u,left,anchor,opt)
            row=assess(W,j,cfg['graph']['layouts'][0]);row.update(axis_localization_order=order,radial_clamp_width=collar)
            d['new_complete_maps'].append(row);save()
            val=row['bounded_middle'];k=val['curvature'];g=val['fixed_g'];ph=val['ordered_phase']
            # Rank only after the true entire bounded map and both free normal balls were read.
            score=max(g[0],ph[0],op['r']*k[0]-1) if k is not None and val['invalid_shape_locations']==0 else 1.e12
            choices.append((score,j,opt))
        score,j,opt=min(choices,key=lambda x:(x[0],x[1]))
        W=physical.PhysicalGraph(M,cert,w,u,left,anchor,opt)
        final=assess(W,len(choices),cfg['graph']['layouts'][1]);final.update(source_chart=j)
        d['new_complete_maps'].append(final)
        d.update(status='completed a rigorously constrained new radius and the complete finite spatial candidates',
                 selected_working_chart=j,coarse_selection_score=score,
                 scope='The certified shared radius and circle signs refer to frozen dyadic turning and boundary data. The registered displacement integrals have independent numerical errors. The finite chart uses one position, clamps one Fourier representation of three primary traces at each boundary and is read before and after radial compression. All spatial Gram, phase, normal and curvature results are finite observations. The compressed diameter envelope and each fixed donor have their separate stated bounds.')
        save()
    except Exception as exc:
        d.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
