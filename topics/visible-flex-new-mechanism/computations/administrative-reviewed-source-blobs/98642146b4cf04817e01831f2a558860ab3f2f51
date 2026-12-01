"""Choose measured normal targets from both B0 trajectories, solve their coupled scale and phase, then fit one actual space-time position."""
import numpy as np
from r940_rotated_differentials_positive_scalar_integrating_factors_and_curvature_windows import polar_data,rotated_data,factors,targets
from r940_free_tangent_phase_and_conformal_scale_of_a_measured_closed_sphere_normal import free_phase
from r940b_material_window_normal_rotations_and_known_conformal_six_jet_comparison import compose,rules
from r940b_one_cartesian_trajectory_for_the_positive_scale_and_a_measured_spatial_rotation import combine_rotation
from r940_material_hamiltonian_motion_through_parabolic_curves_and_its_unit_scale_spatial_lift import patches,transport,unit_phase
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def mark_time(y,t,D):
    # All three spatial columns come from the same saved state at the same clock.
    return dict(time=t,extent_scaled=(y[:,0].max(axis=0)-y[:,0].min(axis=0))/D)


@measured('B0_sphere_normal_sheet_trials_with_shared_whole_time_positional_reconstruction')
def modes(problem,states,times,orientation,eta,labels):
    if len(states)!=len(times) or not len(times) or min(times)<=0:raise ValueError('noninitial clock samples required')
    X=problem.x;S=problem.S;D=problem.D
    spatial_axes=rules(X,states[-1][1])
    descriptions=[('fixed_stable',0.,0.,False),('fixed_wide',1.,0.,False),
                  ('free_stable',0.,0.,True),('free_intermediate',.32,0.,True),('free_wide',1.,0.,True),
                  ('three_dimensional_shear',.72,1.,True),('reverse_shear',.72,-1.,True),
                  ('moving_wide_shear',1.,1.,True)]
    records={};readbacks={};errors=(ArithmeticError,ValueError,np.linalg.LinAlgError)
    regions,geometry=patches(X,labels,orientation)
    for t,(stable,wide) in zip(times,states,strict=True):
        donors=[];polar_errors=[]
        for y in (stable,wide):
            try:
                donors.append(polar_data(X,y));polar_errors.append(None)
            except errors as error:
                donors.append(None);polar_errors.append(str(error))
        for name,frac,angle,free in descriptions:
            log=readbacks.setdefault(name,[])
            if (frac<1. and donors[0] is None) or (frac>0. and donors[1] is None):
                log.append(dict(time=t,polar_errors=polar_errors));continue
            try:
                R,dR,low=combine_rotation(*donors,frac)
                if angle:
                    R,dR,check=compose(X,R,dR,orientation,S,spatial_axes,t,angle)
                else:check=None
                if free:
                    seed=stable if frac==0. else wide if frac==1. else (1.-frac)*stable+frac*wide
                    goal,doc=free_phase(X,seed,R,dR,problem.scalar,problem.area,orientation,.1*D)
                    cases=[('phase',goal)]
                else:
                    d=rotated_data(X,R,dR);offers,doc=factors(d,problem.scalar,problem.area,.1*D,eta)
                    cases=[(kind,targets(d,problem.scalar,v)) for kind,v in offers]
                for kind,target in cases:
                    if all(np.all(np.isfinite(row)) for row in target):
                        records.setdefault((name,kind),[]).append((t,target))
                    else:
                        log.append(dict(time=t,kind=kind,error='nonfinite physical target'))
                log.append(dict(time=t,reference_polar_minimum=low,window=check,scale_and_rotation=doc))
            except errors as error:
                log.append(dict(time=t,error=type(error).__name__+': '+str(error)))
        if regions:
            for amplitude in (-1.15,.80,1.55):
                name='material_Hamiltonian_'+str(amplitude)
                log=readbacks.setdefault(name,[])
                try:
                    amount=t**3*(10.+t*(-15.+6.*t))*amplitude
                    R,dR,flow=transport(len(X),regions,amount)
                    goal,doc=unit_phase(X,stable,R,dR,problem.area,orientation,.1*D)
                    if not all(np.isfinite(v).all() for v in goal):raise ArithmeticError('nonfinite Hamiltonian spatial targets')
                    records.setdefault((name,'unit_scale'),[]).append((t,goal))
                    log.append(dict(time=t,flow=flow,measured_reference_closure=doc))
                except errors as error:log.append(dict(time=t,error=str(error)))
    choices=[];reports=[]
    for baseline in (0.,.30,1.):
        parents=[y0 if baseline==0. else y1 if baseline==1. else (1.-baseline)*y0+baseline*y1 for y0,y1 in states]
        for (name,kind),goals in records.items():
            if len(goals)!=len(times):continue
            rec=[(t,Y,aim) for (t,aim),Y in zip(goals,parents,strict=True)]
            try:
                q,weight=problem.fit(rec)
                if not np.isfinite(q).all():raise ArithmeticError('nonfinite fitted position coefficients')
                choices.append((baseline,name+'_'+kind,q,weight))
            except errors as error:
                reports.append(dict(baseline=baseline,source=name,kind=kind,error=str(error)))
        reports.append(dict(baseline=baseline,terminal=mark_time(parents[-1],times[-1],D)))
    return choices,dict(rotation_sources=descriptions,material_Hamiltonian_regions=geometry,all_computed_phase_and_scale_fields=readbacks,
                         full_spatial_sources=reports,weights_count=problem.model.count)
