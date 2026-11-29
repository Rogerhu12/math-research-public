"""Complete real three-Gram and physical observations of one R836 trial at fixed material labels."""
from decimal import Decimal,localcontext,ROUND_CEILING

import numpy as np
from r703_material_geometry_observer import cones,barrier
from r761_unrestricted_frame_and_solid import projected_geodesic_rows
from r773_finite_height_physical_rows import rigid_and_shell
from r792_actual_full_shape_solve_20261128 import hard
from r809_same_surface_full_position_observer import rigid,quadrature
from r825_complete_physical_geometry_rows import cap_record


def actual_caps(book,band,info,level,depth,center,amp):
    # Actual parent at fixed target has the same signed R734 graph and absolute cap normalization.
    # g_lambda= g_* + (1-lambda) Q0 on the deep cap; Q0,Qnew are positive semidefinite.
    parent=cap_record(band.base,info,1.,depth,np.zeros(3),np.zeros((2,2,2)),book)
    current=cap_record(band.base,info,1.,depth,center,amp,book)
    result=[]
    with localcontext() as ctx:
        ctx.prec=85;ctx.rounding=ROUND_CEILING
        lam=Decimal.from_float(float(level))
        for side,(old,new) in enumerate(zip(parent,current,strict=True)):
            if not old["available"] or not new["available"]:
                raise FloatingPointError("both real whole positive caps are required")
            original=Decimal(old["normalized_metric_operator_upper"])
            now=Decimal(new["normalized_metric_operator_upper"])
            if level==1.:cost=now
            elif not np.any(amp[side]):cost=lam*original
            else:cost=max(now,(Decimal(1)-lam)*original)
            result.append(dict(new,normalized_metric_operator_upper=str(cost),
                actual_source_fixed_upper=str(original),actual_new_fixed_upper=str(now),
                target_interpolation=float(level)))
    return result


