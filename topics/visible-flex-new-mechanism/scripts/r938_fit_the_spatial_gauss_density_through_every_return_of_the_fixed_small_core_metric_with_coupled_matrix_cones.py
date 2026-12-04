"""Locate short-return normal costs and solve for a single registered Gauss density in physical distance."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from r938_build_a_positive_global_gauss_density_in_physical_conformal_distance_with_both_registered_rim_moments import GlobalDensity, Frame, TAU
from r938_bound_the_normal_differential_by_full_finite_matrix_cones_on_a_global_registered_longitude_density import Mesh, Bounds, grid_angles, initial, cone_step
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Shear
from r938_register_the_actual_height_and_compare_the_periodic_tangent_primitives_of_integrable_spherical_disks import primitive
from r938_repair_the_returning_small_core_gauss_latitude_and_register_the_actual_height_of_both_tangent_columns import file_info, inspect_ends, differential, report, radial_samples


def current_cost(S,G,y,theta):
    model=Mesh(G,y,theta);vs=[];az=[]
    c=S.base.coefficients(y)
    for a,b in zip(y,c):
        _,s=S.station(a,theta,b);z,zt,j,phi,v,u=s;vs.append(np.column_stack((z,zt,j,v)));az.append(u)
    V=np.asarray(vs);az=np.asarray(az);op,D=model.normal(V);rows=[]
    for left,right in [(0,S.T),(0,.011),(.011,.0218),(.0218,.037),(.037,.09),(.09,S.T)]:
        ids=np.flatnonzero((y>=left)&(y<=right))
        if not len(ids):continue
        i,j=np.unravel_index(np.argmax(op[ids]),op[ids].shape);i=ids[i];z,zt,jj,v=V[i,j];P=model.P[i];ty=model.ty[i]
        rows.append(dict(interval=[left,right],y=float(y[i]),theta=float(theta[j]),u=float(az[i,j]%TAU),
            op=float(op[i,j]),P=float(P),t_y=float(ty),j=float(jj),height=float(z),z_theta=float(zt),u_y_at_theta=float(v),
            vertical_area_term=float(ty*jj/np.sqrt(1-z*z)),columns=[[float(D[0][i,j]),float(D[2][i,j])],[float(D[1][i,j]),float(D[3][i,j])]]))
    return rows


def physical_read(G,cuts,opts,ends,uend,offset,out,tag):
    y=np.unique(np.r_[cuts,np.linspace(0,G.T,opts['held_y']),.02167627341654471,.029599315649749575])
    ans=[];records=[]
    for i,(n,shift) in enumerate(opts['held_angles']):
        u=TAU*(np.arange(n)+shift)/n
        W,stats=report(G,y,u)
        stats['tangent_primitive']=primitive(y,u,W,G.radial(y)[1]);ans.append(stats)
        if i==len(opts['held_angles'])-1:
            q=out/(tag+'-whole-field.npz')
            np.savez_compressed(q,y=y,u=u,**{k:W[k] for k in ('N','N_y','N_u','e','T','Uu','Uy','curl','div','j','flow')});records.append(file_info(q))
    deg,nu=opts['height_read']
    nodes,weights=np.polynomial.legendre.leggauss(deg);pan=np.unique(np.r_[cuts,np.linspace(0,G.T,41)])
    yp=((pan[1:]+pan[:-1])[:,None]/2+np.diff(pan)[:,None]*nodes/2).ravel()
    wt=(np.diff(pan)[:,None]*weights/2).ravel();vv=TAU*(np.arange(nu)+.287)/nu
    center=offset.copy();per=0.
    for ix in np.array_split(np.arange(len(yp)),max(1,len(yp)//18)):
        z=G.evaluate(yp[ix,None],vv[None,:]);center+=wt[ix]@z['Uy'].mean(axis=1)
        per=max(per,float(TAU*np.max(np.linalg.norm(z['Uu'].mean(axis=1),axis=1))))
    return dict(material_layouts=ans,centroid=center.tolist(),centroid_grid_period=per,
                original_rims=inspect_ends(G,ends,uend),finite_difference=differential(G,G.T*(np.arange(1,18)+.313)/19,TAU*(np.arange(17)*.121+.372),8e-7),fields=records)


def main():
    settings=json.loads(Path(sys.argv[1]).read_text());o=settings['global_density'];src,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    doc=dict(status='enter',initial_programs=[],matrix_programs=[],old_single_centers=0,old_spherical_maps=0,old_space_solves=0);start=time.perf_counter_ns()
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def archive(tag,G):
        file=out/(tag+'.npz');G.archive(file,settings['input_objects']['frame']['sha256'])
        return file_info(file)
    try:
        save();files={}
        for k,val in settings['input_objects'].items():
            q=src/val['name']
            if file_info(q)!=val:raise ValueError('Changed complete rim or metric '+k)
            files[k]=q
        F=Frame.load(files['frame']);S=Shear.load(files['frame'],files['parent'])
        with np.load(files['rims'],allow_pickle=False) as rim:
            ends=[rim['independent_left'],rim['independent_right']];uend=rim['independent_u']
            off=rim['left'][0].mean(axis=0)-rim['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        doc.update(original_frame=settings['input_objects']['frame'],original_periodic_shear=settings['input_objects']['parent'],material_T=F.T)
        def layouts(G):
            chart=np.unique(np.r_[S.base.turn,G.T*G.knots,G.C.coordinate(G.C.knots),.02167627341654471,.029599315649749575])
            y0=np.unique(np.r_[chart,np.linspace(0,G.T,o['initial_y']),np.linspace(0,.07,12)])
            y1=np.unique(np.r_[chart,np.linspace(0,G.T,o['cone_y']),np.linspace(0,.09,28)])
            y2=np.unique(np.r_[chart,(np.arange(o['check_y'])+.391)*G.T/o['check_y'],.09*(np.arange(40)+.371)/40])
            return chart,Mesh(G,y0,grid_angles(G.h,o['initial_theta'],.413)),Mesh(G,y1,grid_angles(G.h,o['cone_theta'],.137)),Mesh(G,y2,grid_angles(G.h,o['check_theta'],.379))
        success=None
        for attempt,knots in enumerate(o['knot_sets']):
            G=GlobalDensity(F,knots,o['modes'],o['order']);chart,W,M,H=layouts(G)
            if not attempt:
                yy=np.unique(np.r_[H.y,M.y,S.base.breaks,S.base.turn,.02167627341654471,.029599315649749575])
                doc['source_normal_cost']=current_cost(S,G,yy,grid_angles(G.h,o['profile_theta'],.11))
                doc['source_rim_basis_means']=G.h.mean[:6].tolist();doc['centered_basis_integral_error']=float(G.h.integral_error);save()
            guard=Bounds(G,chart,o['density_floor'],o['height_cap'])
            step=dict(attempt=attempt,knots=knots,unknowns=G.control.size,pivot=G.pivot,radial_moments=G.moment.tolist(),trace_mean_shift=G.end_mean_error)
            doc['initial_programs'].append(step)
            def first_log(log):step['LP']=log;save()
            x=initial(G,W,guard,o,first_log)
            if x is not None:
                G.control=x.copy();step['accepted']=True;step['true_normal']=H.describe(x)
                step['definition']=archive('first-globally-admissible-density',G);save()
                success=(G,chart,M,H,guard);break
            step['accepted']=False;save()
        if success is None:
            doc.update(status='completed_chart_feasibility_only',scope='These finite registered spline spaces and guards did not yield an admissible candidate.');save();return
        G,chart,M,H,guard=success
        doc['new_densities']=[dict(tag='first',definition=step['definition'],normal=step['true_normal'])];save()
        for i,B in enumerate(o['matrix_budgets']):
            x=G.control.copy();it=dict(stage=i,design_B=B,working_sites=[len(M.y),len(M.theta)],independent_sites=[len(H.y),len(H.theta)])
            doc['matrix_programs'].append(it)
            def cone_log(log):it['exchange']=log;save()
            ret,log=cone_step(G,M,H,guard,x,B,o,cone_log)
            if ret is None:
                it['accepted']=False;save();continue
            val,ctrl,rd=ret;G.control=ctrl;it.update(accepted=True,measured_normal=val)
            f=archive('complete-global-y-density-stage-%d'%i,G)
            doc['new_densities'].append(dict(tag=i,definition=f,normal=rd));save()
        q=archive('selected-global-y-gauss-frame',G);doc['selected']=q
        GX=GlobalDensity(F,G.knots,o['modes'],o['second_order'])
        lo,hi,_=guard.scan(G.control);c=G.coefficients_array;alternate=GX.start+GX.moment@c
        doc['checks']=dict(whole_angular_bernstein_spline_minimum=lo,bernstein_maximum_height_on_guard_radii=hi,
            original_endpoint_moment_error=float(np.max(abs(G.start+G.moment@c-G.end))),
            independent_endpoint_moment_error=float(np.max(abs(alternate-G.end))),order_change_on_all_radial_moments=float(np.max(abs(GX.moment-G.moment))),
            hard_mean_height_error=G.end_mean_error,old_angle_mass_means=G.h.mean.tolist(),coefficient_magnitude=float(np.max(abs(c))))
        save()
        doc['physical']=physical_read(G,np.unique(np.r_[chart,G.breaks]),o,ends,uend,off,out,'selected-global-y-gauss-frame');save()
        doc.update(status='completed_global_y_gauss_density',scope='A B-spline in actual conformal distance carries the registered rate across every turn. The terminal angular moment is eliminated with the stored quadrature. The angular Bernstein lower bound uses floating coefficients. Cone exchange and independent material derivatives are finite reads, without a continuum curvature certificate or an immersed position.');save()
    except BaseException as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
    finally:print('GLOBAL_Y_GAUSS_FRAME_RESULT',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()
