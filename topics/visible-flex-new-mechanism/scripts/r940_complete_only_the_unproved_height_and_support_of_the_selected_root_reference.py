"""Finish only the unproved whole height/support enclosure of the selected reference.

The previous LP and complete profile focal certificate are reused. Its
reported NaN height invalidated its whole-reference flag; no such flag is
accepted here. A nonnegative square root is enclosed at the two endpoints
before union, and every output must be finite.
"""
import json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from actual_pole_path_restore import restore_same_pair
from root_reference_selection import dependent_controls
from directed_short_flux_math import ar,hull,bounds,Spline,sha
ctx.prec=224

def finite_bounds(x):
    y=bounds(x)
    if not all(math.isfinite(q) for q in y):raise ArithmeticError('nonfinite directed interval')
    return y

def nonnegative_square_root(x):
    # An Arb union with a zero endpoint may extend a tiny amount below zero.
    # Take each nonnegative endpoint's root separately; never sqrt that ball.
    lo=max(arb(0),arb(x.lower()));hi=max(arb(0),arb(x.upper()))
    y=lo.sqrt().union(hi.sqrt());finite_bounds(y);return y

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);start=time.perf_counter()
    actual=restore_same_pair(cfgpath,root,out);cfg=actual['cfg']
    path=root/'prior-reference'/'new-fixed-radial-target-with-a-whole-root-reference-cap.npz'
    if sha(path)!=cfg['selected_reference_parameter_sha256']:raise ArithmeticError('the selected reference parameters changed')
    summary=json.loads((root/'prior-reference'/'new-complete-reference-selection-summary.json').read_text())
    old=summary['directed_complete_reference']
    if not old['full_profile_certified']:raise ArithmeticError('no previous complete focal proof')
    for key in ('SOC_excess','angular_margin','regular_speed_gap'):
        if not all(math.isfinite(v) for v in old[key]):raise ArithmeticError('invalid inherited profile proof')
    if not (old['SOC_excess'][1]<0 and old['angular_margin'][0]>0 and old['regular_speed_gap'][0]>0):
        raise ArithmeticError('inherited complete profile inequalities are not strict')
    if not (old['terminal']['q'][0]>0 and old['terminal']['factor_margin'][0]>0):
        raise ArithmeticError('the analytic nonflat-to-flat join was not paid')
    with np.load(path,allow_pickle=False) as p:
        binary=p['radius_controls'];knots=p['knots'];L=F(str(p['exact_free_length']))
        z0=F(str(p['negative_area_depth']));rp=F(str(p['flat_polar_radius']))
        lam=F(str(p['exact_lambda']));index=int(p['area_dependent_control'])
    R=hull(ar(F(q)) for q in cfg['reused_R_interval'])
    Af=hull(ar(F(q)) for q in cfg['reused_Af_interval'])
    k,c=dependent_controls(binary,knots,L,R,Af,z0,rp,lam,index)
    lv=ar(L);r=ar(F(cfg['proved_reference_radius']));z=ar(z0);la=ar(lam)
    J=(1+la*la*z**4/6).sqrt();vmax=R*la*la*z**3/3
    height=ar(F(float(actual['height'])))
    Y0=height+(z/J*(1-vmax*vmax).sqrt()).union(z)
    Y=Y0
    hmax=R*la*la*z*z*J
    shoulder_support=R*(1-vmax*vmax).sqrt()-Y0*vmax-r
    if not shoulder_support.lower()>0:raise ArithmeticError('invalid full shoulder support')
    spl=Spline(knots,c,5)
    maxnorm=arb(((R*J)**2+Y0**2).upper())
    minsupport=arb(shoulder_support.lower())
    count=0;geometry=[]
    subdivisions=int(cfg['reference_geometry_subdivisions'])
    for i in range(5,len(k)-6):
        for j in range(subdivisions):
            a=k[i]+(k[i+1]-k[i])*F(j,subdivisions)
            b=k[i]+(k[i+1]-k[i])*F(j+1,subdivisions)
            mid=ar((a+b)/2);half=lv*ar((b-a)/2)
            at=spl.jets(mid)
            # Use already proved |C_l|<=1 and |C_ll|<=1/r to avoid
            # interval dependency inflation in a de Boor derivative over a box.
            C=at[0]+arb(0,half.upper())
            V=at[1]/lv+arb(0,(half/r).upper())
            if i==len(k)-7:
                V=arb(-1);T=arb(0)
            else:T=nonnegative_square_root(1-V**2)
            step=lv*ar(b-a)*T
            wholeY=arb(Y.lower()).union(arb((Y+step).upper()))
            for q in (C,V,T,wholeY):finite_bounds(q)
            norm=C*C+wholeY*wholeY;support=C*T-wholeY*V-r
            maxnorm=max(maxnorm,arb(norm.upper()))
            minsupport=min(minsupport,arb(support.lower()))
            Y+=step;count+=1
            geometry.append(dict(a=str(a),b=str(b),height=finite_bounds(wholeY),
                                 support_lower=finite_bounds(support)[0],
                                 radius_squared_upper=finite_bounds(norm)[1]))
    maxnorm=max(maxnorm,arb((ar(rp)**2+Y**2).upper()))
    minsupport=min(minsupport,arb((Y-r).lower()),arb((R-r).lower()))
    diameter=2*maxnorm.sqrt()
    report=dict(status='new_complete_reference_height_and_support_are_finite_and_directed',
        reference_parameter_sha256=sha(path),selected_length=str(L),
        reused_profile_certificate_run=48265195428,
        previous_nonfinite_height_invalidated_its_whole_geometry_flag=True,
        previous_LP_and_whole_profile_curvature_not_repeated=True,
        proved_reference_radius=cfg['proved_reference_radius'],
        complete_polar_height=finite_bounds(Y),
        complete_point_diameter_upper=finite_bounds(diameter)[1],
        full_isotropic_inward_offset_support_lower=finite_bounds(minsupport)[0],
        full_negative_shoulder_support=finite_bounds(shoulder_support),
        full_geometry_cells=count,
        complete_reference_reach_certified=bool(minsupport.lower()>0),
        no_nonround_realization_or_task_completion_claimed=True,
        no_old_world_PDE_or_global_area_integral_repeated=True,
        wall_seconds=time.perf_counter()-start)
    (out/'whole-new-reference-height-and-support-cells.json').write_text(json.dumps(geometry,allow_nan=False,separators=(',',':')))
    (out/'whole-new-reference-height-and-support-summary.json').write_text(json.dumps(report,allow_nan=False,indent=2)+'\n')
    report['cell_output_sha256']=sha(out/'whole-new-reference-height-and-support-cells.json')
    report['summary_sha256']=sha(out/'whole-new-reference-height-and-support-summary.json')
    print('NEW_COMPLETE_ROOT_REFERENCE_DIRECTED_GEOMETRY_RESULT',json.dumps(report,allow_nan=False),flush=True)
    if not report['complete_reference_reach_certified']:raise ArithmeticError('new reference support failed')
if __name__=='__main__':main()
