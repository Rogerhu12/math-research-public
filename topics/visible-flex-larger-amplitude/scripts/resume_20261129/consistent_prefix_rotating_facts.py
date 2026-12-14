"""Independent signed-offset measurements for one physical ambient field on every actual chart."""
from hashlib import sha256
import numpy as np
import rotating_meridian_world_flow as rotation
import consistent_prefix_true_section_metrics as previous
import consistent_macro_material_director as material

def certificate(world):
    reference=previous.certificate(world)
    return dict(scope="Run96 differentiated finite Cartesian shell and its own initial metric.",
        original_continuous_R873_reference=reference,
        positive_angular_second_form_on_this_entire_finite_surface_verified=False,
        positive_hyperbolic_width_on_this_entire_finite_surface_verified=False,
        continuous_finite_core_reach_lower=None,full_shell_reach=None,full_isometry=None,
        D_upper=None,held_lower=None,held_ratio_lower=None,grip_ratio_lower=None,
        represented_spatial_primitive_period_closed_by_declared_correction=True,
        actual_material_reference="The C2 quintic angular arclength and all spatial primitives are shared at every true material label. The finite shell uses its own phase zero.",
        five_arc_continuous_reserve=.17,
        exact_transverse_curvature_bound_for_final_interpolated_surface=None,
        actual_gc_width=world.width,actual_matching_width=world.pad,actual_central_length=world.central,
        finite_normal_and_metric_return="All finite physical Gram rows, curvatures, moving signed tube and world mesh measurements are taken from the same new represented surface.")


def identity(coeff):
    raw=np.ascontiguousarray(coeff,dtype="<f8").tobytes()
    return dict(shape=list(coeff.shape),bytes=len(raw),sha256=sha256(raw).hexdigest())


def record_min(out,key,values,mask,x,q,piece,alpha,d):
    sub=np.where(mask,values,np.inf)
    ij=np.unravel_index(np.argmin(sub),values.shape)
    val=float(sub[ij])
    if not np.isfinite(val):return
    old=out.get(key)
    if old is None or val<old["value"]:
        out[key]=dict(value=val,phase=float(alpha),material_x=float(piece+x[ij[0]]),
                      material_psi=float(q[ij[1]]),offset=None if d is None else float(d))


def positions(world,piece,x,q,alpha):
    xx,qq=np.meshgrid(x,q,indexing="ij")
    return world.chart(piece,xx,qq,alpha)[...,0,:]


def position_frame(world,piece,x,q,alpha):
    # Independent radial and angular fourth-order differences of F itself.
    # The end stencils stay on their one-sided physical chart.
    h=world.step
    start=np.clip(x-2*h,0.,1.-4*h);nodes=start[:,None]+h*np.arange(5)
    grid,ids=np.unique(nodes.ravel(),return_inverse=True)
    values=positions(world,piece,grid,q,alpha)[ids.reshape(nodes.shape)]
    address=(x-start)/h
    weights=[]
    for k in range(5):
        other=[i for i in range(5) if i!=k]
        poly=np.polynomial.Polynomial.fromroots(other)
        weights.append(poly.deriv()(address)/(h*poly(k)))
    radial=np.einsum("ki,ikqc->iqc",np.asarray(weights),values,optimize=True)
    qs=np.concatenate([q+k*h for k in (-2,-1,0,1,2)])
    fq=positions(world,piece,x,qs,alpha).reshape(len(x),5,len(q),3)
    angular=(fq[:,0]-8*fq[:,1]+8*fq[:,3]-fq[:,4])/(12*h)
    return np.stack((fq[:,2],radial,angular),axis=-2)


