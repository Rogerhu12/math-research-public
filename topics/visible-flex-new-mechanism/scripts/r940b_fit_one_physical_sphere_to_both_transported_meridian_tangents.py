"""Fit the integrated radial and transverse physical requests at all clocks with a single smooth periodic material expansion."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_full_transverse_clock_compatibility_and_regular_spatial_meridian_shooting import fit_one_time
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B1_single_space_time_position_fitted_to_both_integrated_physical_tangents_and_the_true_cap_collars')
def common_position(data,pose,radius,allow_tangent):
    m=data.model;n=m.k*m.nt;M=np.zeros((n,n));rhs=np.zeros((n,3));reports=[]
    X=data.X;h=X[:,1:3]@X[:,1:3].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h))
    w=np.sqrt(np.repeat(data.q,len(data.p))/len(data.p));D=m.D
    for t in data.times:
        (Y,R,P),r=fit_one_time(data,t,pose,radius,allow_tangent);raw=m.mantle(X,data.cap,t,pose);B=m.system(data.b,t)
        target=np.stack((R,P),axis=2).reshape(-1,2,3)-raw[:,1:3];JT=L@B[:,1:3];J0=B[:,0];G=Y.reshape(-1,3)-raw[:,0]
        donor=data.T[t].reshape(-1,6,3)
        dt,dh,_,W,C,err,bend=select_frame(donor,X,h,D)
        second=W@(B[:,3:]-C@B[:,1:3])
        target_second=dh+W@(donor[:,3:]-raw[:,3:]-C@(donor[:,1:3]-raw[:,1:3]))
        other_tangents=dt+L@(donor[:,1:3]-raw[:,1:3])
        for A,v,fact in ((J0[:,None,:],G[:,None,:],1.),(JT,L@target,.24*D),
                         (JT,other_tangents,.10*D),(second,target_second,.06*D**2)):
            a=(A*(w*fact)[:,None,None]).reshape(-1,n);b=(v*(w*fact)[:,None,None]).reshape(-1,3)
            M+=a.T@a;rhs+=a.T@b
        r.update(physical_time=t,donor_Gram_error=err,donor_curvature_ratio=bend,whole_two_principal_curvature_target_weight=.06*D**2);reports.append(r)
    norms=np.maximum(np.sqrt(np.diag(M)),.0007*D)
    cf=cho_factor(M/norms[:,None]/norms[None,:]+.014**2*np.eye(n),lower=True)
    q=cho_solve(cf,rhs/norms[:,None])/norms[:,None]
    return q.reshape(m.nt,m.k,3),dict(times=reports,spatial_and_temporal_scalar_controls=n,
            initial_position_identically_the_returned_B11_body=True,exact_periodicity_in_material_angle=True,
            all_new_positions_use_the_actual_shared_C2_meridian_field=True)
