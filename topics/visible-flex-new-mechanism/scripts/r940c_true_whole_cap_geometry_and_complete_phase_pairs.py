"""Full-cap sampling, true all-angle ordered ball pairs and initial support for the independent C shell."""
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import cloud
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import between,within,axis_projection
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import UPPER,target
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('C_true_complete_grip_free_53_annulus_and_both_orders_of_all_angle_point_balls')
def observe(surface,rows,angle=47):
    X,N,cap,cn,kmax=cloud(surface,angle)
    t,p=np.meshgrid(np.unique(np.r_[np.linspace(1.13,UPPER,17),1.14,1.59,1.625]),2*np.pi*np.arange(2*angle+1)/(2*angle+1),indexing='ij')
    branches=[('upper-flat',t.ravel(),p.ravel(),1.)]
    for k,a,b in dict.fromkeys(tuple(r['curvature_site']) for r in rows):
        branches.append((k,np.array([a]),np.array([b]),-1. if k in ('upper','lower-flat') else 1.))
    for k,t,p,sign in branches:
        y=surface.six(k,t,p);n,kk=real_principal(y)
        X=np.vstack((X,y[:,0]));N=np.vstack((N,sign*n));kmax=max(kmax,float(np.max(abs(kk))))
    whole=np.vstack((X,cap));D=float(np.max(pdist(whole[ConvexHull(whole).vertices])));tau=.1*D
    T=cKDTree(X);C=cKDTree(cap);t2=cKDTree(axis_projection(X));c2=cKDTree(axis_projection(cap))
    pairs=[]
    for sign in (-1,1):
        for kind,row in (('moving-moving',within(X,T,N,sign*tau)),('held-held',within(cap,C,cn,sign*tau)),
                ('moving-to-held',between(axis_projection(X+sign*tau*N),c2,True)),
                ('held-to-moving',between(axis_projection(cap+sign*tau*cn),t2,True))):
            pairs.append(dict(kind=kind,sign=sign,defect=tau*tau-row['distance2'],**row))
    rot=np.array([-1.,-1.,1.]);opp=np.vstack((X*rot,cap));normal=np.vstack((N*rot,cn))
    # Finite supporting slopes retain the actual zeros of their prior selection; choose
    # the strongest raw certificate from this family's full starting and opposite shell.
    candidates=[]
    for tilt in (-.16,-.36,-5/12,-.62,-.85):
        for ang in (0.,.08,-.08):
            e=np.array([np.cos(ang),np.sin(ang),tilt]);e/=np.linalg.norm(e)
            a=int(np.argmax(whole@e));b=int(np.argmax(opp@e));h=float((whole[a]-opp[b])@e)
            inclear=float(np.min(np.linalg.norm(whole[a]-opp+tau*normal,axis=1))-.4*D)
            candidates.append((h,inclear,e,a,b))
    held,inclear,axis,i,j=max(candidates,key=lambda v:v[0])
    maxdef=max(z['defect'] for z in pairs)
    ratio=tau*max(kmax,.82,max(r['max_principal'] for r in rows))
    return dict(D0=D,tau=tau,curvature_ratio=ratio,ball_defect=maxdef,all_phase_finite_pairs=pairs,
                held=held,held_fraction=held/D,held_axis=axis,witness=whole[i],other_support=opp[j],
                partner_margin=inclear,grip=2.26,grip_pass=2.26>=.2*D,
                finite_pass=bool(ratio<1 and maxdef<=3e-8 and held>.3*D and inclear>=0 and 2.26>=.2*D),
                continuous_reach_verified=False,continuous_held_verified=False)