def scan_piece(dest,j,alpha,height,x,q,piece,sp,word,offsets):
    n,_=rotation.original.direction(j,1.)
    F=j[...,0,:]
    raw_min=np.full(n.shape[:-1],np.inf);rho_min=raw_min.copy()
    rho_max=np.zeros_like(raw_min)
    record=dest.setdefault(str(piece),{})
    masks={"whole_piece":np.ones_like(raw_min,dtype=bool)}
    if piece in (1,3):
        l=previous.control.clock(x if piece==1 else 1-x)[0]
        edge=dest["physical_matching_edge"];gc=dest["physical_cauchy_width"];L=previous.control.L
        for name,mask in (("upper_Cauchy",l<=gc+1.e-10),("upper_matching",(l>gc+1.e-10)&(l<edge-1.e-10)),
                          ("central",(l>=edge-1.e-10)&(l<=L-edge+1.e-10)),
                          ("lower_matching",(l>L-edge+1.e-10)&(l<L-gc-1.e-10)),("lower_Cauchy",l>=L-gc-1.e-10)):
            masks[name]=np.broadcast_to(mask[:,None],raw_min.shape)
    for d in offsets:
        val,raw,omega,rho,R,base=rotation.packet(F,n,d,alpha,height,word)
        raw_min=np.minimum(raw_min,raw);rho_min=np.minimum(rho_min,rho);rho_max=np.maximum(rho_max,rho)
        for label,m in masks.items():
            group=record.setdefault(label,{"signed_sites":0,"nonpositive_sites":0,"baseline_nonpositive":0,
                       "baseline_failure_rotating_positive":0,"baseline_positive_rotating_failure":0})
            group["signed_sites"]+=int(np.count_nonzero(m))
            group["nonpositive_sites"]+=int(np.count_nonzero(m&(raw<=0)))
            group["baseline_nonpositive"]+=int(np.count_nonzero(m&(base<=0)))
            group["baseline_failure_rotating_positive"]+=int(np.count_nonzero(m&(base<=0)&(raw>0)))
            group["baseline_positive_rotating_failure"]+=int(np.count_nonzero(m&(base>0)&(raw<=0)))
            for label2,a in (("minimum_raw",raw),("minimum_normalized",val),("minimum_offset_axis_radius",R),
                             ("minimum_offset_center_distance",rho),("minimum_word",omega),("negative_maximum_word",-omega)):
                record_min(group,label2,a,m,x,q,piece,alpha,d)
    # In exact arithmetic |f(tau)|,|f'(tau)|<1 by R873. The following
    # pointwise-in-material bound only covers the offset direction, holding
    # F,n fixed. Floating evaluations have no outward-roundoff enclosure.
    gap=(offsets[-1]-offsets[0])/(2*(len(offsets)-1))
    a=rotation.original.RADIUS;R0=np.hypot(F[...,0],F[...,1])
    lower=R0-a;valid=lower>1.e-10
    den=np.where(valid,lower,1.)
    dx=1+1.5/den;dy=2+(R0+a)/den;slope=np.hypot(dx,dy)
    low=rho_min-slope*gap;high=rho_max+slope*gap
    valid &= low>1.e-12
    csum=float(np.sum(abs(word.active)));m=(word.coeff.shape[1]-1)//2
    omega_limit=1.875+min(word.cap,2*csum)
    domega=15*slope/np.where(valid,low,1.)+csum*(4*dx+6.25*dy+2*m/den)
    size=np.hypot(1,omega_limit)
    lipschitz=2*(size*slope+high*domega)+np.sqrt(2.)*size*high/den
    infimum=raw_min-gap*lipschitz
    for label,mk in masks.items():
        group=record[label];good=mk&valid
        group["sites_with_offset_bound"]=group.get("sites_with_offset_bound",0)+int(good.sum())
        group["sites_without_offset_bound"]=group.get("sites_without_offset_bound",0)+int((mk&~valid).sum())
        group["strictly_positive_offset_bound_sites"]=group.get("strictly_positive_offset_bound_sites",0)+int((good&(infimum>0)).sum())
        record_min(group,"minimum_offset_interpolation_lower_estimate",infimum,good,x,q,piece,alpha,None)


