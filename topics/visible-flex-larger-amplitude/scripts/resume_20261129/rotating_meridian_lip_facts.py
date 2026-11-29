"""Independent signed-offset measurements for one physical ambient field on every actual chart."""
from hashlib import sha256
import numpy as np
import rotating_meridian_world_flow as rotation
import mixed_type_lip_facts as previous
import mixed_type_lip_world as physical

certificate=previous.certificate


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
    if piece in (1,3):
        side=(piece-1)//2
        v=previous.control.clock(x if side==0 else 1-x)[0]
        return physical.Beam(world,side,q,alpha,v,world.radial_q).pos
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
        position_derivative_definition="Independent one-sided/centered five-point derivatives of actual represented Cartesian position in both material variables; these normal estimates are refined independently of tagged frame derivatives.",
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
            section["maximum_normal_difference_from_original_tagged_sixjet"]=max(
                section.get("maximum_normal_difference_from_original_tagged_sixjet",0.),float(difference.max()))
            scan_piece(out,j,alpha,world.height,x,q,piece,world.sp,word,offsets)
    return out


def measure(world,phases,nx,nq):
    original=previous.measure(world,phases,nx,nq)
    original["shared_world_rotating_flow"]=measure_flow(world,phases,nx,nq,world.flow_offsets)
    return original
