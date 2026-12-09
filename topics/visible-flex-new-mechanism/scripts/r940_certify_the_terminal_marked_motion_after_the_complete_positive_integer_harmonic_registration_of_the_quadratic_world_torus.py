"""Evaluate the same harmonic material anchors on the two exact world surfaces."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_bowl_terminal_rolling_motion import World
from registered_period_return import patches,chart,lift_inverse
from directed_terminal_point import J,a,spline
from certify_full_marked_world_positions import inverse
from independent_registered_wide_torus import Wide
from conformal_scale_window import coeff
from canonical_joint_normal import report


def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=208
    z=np.load(root/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    q=np.load(root/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
    at=np.load(root/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
    physical=json.loads((root/'directed-material-and-image-motion-for-the-physical-quadratic-world-recovery.json').read_text())
    prior=json.loads((root/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    if not physical['required_reach_certifies_both_motion_bounds'] or min(at['exact_determinant_certificate'][-1,2:])<0:
        raise ArithmeticError('physical or material premise missing')
    if not (at['exact_determinant_certificate'][-1,2]==0 and at['exact_determinant_certificate'][-1,3]>.968):
        raise ArithmeticError('global positive material inverse certificate')
    end=[];world=Wide(root);rad=0.
    for j,t in ((0,0),(-1,1)):
        obj=World(root,t,world,z,q);raw=at['integer_periodic_quintic_controls'][j]
        den=int(at['control_denominator'])
        if np.max(np.abs(raw))>=2**52 or den!=2**32:raise ArithmeticError('exact dyadic conversion')
        control=raw.astype(float)/den;BC=patches(control)/14400
        def lift(x):return [w+v for w,v in zip(x,spline(x,control))]
        shift=at['translations'][j];labels=at['anchors']
        positions=lift_inverse(labels+shift,BC)[0];offset=np.rint(labels+shift-chart(positions,BC)[0]);endpoint=[]
        for number,(label,pt,k) in enumerate(zip(labels,positions,offset)):
            target=[a(x)+a(b) for x,b in zip(label,shift)]
            rawp=inverse(lift,target,pt+k,'positive harmonic material mark '+str(number))
            rad=max(rad,max(float(v.x.rad()) for v in rawp))
            # Fold only by an exact integer. The physical point is periodic.
            rawp=[J(v.x-int(np.floor(float(v.x.mid())))) for v in rawp]
            endpoint.append([v.x for v in obj.actual(rawp)])
        end.append(endpoint)
    D=arb(2634433801231)/10**12;need=3*D/10
    # This weaker rational bound uses the already certified same physical
    # world curvature and initial diameter, untouched by reparametrization.
    force=arb(99925473562028)/10**14
    if not arb(physical['terminal_scale_forced_by_problem_reach'])>force:
        raise ArithmeticError('changed physical endpoint curvature')
    records=[]
    for rec in prior['measures']:
        a0,b,c=coeff(*end,rec);disc=c*c-b*(a0-need*need)
        root_scale=arb(0) if disc<0 else ((c+disc.sqrt())/b).upper()
        smin=max(force,(c/b).upper());v=a0+b*smin*smin-2*c*smin
        if smin>force:v=a0-c*c/b
        if not root_scale<force or not v>need*need:
            raise ArithmeticError(('real new atlas does not meet the old threshold',rec['sign'],str(root_scale)))
        records.append(dict(sign=rec['sign'],larger_scale_root=str(root_scale),displacement_over_Dcap_at_all_admissible_scales=str((v.sqrt()/D).lower())))
    result=dict(fixed_material_labels=len(at['anchors']),scale_forced_by_terminal_reach=str(force),
        physical_image_change_strict_lower=physical['absolute_image_change_lower_if_terminal_reach'],
        signed_bounds=records,inverse_lift_max_coordinate_radius=rad,material_certificate=at['exact_determinant_certificate'][-1].tolist())
    report(out,'two-signed-harmonic-material-motion-witnesses-on-the-physical-quadratic-world-torus.json',result)
    print('true registered harmonic endpoint witnesses',result,flush=True)
if __name__=='__main__':main()
