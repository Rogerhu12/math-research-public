"""Recover the moving-clock object and register one new complete latitude of its retained spindle."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
from fractions import Fraction
import numpy as np
from flint import ctx
import r938_enclose_the_spindle_radius_and_both_physical_mirrors_on_their_new_common_turn_intervals as prior
import r938_continue_the_paid_positive_rim_direction_and_search_the_remaining_physical_spindle_cuts as fit

cut=fit.cuts;P=prior.P;hard=prior.hard;radial=prior.radial


def save_state(c,y):
    p=c.cut_radius(y);t=c.cut_data(p);ref=dict(c.ref,p1=str(P.fraction(p)))
    raw,ref,full,shape=prior.hard_state(SimpleNamespace(raw=c.raw,ref=ref,coordinates=c.coordinates,
        physical_spans=c.physical_spans,R_solve=c.R_solve),y)
    H=float(full['height']);D=json.loads(str(raw['data']));old_meta=D['ports'][1]
    angles=np.arctan2(np.diag(t['arrival_tangent'][:,:2]),t['arrival_tangent'][:,2])
    # Preserve the hard material definition and separately record the world frame used by this cut.
    ports=[]
    for i,m in enumerate(old_meta):
        z=dict(m);X=t['position'][i].copy();X[2]+=H-c.cut.H
        z.update(position=[float(X[i]),float(X[2])],angle=float(angles[i]),latitude_normal_curvature=float(t['ell'][i]))
        ports.append(z)
    D['ports'][1]=ports;D['selected_receiving_P']=float(p);D['registered_receiver_height']=H
    raw['data']=np.array(json.dumps(D));full['data']=raw['data']
    return raw,ref,full,shape


def jsonvalue(value):
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,np.ndarray):return value.tolist()
    raise TypeError('Cannot encode '+type(value).__name__)


def main():
    cli=argparse.ArgumentParser()
    for k in ('config','parent','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['operator']
    out=args.out;out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns();ctx.prec=opt['precision']
    doc=dict(status='entered',new_shoulder_or_disk_solves=0,old_transition_programs_repeated=0,steps=[],held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(doc,default=jsonvalue,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def checkpoint(y,trace,reads,origin):
        doc.update(steps=trace,current=reads,starting_registered_cut=origin)
        np.savez_compressed(out/'current-cut-and-mirror-controls.npz',y=y,starting_cut=c.Pstart)
        save()
    save()
    try:
        src,ref,rims,Harch=prior.members(args.parent,cfg)
        old=json.loads((args.parent/cfg['files'][3]['as_name']).read_bytes())
        if (old['status']!='selected_geometry_and_radius_directed' or
                [q['accepted'] for q in old['steps']]!=[.6,.6,.33,.33] or
                set(old['strict_latitude']['physical_exclusions'])!={'positive_coupled'} or
                old['strict_latitude']['cells']!=2450 or not old['terminal_registration_within_requested_numerical_window']):
            raise ValueError('This is not the registered selection of the preceding moving-knot program')
        doc['paid_status']=dict(programs=len(old['steps']),physical_trials=sum(len(v['trials']) for v in old['steps']),
            selected_curves=cfg['files'][1:3],old_point=old['strict_latitude']['physical_exclusions']['positive_coupled'])
        with np.load(args.parent/cfg['files'][0]['name'],allow_pickle=False) as z:
            donor=cut.ruled.ReceivingCuts(z)
        c=cut.Coordinates(src,ref,opt,rims,donor)
        if abs(c.v1+donor.v)>1e-12 or c.g.w[-1]!=0:raise ValueError('Initial terminal slope or flat ruling acceleration differs from the saved exact material')
        doc['permanent_zero_knots']=c.shared
        paid=json.loads((args.parent/cfg['files'][4]['as_name']).read_bytes())
        with np.load(args.parent/cfg['files'][5]['name'],allow_pickle=False) as saved:
            if float(saved['starting_cut'])!=c.Pstart:raise ValueError('Saved initial radius changed')
            y0=saved['y'].copy()
        doc['recovered_first_direction']=dict(run=47268762988,original_positive_lp=1,
            original_first_full_scale_physical_trial=1,old_endpoint_jacobian_repeated=0,
            new_fractions_on_that_direction=opt['untried_first_positive_fractions'])
        y,hist,reads,init=fit.find(c,opt,checkpoint,paid,y0)
        if abs(c.cut_radius(y)-c.Pstart)<opt['minimum_new_cut']:
            doc['status']='no_admitted_receiving_latitude';save();return
        raw,ref,full,shape=save_state(c,y);p=c.cut_radius(y);right=c.receiving_rim(y);left,_,u=rims
        H=float(full['height']);L=float(full['L'])
        end=donor.nine(p,u);end[0,0,:,2]+=H-donor.H
        replay=float(np.max(np.linalg.norm(right-np.stack((end[0,0],end[1,0],end[0,1])),axis=-1)))
        if replay>3e-10:raise ArithmeticError('The fast full receiving ring did not reproduce the archived position derivative')
        D=donor.boundary_trace(p);axis_a=Fraction(ref['a'][-1]);curves=np.asarray(full['exact_b'])
        imposed=[float(-axis_a*Fraction(ref['curvature_carriers'][1-i][-1])/(Fraction(ref['p1'])*Fraction(curves[i,-1]))) for i in (0,1)]
        ellerror=np.array(imposed)-D['ell']
        if np.max(abs(ellerror))>1e-10:raise ArithmeticError('The angular curvatures at the actual receiving cut changed')
        np.savez_compressed(out/'new-two-changed-meridians-at-their-selected-length.npz',**raw)
        np.savez_compressed(out/'new-closed-bridge-axes-and-radius.npz',**full)
        np.savez_compressed(out/'new-full-receiving-rim-in-true-material-labels.npz',p=p,height=H,u=u,nine=end,
            left_X_T_U=np.asarray(left),right_X_T_U=right)
        (out/'new-exact-radius.json').write_text(json.dumps(ref,allow_nan=False)+'\n')
        doc.update(selected_controls=y.tolist(),actual_cut=dict(old=c.Pstart,new=float(p),displacement=float(p-c.Pstart),
            old_height=Harch,new_height=H,terminal_meridian_slope=str(ref['v1']),ruling_incoming_slope=-donor.v,
            terminal_acceleration='0',angle_nine_to_fast_three=replay,ell=D['ell'].tolist(),imposed_shape=imposed,
            angular_end_shape_errors=ellerror.tolist(),relative_first_form=D['relative_first_form'].tolist()),
            exact_working_shape=shape,fixed_input=dict(length=L,pole_height=H,initial_radius=float(Fraction(ref['p0'])),
                final_radius=float(Fraction(ref['p1'])),working_ball=max(c.R_solve,H)));save()
        for lev in opt['held']:
            g=cut.Grid(c,*lev);rec=fit.base.joint.summary(g,y);X,_=g.world(y,False)
            name='held-meridians-after-moving-the-rim-%d.npz'%lev[0]
            np.savez_compressed(out/name,s=g.coordinates_s(y),registered_heading_radius_height=X,p_v_acc=g.profiles(y))
            doc['held'].append(dict(layout=lev,field=name,**rec));save()
        doc['directed_levels']=[]
        for n in opt['direction_meshes']:
            cells,dmin,axisrad,rows=prior.new_enclosures(raw,ref,n)
            Dmin=max(2*P.fraction(H),prior.data.down(dmin));B=Fraction(10)/Dmin
            test=dict(subdivisions=n,cells=len(cells),D_lower=str(Dmin),curvature_budget=str(B),axis_radius_upper=str(axisrad),
                **hard.inspect(cells,rows,B))
            doc['strict_latitude']=test;doc['directed_levels'].append(dict(subdivisions=n,cells=len(cells),
                all_cell_margins=test['all_signed_joint_frame_and_chord_rows_strict'],point_witnesses=list(test['physical_exclusions'])))
            save()
            if test['physical_exclusions'] or test['all_signed_joint_frame_and_chord_rows_strict']:break
        doc['strict_terminals']=prior.directed_terminals(raw,ref,right,opt['terminal_subdivisions'])
        seg=radial.segments(ref);cells=radial.radial_cells(seg,opt['meridian_enclosure_subdivisions'])
        signs={j:k for _,_,_,_,j,k in seg if j>=0}
        reg=radial.prepare([left,list(right)],u)
        pv=[(Fraction(ref[k]),Fraction(ref[v])) for k,v in [('p0','v0'),('p1','v1')]]
        doc['strict_registered_meridians']=radial.compare_directed(radial.reference(cells,prior.ar(B),signs),reg,u,pv,prior.ar(B))
        test=doc['strict_latitude'];doc['all_pointwise_latitude_margins_certified']=test['all_signed_joint_frame_and_chord_rows_strict']
        doc['terminal_registration_within_requested_numerical_window']=doc['strict_terminals']['absolute_curve_error_upper']<opt['terminal_enclosure_window']
        doc.update(selected_continuation=bool(doc['terminal_registration_within_requested_numerical_window'] and
            test['exact_axis_shapes_strict'] and not test['physical_exclusions'] and not doc['strict_registered_meridians']['excluded_for_registered_data']),
            status='new_physical_cut_and_spatial_axes_enclosed',scope='The archived finite ruled disk supplies all nine Cartesian traces at the selected physical P in the original material angle. The true rational material radius matches the declared P and slope exactly. The two physical mirror endpoint position errors are enclosed. The separate uniform analytic disk theorem does not certify the error from its exact full rim to this finite approximation. These are necessary tests; a full spatial bridge has not been obtained.');save()
    except Exception as err:
        doc.update(status='failed',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
