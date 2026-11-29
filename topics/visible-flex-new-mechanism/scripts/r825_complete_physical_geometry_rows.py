"""Actual two-band observation and continuous two-cap costs for every R825 homotopy state."""
import hashlib
import json
import numpy as np
from r703_material_geometry_observer import cones,barrier
from r761_unrestricted_frame_and_solid import projected_geodesic_rows
from r773_finite_height_physical_rows import rigid_and_shell
from r809_same_surface_full_position_observer import rigid,quadrature
from r819_true_induced_metric_and_world_curl import coefficients
from r825_native_cartesian_caps_and_full_tail import whole_cap,homotopy_bounds,upper,maximum
from r825_paid_cap_and_material_carrier import weights,token
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans
from r772_paid_true_ray import into_interval,RATIOS


def cap_record(base,info,level,depth,delta,amps,book):
    absolute=base.base_amp+amps;C=base.C+delta
    def evaluate(k,s):
        maj=base.native.bound[str(s)]['accepted']['original_cell_majorants']
        # One immediately adjacent true cell covers any IEEE/exact endpoint offset.
        inner=book.once('r825_actual_bound_'+str(s)+'_'+str(depth)+'_'+token(absolute[k]),
                  lambda:whole_cap(s,max(0,depth-1),weights(absolute[k]),maj))
        if level==1.:
            h=dict(available=True,relative_design_metric_upper=inner['true_all_angular_metric_upper'],
                   true_curvature_upper=inner['true_principal_curvature_upper'],normal_drift_upper=inner['normal_drift_upper'],
                   complete_six_deviation=inner['all_six_deviation'])
        else:
            si=info['true_original_sectors'][s]
            old=[si[n] for n in ('deep','cap_splice','whole_true_ray_collar')]
            if not all(r['available'] for r in old):
                return dict(available=False,side=s,reason='Whole actual R799/R809 cap enclosure unavailable.')
            errors=[maximum(*(r['deviation'][i] for r in old)) for i in range(6)]
            eta=maximum(*(r['eta'] for r in old))
            h=homotopy_bounds(s,level,eta,errors,inner)
        if not h['available']:return {**h,'side':s}
        rho=into_interval(RATIOS[s]);width=L0/(2**max(0,depth-1))
        rad=rho*(B+width) if s==-1 else B
        origin=[I(float(q)) for q in (C if s==-1 else np.zeros(3))]
        off=monotone_trans(origin[0]**2+origin[1]**2,'sqrt')
        tilt=I(abs(float(info['theta']))) if s==-1 else ZERO
        kt=upper(h['true_curvature_upper'])
        pos=upper(h['complete_six_deviation'][0]);w=upper(inner['W_upper'])
        dz=2*rho*width**4+pos
        R=off+rad+dz;low=origin[2]-tilt*rad-dz;high=origin[2]+tilt*rad+dz
        normal=ONE-I(abs(float(info['theta'])))-w-upper(h['normal_drift_upper'])
        lam=I('.845')/I('.29');cylinder=I('.285')-I('.00001')-R-I('.06')
        wall=I('.285')+I('.02')+I('.04')*lam-(R+lam*(-low-I('.045'))+I('.06')*monotone_trans(ONE+lam**2,'sqrt'))
        return dict(available=True,side=s,depth=depth,body_frame_spin=float((1-level)*base.spin if s==-1 else 0.),
               max_radius_upper=str(R.hi),minimum_z_lower=str(low.lo),maximum_z_upper=str(high.hi),
               normalized_metric_operator_upper=h['relative_design_metric_upper'],principal_curvature_upper=str(kt.hi),
               full_deep_physical_pass=bool((3*kt).hi<100 and min(normal.lo,cylinder.lo,wall.lo)>0),
               both_plane_normal_lower=str(normal.lo),actual_cylinder_tube_margin_lower=str(cylinder.lo),
               actual_slant_wall_tube_margin_lower=str(wall.lo),true_six_deviation=h['complete_six_deviation'],
               whole_target_metric_bound=inner['true_all_angular_metric_upper'],positive_curve_box=inner['physical_distance'])
    return [book.once('r825_actual_cap_pose_'+str(s)+'_'+str(depth)+'_'+float(level).hex()+'_'+token(absolute[k],C if k==0 else []),
                      lambda k=k,s=s:evaluate(k,s)) for k,s in enumerate((-1,1))]


def normalized(six,design):
    u,v,l=np.moveaxis(coefficients(design)[0],-1,0)
    T=six[2]/l[...,None];P=(six[1]-v[...,None]*T)/u[...,None]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    a,b,c=dot(P,P)-1.,dot(P,T),dot(T,T)-1.
    return a,b,c,abs((a+c)/2)+np.sqrt(((a-c)/2)**2+b*b)


