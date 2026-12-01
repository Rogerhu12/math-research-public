"""Fit intermediate chords, three true Gram rows and the true fixed-metric Hessian targets in one Cartesian field."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_intrinsic_chord_graph_and_distributed_material_loads import constrained_quadratic
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B0_iterate_spatial_chord_shell_majorants_and_measured_three_Gram_principal_pair_targets_at_all_phase_nodes')
def next_step(model,records,graph,q,eta,relative_target,supports,preferred=None):
    n=model.count;M=np.zeros((n,n));b=np.zeros((n,3));doc=[];terminal=None
    for t,X,X0,h,F,mask in records:
        if t<=0.:continue
        y=model.apply(X,F,t,q);K=model.at_time(F,t)
        changes,ann=graph.project(y[:,0],eta)
        geom=select_frame(y,X0,h,model.D);T,H,L,W,C,metric,kappa=geom
        J=L@K[:,1:3];JH=W@(K[:,3:]-C@K[:,1:3])
        E,cur,_,_,_=spectra(y,h);scale=np.sqrt((.18+mask+np.minimum(3.,abs(E).max(axis=1))+
               2.*np.maximum(0.,np.minimum(2.5,.1*model.D*abs(cur).max(axis=1))-.82))/len(y))
        for jac,aim,weight in ((J,T,.48),(JH,H,.040*model.D)):
            A=(jac*(weight*scale)[:,None,None]).reshape(-1,n);r=(aim*(weight*scale)[:,None,None]).reshape(-1,3)
            M+=A.T@A;b+=A.T@r
        jer=K[graph.j,0]-K[graph.i,0];w=3.*graph.local_weights
        A=jer*w[:,None];v=changes*w[:,None];M+=A.T@A;b+=A.T@v
        if t==1.:terminal=(y[:,0],K[:,0])
        doc.append(dict(time=t,current_maximum_Gram_error=metric,current_maximum_bend_product=kappa,intervals=ann))
    mass=np.maximum(np.sqrt(M.diagonal()),.018);fac=cho_factor(M/mass[:,None]/mass[None,:]+.04**2*np.eye(n),lower=True)
    free=cho_solve(fac,b/mass[:,None])/mass[:,None]
    if not supports or relative_target==0.:return free,dict(current_sites=doc,distributed_load=False)
    if terminal is None:raise ValueError('one actual terminal time is needed for the material loads')
    y,K=terminal;R=[];needed=[];old=[]
    for load,s in supports:
        a=float(np.sum(load*y))-s;R.append(K.T@load);old.append(a)
        needed.append(relative_target*model.D-a)
    step,spec=constrained_quadratic(fac,mass,free,R,needed)
    if step is None:return None,dict(current_sites=doc,distributed_load=True,old_support=old,details=spec)
    return step,dict(current_sites=doc,distributed_load=True,old_support=old,details=spec,
                     full_predicted_two_supports=[old[i]+float(np.sum(R[i]*step)) for i in range(2)])


def load_values(supports,y,D):
    if not supports:return []
    return [(float(np.sum(a*y))-b)/D for a,b in supports]


def merit_at(s,rows,D,eta,target,loads_now):
    q=s['eta'] if 'eta' in s else s['maximum_metric_error']
    bend=s['maximum_tau_times_curvature'];ball=s['ball_defect_over_D2'];lower=s['largest_both_component_finite_lower_ratio']
    if loads_now:lower=max(lower,min(loads_now))
    gap=max(target-lower,0.)
    sec=np.mean([v['rms']**2 for v in rows])**.5
    return q+.65*sec+2.8*max(0.,bend-1.)+61.*max(0.,ball)+3.2*gap
