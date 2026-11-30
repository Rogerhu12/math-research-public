"""Direct material motion and signed curvature/rolling comparisons on the free-disk phase family."""
import numpy as np
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import (
    labels,immutable_cap,rotation,registration,diameter)
from r940c_actual_spherical_twists_global_physical_frames_and_full_material_registration import (
    physical_cloud,joint_geometry,distinct_oriented_points,real_principal,axis_projection,within,between)
from r940c_material_disk_maps_and_smooth_local_spatial_normal_shifts import disk_jet
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured
from scipy.spatial import cKDTree


def layout(w,count,rings):
    data=labels(count,rings,C=True);rows=[w.six(k,t,p) for k,t,p in data]
    cap=immutable_cap(count);vs=np.vstack([z[:,0] for z in rows]+[cap])
    N=[];km=.82
    for (k,t,p),raw in zip(data,rows,strict=True):
        y=raw.copy();ids=t==0 if k=='lower-flat' else np.zeros(len(t),bool)
        if np.any(ids):
            # Polar t=0 has a regular Cartesian chart; read two transverse first derivatives and three Hessian entries.
            h=w.six(k,t[ids],p[ids]+np.pi/2);j=w.six(k,t[ids],p[ids]+np.pi/4)
            y[ids,2]=h[:,1];y[ids,5]=h[:,3];y[ids,4]=j[:,3]-(h[:,3]+y[ids,3])/2
        n,v=real_principal(y);km=max(km,float(np.max(abs(v))))
        N.append((-1 if k in ('upper','lower-flat') else 1)*n)
    nr=np.vstack(N);n=len(nr)
    from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import upper_static
    nc=upper_static(cap[:,0],cap[:,1])[1]
    return data,rows,vs,(vs[:n],nr,cap,nc,km)


def selected_turns(X,split,count,phases,rounds):
    if count%phases:raise ValueError('phase samples must hit the original angular labels')
    cap=X[split:];a=X[:split].reshape(-1,count,3);summ=[];best=None
    for i in range(1,phases):
        shift=count*i//phases;R=rotation(2*np.pi*i/phases)
        Y=np.vstack((np.roll(a,-shift,axis=1).reshape(-1,3)@R.T,cap))
        z=registration(X,Y,rounds)
        z['phase_turn']=[i,phases];summ.append([i,z['lower'],z['finite_upper']])
        if best is None or z['lower']>best['lower']:best=z
    return best,summ


@measured('C_material_alignment_both_E3_components_and_whole_sampled_rolling_only_at_its_own_diameter')
def evaluate(w,metric_rows,angle=121,previous=None,dense=False):
    count=96 if dense else 48;rings=21 if dense else 12;phases=16 if dense else 8
    mats,six,X,extra=layout(w,count,rings)
    cloud=[physical_cloud(w,metric_rows,angle),extra]
    if previous is not None:cloud.append(physical_cloud(previous[0],previous[1],angle))
    geo=joint_geometry(cloud)
    best,history=selected_turns(X,len(extra[0]),count,phases,36 if dense else 20)
    ratio=best['lower']/geo['D0']
    geo.update(material_alignment=best,material_phase_bounds=history,material_sample_count=len(X),material_angle_count=count,
               material_rings_parameter=rings,material_ratio=ratio,material_phase_count=phases,
               sampled_curvature_and_rolling_pass=bool(geo['curvature_ratio']<1. and geo['ball_defect']<=3.e-8),
               finite_material_lower_and_geometry_pass=bool(ratio>=.3 and geo['curvature_ratio']<1. and geo['ball_defect']<=3.e-8),
               exact_material_displacement_verified=False,strict_euclidean_image_noncongruence_verified=False)
    # This legacy field is historical and included the former held-distance gate.
    geo['former_held_geometry_flags']=geo.pop('finite_pass')
    geo['finite_pass']=geo['finite_material_lower_and_geometry_pass']
    return geo


def objective(eta,g):
    return 1.25*eta+max(0.,g['curvature_ratio']-.993)+1.35*max(0.,.303-g['material_ratio'])


def advances(old_eta,old,eta,g):
    if not np.isfinite([eta,g['curvature_ratio'],g['ball_defect'],g['material_ratio']]).all():return False
    if g['ball_defect']>max(3.e-8,old['ball_defect']+1.e-9):return False
    if g['curvature_ratio']>max(1.,old['curvature_ratio']+.00025):return False
    if old['material_ratio']>=.3 and g['material_ratio']<.3:return False
    if eta>old_eta+.002:return False
    return objective(eta,g)<objective(old_eta,old)-1.e-5