def measure_flow(world,phases,nx,nq,offset_count):
    cutoff=rotation.original.RADIUS
    offsets=np.linspace(-cutoff,cutoff,offset_count)
    x=(np.arange(nx)+.413)/nx
    extra=previous.control.extra_local(world.edge)
    x=np.sort(np.unique(np.r_[0.,1.,x,extra,1-extra]))
    x=x[np.r_[True,np.diff(x)>1.e-10]]
    q=np.sort(np.unique(np.r_[2*np.pi*(np.arange(nq)+.219)/nq,.003,.009,.013,
                     world.donor.center,world.donor.center+world.donor.shift]))
    xx,qq=np.meshgrid(x,q,indexing="ij")
    out=dict(physical_matching_edge=world.edge,physical_cauchy_width=world.width,
        coefficient_identity=identity(world.flow_coeff),physical_phase_count=len(phases),
        offset_count=len(offsets),outer_extent=float(cutoff),actual_angular_nodes=len(q),actual_piece_radial_nodes=len(x),
        position_derivative_definition="The rotating field uses the actual defining C2 Cartesian basis derivatives. Independent five-point derivatives of that same position estimate the separately reported stencil discrepancy.",
        analytic_radial_velocity_equals_radius=True,
        all_material_signed_positivity_verified=False,all_principal_curvatures_verified=False,
        degree_one_and_complete_center_clearance_verified=False,continuous_whole_reach_verified=False)
    for alpha in phases:
        word=rotation.Word(world.flow_coeff,alpha,world.sp["flow_word_cap"])
        for piece in range(4):
            tagged=world.chart(piece,xx,qq,alpha)
            j=position_frame(world,piece,x,q,alpha)
            normal,_=rotation.original.direction(j,1.)
            tagged_normal,_=rotation.original.direction(tagged,1.)
            difference=np.linalg.norm(normal-tagged_normal,axis=-1)
            section=out.setdefault(str(piece),{})
            section["maximum_independent_stencil_normal_difference_from_actual_C2_sixjet"]=max(
                section.get("maximum_independent_stencil_normal_difference_from_actual_C2_sixjet",0.),float(difference.max()))
            scan_piece(out,tagged[...,:3,:],alpha,world.height,x,q,piece,world.sp,word,offsets)
    return out



def cubic_reference_geometry(world,donor,q,alpha,radius):
    # Isolate the historical donor interpolation on its own positions.
    # This does not execute a prior optimizer or transfer its controls.
    t,tq,_,b,_,_,P,tagged_Pq,_=donor.values(q,alpha)
    beta,bt,btt=material.target.actual_latitude(t,alpha)
    u,ut,_=material.unit_derivatives(t,beta,bt,btt)
    h=donor.ratio*donor.d;d=donor.d
    j=np.exp(1j*t);xy=(h*material.P0**2-d*material.P0*material.Z0)*j
    zz=np.full_like(t,h*material.Z0*material.P0+d*material.P0**2)
    jac=np.full_like(t,material.P0)
    for c,p in zip(donor.centers(alpha),donor.pieces):
        delta=t-c;active=(delta>=-p.h)&(delta<=p.h)
        rows=p.integral(np.clip(delta,-p.h,p.h),nu=1)*active[:,None]
        jac+=rows[:,0];xy+=np.exp(1j*c)*(h*(rows[:,3]+1j*rows[:,4])+d*(rows[:,5]+1j*rows[:,6]))
        zz+=h*rows[:,1]+d*rows[:,2]
    vector=np.stack((xy.real,xy.imag,zz),axis=-1)
    for c,w in zip(donor.coefficients,donor.windows):
        inside=(t>=w.nodes[0])&(t<=w.nodes[-1])
        vector+=d*c*w.primitive(np.clip(t,w.nodes[0],w.nodes[-1]),nu=1)*inside[:,None]
    implicit=donor.lam/jac
    v=(vector/donor.lam+radius*ut)*implicit[:,None]
    tagged=tagged_Pq+radius*ut*tq[:,None]
    return P+radius*u,v,tagged


