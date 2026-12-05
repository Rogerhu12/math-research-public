"""Read the same retained complete physical sphere in its canonical seed chart.
Every real ambient layer is retained; only the three known diffeomorphic clocks
are omitted. Both hard material angles are unchanged. This is not a new image.
"""
import gc,hashlib,json,sys,time,traceback
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import StadiumCurve
from r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits import compose_saved_ambient,read_retained
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import ball_pairs,info,plain
from r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations import (
    Basis,Radial,Harmonic,coordinates,geometry)
from r938_measure_the_mixed_physical_area_modes_of_the_capacity_potential_and_the_free_winding_angle_on_the_whole_polar_annulus import (
    read as mixed_read,linear as mixed_linear)

TAU=2*np.pi

def actual_geometry(W):
    P,I,inv,A=geometry(W,1.)
    cross=np.cross(W[1],W[2]);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
    values=np.einsum('knc,nc->kn',W[3:],N)
    II=np.stack((values[0],values[1],values[1],values[2]),axis=-1).reshape(-1,2,2)
    li=np.linalg.inv(np.linalg.cholesky(I))
    k=np.linalg.eigvalsh(li@II@np.swapaxes(li,1,2))
    return P,I,inv,A,area,N,k

def mixed_adapter(harm,basis,radial,W):
    val=coordinates(basis,radial,harm.coeff)
    P,I,inv,A,area,N,k=actual_geometry(W)
    mass=basis.weights*area
    U=float(harm.cap);Ea=float(harm.dual*TAU);L=TAU**2/Ea
    form=SimpleNamespace(capacity_basis=basis.mats[0][:,harm.idx[0]],degree_basis=basis.mats[0],
        ii=harm.idx[0],full=np.r_[harm.idx[1],0],G=basis.mats[1:3])
    sol=dict(capacity_trial=val[0,:,0],angle=val[0,:,1],measure=mass,
        high=np.array([[U]]),low=np.array([[L]]),angle_energy=Ea,
        stiffness_factor=harm.fac[0],degree_free=harm.fac[1],
        inverse=inv,tangent=P,gradient_high=harm.grad[:,:,0,None],angle_grad=harm.grad[:,:,1])
    return form,sol,val,(area,N,k)

def additional_odd_modes(sol):
    w=np.clip(sol['capacity_trial'],0,1);a=sol['angle'];mass=sol['measure'];area=mass.sum()
    tests=[np.ones_like(w),np.cos(np.pi*w),np.sin(np.pi*w)]
    return [dict(mode=m,amplitudes=[float(abs(np.sum(mass*f*np.exp(1j*m*a)))/area) for f in tests])
        for m in (1,3,5)]

