"""One scalar Dirichlet field on both true grids, its cap sewing, and its physical rows."""
import json

import numpy as np

from r703_material_geometry_observer import cones,barrier
from r734_true_dyadic_tail import I,ONE,monotone_trans
from r761_unrestricted_frame_and_solid import projected_geodesic_rows
from r773_finite_height_physical_rows import rigid_and_shell
from r785_actual_nonlinear_cap_continuation_20261128 import pack
from r785_actual_matched_pose_search import finite_json
from r809_same_surface_full_position_observer import quadrature,rigid
from r825_paid_cap_and_material_carrier import center,weights,rotation,anchored
from r825_native_cartesian_caps_and_full_tail import cap_jets
from r836_actual_design_curvature_and_material_harmonic_rows import actual_rows,design
from r844_scalar_capacity_and_single_material_angle import CapacityBasis,MaterialAngle,marked_flux
from scipy.interpolate import PPoly
from types import SimpleNamespace
from r847_marked_physical_source_and_radial_design import radial_metric,protected_knots
from r847_nonconstant_dirichlet_and_matched_cap_world_field import Dirichlet,MaterialPosition


def translate_caps(caps,center0,new_center):
    # Interval difference uses actual binary endpoints even when a rounded floating delta is 0.
    shift=[I(float(v))-I(float(p)) for v,p in zip(new_center,center0,strict=True)]
    horizontal=monotone_trans(shift[0]**2+shift[1]**2,'sqrt')
    slope=I('.845')/I('.29')
    cap=dict(caps[0])
    rad=I(cap['max_radius_upper'])+horizontal
    low=I(cap['minimum_z_lower'])+shift[2]
    high=I(cap['maximum_z_upper'])+shift[2]
    cylinder=I(cap['actual_cylinder_tube_margin_lower'])-horizontal
    wall=I(cap['actual_slant_wall_tube_margin_lower'])-horizontal+slope*shift[2]
    cap.update(max_radius_upper=str(rad.hi),minimum_z_lower=str(low.lo),maximum_z_upper=str(high.hi),
               actual_cylinder_tube_margin_lower=str(cylinder.lo),actual_slant_wall_tube_margin_lower=str(wall.lo),
               full_deep_physical_pass=bool(cap['full_deep_physical_pass'] and cylinder.lo>0 and wall.lo>0))
    return [cap,dict(caps[1])]


def read_cap(r,phi,record,amp,angle,C):
    W,Wp,Z=[center(record[k]) for k in ('slope','slope_prime','z')]
    modes={j:list(map(center,record['modes'][str(j)])) for j in (2,3)}
    raw=cap_jets(r,W,Wp,Z,modes,weights(amp),phi)['six']
    return anchored(raw,rotation(1,angle),C)