def prefix_diagnostics(world,phases,nq):
    from positive_macro_director import Director as CubicDirector
    old=CubicDirector(world.donor.divisions)
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,world.donor.center,
               world.donor.center+world.donor.shift])
    # Both a full set of real material stations and the current moving packet
    # are present even at the three characteristic finite evaluation grids.
    q=np.sort(np.unique(np.r_[q,world.donor.psi_at_longitude(
        np.linspace(.03,.08,max(17,nq)),0.),world.donor.psi_at_longitude(
        np.linspace(1.98-material.target.WIDTH[-1],1.98+material.target.WIDTH[-1],2*nq+1),0.)]))
    base={};out={}
    def keep(name,values,alpha,addresses,**extra):
        flat=np.asarray(values);k=int(np.argmax(flat))
        v=float(flat.ravel()[k]);old=out.get(name)
        if old is None or v>old["value"]:out[name]=dict(value=v,phase=float(alpha),material_psi=float(np.asarray(addresses).ravel()[k]),**extra)
    for alpha in phases:
        for piece,r in ((0,2.),(2,1.)):
            x=1.
            # Both material endpoints are on a true core: upper outer rim r=2
            # at x=1, lower inner rim r=1 at its x=1.
            xx=np.full_like(q,x);a=world.chart(piece,xx,q,alpha)
            f=a[...,0,:];new=a[...,2,:]
            pos,cub,tag=cubic_reference_geometry(world,old,q,alpha,r)
            h=world.step
            def oldpos(shift):return cubic_reference_geometry(world,old,q+shift,alpha,r)[0]
            def newpos(shift):return world.chart(piece,xx,q+shift,alpha)[...,0,:]
            def fd(fun,step):return (fun(-2*step)-8*fun(-step)+8*fun(step)-fun(2*step))/(12*step)
            g=np.sum(new*new,axis=-1);g_old=np.sum(cub*cub,axis=-1);g_tag=np.sum(tag*tag,axis=-1)
            grouped=(g,g_old,g_tag)
            if r not in base:base[r]=grouped
            for name,val in (("new_true_angular_Gram_change",abs(g/base[r][0]-1)),
                 ("old_continuous_target_tag_Gram_change",abs(g_tag/base[r][2]-1)),
                 ("old_finite_cubic_position_Gram_change",abs(g_old/base[r][1]-1)),
                 ("old_tag_to_implicit_position_derivative",np.linalg.norm(tag-cub,axis=-1)),
                 ("old_stencil_to_implicit_position_derivative",np.linalg.norm(fd(oldpos,h)-cub,axis=-1)),
                 ("new_stencil_to_exact_position_derivative",np.linalg.norm(fd(newpos,h)-new,axis=-1)),
                 ("new_halfstep_stencil_to_exact_position_derivative",np.linalg.norm(fd(newpos,h/2)-new,axis=-1))):
                keep(name,val,alpha,q,core_piece=piece,radius=r)
    return dict(phase_count=len(phases),material_angle_count=len(q),finite_stencil_step=float(world.step),
            actual_quintic_minimum_speed_control=world.donor.material["minimum_arclength_Bernstein_speed"],
            greatest_uncorrected_spatial_period=float(max(np.linalg.norm(world.donor.original_period_defect(t)) for t in phases)),
            maximum_closed_node_position_correction=world.maximum_node_endpoint_correction,
            maximum_by_metric=out,comparison="Each field uses its own zero-phase angular Gram at its own fixed material labels. The reference cubic implicit derivative uses its differentiated stored primitives; the historical two Newton evaluations and its finite five-point stencil are separately observable. All maxima are sampled, without a continuous enclosure.")


def independent_prefix_and_collars(world,phases,nq):
    phases=np.asarray(phases)
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                world.donor.center,world.donor.center+world.donor.shift])
    by_side=[];levels=np.array([0.,.125,.25,.5,.75,.875,1.])
    for side in (0,1):
        sections={};failures=[];returned=[]
        x=np.r_[world.width*levels,world.width+world.pad*levels[1:]]
        try:
            base=world.collar(side,0.).sample_pairs(x[:,None],q[None,:])
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
            by_side.append(dict(side=side,returned_phases=0,failures=[dict(phase=0.,type=type(error).__name__,message=str(error))]))
            continue
        for alpha in phases:
            try:
                jet=world.collar(side,alpha).sample_pairs(x[:,None],q[None,:])
                for lower in (False,True):
                    cur=jet.copy();ini=base.copy()
                    if lower:
                        for a in (cur,ini):
                            a[...,0,2]-=previous.control.H
                            a[...,1,:]*=-1.;a[...,4,:]*=-1.
                    values=previous.row_comparison(cur,ini)[...,0]
                    for section,mask in (("Cauchy",x<=world.width),("matching",x>world.width)):
                        name=("lower_" if lower else "upper_")+section
                        subset=values[mask];ii,jj=np.unravel_index(np.argmax(subset),subset.shape)
                        val=float(subset[ii,jj]);r=int(np.flatnonzero(mask)[ii])
                        if name not in sections or val>sections[name]["value"]:
                            sections[name]=dict(value=val,phase=float(alpha),material_psi=float(q[jj]),
                                      upper_to_lower_physical_l=float(previous.control.L-x[r] if lower else x[r]))
                returned.append(float(alpha))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:
                failures.append(dict(phase=float(alpha),type=type(error).__name__,message=str(error)))
        by_side.append(dict(side=side,requested_phases=len(phases),returned_phases=len(returned),
                           individual_failure_phases=failures,actual_frozen_Gram_by_section=sections))
    return dict(phase_count=len(phases),material_psi_count=len(q),physical_stations_per_direction=len(x),
                donor_and_stencil=prefix_diagnostics(world,phases,nq),true_sleeves=by_side,
                scope="Measured directly on the actual C2 material collars and matching strips, independently of the central entropy solve. Each uses its own true phase-zero metric. The global torus measurements have their own return status.")