def build_basis(q,u,spec):
    return Basis(q,u,np.array(spec['radial_breaks']),spec['angular_modes'])

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='new_canonical_chart_and_actual_harmonic_trials',scope=c['scope'],layouts=[],errors=[],
        old_scientific_solves_repeated=0,old_ambient_world_layers_omitted=0)
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        print('CANONICAL_HODGE_PROGRESS',json.dumps(dict(status=doc['status'],layouts=len(doc['layouts']),elapsed_ns=doc['elapsed_ns'])),flush=True)
    write()
    try:
        path=read_retained(c['retained_clock_definition'])
        with np.load(path,allow_pickle=False) as z:old={key:z[key].copy() for key in z.files}
        seed=FoldedStadium(c);canonical=compose_saved_ambient(StadiumCurve(seed),old,seed)
        doc['same_image_identity']=dict(retained_definition=info(path),physical_clocks_removed=int(old['clock_count']),
            identity='Phi composed with (seed composed with chi) equals (Phi composed with seed) composed with chi',
            chi_is_the_retained_global_positive_clock_diffeomorphism=True,
            chi_is_identity_on_both_hard_open_collars=True,all_actual_ambient_layers_retained=True,
            no_new_physical_candidate_claimed=True)
        hard=seed.caps(c['hard_angles'],c['hard_sample_radii'])
        w=c['hard_coordinate_width'];hq=np.array([0,w*.37,1-w*.37,1.]);hu=TAU*(np.arange(59)+.271)/59
        hqq,huu=np.meshgrid(hq,hu,indexing='ij')
        hardW=canonical.evaluate(hqq.ravel(),huu.ravel());baseW=StadiumCurve(seed).evaluate(hqq.ravel(),huu.ravel())
        doc['hard_world_six_error']=float(abs(hardW-baseW).max())
        for index,spec in enumerate(c['canonical_layouts']):
            nr,nu,shift=spec['radial_points'],spec['angles'],spec['angular_shift']
            ends=np.array(spec['end_stations'])
            q=np.unique(np.r_[0.,w*.23,w*.79,w+1e-6,ends,(np.arange(nr)+spec['radial_shift'])/nr,
                1-ends,1-w-1e-6,1-w*.79,1.])
            u=TAU*(np.arange(nu)+shift)/nu;qq,uu=np.meshgrid(q,u,indexing='ij')
            W=canonical.evaluate(qq.ravel(),uu.ravel())
            wp=out/('canonical-whole-world-'+str(index)+'.npz')
            np.savez_compressed(wp,q=q,u=u,six_world_jets=W.reshape(6,len(q),len(u),3),
                configuration=np.array(json.dumps(spec,sort_keys=True)),
                retained_world_definition_sha256=np.array(c['retained_clock_definition']['sha256']))
            P,I,inv,A,area,N,k=actual_geometry(W)
            unused,balls=ball_pairs(np.vstack((W[0],hard[0])),np.vstack((N,hard[1])),
                c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
            row=dict(index=index,definition=info(wp),points=len(q)*len(u),
                maximum_principal_curvature=float(abs(k).max()),normal_balls=balls,
                original_coordinate_condition_maximum=float(np.max(np.linalg.eigvalsh(I)[:,1]/np.linalg.eigvalsh(I)[:,0])))
            doc['layouts'].append(row);write()
            basis=build_basis(q,u,spec);radial=Radial(lambda x:np.ones_like(np.asarray(x,dtype=float)),1.)
            harm=Harmonic(W,1.,basis,radial,locked=False)
            form,sol,val,geo=mixed_adapter(harm,basis,radial,W)
            report,unused=harm.record(W,1.,basis)
            report.pop('fixed_metric_error',None);report.pop('maximum_absolute_log_stretch',None)
            safe,lipschitz=harm.safe_scale()
            row.update(harmonic_trials=report,mixed_physical_area=mixed_read(sol,c['target_metric_epsilon']),
                odd_mixed_physical_area=additional_odd_modes(sol),
                physical_annulus_area=float(sol['measure'].sum()),
                physical_complete_area=float(sol['measure'].sum()+2*np.pi*c['hard_radius']**2),
                coefficient_dimensions=list(harm.coeff.shape),
                global_safe_material_scale=safe,unscaled_global_lipschitz_bound=lipschitz,
                trials_are_valid_without_claiming_their_coordinate_map_is_injective=True,
                numerical_integrals_are_not_directed_continuous_bounds=True)
            fp=out/('canonical-harmonic-trials-'+str(index)+'.npz')
            np.savez_compressed(fp,q=q,u=u,harmonic_coefficients=harm.coeff,harmonic_coordinates=val,
                capacity_gradient=harm.grad[:,:,0],angle_gradient=harm.grad[:,:,1],measure=sol['measure'],
                conductivity=harm.info[3],stiffness_factor=harm.fac[0][0],degree_factor=harm.fac[1][0],
                capacity_indices=harm.idx[0],angle_indices=harm.idx[1],capacity_energy=np.array(harm.cap),
                angular_energy=np.array(harm.dual*TAU),modulus=np.array(harm.T),
                configuration=np.array(json.dumps(spec,sort_keys=True)))
            row['harmonic_definition']=info(fp);write()
            if index==0:
                values,stress=mixed_linear(form,sol)
                centres=W[0][np.array([len(W[0])//3,3*len(W[0])//5])]
                ambient=AmbientBasis(centres,np.array([.85,1.15]),c,seed.height)
                B,unused=ambient.material(W);C=np.array([[[.3,-.2,.4]],[[-.1,.35,.2]]])
                dW=(B.reshape(6*len(W[0]),2)@C[:,0]).reshape(W.shape)
                scale=float(np.max(np.linalg.norm(dW[0],axis=1)))
                if scale<=1e-12:raise ArithmeticError('New physical diagnostic direction vanished')
                dW/=scale
                direct=np.einsum('jnac,nac->j',stress,dW[1:3].transpose(1,0,2))
                h=c['gradient_step'];vv=[]
                for sign in (1,-1):
                    hh=Harmonic(W+sign*h*dW,1.,basis,radial,locked=False)
                    ff,ss,unused,unused2=mixed_adapter(hh,basis,radial,W+sign*h*dW)
                    vv.append(np.linalg.norm(np.asarray(mixed_read(ss)['real_vector']).reshape(-1,2),axis=1))
                fd=(vv[0]-vv[1])/(2*h)
                error=float(np.linalg.norm(fd-direct)/max(1.,np.linalg.norm(fd),np.linalg.norm(direct)))
                dp=out/'canonical-mixed-area-actual-shape-direction.npz'
                np.savez_compressed(dp,values=values,derivative=direct,finite_difference=fd,direction=dW)
                row['new_mixed_area_shape_derivative']=dict(relative_error=error,definition=info(dp),
                    actual_position_direction_maximum=1.,includes_both_harmonic_responses=True)
                write()
                if error>c['gradient_tolerance']:raise ArithmeticError('The canonical mixed-area shape derivative failed')
            del basis,harm,form,sol,val,P,I,inv,A,area,N,k,W
            gc.collect()
        doc['status']='same_complete_image_read_in_two_new_canonical_harmonic_layouts';write()
    except BaseException as exc:
        doc['status']='partial';doc['errors'].append(dict(error=repr(exc)));traceback.print_exc();raise
    finally:
        write();print('CANONICAL_HODGE_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)

if __name__=='__main__':main()
