"""Floating curvature-step proposals on a straight segment of true Cartesian position jets at a finite set of sites."""
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import symmetric_pull,fixed_connection
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B1_measured_true_donor_principal_curvature_and_finite_good_lengths_for_an_affine_Cartesian_step')
def limit(rows,D):
    target=1./(.1*D);gains=[];extrema=[]
    for time,registered,Y,Z in rows:
        T=Y[:,1:3];h=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h));W=symmetric_pull(L)
        d=Z-Y;S=np.linalg.svd(L@d[:,1:3],compute_uv=False)[:,0]
        G=fixed_connection(Y,h);Q=W@(d[:,3:]-G@d[:,1:3])
        # The symmetric off-diagonal contribution has coefficient |2 u1 u2|<=1 for a unit vector.
        norm=np.linalg.norm(Q,axis=2);H=np.maximum(norm[:,0],norm[:,2])+norm[:,1]
        normal=np.cross((L@T)[:,0],(L@T)[:,1])
        II=(W@(Y[:,3:]@normal[:,:,None]))[:,:,0]
        k=np.max(abs(np.linalg.eigvalsh(II[:,[0,1,1,2]].reshape(-1,2,2))),axis=1)
        local=[]
        for ratio in (.99995,1.):
            K=ratio*target
            if np.max(k)>K:
                local.append(None);continue
            rate=H+2.*K*S;bound=np.ones(len(k))
            np.divide(K-k,rate,out=bound,where=rate>0.)
            bound=np.minimum(bound,.90/np.maximum(1.e-20,S))
            local.append(float(min(1.,np.min(bound))))
        extrema.append(dict(time=float(time),registered=bool(registered),largest_start_product=float(k.max()/target),
                            largest_relative_tangent_change=float(S.max()),largest_covariant_second_change=float(H.max()),floating_pointwise_step_proposals=local))
        gains.append(local)
    uniform=[min(float(v[i]) for v in gains) if all(v[i] is not None for v in gains) else None for i in (0,1)]
    usable=[z for z in uniform if z is not None and z>1.e-13]
    return usable,dict(uniform_pointwise_step_limits=uniform,measurements=extrema,continuous_material_or_time_coverage=False)
