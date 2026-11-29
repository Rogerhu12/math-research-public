"""Physical full-angle rows, common material phase and both frame/whole-shell qualifications."""
import numpy as np
from r703_material_geometry_observer import cones,barrier
from r761_unrestricted_frame_and_solid import cap_fields,projected_geodesic_rows
from r773_finite_height_physical_rows import rigid_and_shell
from r792_same_material_full_observer import integral,make_phase
from r799_general_spatial_stiefel_ring import dot


def rows(g,physical,state,weight):
    E=g.E[:,None];six=physical['actual_six'];J=physical['actual_phi_psi']
    # RA and RB contain every finite angular coefficient including both zero modes.
    # Ordinary physical errors are separately recovered directly from the same six-jet.
    components=[physical['RA']/E,np.sqrt(2.)*physical['RB']/np.sqrt(E)]
    c,_=cones(six,g.theta)
    components += [.20*barrier((.13 if i<4 else .25)-v,.003) for i,v in enumerate(c)]
    w=np.sqrt(weight[:,None]*g.r[:,None]*np.sqrt(E)*J/g.N)
    return (w[...,None]*np.stack(components,axis=-1)).reshape(len(g.r),-1)


def partial(g,ix,x,weights,wder):
    h=g.subset(ix);o,s,_,_=h.physical(x)
    return rows(h,o,s,weights[ix]),-weights[ix]@o['true_rate']-wder[ix]@o['true_rate_r']


def whole_rows(g,x):
    a,b=integral(g.r);R,p=partial(g,np.arange(len(a)),x,a,b)
    return R,.1*(p+g.prior_scalar+x[0])


def active(g,j):
    d=g.D
    if j<4:return np.flatnonzero(np.any(g.w!=0,axis=0))
    i=(j-4)//6 if j<4+6*d.n else (j-4-6*d.n)//(4*(len(d.nu)-2))
    return np.flatnonzero(np.any(g.b[:,:,i]!=0,axis=0))


def observe(g,x,sectors,external=None):
    o,st,Q,C=g.physical(x,phase=external[0] if external is not None else None)
    phase=make_phase(g,o['true_rate'],o['true_rate_r']) if external is None else external
    tau=phase[1](g.r);spin=g.prior_scalar+x[0]+tau[0];six=o['actual_six'];center=C[0][0]
    cfg={'E':g.E,'center':center,'source_z_quadrature_error_bound':g.zerr}
    v=np.zeros(4);v[0]=g.theta;caps=sectors(g.theta,center);d=rigid_and_shell(g.r,g.phi,six,v,cfg,caps)
    _,lm=projected_geodesic_rows(g.length-g.zerr,center,16,16,1.,g.theta)
    rim=[]
    for i,ang,org,tw in ((0,g.theta,center,g.prior_scalar+x[0]),(-1,0.,np.zeros(3),0.)):
        phi=st['Phi'][0][i]+tw;er,et,_=cap_fields(phi,ang);r=g.r[i]
        target=(org+r*er,er,et,np.zeros_like(er),et/r,-er/r)
        rim.append([float(np.max(np.linalg.norm(a[i]-b,axis=-1))) for a,b in zip(six,target)])
    W=o['actual_phi_psi'];rad=integral(g.r)[0];res=rows(g,o,st,rad);F,Fr,Ft=six[:3]
    e=g.E[:,None];a=dot(Fr,Fr)/e-1;b=dot(Fr,Ft)/np.sqrt(e);c=dot(Ft,Ft)-1
    eta=abs((a+c)/2)+np.sqrt(((a-c)/2)**2+b*b)
    peak=np.unravel_index(eta.argmax(),eta.shape)
    d.update(actual_primary_cap_twist=float(spin),actual_rim_six=rim,true_center=center.tolist(),theta=g.theta,
        full_material_peak=[float(g.r[peak[0]]),float(st['Phi'][0][peak]-tau[peak[0]])],
        registered_entire_deep_physical_pass=all(c.get('full_deep_physical_pass',False) for c in caps),
        true_pose_length_margin_estimate=float(lm-g.zerr),angular_norm_bound_max=float(abs(c).max()),
        material_three_gram_peaks=[float(abs(v).max()) for v in (a,b,c)],
        phase_consistency=[float(abs(o['true_rate']-o['optimal_rate']).max()),float(abs(o['true_rate_r']-o['optimal_rate_r']).max())],
        actual_primitive_jet_differences=o['physical_primitive_jet_differences'],
        literal_gram_identities=[float(abs(o[n]).max()) for n in ('radial_metric_identity_check','mixed_identity_check')],
        circle_J_lower_sampled_r=float(st['estimated_minimum_J'].min()),reference_minor_sampled_r=float(g.chart.min()),
        norm_and_closure_residuals=st['literal_frame_jet_residuals']+[float(abs(v-float(i==0)).max()) for i,v in enumerate(st['means_J'])]+
           [float(abs(v).max()) for v in st['means_V']],degrees=[g.D.k,len(g.D.nu)-1,2*(len(g.D.nu)-1)],radius_count=len(g.r),angle_count=g.N,
        rms_plus_shape=float(np.sqrt(np.sum(res*res)+(.1*spin)**2)),continuous_interior_bound=False)
    return d,phase,dict(all_RA=o['all_RA'],all_RB=o['all_RB'],material_labels=st['Phi'][0]-tau[:,None],tau=tau,
          six=np.stack(six),Q=np.array(Q),C=np.array(C),physical_J=W,all_rate=o['true_rate'],all_rate_r=o['true_rate_r'])
