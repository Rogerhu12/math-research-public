"""Physical work and independent reads of one registered continuous material representative."""
from copy import copy
import numpy as np
from scipy.interpolate import BPoly
from r703_material_geometry_observer import cones,barrier
from r773_finite_height_physical_rows import rigid_and_shell
from r761_unrestricted_frame_and_solid import cap_fields,projected_geodesic_rows
from r785_saved_bridge_rows import RHO,B,LEFT
from r792_registered_closed_curve_jets import register,gauge,physical,dot,complete_velocity_observations


def subgrid(g,ix):
    h=copy(g);h.r=g.r[ix];h.E=g.E[ix];h.Ep=g.Ep[ix];h.seed=g.seed[:,ix];h.b=g.b[:,ix,:];h.w=g.w[:,ix];return h


def integral(r):
    h=np.diff(r)
    return (np.r_[h,0.]+np.r_[0.,h])/2,(np.r_[h*h,0.]-np.r_[0.,h*h])/12


def state(g,x,theta,external=None):
    gamma,pose=g.inputs(x,theta);st=register(g.r,gamma,g.D.columns,g.order)
    ref,refd=gauge(st,pose)
    quiet=(g.r<=float(RHO[-1]*(B+LEFT)))|(g.r>=float(B-LEFT))
    ref[quiet]=0.;refd[quiet]=0.
    k,dk=(ref,refd) if external is None else (external(g.r),external(g.r,nu=1))
    return st,pose,k,dk,ref,refd,physical(st,pose,k,dk)


def compact_rows(g,st,six,theta,radw):
    ix=np.arange(0,g.N,max(1,g.N//(4*g.D.columns+1)));sh=[a[:,ix] for a in six]
    E=g.E[:,None];Fr,Ft=sh[1:3]
    rr=[dot(Fr,Fr)/E-1,np.sqrt(2.)*dot(Fr,Ft)/np.sqrt(E),dot(Ft,Ft)-1]
    vals,_=cones(sh,theta);rr+=[.20*barrier((.13 if i<4 else .25)-v,.003) for i,v in enumerate(vals)]
    w=np.sqrt(radw[:,None]*g.r[:,None]*np.sqrt(E)*st['J'][:,ix]/len(ix))
    return (np.stack(rr,axis=-1)*w[...,None]).reshape(len(g.r),-1)


def make_phase(g,k,dk):
    p=BPoly.from_derivatives(g.r,np.stack((k,dk),axis=1));a=p.antiderivative()
    return p,lambda r:a(r)-a(g.r[-1])


def full(g,x,theta,sector_fun,external=None,velocity_data=False):
    st,pose,k,dk,rf,rfd,six=state(g,x,theta,external[0] if external is not None else None)
    phase=make_phase(g,k,dk) if external is None else external
    tau=phase[1](g.r);Q,_,_,t,_,_=pose;spin=x[0]+tau[0];C=t[0];rims=[]
    for i,ang,cen in ((0,theta,C),(-1,0.,np.zeros(3))):
        er,et,_=cap_fields(st['phase'][i].real+(x[0] if i==0 else 0.),ang);r=g.r[i]
        target=[cen+r*er,er,et,np.zeros_like(er),et/r,-er/r]
        rims.append([float(np.max(abs(a[i]-b))) for a,b in zip(six,target)])
    ctx={'center':C,'E':g.E,'source_z_quadrature_error_bound':g.zerr}
    v=np.zeros(4);v[0]=theta;sectors=sector_fun(theta,C)
    obs=rigid_and_shell(g.r,g.phi,six,v,ctx,sectors)
    Fr,Ft=six[1:3];gram=[dot(Fr,Fr)/g.E[:,None]-1,dot(Fr,Ft)/np.sqrt(g.E[:,None]),dot(Ft,Ft)-1]
    eig=abs((gram[0]+gram[2])/2)+np.sqrt(((gram[0]-gram[2])/2)**2+gram[1]**2);j=np.unravel_index(np.argmax(eig),eig.shape)
    material=st['phase']-tau[:,None];weights=integral(g.r)[0];res=compact_rows(g,st,six,theta,weights)
    z=g.theta0;rot0=np.array([[np.cos(z),0,np.sin(z)],[0,1,0],[-np.sin(z),0,np.cos(z)]])
    zz=tau[0];spinrot=np.array([[np.cos(zz),-np.sin(zz),0],[np.sin(zz),np.cos(zz),0],[0,0,1]])
    _,length_margin=projected_geodesic_rows(g.length-g.zerr,C,16,16,1.,theta)
    obs.update(registered_entire_deep_physical_pass=all(v.get('full_deep_physical_pass',False) for v in sectors),
      target_radial_length=g.length,true_pose_length_margin_estimate=float(length_margin-g.zerr),
      gram_components=[float(np.max(abs(v))) for v in gram],actual_material_peak_location=[float(g.r[j[0]]),float(material[j])],
      actual_primary_cap_twist=float(spin),actual_rim_six=rims,target_sine=float(np.sin(theta)),true_center=C.tolist(),
      radius_count=len(g.r),angle_count=g.N,actual_cap_R_in=(Q[0]@rot0@spinrot).tolist(),true_phase_holonomy=float(tau[0]),
      radial_gauge_difference=[float(np.max(abs(k-rf))),float(np.max(abs(dk-rfd)))],
      angular_norm_bound_max=float(np.max(st['computed_angular_metric_bound'])),speed_Fourier_norm_max=float(np.max(st['speed_l1'])),
      speed_spectral_leak=float(st['speed_leak']),J_means=[st['literal_J_mean_error'],*st['actual_period_error']],
      actual_finite_unweighted_angular_error=float(np.max(abs(st['literal_angular_metric']))),
      true_full_jets_continuous_certificate=None,rms_plus_shape=float(np.sqrt(np.sum(res*res)+(.1*spin)**2)))
    spectra=complete_velocity_observations(st,np.array([.1,.1,.1,1.,1.,1.,1.])) if velocity_data else None
    return obs,phase,spectra


def derivative_part(g,ids,x,theta,weights,dweights):
    h=subgrid(g,ids);st,pose,k,dk,ref,refd,six=state(h,x,theta)
    return compact_rows(h,st,six,theta,weights[ids]),-(weights[ids]@k+dweights[ids]@dk)


def constrained_rows(g,x,theta):
    w,v=integral(g.r);a,p=derivative_part(g,np.arange(len(w)),x,theta,w,v)
    return a,.1*(p+x[0])


def active_radii(g,j):
    n=g.D.n
    if j<4:return np.flatnonzero(np.any(g.w!=0,axis=0))
    i=(j-4)//6 if j<4+6*n else (j-4-6*n)//(3*(2*g.D.k+1))
    return np.flatnonzero(np.any(g.b[:,:,i]!=0,axis=0))
