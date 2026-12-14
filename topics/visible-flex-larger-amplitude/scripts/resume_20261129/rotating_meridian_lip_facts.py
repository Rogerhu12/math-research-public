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
    return rotation.shared_position_frame(np, positions, world, piece, x, q, alpha)


def scan_piece(dest,j,alpha,height,x,q,piece,sp,word,offsets):
    return rotation.shared_scan_piece(np, previous, record_min, rotation, dest, j, alpha, height, x, q, piece, sp, word, offsets)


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
