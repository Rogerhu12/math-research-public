"""A new initial metric shortens only the middle product cylinder.

Reuse the entire selected cap metric, its full curvature certificate, and
the complete finite interval table. Translate the north cap by -delta ey
and reflect the south cap. No original height integral or curve cover is repeated.
"""
import json,sys,math,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
from directed_short_flux_math import ar,hull,bounds,sha
from actual_pole_path_restore import restore_same_pair
ctx.prec=224

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);start=time.perf_counter()
    actual=restore_same_pair(cfgpath,root,out);cfg=actual['cfg']
    directory=root/'proved-reference-geometry'
    table=directory/'whole-new-reference-height-and-support-cells.json'
    summary=directory/'whole-new-reference-height-and-support-summary.json'
    if sha(table)!=cfg['proved_reference_geometry_table_sha256'] or sha(summary)!=cfg['proved_reference_geometry_summary_sha256']:
        raise ArithmeticError('the previously paid whole cap geometry changed')
    rows=json.loads(table.read_text());old=json.loads(summary.read_text())
    if not old['complete_reference_reach_certified']:raise ArithmeticError('the complete original cap geometry is not paid')
    delta=F(cfg['new_cap_vertical_shift']);height=F(float(actual['height']))
    extension=F(float(actual['target'].base.density.model.e));oldh=height-extension;newh=oldh-delta
    if newh<=F(1,32):raise ArithmeticError('the stated new small weak-seat panel does not fit the cylinder')
    upper=F(0)
    for row in rows:
        n=F(float(row['radius_squared_upper']));y=F(float(row['height'][0]))
        upper=max(upper,n-2*delta*y+delta*delta)
    R=hull(ar(F(s)) for s in cfg['reused_R_interval'])
    z=ar(F(cfg['preserved_negative_area_depth']));lam=ar(F(cfg['exact_lambda']))
    J=(1+lam**2*z**4/6).sqrt()
    # Include the entire shorter central cylinder and retained negative shoulder.
    hard=(R*J)**2+(ar(height-delta)+z)**2
    upper=max(upper,F(float(bounds(hard)[1])))
    D=2*ar(upper).sqrt();r=ar(F(cfg['proved_reference_radius']))
    support=ar(F(float(old['full_isotropic_inward_offset_support_lower']))-delta)
    polar=[F(float(v))-delta for v in old['complete_polar_height']]
    if not support.lower()>0 or not D.upper()<10*r.lower():
        raise ArithmeticError(('the shortened complete reference does not meet its own diameter ratio',str(D),str(support)))
    report=dict(status='shorter_product_cylinder_gives_a_complete_reference_meeting_the_required_reach_ratio',
        selected_cap_parameter_sha256=old['reference_parameter_sha256'],
        cap_vertical_shift_exact=str(delta),old_central_half_height_exact=str(oldh),
        new_central_half_height_exact=str(newh),new_central_half_height=float(newh),
        unchanged_reference_reach_lower=str(F(cfg['proved_reference_radius'])),
        new_complete_point_diameter_upper=bounds(D)[1],
        new_full_isotropic_inward_support_lower=bounds(support)[0],
        new_polar_height=[math.nextafter(float(polar[0]),-math.inf),math.nextafter(float(polar[1]),math.inf)],
        retained_geometry_cells=len(rows),old_geometry_table_sha256=sha(table),
        no_old_height_integral_or_profile_curvature_or_PDE_repeated=True,
        cap_metric_and_all_cap_derivatives_unchanged_by_translation=True,
        only_the_initial_central_product_length_changes=True,
        small_polar_or_weak_seat_depression_requires_its_own_new_profile=True,
        no_nonround_fixed_metric_realization_or_macroscopic_task_completion_claimed=True,
        wall_seconds=time.perf_counter()-start)
    (out/'shorter-complete-root-reference-summary.json').write_text(json.dumps(report,allow_nan=False,indent=2)+'\n')
    report['summary_sha256']=sha(out/'shorter-complete-root-reference-summary.json')
    print('NEW_SHORTER_COMPLETE_ROOT_REFERENCE_RESULT',json.dumps(report,allow_nan=False),flush=True)
if __name__=='__main__':main()
