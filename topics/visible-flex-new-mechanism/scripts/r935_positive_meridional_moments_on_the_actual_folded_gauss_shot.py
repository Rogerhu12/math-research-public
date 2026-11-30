"""Use the three existing endpoint moments on the actual tilted, folded and posed surface after a spherical step."""
from scipy.interpolate import CubicHermiteSpline
import numpy as np

from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import B
from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import ramp_numpy
from r935_three_direction_meridional_endpoint_moments_on_the_true_body import moment
from r935_couple_the_complete_fourier_shoulder_modes_to_actual_metric_and_curvature import InteriorPrototype
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table


def corrected(W,tab,pose,amount,c):
    nr,na=c['moment_mesh']
    if nr<12 or na<9 or na%2!=1:raise ValueError('invalid meridional correction grid')
    h=B/nr;y=np.linspace(0.,B,nr+1);p=2*np.pi*np.arange(na)/na
    yy,pp=np.meshgrid(y,p,indexing='ij')
    src=InteriorPrototype(W,tab,pose,amount).orbit(yy,pp,0.)['six'];original=W.orbit(yy,pp,0.)['six']
    rv=src[:,:,1];ra=src[:,:,3]
    _,_,_,m,my=W.base.radial_data(y)
    speed=np.linalg.norm(rv,axis=-1)
    if np.min(speed)<=1.e-9:raise ValueError('the input folded shot has a singular measured meridian')
    U=rv/speed[...,None];speed_y=np.sum(U*ra,axis=-1);Uy=(ra-speed_y[...,None]*U)/speed[...,None]
    l,ly,_=ramp_numpy(y,*c['moment_waist']);r,ry,_=ramp_numpy(y,*c['moment_cap'])
    gate=l*(1-r);gate_y=ly*(1-r)-l*ry
    def roots(gamma):
        wanted=speed+gamma*gate[:,None]*(m[:,None]-speed)
        wanted_y=speed_y+gamma*(gate_y[:,None]*(m[:,None]-speed)+gate[:,None]*(my[:,None]-speed_y))
        z=np.zeros_like(rv);zy=np.zeros_like(ra);records=[];ratios=[]
        for j in range(na):
            mass=h*wanted[1:-1,j];goal=h*np.sum(rv[1:-1,j],axis=0)
            ratio=float(np.linalg.norm(goal)/np.sum(mass));ratios.append(ratio)
            if ratio>=1:raise ValueError('source meridian exceeds the available corrected length at material angle '+str(j))
            try:
                _,lam,rec=moment(U[1:-1,j],gate[1:-1],mass,goal,c['moment_tolerance']*mass.sum())
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                raise ArithmeticError('angle '+str(j)+' of '+str(na)+': '+str(exc)) from exc
            a=U[:,j]+gate[:,None]*lam;ay=Uy[:,j]+gate_y[:,None]*lam
            size=np.linalg.norm(a,axis=-1);T=a/size[:,None]
            Ty=(ay-T*np.sum(T*ay,axis=-1)[:,None])/size[:,None]
            z[:,j]=wanted[:,j,None]*T-rv[:,j]
            zy[:,j]=wanted_y[:,j,None]*T+wanted[:,j,None]*Ty-ra[:,j]
            records.append(dict(**rec,lambda_vector=lam.tolist()))
        return z,zy,records,ratios

    attempted=[]
    for gamma in c['moment_speed_fractions']:
        if not 0<gamma<=1:raise ValueError('unusable meridional speed fraction')
        try:z,zy,records,ratios=roots(gamma)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            attempted.append(dict(fraction=gamma,reason=repr(exc)))
            continue
        break
    else:raise ArithmeticError('all material-matched speed levels unresolved: '+repr(attempted))
    edge=max(float(np.max(abs(z[[0,-1]]))),float(np.max(abs(zy[[0,-1]]))))
    if edge>c['endpoint_tolerance']:raise ValueError('the measured correction is active at the hard end')
    # The tangent correction and its radial derivative are clamped throughout both protected open collars.
    off=gate==0;z[off]=0.;zy[off]=0.
    v=CubicHermiteSpline(y,z,zy).antiderivative();dc=v(y)-v(0.)
    raw=dc[-1].copy()
    # Correct only the observed floating-point closure debit. Keep both exact protected collars fixed.
    fix,f1,f2=ramp_numpy(y,c['moment_waist'][1],c['moment_cap'][0])
    dc-=fix[:,None,None]*raw;z-=f1[:,None,None]*raw;zy-=f2[:,None,None]*raw
    if np.max(abs(raw))>c['moment_maximum_debit']:raise ArithmeticError('measured normalized endpoint root is unresolved')
    pos=src[:,:,0]+dc;vel=src[:,:,1]+z;acc=src[:,:,3]+zy
    used=gate==1;E=np.sum(vel**2,axis=-1)/m[:,None]**2-1
    q=amount*pose;_,lift=W.basis.motions(y,q)
    data=np.stack((pos-original[:,:,0],vel-original[:,:,1],acc-original[:,:,3]),axis=1)
    for i in range(3):data[:,i,:,2]-=lift[:,i,None]
    debit=float(np.max(abs(data[[0,-1]])))
    if not np.isfinite(data).all() or debit>c['endpoint_tolerance']:raise ValueError('true hard material endpoint changed in the normalized shot')
    data[[0,-1]]=0.
    return Table.from_grid(y,data),q,dict(method='actual folded spatial frame and the existing three positive endpoint moments',
                available=True,prototype_fraction=amount,selected_speed_fraction=gamma,failed_larger_speed_changes=attempted,roots=records,capacity_range=[min(ratios),max(ratios)],
                tangent_and_acceleration_edge_debit=edge,resampled_hard_end_debit=debit,
                vector_closure_before_small_roundoff_correction=raw.tolist(),minimum_hessian=min(v['minimum_hessian'] for v in records),
                maximum_sampled_E_on_full_speed_region=float(np.max(abs(E[used]))),actual_selected_speed_radial_labels=y[used].tolist(),
                sampled_E_on_all_knots=float(np.max(abs(E))),full_E_F_G_and_all_closed_geometry_replayed=True)
