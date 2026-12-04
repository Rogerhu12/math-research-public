"""Start inside the complete chart, then reduce its two actual normal columns on two grids."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from r938_build_a_positive_global_gauss_density_in_physical_conformal_distance_with_both_registered_rim_moments import GlobalDensity,Frame
from r938_construct_a_positive_density_control_net_before_moving_its_full_normal_derivative_inside_finite_matrix_cones import Chart,anchor,fit_direction
from r938_bound_the_normal_differential_by_full_finite_matrix_cones_on_a_global_registered_longitude_density import Mesh,grid_angles
from r938_fit_the_spatial_gauss_density_through_every_return_of_the_fixed_small_core_metric_with_coupled_matrix_cones import physical_read,file_info


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['anchor_cone'];start=time.perf_counter_ns()
    doc=dict(status='enter',anchors=[],stages=[],old_feasibility_LP=0,old_spherical_maps=0,old_peak_replays=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def archive(name,G):
        p=out/(name+'.npz');G.archive(p,cfg['input_objects']['frame']['sha256']);return file_info(p)
    try:
        save();files={}
        for k,val in cfg['input_objects'].items():
            q=inp/val['name']
            if file_info(q)!=val:raise ValueError('Different prior object '+k)
            files[k]=q
        previous=json.loads(files['earlier_density'].read_text())
        if previous['status']!='completed_chart_feasibility_only' or len(previous['matrix_programs']) or [len(q['LP']) for q in previous['initial_programs']]!=[20,5]:
            raise ValueError('This program starts after exactly the paid infeasible-chart exchange')
        F=Frame.load(files['frame']);G=GlobalDensity(F,o['knots'],o['modes'],o['order'])
        with np.load(files['rims'],allow_pickle=False) as rim:
            ends=[rim['independent_left'],rim['independent_right']];uend=rim['independent_u']
            off=rim['left'][0].mean(axis=0)-rim['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        turn=np.array(cfg['stored_intrinsic_turns'])
        if turn[0]!=0 or abs(turn[-1]-G.T)>1e-10 or np.max(abs(G.raw_clock(turn[1:-1])[1]))>3e-9:raise ValueError('Different intrinsic turning radii')
        guard_y=np.unique(np.r_[turn,G.T*G.knots,G.C.coordinate(G.C.knots),np.linspace(0,G.T,65),.02167627341654471,.029599315649749575])
        guard=Chart(G,guard_y,o['density_floor'],o['height_cap'])
        meshes=[]
        for ny,nu,shift in o['cone_grids']:
            yy=np.unique(np.r_[guard_y,G.T*(np.arange(ny)+shift)/ny,.135*(np.arange(59)+shift)/59,.026666666666666665])
            meshes.append(Mesh(G,yy,grid_angles(G.h,nu,shift)))
        chosen=None;doc['earlier_summary']=cfg['input_objects']['earlier_density'];doc['prior_source_witness']=previous['source_normal_cost'][0]
        doc['original_frame']=cfg['input_objects']['frame'];doc['guard_y']=guard_y.tolist();save()
        for i,(left,right) in enumerate(o['widths']):
            x,info=anchor(G,left,right);row=dict(index=i,left=left,right=right)
            doc['anchors'].append(row)
            if x is None:row['singular_moment']=True;save();continue
            lo,hi=guard.measure(x);row.update(info,global_rate_lower=lo,guard_height_upper=hi)
            if lo>o['density_floor'] and hi<o['height_cap']:
                row['normal']=[m.describe(x) for m in meshes];worst=max(a['maximum'] for a in row['normal'])
                if chosen is None or worst<chosen[0]:
                    chosen=(worst,x.copy(),i);G.control=x.copy()
                    row['definition']=archive('lawful-global-y-anchor-%d'%i,G)
            save()
        if chosen is None:
            doc.update(status='no_lawful_anchor',scope='No member of these control-width families supplied the required positive chart.');save();return
        _,x,i=chosen;G.control=x.copy();doc['selected_anchor']=i;doc['first']=archive('selected-analytic-anchor',G);save()
        for i in range(o['outer_steps']):
            row=dict(index=i);doc['stages'].append(row)
            def write_direction(k,d):
                f=out/('global-density-direction-%d-%d.npz'%(i,k));np.savez_compressed(f,delta=d,origin=x,reference=cfg['input_objects']['frame']['sha256']);return file_info(f)
            def log(z):row['exchange']=z;save()
            best,history,B=fit_direction(G,meshes,guard,x,o,write_direction,log)
            row['protected_normal_budget']=float(B)
            if best is None:
                row['accepted']=False;save();break
            score,x,step,k=best;G.control=x.copy()
            row.update(accepted=True,normal=score,actual_coefficient_amplitude=step,selected_exchange=k,definition=archive('global-density-cone-state-%d'%i,G))
            save()
        doc['selected']=archive('selected-global-y-gauss-frame',G)
        doc['endpoints']=dict(centered_angular_means=G.h.mean.tolist(),height_mean_error=G.end_mean_error,
            final_rate_lower=guard.measure(G.control)[0],guard_height_upper=guard.measure(G.control)[1],
            first_radial_moment_error=float(max(abs(G.start+G.moment@G.coefficients_array-G.end))))
        GX=GlobalDensity(F,G.knots,o['modes'],o['second_order'])
        doc['endpoints']['second_order_radial_moment_error']=float(max(abs(G.start+GX.moment@G.coefficients_array-G.end)))
        doc['selected_world_azimuth_cost']=[m.describe(G.control) for m in meshes];save()
        doc['physical']=physical_read(G,np.unique(np.r_[guard_y,G.breaks]),o,ends,uend,off,out,'selected-global-y-gauss-frame')
        doc.update(status='complete_positive_density_and_coupled_cones',scope='One explicit control net starts inside all angular Bernstein density guards. The cone exchange and normal estimates concern the fixed finite working and held grids. The output includes the full field, its terminal-moment checks and independent material reconstructions. Spatial immersion, height registration, curvature and reach remain independent conditions.');save()
    except BaseException as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
    finally:print('POSITIVE_CONTROL_NET_RESULT',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()
