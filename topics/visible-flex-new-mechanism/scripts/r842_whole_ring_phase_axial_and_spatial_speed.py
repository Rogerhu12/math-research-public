"""All four nested displacements on the real ring; each output table defines one literal C2 surface."""
import numpy as np

import r750_rigid_annulus as hard
import r811_literal_periodic_displacement as tensor
import r842_returned_physical_meridian_and_parallel_material as source


def grid(build,original,ref):
    e=source.profile_mesh(original,ref)
    p=build.ring.length
    s=tensor.merge_labels(original['sigma'],np.linspace(0,p,385*ref))
    return dict(ell=e,sigma=s,half=p/2,hard_vertices=np.broadcast_to(((e==e[0])|(e==e[-1]))[:,None],(len(e),len(s))).copy())


def prefix(s,f):
    return np.r_[0.,np.cumsum(np.diff(s)*(f[:-1]+f[1:])/2)]


def integral_at(s,f,prefixes,v):
    idx=np.clip(np.searchsorted(s,v,side='right')-1,0,len(s)-2)
    d=v-s[idx];span=s[idx+1]-s[idx]
    return prefixes[idx]+d*(f[idx]+.5*d*(f[idx+1]-f[idx])/span)


def inverse_integral(s,speed,pref,z):
    if np.min(speed)<=0.:raise ArithmeticError('Nonpositive true polygonal speed field.')
    idx=np.clip(np.searchsorted(pref,z,side='right')-1,0,len(s)-2)
    d=(speed[idx+1]-speed[idx])/(s[idx+1]-s[idx]);rhs=z-pref[idx]
    discr=speed[idx]**2+2*d*rhs
    if np.any(discr<=0.):raise ArithmeticError('Unusable inverse arclength discriminant.')
    return np.clip(s[idx]+2*rhs/(speed[idx]+np.sqrt(discr)),s[idx],s[idx+1])


def per_row(ring,record,i,s,constant,phase):
    p=ring.length;K=source.K;O=ring.origin
    x0,Q0,th0,x,Q,th=(record[k][i] for k in ('x0','Q0','theta0','x','Q','theta'))
    D0=p+K*Q0;D=p+K*Q;C=constant['C']
    U0,U=np.sin(th0),np.sin(th);dx=np.cos(th)
    if dx<=.2:raise ArithmeticError('Axial full-material correction divided outside the inner fillet.')
    b=C*(Q0-Q)/(D0*D);bp=C*(U0/D0**2-U/D**2)
    def project(v):
        base,T0,N0,k0,K0=source.ring_geometry(ring,v);h0=1+Q0*k0
        z0=(v+Q0*K0)/D0
        z=z0+b
        inv,Y,T,N,A,err=source.material_inverse(ring,Q,z)
        yn=(Y-Q*N-O)/D
        W=O+D0*yn
        yu=(K*z-A)/D-K*np.sum(yn*T,axis=1)/D
        zu=U0*(K0-K*z0)/D0
        tang=K*U0*np.sum(yn*T,axis=1)+D0*(U*yu+zu+bp)
        return base,N0,h0,z0,W,h0*tang,err
    Y,N0,h,z0,W,J,err=project(s)
    J=J.copy();J[-1]=J[0]
    QJ=prefix(s,J);mean_error=QJ[-1]/p
    # Remove only the finite-rule residual, retain its full value in the receipt.
    deriv=-(J-mean_error)/dx
    prim=prefix(s,deriv);xi=prim.copy();xi[0]=xi[-1]=0.
    a=np.hypot(h,deriv);Dint=prefix(s,a)
    v=inverse_integral(s,a,Dint,z0*Dint[-1]);v[0]=0.;v[-1]=p
    _,_,_,_,VV,_,err2=project(v)
    xi_v=integral_at(s,deriv,prim,v)
    def spatial(a,z):return np.column_stack((np.broadcast_to(a,len(s)),z))
    Z=spatial(x0,Y-Q0*N0);raw=spatial(x,Y-Q*N0);planar=spatial(x,W)
    axial=spatial(x+xi,W)
    origin=np.r_[x,O]
    F=origin+(spatial(x+xi_v,VV)-origin)*D0/Dint[-1]
    q=hard.turn(phase)
    inc=np.stack([raw-Z,planar-raw,axial-planar,F-axial],axis=-1)
    inc=np.einsum('ab,nbj->naj',q,inc)
    seam=inc[-1]-inc[0];inc[-1]=inc[0]
    return dict(displacement=inc,J_original=J,actual_quadrature_mean=mean_error,raw_axial_period=prim[-1],
            original_angle_inverse_error=max(err,err2),spatial_arc_radius=Dint[-1],fixed_arc_radius=D0,
            axial_s=deriv,registered_material_label=v,seam_before_exact_identification=seam,
            minimum_parallel_speed=float(h.min()),local_meridian_angle=th,phase=phase,t=record['t'])


def fixed_source_grid(rings,ref):
    key=[rings.level,ref];kind='r842_closed_source_fillets_and_all_shoulder_material_knots'
    if rings.p.filename(kind,key).is_file():return rings.p.get(kind,key,None)
    original=rings.mat.rings.grid(ref)
    return rings.p.get(kind,key,lambda:grid(rings.build,original,ref))


def full_coefficients(rings,ph,ref,sign):
    key=[ph,rings.level,ref,sign];kind='r842_four_complete_literal_material_displacement_tensors'
    if rings.p.filename(kind,key).is_file():return rings.p.get(kind,key,None)
    g=fixed_source_grid(rings,ref);e=g['ell'];s=g['sigma'];order=24 if ref==1 else 36
    profile=rings.p.get('r842_actual_signed_returning_meridian_and_matched_end',key,
            lambda:source.real_profile(rings.build,e,source.PARAM*ph*sign,order))
    constant=rings.p.get('r842_original_whole_ring_tangent_primitive_and_phase_constant',[rings.level,ref],
                         lambda:source.constants(rings.build.ring,s,order))
    rows=[]
    for i,u in enumerate(e):
        k=key+[float(u).hex()]
        if abs(u-source.CENTRE)>=source.DISTS[1]+source.WIDTH[1] or ph==0.:
            rows.append(np.zeros((len(s),3,4)))
        else:
            v=rings.p.get('r842_complete_registered_spatial_ring_and_actual_integral_discrepancies',k,
                         lambda:per_row(rings.build.ring,profile,i,s,constant,ph))
            rows.append(v['displacement'])
    return rings.p.get(kind,key,lambda:tensor.table(g,np.stack(rows)))