class Field:
    def __init__(self,space,info,opt):
        self.space,self.info,self.opt=space,info,opt
        src=space.src
        # Only construction of the conjugate interpolant uses these separated points.
        # Observations below retain all original radial labels, on both grids.
        work=src.records['work'][0]
        idx=protected_knots(work,info['old_seams'],opt['angle_knot_spacing'])
        self.rfit=work[idx]
        self.pfit=2*np.pi*np.arange(opt['fit_angles'])/opt['fit_angles']
        self.basis=CapacityBasis(np.linspace(space.a,space.b,opt['dirichlet_spans']+1),opt['dirichlet_degree'])
        if len(self.pfit)<2*self.basis.order+3 or len(self.pfit)%2!=1:
            raise ValueError('incomplete odd angular circle for the scalar fit')
        self.Efit,self.Epfit=src.material(self.rfit,'work')
        self.c0=np.asarray(info['center'],float)
        self.theta=info['theta']

    def absolute_center(self,x):
        c,_,_=self.space.components(x)
        return self.c0+c

    def payload(self,x):
        """Paid once per actual height/metric: solve scalar once and read one C2 position on both grids."""
        sp=self.space
        c,eta,_=sp.components(x)
        r,p=self.rfit,self.pfit
        u=sp.height(x,r,p)
        E,Ep,delta_len=radial_metric(r,self.Efit,self.Epfit,eta)
        G=np.zeros((len(r),len(p),2,2));G[...,0,0]=E[:,None];G[...,1,1]=r[:,None]**2
        measure=np.broadcast_to(quadrature(r)[:,None]*(2*np.pi/len(p)),G.shape[:2])
        traces=sp.boundaries(x,self.c0,self.opt['ellipse_scale'],self.opt['angular_certification_nodes'])
        fit=Dirichlet(self.basis,r,p,measure,G,u[1],u[2],traces,self.opt['radial_qr_block'])
        f=MaterialPosition(fit,self.opt['collar_widths'],self.opt['relative_winding'])
        flux=f.original_boundary_flux()
        out=dict(regular=np.array(True),x=np.asarray(x),eta=np.array(eta),center=self.absolute_center(x),
                 r_fit=r,phi_fit=p,coeff=fit.coeff,root_R=fit.qr.R,root_Qt_rhs=fit.qr.right,
                 singular=fit.qr.full_spectrum,actual_scalar_matrix_columns=np.array(self.basis.columns),
                 desired_flux=f.sigma,angle_polynomial=f.angle.primitive.c,anchor_rate=f.angle.anchor_rate.c,
                 original_rim_periods=flux['angular_periods'],inner_angular=flux['inner_angular'],
                 outer_angular=flux['outer_angular'],radial_mark=np.array(flux['radial_mark']),
                 radial_length_delta=np.array(delta_len))
        for k,trace in enumerate(traces):
            out['rim'+str(k)]=trace.trace.c
        return out

    def physical(self,q,label):
        """Restore the unique finite angular primitive and radial phase from the paid scalar model."""
        sp=self.space
        r,p,old,E0,Er0=sp.src.records[label]
        traces=sp.boundaries(q['x'],self.c0,self.opt['ellipse_scale'],self.opt['angular_certification_nodes'])
        f=MaterialPosition.__new__(MaterialPosition)
        f.widths=np.asarray(self.opt['collar_widths'],float);f.spin=self.opt['relative_winding']
        f.fit=SimpleNamespace(basis=self.basis,traces=traces,coeff=q['coeff'])
        f.branch=traces[0].ellipse
        f.anchor=float(traces[1].log_taylor(np.array([0.]))[0,0,0].imag)
        ang=MaterialAngle.__new__(MaterialAngle);ang.r=q['r_fit'];ang.turn=1.
        ang.n=np.rint(np.fft.fftfreq(len(q['phi_fit']))*len(q['phi_fit'])).astype(int)
        ang.primitive=PPoly.construct_fast(q['angle_polynomial'],ang.r,extrapolate=False)
        ang.anchor_rate=PPoly.construct_fast(q['anchor_rate'],ang.r,extrapolate=False)
        ang.anchor=ang.anchor_rate.antiderivative();ang.outer_value=ang.anchor(ang.r[-1]);f.angle=ang
        z=sp.height(q['x'],r,p)
        v=f.read(r,p,z);E,Er,_=radial_metric(r,E0,Er0,float(q['eta']))
        G=np.zeros((len(r),len(p),2,2));G[...,0,0]=E[:,None];G[...,1,1]=r[:,None]**2
        log=v['log_chart'];desired=marked_flux(G,z[1],z[2],log[[1,2]].real,-1.)
        return dict(world=v['world'],conjugate=log[[1,2]].imag-desired,E=E,Ep=Er)

    def observe(self,q,offset,mu,cfg,labels):
        """The same fixed-target correction offset is present in the work and independent surfaces."""
        sp=self.space
        C=q['center'];S=self.info['S']+float(q['radial_length_delta']);zerr=self.info['zerr']
        caps=translate_caps(self.info['caps'],self.c0,C)
        length,lmargin=projected_geodesic_rows(S-zerr,C,16,16,1.,self.theta)
        rows={};summaries={}
        for label in labels:
            r,p,old,E0,Ep0=sp.src.records[label]
            state=self.physical(q,label)
            f=state['world']
            correction=offset[label]
            # The difference of the two complete positional fields has vanishing cap three-traces.
            if mu!=1:f+=(1.-mu)*correction
            E,Er=state['E'],state['Ep']
            G,inv,lo,K=design(f,r,E,Er,1.)
            phys=actual_rows(f,G,inv,lo,K)
            rad=r[:,None,None]
            six=(f[0],f[1],f[2]/rad,f[3],f[4]/rad,f[5]/rad**2)
            cen=C
            c,h=cones(six,self.theta)
            # Evaluate both rigid ends and independent original analytic cap jets at the positive cuts.
            true1=read_cap(r[0],p,self.info['rim'][0],self.info['amplitudes'][0],self.theta,cen)
            true2=read_cap(r[-1],p,self.info['rim'][1],self.info['amplitudes'][1],0.,np.zeros(3))
            gap=f[:,[0,-1]]-np.stack((true1,true2),axis=1)
            ri,ro=self.info['hard_radii']
            inner=rigid(ri,p,self.theta,C,0.);outer=rigid(ro,p,0.,np.zeros(3),0.)
            joined=tuple(np.concatenate((a[None],b,d[None])) for a,b,d in zip(inner,six,outer,strict=True))
            geom=rigid_and_shell(np.r_[ri,r,ro],p,joined,[self.theta],
                    dict(E=np.r_[1.,E,1.],center=C,source_z_quadrature_error_bound=zerr),caps)
            w=quadrature(r)[:,None]*r[:,None]*np.sqrt(E[:,None])
            wt=np.sqrt(w/(np.sum(w)*len(p)))
            g=phys['defect'];a,b,k=g[...,0,0],g[...,0,1],g[...,1,1]
            s=cfg['physical_length_scale'];pen=cfg['shape_weight']
            v=[(wt*field).ravel() for field in (a,np.sqrt(2.)*b,k)]
            v.append((wt*cfg['pde_weight']*s*s*phys['darboux']).ravel())
            v.append((wt[...,None]*cfg['pde_weight']*s*phys['horizontal_laplacian']).ravel())
            raw=state['conjugate']
            v.extend([(mu*cfg['conjugate_weight']*wt*s*raw[0]/np.sqrt(E[:,None])).ravel(),
                      (mu*cfg['conjugate_weight']*wt*s*raw[1]/r[:,None]).ravel()])
            v.extend([(pen*wt*barrier((.13 if i<4 else .23)-y,.003)).ravel() for i,y in enumerate(c)])
            curv=phys['curvature'];tr=curv.sum(axis=-1);det=curv.prod(axis=-1);M=cfg['curvature_soft_guard']
            for sign in (-1,1):
                v.append((pen*wt*barrier(-(1+sign*tr/M+det/M**2),.003)).ravel())
            margins=[geom['both_true_outer_cap_support_margin_estimate'],geom['macro_margin'],1.-geom['diameter'],
                     geom['full_material_hold_diameter_lower']-.2*geom['diameter']]
            for side in caps:
                margins.extend(float(side[k]) for k in ('both_plane_normal_lower','actual_cylinder_tube_margin_lower',
                                                        'actual_slant_wall_tube_margin_lower'))
                margins.append(1.-.03*float(side['principal_curvature_upper']))
            v.extend((cfg['world_weight']*length,cfg['world_weight']*barrier(-np.asarray(margins),.0002)))
            y=np.concatenate(v)
            if not np.isfinite(y).all():raise FloatingPointError('nonfinite actual material or physical observation')
            gmax=phys['ordinary_relative_eta'];ij=np.unravel_index(np.argmax(gmax),gmax.shape)
            geom.update(eta=max(float(np.max(gmax)),*[float(z['normalized_metric_operator_upper']) for z in caps]),
                ordinary_design_eta=float(gmax[ij]),ordinary_design_eta_label=[float(r[ij[0]]),float(p[ij[1]])],
                actual_rim_six=np.max(np.linalg.norm(gap,axis=-1),axis=2).T.tolist(),
                true_cap_normalized_metric_upper=[dict(side=z['side'],bound=z['normalized_metric_operator_upper']) for z in caps],
                registered_entire_deep_physical_pass=all(z['full_deep_physical_pass'] for z in caps),
                actual_primary_cap_twist=0.,theta=self.theta,center=C.tolist(),
                true_pose_length_margin_estimate=float(lmargin-zerr),target_radial_length=float(S),
                radial_geodesic_is_target_row=True,horizontal_jacobian_lower=float(phys['horizontal_determinant'].min()),
                height_chart_margin=float(phys['height_positive'].min()),darboux_peak=float(abs(phys['darboux']).max()),
                applied_horizontal_laplacian_peak=float(np.linalg.norm(phys['horizontal_laplacian'],axis=-1).max()),
                angular_norm_bound_max=float(np.max(abs(k))),all_three_gram_peaks=[float(np.max(abs(z))) for z in (a,b,k)],
                true_chart_conjugate_peak=[float(np.max(abs(z))) for z in raw],
                true_chart_normalized_conjugate_peak=[float(s*np.max(abs(raw[0])/np.sqrt(E[:,None]))),
                    float(s*np.max(abs(raw[1])/r[:,None]))],actual_position_offset_fraction=1.-mu,
                ordinary_continuous_enclosure=None,rms_plus_shape=float(np.linalg.norm(y)))
            rows[label]=y;summaries[label]=geom
        return {**{k+'_rows':v for k,v in rows.items()},**{k:np.frombuffer(pack(finite_json(v)),np.uint8) for k,v in summaries.items()},
                'regular':np.array(True),'x':q['x']}


def qualifies(result,tolerance,cfg):
    from r836_actual_whole_material_physical_observer import qualifies as physical
    if not result.get('regular',False) or not physical(result,tolerance,cfg):return False
    return all(row['actual_position_offset_fraction']==0. and row['height_chart_margin']>0 and
               max(row['true_chart_normalized_conjugate_peak'])<=tolerance
               for row in (result['work'],result['independent']))
