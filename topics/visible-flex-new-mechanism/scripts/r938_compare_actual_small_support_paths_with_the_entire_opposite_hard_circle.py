"""Read new real meridian paths and an entire opposite-rim distance gate on the retained small support."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
from numpy.polynomial.legendre import leggauss
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
from r938_extended_entropy_arithmetic_for_the_unfinished_actual_height_roots import RecoveredHeightCoordinates
from r938_centered_support_evaluations_at_new_material_angles import FastPreciseSupport
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain

def main():
    cfg,tmp,out=map(Path,sys.argv[1:4]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_material_fields_recomputed=0,old_clocks_refitted=0,
        path_reads=[],errors=[])
    outer=raw=None;u=None
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        q=out/'summary.tmp';q.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');q.replace(out/'summary.json')
        print('SMALL_REAL_PATH_PROGRESS',json.dumps(dict(status=doc['status'],path_reads=len(doc['path_reads']),
            elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('native','paid_native'),('core','paid_core'),('world','paid_world'),('fixed','paid_fixed_definition')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed retained input '+key)
        for rec in c['paid_recovery_files']:
            if info(tmp/'recovery'/rec['name'])!=rec:raise ValueError('Changed old boundary data '+rec['name'])
        with np.load(tmp/'world'/c['paid_world']['name'],allow_pickle=False) as f:z={k:f[k].copy() for k in f.files}
        with np.load(tmp/'native'/c['paid_native']['name'],allow_pickle=False) as f:native=K.NativeRuling.restore(f)
        with np.load(tmp/'core'/c['paid_core']['name'],allow_pickle=False) as f:
            par={k:float(f[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        with np.load(tmp/'fixed'/c['paid_fixed_definition']['name'],allow_pickle=False) as f:
            centers=f['centers'].copy();radius=float(f['radius']);temperature=float(f['temperature'])
        anchors=[]
        for rec in c['paid_recovery_anchors']:
            with np.load(tmp/'recovery'/rec['name'],allow_pickle=False) as f:anchors.append({k:f[k].copy() for k in f.files})
        with np.load(tmp/'recovery'/c['paid_calibration']['name'],allow_pickle=False) as f:
            calibration={k:f[k].copy() for k in f.files}
        prior=json.loads((tmp/'recovery'/'summary.json').read_bytes());L=c['physical_length']
        hard=[K.Hard(native,par,L,j,c['native_flat_distance']) for j in range(2)]
        rr=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],radius),
            K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],radius)]
        raw=FastPreciseSupport(rr,centers,radius,temperature,c['support_batch'])
        rims=[E.PhysicalRim(hard[j],raw,j,L,c['donor_chart_extent'][j]) for j in range(2)]
        outer=RecoveredHeightCoordinates(raw,hard,rims,c,calibration,anchors,prior['initial_coordinate_report'])
        world=K.World(raw,hard,outer,c);world.rims=rims
        world.patches=[MomentReturn(rims[j],c['physical_core'][j],c['physical_return'][j]) for j in range(2)]
        u=np.array(c['path_angle_multiples_of_pi'])*np.pi;outer.prepare(u)
        anchorfile=out/'new-selected-real-path-anchors.npz';outer.save_anchors(anchorfile,u)
        doc.update(restored_boundary_rows=outer.report['restored_anchor_rows'],new_boundary_definition=info(anchorfile),physical_parameters=par)
        save()
        S,h,H,alpha=(par[k] for k in ('S','h','H','alpha'))
        if not (0<h<=1 and 0<alpha/h<np.pi/2):raise ValueError('The analytic cap box applies only in the stated positive hemisphere')
        # At fixed alpha, cos(eta)cos(lambda)=cos(alpha). For 0<h<=1,
        # cos(lambda/h)/cos(lambda) decreases and sin(lambda/h)/cos(lambda) increases.
        # Hence this box encloses the ENTIRE analytic cap boundary, not just its sampled axes.
        cap_box=np.array([[-S*h*np.sin(alpha/h),-S*ellipeinc(alpha,h*h),H-S*h*(1-np.cos(alpha/h))],
                          [ S*h*np.sin(alpha/h), S*ellipeinc(alpha,h*h),H]])
        hardu=np.array(c['hard_angle_multiples_of_pi'])*np.pi
        left=hard[0](np.zeros(len(hardu)),hardu);right=hard[1](np.ones(len(hardu)),hardu)
        distance_to_box=np.linalg.norm(np.maximum(np.maximum(cap_box[0]-left[0],left[0]-cap_box[1]),0),axis=1)
        # The target is the whole cap circle; this lower bound is independent of angular registration.
        hardX=np.vstack((left[0],right[0]));diameter_lower=float(np.linalg.norm(hardX[:,None]-hardX[None,:],axis=-1).max())
        r=c['conditional_reach_radius'];doc['hard_circle_box']=dict(bounds=cap_box,
            original_angles=hardu,lower_points=left[0],upper_points=right[0],whole_opposite_circle_distance_lower=distance_to_box,
            finite_hard_diameter_lower=diameter_lower,conditional_reach_radius=r,
            reaches_goal_lower_radius=diameter_lower>=10*r,
            scope='The enclosing-box formula is analytic; its floating evaluations and native donor values still require directed enclosures for a strict numerical certificate.')
        f=out/'actual-original-angle-hard-points.npz';np.savez_compressed(f,u=hardu,left_six=left,right_six=right,cap_box=cap_box)
        doc['hard_points_definition']=info(f);save()
        chainx=np.array(c['chain_radial_points']);CW=world.physical(L*chainx,u)
        chord=np.linalg.norm(np.diff(CW[0],axis=0),axis=2)
        if np.any(chord>=2*r):raise ValueError('A real chain chord is outside the conditional reach radius')
        upper=2*r*np.arcsin(chord/(2*r));chain_upper=upper.sum(axis=0)
        f=out/'actual-conditional-reach-chains.npz'
        np.savez_compressed(f,x=chainx,u=u,six_physical_jets=CW,chord_lengths=chord,conditional_intrinsic_arc_upper=upper)
        a=float(distance_to_box.max());b=float(chain_upper.min())
        doc['conditional_chain_gate']=dict(definition=info(f),chain_upper=chain_upper,
            longest_chord=float(chord.max()),whole_circle_lower=a,short_chain_upper=b,
            ratio=a/b,necessary_metric_error=max(0.,(a*a-b*b)/(a*a+b*b)),
            scope='If the closed image has reach at least the fixed r, BLW bounds its global intrinsic distance along this chain. Every lower material latitude point has the same reference distance to the opposite latitude, even when angular registration is arbitrary. Native coordinates and numerical support evaluations are finite evidence until directed errors are enclosed.')
        doc['status']='new_actual_chain_gate_read';save()
        breaks=np.array(c['integration_breaks'])
        for order in c['gauss_orders']:
            q,w=leggauss(order);xs=[];ws=[]
            for a0,b0 in zip(breaks[:-1],breaks[1:]):
                xs.append((a0+b0)/2+(b0-a0)*q/2);ws.append((b0-a0)*w/2)
            xs=np.concatenate(xs);ws=np.concatenate(ws);W=world.physical(L*xs,u)
            speed=L*np.linalg.norm(W[1],axis=2);length=ws@speed
            f=out/('new-real-meridian-quadrature-'+str(order)+'.npz')
            np.savez_compressed(f,x=xs,u=u,weights=ws,six_physical_jets=W,coordinate_speed=speed)
            T=W[1];A=W[3];curve_curvature=np.linalg.norm(np.cross(T,A),axis=2)/np.linalg.norm(T,axis=2)**3
            doc['path_reads'].append(dict(order=order,definition=info(f),lengths=length,
                maximum_path_curvature=curve_curvature.max(axis=0),
                maximum_transverse_mirror_coordinate=np.max(np.abs(W[0,:,:,0]*np.sin(u)-W[0,:,:,1]*np.cos(u)),axis=0),
                minimum_height_derivative=W[1,:,:,2].min(axis=0),
                scope='These are true physical coordinate-curve arclengths with independent quadrature orders, not an assertion that these paths are shortest or that quadrature discrepancy is a rigorous error bound.'))
            doc['status']='real_path_quadrature_'+str(order);save()
        doc['status']='real_path_and_entire_opposite_circle_gate_retained'
        doc['scope']='Only new original-angle curves and hard points are evaluated. The fixed smooth support and its actual physical return collars are unchanged. No old complete field, primitive-clock fit, or inverse chunk is repeated.'
    except Exception as ex:
        doc['errors'].append(dict(error=repr(ex)));traceback.print_exc();doc['status']='partial'
        raise
    finally:
        if outer is not None and u is not None:
            doc['final_coordinate_report']=outer.report.copy()
            f=out/'new-selected-real-path-final-anchors.npz';outer.save_anchors(f,u)
            doc['final_boundary_definition']=info(f)
        if raw is not None:doc['precision_report']=raw.precision_report.copy()
        save();print('SMALL_REAL_PATH_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
