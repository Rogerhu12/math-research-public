"""Resolve fixed-material radial speed into the terms of the actual selected spatial registrations."""
from fractions import Fraction as Q
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_constant_amplitude_ninety_columns_and_true_orbit_trials import vectors
from r938_vectorized_registered_angular_core_gram_variations import first_inputs,projected,evaluate
from r938_single_cartesian_clock_both_complete_bridge_columns import true_material_time
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import PHI,NROOT,basis,compose,solve_angle
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN,L1
from r938_hard_end_cartesian_fields_with_one_positive_clock import physical_raw,gauge,limits
from r938_postregistered_cartesian_fields_on_both_complete_bridges import basis as added_basis


def observe(port,z,arm,x,phi,terms,details):
    t=true_material_time(port,arm,x)
    q,a,_=unpack(z)
    six=port.meridians(np.array([t]),np.array([phi]),a,port.split(q)[-1])['six'][:,0,0,:]
    qt=Q.from_float(float(t));m,D=port.world.law.law.bound(qt,qt)
    m=(m.lo+m.hi)/(2*DEN);D=(D.lo+D.hi)/(2*DEN)
    st=float(port.clock.at(variable(float(t),(1,0,0))).at(1,0))
    V=np.stack(list(terms.values()))*st/m
    T=six[1]/m;B=six[2]/D;diff=float(np.linalg.norm(V.sum(axis=0)-T))
    if not np.isfinite(diff):raise ArithmeticError('nonfinite radial decomposition')
    C=np.column_stack((T,B));gram=C.T@C
    return dict(arm=arm,arclength=x,material_time=t,material_phi=phi,term_names=list(terms),terms=V.tolist(),
                pairwise_dot_products=(V@V.T).tolist(),tangent=T.tolist(),angular=B.tolist(),
                radial_sum_discrepancy=diff,confirmed_for_physical_world=bool(diff<=3.e-5*max(1.,np.linalg.norm(T))),normalized_Gram=gram.tolist(),eigenvalues=np.linalg.eigvalsh(gram).tolist(),
                area=float(np.linalg.norm(np.cross(T,B))),six=six.tolist(),details=details)


def single(port,z,arm,x,phi):
    q,a,_=unpack(z);values=port.split(q)[-1];v=values[vectors(port)[arm]];d=np.zeros_like(v)
    s=variable(np.array([[x]]),(1,0,0));rho,lam,floor=gauge(port.world,arm,s,a,v,d,0.)
    raw,res=solve_angle(rho,np.array([phi]));y=variable(raw,(0,1,0));e=basis(raw,2*NROOT)
    marker=compose(rho,raw,e,Jet(raw),-1,2);density=compose(rho,raw,e,Jet(raw),0,2)
    def scalar(j,i=0):return float(np.asarray(j.at(i,0)).ravel()[0])
    ps=scalar(marker,1);py=scalar(density);l=scalar(lam);ls=scalar(lam,1)
    def traces(jets,i=0,j=0):return np.array([float(np.asarray(vv.at(i,j)).ravel()[0]) for vv in jets])
    Z=physical_raw(port.world,arm,s,y,a,v,d,0.);Z0=physical_raw(port.world,arm,s,Jet(0.),a,v,d,0.)
    terms=dict(anchor=(1-l)*traces(Z0,1),raw_radial=l*traces(Z,1),
               dilation=ls*(traces(Z)-traces(Z0)),angle_inverse=-l*(ps/py)*traces(Z,0,1),
               registered_cartesian=added_basis(np.array([x]),np.array([phi]),arm,1,0)[0,0]@port.c[arm])
    return observe(port,z,arm,x,phi,terms,dict(raw_y=float(raw[0,0]),density=py,P_s=ps,lambda_value=l,
                   lambda_s=ls,raw_Z_s=traces(Z,1).tolist(),raw_Z_theta=traces(Z,0,1).tolist(),
                   X_minus_anchor=(traces(Z)-traces(Z0)).tolist(),inverse_residual=res,clock_floor=floor))


def old_axis(port,z,x,y):
    q,a,_=unpack(z);pp,D,center,G,_,_=first_inputs(np.array([x]),port,port.split(q)[-1])
    rho,curve=projected(pp);yy=np.array([y]);marker=evaluate(rho,yy,-1);density=evaluate(rho,yy)
    C=evaluate(curve,yy,-1);U=evaluate(curve,yy)
    scalar=lambda v:float(np.asarray(v).ravel()[0])
    vec=lambda v:v[0,0,:,0]
    d=scalar(D[0]);ds=scalar(D[1]);p=scalar(marker[1]);py=scalar(density[0])
    terms=dict(center=vec(center[1]),radius=ds*(G[0][0]@vec(C[0])),
               frame=d*(G[1][0]@vec(C[0])),raw_curve=d*(G[0][0]@vec(C[1])),
               angular_inverse=-d*(p/py)*(G[0][0]@vec(U[0])))
    phi=(PHI+scalar(marker[0]))%(2*np.pi)
    return observe(port,z,0,x,phi,terms,dict(raw_y=y,P_s=p,density=py,D_s=ds))


def breakdown(port,z,oldport,zold,marks,stored):
    x=float(L1)-1/32;old=[];comparison=[]
    for y in (np.pi,2*np.pi*(15+.317)/31):
        before=old_axis(oldport,zold,x,y);old.append(before)
        comparison.append(single(port,z,0,x,before['material_phi']))
    now=[single(port,z,g['arm'],g['s'],g['phi']) for g in marks
         if limits(g['arm'])[0]<g['s']<limits(g['arm'])[1]]
    original=[]
    for stage,item in stored.items():
        if not item:continue
        candidates=[i for i,x0 in enumerate(item['bridge_arclengths']) if limits(i)[0]<x0<limits(i)[1]]
        if candidates:
            i=candidates[0];original.append(dict(stage=stage,data=single(port,z,i,item['bridge_arclengths'][i],
                                            item['unrotated_material_azimuth'])))
    return dict(old_retained_at_previous_worst_raw_labels=old,same_registered_labels_in_current_surface=comparison,
                current_grid_extrema=now,at_archived_complete_grid_extrema=original)