def measure(world,phases,nx,nq):
    original=previous.measure(world,phases,nx,nq)
    original["shared_world_rotating_flow"]=measure_flow(world,phases,nx,nq,world.flow_offsets)
    original["consistent_prefix_and_stencil"]=world.stored_prefix if getattr(world,"stored_prefix",None) is not None else independent_prefix_and_collars(world,phases,nq)
    return original


# Shared formulas receive the calling model and its original dependencies.
def shared_donor_bound(Fraction, material, profile):
    error=profile.coefficient_rounding_bounds()
    bound=Fraction(727,1000)
    # R895 gives |tan beta|<.941 on the new reference profile even after
    # allowing the cutoff, positive convolution and both distinct marks.
    cap=Fraction(941,1000)+error[0]
    okay=bound**2*(1+cap**2)<1
    return dict(slope_upper=material.outward(cap),
                certified_horizontal_lower=material.outward(bound,False) if okay else None,
                exact_represented_profile_coefficient_errors=[material.outward(v) for v in error],
                inequality_evaluated_in_rational_arithmetic=bool(okay))


def shared_whole_angular(donor_bound, high, low, collar):
    ref=donor_bound()["certified_horizontal_lower"]
    spl=collar.elements[-1];coef=spl.c
    # The terminal radial derivative equals sign*u plus this cubic. Bound its
    # three coordinates over every entire material interval of the stored spline.
    # The program's physical radial divisor is knots[1], identical to the one
    # in native_pairs and edge_data. Signed coefficient sums round outwards.
    bot=np.zeros(coef.shape[:2]+(3,));top=bot.copy()
    for i in range(1,6):
        bot=low(bot+low(i*coef[:,:,i,:]));top=high(top+high(i*coef[:,:,i,:]))
    bot=low(bot/collar.knots[1]);top=high(top/collar.knots[1])
    abscoef=high(np.maximum(abs(bot),abs(top)))
    dx=high(np.diff(spl.x))[:,None]
    size=np.zeros_like(abscoef[0])
    for term in abscoef:size=high(high(size*dx)+term)
    square=high(size*size)
    total=high(high(square[:,0]+square[:,1])+square[:,2])
    maximum=float(high(np.sqrt(np.max(total))))
    lower=None if ref is None else float(low(low(ref-maximum)/high(1+maximum)))
    return dict(real_angular_cells=len(dx),maximum_norm_of_CK_velocity_perturbation_upper=maximum,
                whole_material_horizontal_lower=lower,p_at_least_point72_for_this_entire_angle=bool(lower is not None and lower>=.72))


def shared_certificate(material, physical, world):
    note=physical.certificate(world)
    facts=material.core_enclosure(world.donor.divisions)
    note.update(scope="R895 polynomial position, common physical endpoint jets and its own phase-zero metric on the complete two-lip field.",
                finite_polynomial_core=facts,continuous_finite_core_reach_lower=facts["core_reach_lower"],
                new_angular_and_phase_continuum_threshold=None,actual_continuous_reach_verified=False)
    return note


