"""Continue only from the retained geometry and the thirty original hard-bound decisions."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx

import r938_close_and_enclose_both_spindle_mirrors_after_the_radius_length_and_pole_position_change_together as source
import r938_restore_all_eight_spindle_end_conditions_inside_the_hard_bernstein_curvature_chamber as retract

P=source.P;data=source.data;hard=source.hard;radial=source.radial;ar=source.ar
members=source.members;hard_state=source.hard_state;new_enclosures=source.new_enclosures
directed_terminals=source.directed_terminals

def main():
    cli=argparse.ArgumentParser()
    for k in ('config','parent','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    now=time.perf_counter_ns();doc=dict(status='entered',old_optimizations=0,original_thirty_trials_repeated=0,new_shoulder_or_disk_solves=0,held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-now
        file=out/'summary.tmp';file.write_text(json.dumps(doc,allow_nan=False)+'\n');file.replace(out/'summary.json')
    save()
    try:
        raw,ref,rims,Hport=members(args.parent,cfg);opt=cfg['operator'];ctx.prec=opt['precision']
        previous=json.loads((args.parent/cfg['files'][3]['as_name']).read_bytes())
        prior_meridians=json.loads((args.parent/cfg['files'][4]['as_name']).read_bytes())
        if len(previous['steps'])!=6 or not previous['directed']['physical_exclusions'].get('positive_unsigned') or prior_meridians['stages'][-1]['excluded_even_with_unrestricted_interior_mirror_turns']:
            raise ValueError('The actual starting curves or the complete-hard-rim decision changed')
        old=json.loads((args.parent/cfg['files'][5]['as_name']).read_bytes())
        if old['status']!='no_new_complete_meridian_proposal' or len(old['steps'])!=5:
            raise ValueError('The preceding five original programs have a different receipt')
        original=[z for row in old['steps'] for z in row['trials']]
        if len(original)!=30 or any(row.get('admitted') is not False for row in original):
            raise ValueError('The preceding thirty trials changed')
        doc['original_finite_hard_range']=[min(min(x['hard']) for x in original),max(max(x['hard']) for x in original)]
        model0=retract.FixedJunctions(raw,ref,opt,rims);doc['permanent_zero_knots']=model0.shared;save()
        if len(model0.a)!=103 or not (model0.L0==float(F('.885')) and 1.205<model0.H0<1.207):raise ValueError('Unexpected inherited meridian geometry')
        def checkpoint(y,history,selected):
            doc.update(steps=history,current=selected)
            np.savez_compressed(out/'current-joint-controls.npz',y=y,reference_height=model0.H0,reference_length=model0.L0)
            save()
        y,hist,final=retract.find(model0,opt,checkpoint)
        if not np.any(y):
            doc.update(status='no_new_complete_meridian_proposal');save();return
        raw_new,ref_new,whole,shape=hard_state(model0,y)
        if any(F(ref_new['a'][j])!=0 for j in model0.shared):raise ArithmeticError('Exact endpoint correction displaced a structural zero')
        np.savez_compressed(out/'new-two-changed-meridians-at-their-selected-length.npz',**raw_new)
        np.savez_compressed(out/'new-closed-bridge-axes-and-radius.npz',**whole)
        (out/'new-exact-radius.json').write_text(json.dumps(ref_new,allow_nan=False)+'\n')
        doc.update(selected_controls=y.tolist(),exact_working_shape=shape,
            fixed_input=dict(length=float(raw_new['L']),pole_height=float(raw_new['height']),initial_radius=float(F(ref_new['p0'])),
                final_radius=float(F(ref_new['p1'])),working_ball=max(model0.R_solve,float(raw_new['height']))))
        save()
        left,right,labels=rims
        right=[a.copy() for a in right];right[0][:,2]+=y[model0.Hcol]
        # The two numerical references now agree on the selected physical H; preserve
        # the dyadic right port actually used by this finite shooting problem.
        doc['right_position_height_shift_from_archive']=float(raw_new['height'])-Hport
        for lev in opt['held']:
            v=retract.joint.Grid(model0,*lev);rec=retract.joint.summary(v,y);X,_=v.world(y,False);pp=v.profiles(y)
            name='resolved-coupled-meridians-%d.npz'%lev[0]
            np.savez_compressed(out/name,s=v.b.ss*float(raw_new['L'])/model0.L0,registered_heading_radius_height=X,p_v_acc=pp)
            doc['held'].append(dict(layout=lev,field=name,**rec));save()
        sub=opt['directed_subdivisions']
        cells,dmin,axisradius,rows=new_enclosures(raw_new,ref_new,sub)
        H=P.fraction(raw_new['height']);Dmin=max(2*H,data.down(dmin));B=F(10)/Dmin
        doc['strict_latitude']=dict(cells=len(cells),D_lower=str(Dmin),curvature_budget=str(B),axis_radius_upper=str(axisradius),
            **hard.inspect(cells,rows,B));save()
        doc['strict_terminals']=directed_terminals(raw_new,ref_new,right,sub)
        runs=radial.segments(ref_new);rads=radial.radial_cells(runs,opt['meridian_enclosure_subdivisions'])
        signs={j:k for l,h,p,a,j,k in runs if j>=0}
        reg=radial.prepare([left,right],labels);pv=[(F(ref_new[k]),F(ref_new[v])) for k,v in [('p0','v0'),('p1','v1')]]
        doc['strict_registered_meridians']=radial.compare_directed(radial.reference(rads,ar(B),signs),reg,labels,pv,ar(B))
        doc['terminal_registration_within_requested_numerical_window']=doc['strict_terminals']['absolute_curve_error_upper']<opt['terminal_enclosure_window']
        doc['selected_continuation']=bool(doc['terminal_registration_within_requested_numerical_window'] and not doc['strict_latitude']['physical_exclusions'] and doc['strict_latitude']['exact_axis_shapes_strict']
            and not doc['strict_registered_meridians']['excluded_for_registered_data'])
        doc.update(status='selected_geometry_and_radius_directed',scope='The stored radius has exact physical endpoint moments. Shared opposite-sign junction coefficients are identically zero. Numerical closure within the stated window does not assert exact closure. Curve endpoint residuals are enclosed. The meridian-frame check uses the registered finite rim positions and orthonormalized tangents. The ruled analytic receiver and negative shoulder need separate approximation-to-data bounds. Passing these necessary conditions does not establish a spatial bridge.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
