"""Restore both original open donors on one new physical small shape and read the same complete world."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain,metric_report,balls,core_nine
from r938_paired_original_small_donors_with_complete_angular_frame_derivatives import native_rectangle,core_rectangle

def main():
    c=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    started=time.perf_counter_ns();doc=dict(status='entered',old_height_inversions=0,old_geometry_programs_repeated=0,
        old_shape_programs_repeated=0,old_velocity_programs_repeated=0,layouts=[],physical_sections=[],cut_edges=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
        print('SMALL_TRUE_COLLAR_PROGRESS',json.dumps(dict(status=doc['status'],layouts=len(doc['layouts']),
              physical_sections=len(doc['physical_sections']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    save()
    try:
        for folder,key in [('native','paid_native'),('world','paid_world'),('shape','paid_shape'),('core','paid_core')]:
            if info(tmp/folder/c[key]['name'])!=c[key]:raise ValueError('Changed paid definition '+key)
        world,data=K.restore(tmp,c);L=world.L;par=data['par'];native=data['native']
        f=out/'small-two-physical-collar-coordinate-definition.npz'
        np.savez_compressed(f,clock_angles=world.outer.u,clock_values=world.outer.values,
            shape_coefficients=data['shape_coefficients'],configuration=json.dumps(c))
        doc['definition']=info(f);doc['initial_clock']=world.outer.report.copy()
        u=2*np.pi*(np.arange(11)+.387)/11
        v,error,jac=native_rectangle(native,c['native_flat_distance']+.000013,u)
        old,_=native.rectangle(c['native_flat_distance']+.000013,u)
        right=core_rectangle(par,-.000017,u);right0=core_nine(par,-.000017,u)
        doc['new_paired_definition_check']=dict(native_maximum_old_nine_derivative_difference=float(np.max(abs(v[:,:3]-old))),
            core_maximum_old_nine_derivative_difference=float(np.max(abs(right[:,:3]-right0))),
            formal_original_material_inverse_residual=error,minimum_inverse_derivative=jac)
        if max(doc['new_paired_definition_check'][key] for key in ('native_maximum_old_nine_derivative_difference','core_maximum_old_nine_derivative_difference'))>c['new_definition_tolerance']:
            raise ArithmeticError('New paired derivatives do not recover the registered exact functions')
        doc['status']='new_paired_original_functions_and_positive_end_clock_saved';save()
        for side in range(2):
            u=2*np.pi*(np.arange(c['cut_check_angles'])+.619)/c['cut_check_angles']
            x=np.full(len(u),c['material_cut'][0] if side==0 else 1-c['material_cut'][1])
            W=world.outer.geometry(x,u)[2];y,q=world.rims[side].project(W,u)
            distance=(1-2*side)*y[0]
            f=out/('small-physical-collar-cut-edge-'+str(side)+'.npz')
            np.savez_compressed(f,x=x,u=u,six_physical_x_jets=W,transverse_coordinate=y,rim_coordinate=q)
            rec=dict(side=side,definition=info(f),minimum_signed_physical_transverse_distance=float(distance.min()),
                physical_return=c['physical_return'][side],minimum_tubular_denominator=world.rims[side].report['minimum_tubular_denominator'])
            doc['cut_edges'].append(rec);save()
            if distance.min()<=c['physical_return'][side]*1.05:raise ArithmeticError('The registered cut does not cover the full physical return')
        p0=native.p0+native.v*c['native_flat_distance']
        pref=BPoly.from_derivatives([0.,L],[[p0,native.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        previous=None
        for j,(nr,nu,offset) in enumerate(c['new_layouts']):
            x=(np.arange(nr)+.417)/nr
            extra=[]
            for side in range(2):
                core=c['physical_core'][side];micro=.025*core
                d=np.r_[micro*np.array([.41,1.43,2.31]),core*np.array([.19,.31,.73,1.13,1.79]),c['physical_return'][side]*np.array([.37,.91,1.13])]
                t=d/L;extra.extend(t if side==0 else 1-t)
            x=np.unique(np.r_[0.,x,extra,1.]);u=2*np.pi*(np.arange(nu)+offset)/nu
            W=world.physical(L*x,u);rep,N=metric_report(W,pref(L*x))
            f=out/('small-with-two-true-physical-collars-layout-'+str(j)+'.npz')
            np.savez_compressed(f,x=x,u=u,six_physical_jets=W,unit_normal=N,physical_length=L)
            doc['layouts'].append(dict(**rep,definition=info(f),radial_points=len(x),angles=len(u),
                end_matched_coordinate_report=world.outer.report.copy(),physical_rim_reports=[p.report.copy() for p in world.rims]))
            doc['status']='complete_material_layout_'+str(j)+'_saved';save()
            stride=c['ball_radial_stride'];astep=c['ball_angular_stride']
            X=W[0,::stride,::astep].reshape(-1,3);NN=N[::stride,::astep].reshape(-1,3)
            C=data['core_W'];CN=np.cross(C[2],C[1]);CN/=np.linalg.norm(CN,axis=-1)[...,None]
            CX=C[0].reshape(-1,3)[::c['core_ball_stride']];CN=CN.reshape(-1,3)[::c['core_ball_stride']]
            z=data['definition'];sel=np.arange(0,len(z['left_X']),c['left_ball_stride'])
            X=np.vstack((X,CX,z['left_X'][sel],[0.,0.,par['H']]))
            NN=np.vstack((NN,CN,z['left_N'][sel],[0.,0.,1.]))
            mirror=np.array([1.,1.,-1.])
            doc['layouts'][-1]['mixed_native_core_and_mirror_balls']=balls(np.vstack((X,X*mirror)),np.vstack((NN,NN*mirror)),c['test_radius'],128)
            save()
        for side in range(2):
            core=c['physical_core'][side];extent=c['physical_return'][side]
            d=np.unique(np.r_[0.,core*np.array([.11,.23,.251,.41,.73,.97,1.03,1.27,2.7,6.1]),extent*np.array([.09,.27,.49,.71,.93,1.01])])
            u=2*np.pi*(np.arange(c['physical_section_angles'])+.433)/c['physical_section_angles']
            yy,qq=np.broadcast_arrays(((1-2*side)*d)[:,None],u[None,:]);parts=[]
            for k in range(0,yy.size,c['evaluation_batch']):
                parts.append(world.patches[side].graph(yy.ravel()[k:k+c['evaluation_batch']],qq.ravel()[k:k+c['evaluation_batch']]))
            W=np.concatenate(parts,axis=1).reshape(6,len(d),len(u),3)
            rep,N=metric_report(W,np.ones(len(d)))
            f=out/('small-true-transverse-collar-section-'+str(side)+'.npz')
            np.savez_compressed(f,signed_transverse_distance=(1-2*side)*d,original_rim_angle=u,six_physical_transverse_jets=W,unit_normal=N)
            doc['physical_sections'].append(dict(side=side,definition=info(f),**rep,report=world.rims[side].report.copy()))
            save()
        doc['status']='complete_small_actual_radius_world_with_both_true_open_donors'
        doc['hard_reports']=[h.report for h in world.hard]
        doc['literal_open_material_widths']=[.025*q for q in c['physical_core']]
        doc['scope']='One actual spatial radius shape is evaluated in its normal chart and attached to both original finite or analytic donor functions using true transverse plane feet and physical moment returns. A positive radial clock aligns the first material tangent before microscopic chart blending. Both complete material layouts, thin physical sections and mixed signed balls belong to this one definition. A continuous whole-surface tube bound, the analytic shoulder transfer, a common periodic action and one invariant metric at one ppm are still open. Old height inversions, old spatial solves and old angular programs are not repeated.'
    finally:
        save();print('SMALL_TRUE_COLLAR_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