_SAVED=[]


def scattering(w,geo):
    for old_w,old_geo,result in _SAVED:
        if old_w is w and old_geo is geo:return result
    count=geo['material_angle_count'];rings=geo['material_rings_parameter']
    data=labels(count,rings,C=True);Y=[w.six(k,t,p) for k,t,p in data];cap=immutable_cap(count)
    X=np.vstack([y[:,0] for y in Y]+[cap]);n=len(X)-len(cap)
    i,m=geo['material_alignment']['phase_turn'];j=count*i//m;R=rotation(2*np.pi*i/m)
    ix=np.arange(n).reshape(-1,count);ix=np.r_[np.roll(ix,-j,axis=1).ravel(),np.arange(n,len(X))]
    V=np.vstack((X[ix[:n]]@R.T,cap));D=geo['D0'];_,pair=diameter(X);a,b=pair
    direction=(X[a]-X[b])/np.linalg.norm(X[a]-X[b])
    rows=[]
    for z in geo['material_alignment']['components']:
        ids=z['indices'];weights=z['weights']
        from r940_material_labeled_rigid_alignment_for_closed_shell_positions import pose
        cost,p,shift,_,_,_,_=pose(X[ids],V[ids],weights,int(z['parity']))
        dif=V[ids]-X[ids]@p.T-shift;norm=np.sqrt(max(0.,cost))
        adj=np.zeros_like(X)
        if norm>1.e-10:
            wres=dif*(z['weights']/norm)[:,None]
            np.add.at(adj,ids,-wres@p)
            move=ix[ids]<n
            np.add.at(adj,ix[ids[move]],wres[move]@R)
            np.add.at(adj,ix[ids[~move]],wres[~move])
        # The active lower-bound numerator is differentiated at both poses. The row uses
        # the material-label cloud's diameter chord; reevaluation uses the entire geometric cloud.
        adj/=D
        adj[a]-=norm*direction/D**2;adj[b]+=norm*direction/D**2
        rows.append((adj[:n],min(0.,norm/D-.305),int(z['parity'])))
    result=(data,Y,rows)
    _SAVED.append((w,geo,result));del _SAVED[:-3]
    return result


@measured('C_same_label_amplitude_variations_in_true_spatial_and_both_material_directions')
def schur_rows(w,mer,atoms,geo):
    data,world,rows=scattering(w,geo);nq=atoms.n;nt=2*len(atoms.map_indices)
    N=np.zeros((2,nq));U=np.zeros((2,nt));d=np.array([z[1] for z in rows]);a0=0
    for (k,t,p),Y in zip(data,world,strict=True):
        x,dx,_=mer.chart(k,t);Z=disk_jet(x,p);s=np.array([r[0][a0:a0+len(x)] for r in rows]);a0+=len(x)
        er=np.column_stack((np.cos(p),np.sin(p)));ep=np.column_stack((-er[:,1],er[:,0]))
        for j in range(nq):
            ids,g=atoms.one(Z,j)
            if len(ids):N[:,j]+=np.einsum('rnd,d,n->r',s[:,ids],atoms.normal[j],g[:,0])
        for l,j in enumerate(atoms.map_indices):
            ids,g=atoms.one(Z,j)
            if not len(ids):continue
            for v in range(2):
                dY=Y[ids,1]*(er[ids,v]/dx[ids])[:,None]+Y[ids,2]*(ep[ids,v]/x[ids])[:,None]
                U[:,2*l+v]+=atoms.scale[j]*np.einsum('rnd,nd,n->r',s[:,ids],dY,g[:,0])
    return N,U,d


@measured('C_true_same_label_motion_cartesian_spline_rows_including_both_poses')
def spline_rows(w,geo,level):
    from r940c_polynomial_planar_collar_and_complete_material_disk_coordinates import disk_coordinate
    from r940c_sparse_Cartesian_position_coefficients_on_the_free_disk_and_their_complete_physical_rows import columns
    from scipy import sparse
    data,_,records=scattering(w,geo);coords=[]
    for k,t,p in data:
        x=disk_coordinate(k,t)[0];coords.append(x[:,None]*np.column_stack((np.cos(p),np.sin(p))))
    C=columns(np.vstack(coords),level)[0]
    block=sparse.vstack([sparse.hstack([sparse.csr_matrix(a[:,v][None,:])@C for v in range(3)]) for a,_,_ in records])
    return block,np.array([rhs for _,rhs,_ in records])
