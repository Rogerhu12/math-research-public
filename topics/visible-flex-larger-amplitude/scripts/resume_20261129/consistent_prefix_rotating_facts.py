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