class Reader:
    def __init__(self,book,info,cfg,depth):
        self.b,self.info,self.cfg,self.depth=book,info,cfg,depth

    def read(self,surface,r,phi,full,caps=None):
        state=surface.read(r,phi);six=state['unscaled'];rad=r[:,None,None]
        measured=(six[0],six[1],six[2]/rad,six[3],six[4]/rad,six[5]/rad**2)
        theta=self.info['theta'];level=surface.level;C=surface.base.C+surface.center_delta
        spin=(1-level)*surface.base.spin
        angle,ten=cones(measured,theta)
        a,b,c,eta=normalized(six,state['design'])
        wt=np.sqrt(quadrature(r)[:,None]*r[:,None]*np.sqrt(state['E'][:,None]))
        wt/=np.sqrt(np.sum(wt**2)*len(phi))
        rr=r;mass=np.sqrt(quadrature(rr)*rr);mass/=np.linalg.norm(mass)*np.sqrt(len(phi));curl=surface.true_curl(r,phi)
        rows=[(wt*f).ravel() for f in (a,np.sqrt(2.)*b,c)]
        rows.extend((self.cfg['shape_weight']*wt*barrier((.13 if i<4 else .23)-z,.003)).ravel() for i,z in enumerate(angle))
        rows.extend(((self.cfg['curl_weight']*mass[:,None,None]*curl).ravel(),
                     (self.cfg['displacement_weight']*state['actual_jump']/np.sqrt(len(phi))).ravel(),
                     np.array([(surface.gamma-1)*self.cfg['development_weight']])))
        y=np.concatenate(rows)
        if not np.isfinite(y).all():raise FloatingPointError('Nonfinite actual full physical residual.')
        if caps is None:raise ValueError('Real whole-cap records are required on the physical pair.')
        ri,ro=self.info['material']['r'][[0,-1]]
        poses=(rigid(ri,phi,theta,C,spin),rigid(ro,phi,0.,np.zeros(3),0.))
        closed=tuple(np.concatenate((i[None],v,o[None])) for i,v,o in zip(*[poses[0],measured,poses[1]],strict=True))
        g=rigid_and_shell(np.r_[ri,r,ro],phi,closed,[theta],dict(E=np.r_[1.,state['E'],1.],center=C,
              source_z_quadrature_error_bound=self.info['zerr']),caps)
        _,length=projected_geodesic_rows(self.info['physical_length']-self.info['zerr'],C,16,16,1.,theta)
        g['rotational_ordinary_eta_including_current_design_cap_bound']=g['eta']
        if not all(p['available'] for p in caps):all_eta=None
        else:all_eta=max(float(eta.max()),*[float(p['normalized_metric_operator_upper']) for p in caps])
        # The fixed g* radial-geodesic necessary bound applies at λ=1. It is reported as such at every design station.
        edges=surface.r[[0,-1]];sewn=surface.read(edges,phi)['unscaled']
        boundary=surface.base.independent_cap_trace(edges,phi,surface.center_delta,surface.weights,level)
        gap=np.max(np.linalg.norm(sewn-boundary,axis=-1),axis=2).T
        i,j=np.unravel_index(eta.argmax(),eta.shape)
        g.update(eta=all_eta,ordinary_design_eta=float(eta[i,j]),ordinary_design_eta_label=[float(r[i]),float(phi[j])],
             ordinary_all_three_relative_peaks=[float(abs(v).max()) for v in (a,b,c)],
             true_cap_normalized_metric_upper=[dict(side=p['side'],bound=p.get('normalized_metric_operator_upper')) for p in caps],
             registered_entire_deep_physical_pass=all(p.get('full_deep_physical_pass',False) for p in caps),
             true_pose_length_margin_estimate=float(length-self.info['zerr']),radial_geodesic_is_target_row=(level==1.),
             actual_rim_six=gap.tolist(),actual_primary_cap_twist=float(spin),center=C.tolist(),theta=theta,
             angular_norm_bound_max=float(abs(c).max()),signed_displacement_peaks=abs(state['actual_jump']).max(axis=0).tolist(),
             curl_peak=float(np.max(np.linalg.norm(curl,axis=-1))),development_weight_coordinate=float(surface.gamma),
             positive_mass_primitive_roundoff=float(abs(state['positive_mass_vs_literal_primitive']).max()),
             material_inverse_peak=float(abs(state['inverse_r_difference']).max()),
             rms_plus_shape=float(np.linalg.norm(y)),complete_ordinary_continuous_enclosure=None)
        if g.get('depth_pass') and all(p['available'] for p in caps):
            margin=[g['both_true_outer_cap_support_margin_estimate'],g['macro_margin'],1.-g['diameter'],
                    g['full_material_hold_diameter_lower']-.2*g['diameter']]
            for cap in caps:
                margin.extend([float(cap['both_plane_normal_lower']),float(cap['actual_cylinder_tube_margin_lower']),
                    float(cap['actual_slant_wall_tube_margin_lower']),1.-.03*float(cap['principal_curvature_upper'])])
            capsizes=[float(cap['normalized_metric_operator_upper']) for cap in caps]
        else:raise FloatingPointError('Whole actual positive caps or physical envelope unavailable.')
        y=np.r_[y,self.cfg['world_weight']*barrier(-np.asarray(margin),.0002),
                self.cfg['world_weight']*np.asarray(capsizes)]
        g['rms_plus_shape']=float(np.linalg.norm(y))
        return y,g if full else None


def qualified(obs,tol,cfg):
    from decimal import Decimal
    from r792_actual_full_shape_solve_20261128 import hard
    if not obs['regular']:return False
    limit=Decimal(str(tol))
    for o in (obs['work'],obs['independent']):
        if o['eta'] is None or not hard(o,cfg) or not o['radial_geodesic_is_target_row']:return False
        rows=o['true_cap_normalized_metric_upper']
        if [p['side'] for p in rows]!=[-1,1]:return False
        for row in rows:
            if row['bound'] is None:return False
            v=Decimal(str(row['bound']))
            if not v.is_finite() or not 0<=v<=limit:return False
        if max(o['eta'],o['angular_norm_bound_max'],o['curl_peak'],*o['signed_displacement_peaks'],
               abs(o['development_weight_coordinate']-1))>tol:return False
    return True