def shared_addressed(SimpleNamespace, cone, field, weight, whole_angular, world, side, t, q):
    collar=world.collar(side,float(t));current=whole_angular(collar)
    _,T=collar.edge_data(q);T=T[0];z=T[:,2];p=np.sqrt(np.maximum(0,1-z*z))
    H=field.control.H;D=np.stack((-H*z,H*p,0*p),axis=-1)
    mode={"short-gc":"material-harmonics","middle-gc":"moving-harmonics","long-gc":"warped-harmonics"}[world.family]
    previous=field.original.previous
    A=previous.angular(q,t,SimpleNamespace(donor=world.donor,sp=world.sp,family=mode))
    B=previous.temporal(t,world.sp["time_modes"])
    word=np.einsum("rktc,qk,t->qrc",world.z[side],A,B,optimize=True)
    params,base,last,active=cone.safe_words(word[:,:field.control.NC,0],world,D)
    s,w=world.quadrature(world.sp,world.level)
    curve=cone.Trace(params);tangent,_,speed,_,_=curve.eval(s[:,None])
    rb=field.control.radial(s[:,None],world.sp["radial_modes"])
    W=field.original.Beam.evaluate(rb,word[:,field.control.NC:])[...,0]
    current.update(physical_sample_count=len(q),minimum_sampled_horizontal=float(min(p)),
             sampled_horizontal_witness=float(q[np.argmin(p)]),minimum_sampled_four_base_mass=float(np.min(base)),
             minimum_sampled_transformed_four_mass=float(np.min(last)),four_corner_count=int(sum(active)),
             full_six_corner_count=int(sum(~active)),maximum_actual_yaw_motion=float(np.max(abs(params[:,3:]))),
             prescribed_yaw_range=list(world.yaw_range),central_physical_length=world.central,
             actual_yaw_range=[float(min(params[:,0])),float(max(params[:,0]))],
             maximum_edge_unit_error=float(np.max(abs(np.linalg.norm(T,axis=1)-1))))
    try:
        d=weight.Density(s,w,tangent,W,speed,D,params,world.central,world.theta,active)
        current.update(actual_endpoint_error=d.error,actual_full_six_hull_minimum=float(np.min(d.remaining_margin)),
             minimum_returned_residual_density=float(np.min(d.residual_density)),minimum_broadened_corner_mass=d.minimum_window_mass,
             minimum_actual_broadening=d.minimum_window_scale,minimum_free_positive_fraction=d.minimum_free_fraction,
             minimum_true_residual_covariance_eigenvalue=d.physical_minimum_singular)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        current["true_density_failure"]={"type":type(err).__name__,"message":str(err)}
    return current


def shared_endpoint_moment_domain(addressed, cone, donor_bound, world, phases, angular_count):
    q=np.arange(angular_count)*2*np.pi/angular_count
    out={}
    for name,side in (("outer",0),("inner",1)):
        counts=dict(requested_phases=len(phases),returned_phases=0,whole_angular_point72_count=0,
                all_finite_moments_returned=0,sampled_four_corner_count=0,sampled_six_corner_count=0)
        extrema={};fail={}
        def error(t,e):
            key=e["type"],e["message"]
            if key not in fail:fail[key]=dict(first_phase=float(t),last_phase=float(t),phases=0)
            fail[key]["last_phase"]=float(t);fail[key]["phases"]+=1
        for phase in phases:
            try:r=addressed(world,side,float(phase),q)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                error(phase,dict(type=type(exc).__name__,message=str(exc)));continue
            counts["returned_phases"]+=1
            counts["whole_angular_point72_count"]+=int(r["p_at_least_point72_for_this_entire_angle"])
            counts["sampled_four_corner_count"]+=r["four_corner_count"];counts["sampled_six_corner_count"]+=r["full_six_corner_count"]
            if "true_density_failure" in r:error(phase,r["true_density_failure"])
            else:counts["all_finite_moments_returned"]+=1
            fields=("whole_material_horizontal_lower","maximum_norm_of_CK_velocity_perturbation_upper",
                "minimum_sampled_horizontal","minimum_sampled_four_base_mass","minimum_sampled_transformed_four_mass",
                "maximum_actual_yaw_motion","maximum_edge_unit_error","actual_endpoint_error","actual_full_six_hull_minimum",
                "minimum_returned_residual_density","minimum_broadened_corner_mass","minimum_actual_broadening",
                "minimum_free_positive_fraction","minimum_true_residual_covariance_eigenvalue")
            for k in fields:
                value=r.get(k)
                if value is None:continue
                largest=k.startswith("maximum_") or k=="actual_endpoint_error"
                if k not in extrema or (value>extrema[k]["value"] if largest else value<extrema[k]["value"]):
                    extrema[k]=dict(value=value,phase=float(phase))
                    if k=="minimum_sampled_horizontal":extrema[k]["material_psi"]=r["sampled_horizontal_witness"]
        out[name]={**counts,"extrema":extrema,"original_failures":[dict(type=k[0],message=k[1],**v) for k,v in fail.items()]}
    return dict(**out,donor_material_bound=donor_bound(),locus="Entire material angle for each explicitly returned physical phase. Values between the reported physical phases require their own CK enclosure.",
            whole_continuous_phase_horizontal_bound=None,allocated_transverse_radius=cone.R,central_length=world.central,
            permitted_theta_interval=list(world.yaw_range),uniform_base_if_p_at_least_point72_and_theta_at_most_point04_and_length_at_least_point908=True)
