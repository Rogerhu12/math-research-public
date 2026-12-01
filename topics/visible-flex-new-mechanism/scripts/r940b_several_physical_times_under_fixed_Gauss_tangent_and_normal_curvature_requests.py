"""The same real rotation at three physical times, fitted to the returned positions and normal curvatures."""
import numpy as np
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import curvature_pair
from r940b_simultaneous_cartesian_observations_at_several_true_times_on_one_measured_energy_orbit import solve_joint,solve_free_times
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def polar_jets(reference,body,metric,cap):
    T0=reference[1:3];H0=reference[3:];n0=np.cross(*T0);n0/=np.linalg.norm(n0)
    b0=(H0@n0)[[0,1,1,2]].reshape(2,2);Kg=np.linalg.det(b0)/np.linalg.det(metric)
    T=body[1:3];H=body[3:];n=np.cross(*T);n/=np.linalg.norm(n)
    G=np.linalg.cholesky(metric);L=np.linalg.inv(G)
    U,s,V=np.linalg.svd(L@T,full_matrices=False)
    target_T=G@(U@V);normal=np.cross(*target_T);normal/=np.linalg.norm(normal)
    second=(H@n)[[0,1,1,2]].reshape(2,2);eig,frame=np.linalg.eigh(L@second@L.T)
    if abs(Kg)>cap**2:
        raise ValueError('target intrinsic curvature exceeds this finite trial bound')
    principal=curvature_pair(eig[None,:],np.array([Kg]),cap)[0]
    bstar=G@((frame*principal[None,:])@frame.T)@G.T
    gamma=np.linalg.solve(metric,T0@H0.T).T
    target_H=gamma@target_T+bstar.ravel()[[0,1,3],None]*normal
    return np.vstack((target_T-T,target_H-H)),dict(intrinsic_K=Kg,
        source_tangent_singular=s,target_principal=principal,actual_principal_product=float(np.prod(principal)))


def flatten_scalar(v):
    return np.kron(np.asarray(v)[None,:],np.eye(3))


@measured('B11_actual_three_time_tangent_curvature_and_nonaffine_material_requests_on_the_same_coefficient_orbit')
def propose(m,rows,current,optical,controls,anchors,D,times):
    """rows reads the original Cartesian six; current.geometric(z) gives the full previous reduced correction."""
    if not 0<min(times)<=max(times)<=1:raise ValueError('positive actual physical times required')
    a=rows.atlas;lookup={int(label):j for j,label in enumerate(a.ids)}
    C=[];geometry=[];phases=[];physical_scales=[]
    for t in times:
        z=m.clock(t);_,_,c0=m.geometric(z);_,_,dc=current.geometric(z)
        C.append((c0+dc).ravel());geometry.append(rows.read(current,t));phases.append(z)
        physical_scales.append(current.scale(z))
    C=np.stack(C,axis=1);result=[];details=[]
    for ids,w,kind in anchors[:2]:
        w=np.asarray(w,float);w=w/np.sum(abs(w));idx=[lookup[int(i)] for i in ids]
        r=w@(a.Y[idx,0]-a.Y[idx[0],0])
        phi=np.vstack([np.asarray(a.B[0][j:j+1]@m.lift).ravel() for j in idx])
        wrow=w@(phi-phi[0])
        for sites,protect in controls:
            R=[];E=[];reports=[]
            def add(v,delta):
                R.extend(flatten_scalar(v));E.extend(np.stack(delta,axis=1)/np.asarray(physical_scales)[None,:])
            try:
                for site,components in sites:
                    j=lookup[int(site)];delta=[];site_notes=[]
                    for y in geometry:
                        g,record=polar_jets(a.Y[j],y[j],a.h[j],optical/(.1*D));delta.append(g);site_notes.append(record)
                    for h in components:
                        v=np.asarray(a.B[h][j:j+1]@m.lift).ravel()
                        add(v,[g[h-1] for g in delta])
                    reports.append((int(site),tuple(components),site_notes))
                for site,components in protect:
                    j=lookup[int(site)]
                    for h in components:
                        add(np.asarray(a.B[h][j:j+1]@m.lift).ravel(),[np.zeros(3) for _ in times])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                details.append(dict(reason=str(e),material=kind,sites=sites));continue
            base=[w@(y[idx,0]-y[idx[0],0]) for y in geometry]
            if np.linalg.norm(base[-1])<1.e-11:continue
            u=base[-1]/np.linalg.norm(base[-1])
            # Reach the material target at the last time. At other positive times request a graded signed response.
            nx=np.linalg.norm(r);ny=float(u@base[-1]);gap=max(0.,.31*D+nx-ny)
            if nx>=.31*D:
                contraction=max(0.,ny-(nx-.31*D))
                if contraction<gap:gap=-contraction
            add(wrow,[u*(z/phases[-1])*gap for z in phases])
            op,fit=solve_joint(C,np.array(R),np.array(E))
            record=dict(kind=kind,times=times,registered_sites=reports,protected=protect,initial_anchor_moment=r,
                        original_positive_time_moments=base,material_goal_gap=gap,actual_positive_time_scales=physical_scales,first_plateau=float(min(phases)),fit=fit)
            details.append(record)
            if op is not None:result.append(([op],[(0.,phases[0])],record))
            free,assessment=solve_free_times(C,np.array(R),np.array(E),phases)
            free_record=dict(record,fit=assessment,independent_positive_times=True)
            details.append(free_record)
            if free is not None:result.append((free,list(zip([0.,*phases[:-1]],phases,strict=True)),free_record))
    return result,details