class PhysicalObservation:
    def __init__(self,book,info,cfg,depth,reference):
        self.b,self.info,self.cfg,self.depth,self.ref=book,info,cfg,depth,reference

    def read(self,field,grid,x,coef,full):
        s=grid.diagnostic(x,coef)
        world=s["unscaled"];r=grid.r;phi=grid.phi;level=grid.level
        amp,z=grid.space.unpack(x)
        delta=np.r_[coef[0],z[0]]
        C=grid.band.C+delta;theta=grid.band.theta
        cuts=np.asarray(grid.space.edge)
        caps=actual_caps(self.b,grid.band,self.info,level,self.depth,delta,amp)
        rad=r[:,None,None]
        six=(world[0],world[1],world[2]/rad,world[3],world[4]/rad,world[5]/rad**2)
        co,_=cones(six,theta)
        measure=quadrature(r)[:,None]*np.sqrt(np.linalg.det(grid.G))*(2*np.pi/len(phi))
        w=np.sqrt(measure/np.sum(measure))
        E=s["defect"];rows=[(w*v).ravel() for v in (E[...,0,0],np.sqrt(2.)*E[...,0,1],E[...,1,1])]
        scale=self.cfg["physical_length_scale"]
        rows.append((w*self.cfg["pde_weight"]*scale**2*s["darboux"]).ravel())
        rows.append((self.cfg["pde_weight"]*scale*w[...,None]*s["horizontal_laplacian"]).ravel())
        rows.extend((self.cfg["shape_weight"]*w*barrier((.13 if i<4 else .23)-v,.003)).ravel()
                    for i,v in enumerate(co))
        # This additional bounded smooth penalty uses the actual two principal curvatures via their invariants.
        tr=s["curvature"].sum(axis=-1);det=s["curvature"].prod(axis=-1)
        M=self.cfg["curvature_soft_guard"]
        for sign in (-1,1):
            rows.append((self.cfg["shape_weight"]*w*barrier(-(1+sign*tr/M+det/M**2),.003)).ravel())
        ri,ro=self.info["material"]["r"][[0,-1]]
        low=rigid(ri,phi,theta,C,0.);high=rigid(ro,phi,0.,np.zeros(3),0.)
        closed=tuple(np.concatenate((a[None],v,b[None])) for a,v,b in zip(low,six,high,strict=True))
        g=rigid_and_shell(np.r_[ri,r,ro],phi,closed,[theta],dict(E=np.r_[1.,grid.E,1.],
            center=C,source_z_quadrature_error_bound=self.info["zerr"]),caps)
        lrows,lmargin=projected_geodesic_rows(self.info["physical_length"]-self.info["zerr"],C,16,16,1.,theta)
        lmargin=float(lmargin-self.info["zerr"])
        reference=grid.band.independent(cuts,phi,delta,amp)
        # Cuts are included in every mesh, including independent material grids.
        if not np.array_equal(cuts,r[[0,-1]]):
            raise ValueError("actual R836 endpoint material labels changed")
        differences=world[:,[0,-1]]-reference
        capgap=np.max(np.linalg.norm(differences,axis=-1),axis=2).T
        cost=[float(v["normalized_metric_operator_upper"]) for v in caps]
        eta=s["ordinary_relative_eta"];i,j=np.unravel_index(eta.argmax(),eta.shape)
        margins=[g["both_true_outer_cap_support_margin_estimate"],g["macro_margin"],
                 1.-g["diameter"],g["full_material_hold_diameter_lower"]-.2*g["diameter"]]
        for v in caps:
            margins.extend([float(v["both_plane_normal_lower"]),float(v["actual_cylinder_tube_margin_lower"]),
                  float(v["actual_slant_wall_tube_margin_lower"]),1.-.03*float(v["principal_curvature_upper"])])
        if level==1.:rows.append(self.cfg["world_weight"]*lrows)
        rows.extend((self.cfg["world_weight"]*barrier(-np.asarray(margins),.0002),
                     self.cfg["world_weight"]*np.asarray(cost)))
        y=np.concatenate(rows)
        if not np.isfinite(y).all():raise FloatingPointError("nonfinite physical rows")
        if not full:return y,None
        # Interior Jacobian quadrature need not equal the independent boundary line quadrature.
        # Both real measurements are retained; their difference is not a certified integration error.
        tangent=world[1:3,:,:,:2].transpose(1,2,0,3)
        actual_horizontal=tangent@np.swapaxes(tangent,-2,-1)
        energy=.5*(s["horizontal_metric_inverse"]*actual_horizontal).sum(axis=(-2,-1))*np.sqrt(np.linalg.det(s["horizontal_metric"]))
        interior_energy=float(np.sum(quadrature(r)[:,None]*energy)*(2*np.pi/len(phi)))
        pos=world[0,[0,-1],:,:2];vel=world[2,[0,-1],:,:2]
        twice_area=pos[...,0]*vel[...,1]-pos[...,1]*vel[...,0]
        boundary_area=float(np.pi*(twice_area[1].mean()-twice_area[0].mean()))
        if grid.band.base.spin!=0.:raise ValueError("the selected R825 fixed-target cap has a different spin")
        g.update(eta=max(eta[i,j],*cost),ordinary_design_eta=float(eta[i,j]),
            ordinary_design_eta_label=[float(r[i]),float(phi[j])],
            all_normalized_gram_peaks=[float(np.max(abs(e))) for e in (E[...,0,0],E[...,0,1],E[...,1,1])],
            angular_norm_bound_max=float(np.max(abs(E[...,1,1]))),
            actual_rim_six=capgap.tolist(),true_cap_normalized_metric_upper=
               [dict(side=v["side"],bound=v["normalized_metric_operator_upper"]) for v in caps],
            registered_entire_deep_physical_pass=all(v["full_deep_physical_pass"] for v in caps),
            actual_primary_cap_twist=float(grid.band.base.spin),theta=theta,center=C.tolist(),absolute_cap_amplitudes=(grid.band.amplitude+amp).tolist(),
            true_pose_length_margin_estimate=lmargin,radial_geodesic_is_target_row=(level==1.),
            darboux_peak=float(np.max(abs(s["darboux"]))),
            applied_horizontal_laplacian_peak=float(np.max(np.linalg.norm(s["horizontal_laplacian"],axis=-1))),
            horizontal_height_domain_lower=float(np.min(s["height_positive"])),
            horizontal_jacobian_lower=float(np.min(s["horizontal_determinant"])),
            actual_dirichlet_energy_quadrature=interior_energy,boundary_oriented_area_quadrature=boundary_area,
            energy_minus_boundary_quadrature=interior_energy-boundary_area,
            positive_density_integral_quadrature=float(np.sum(quadrature(r)[:,None]*s["dirichlet_integrand"])*(2*np.pi/len(phi))),
            rms_plus_shape=float(np.linalg.norm(y)),complete_ordinary_continuous_enclosure=None)
        return y,g


def qualifies(obs,tol,cfg):
    if not obs["regular"]:return False
    limit=Decimal(str(tol))
    for key in ("work","independent"):
        g=obs[key]
        if not hard(g,cfg) or not g["radial_geodesic_is_target_row"]:return False
        if g["eta"]>tol or g["horizontal_jacobian_lower"]<=0 or g["true_pose_length_margin_estimate"]<0:return False
        if cfg["physical_length_scale"]**2*g["darboux_peak"]>tol:return False
        if cfg["physical_length_scale"]*g["applied_horizontal_laplacian_peak"]>tol:return False
        caps=g["true_cap_normalized_metric_upper"]
        if [c["side"] for c in caps]!=[-1,1]:return False
        for cap in caps:
            val=Decimal(cap["bound"])
            if not val.is_finite() or not 0<=val<=limit:return False
    return True
