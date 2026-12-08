"""Exact C2 exponential-flow graphs on one saved complete disk field.

The stored parent field is retained as a genuine evaluator. The new scalar
height is a cardinal C2 field multiplied by the original flat collar cutoff.
Every world derivative below is the exact derivative of that nonlinear
physical field. No C1 normal field is used as a C2 displacement generator.
"""
import numpy as np
from scipy import sparse
import disk_phase_one as P
from regular_disk_caps import CardinalDiskField
from finite_focal_reserve import FiniteFocalReserve,triplet
from finite_ball_center_reserve import FiniteBallCenterReserve

PAIRS=((0,0),(0,1),(1,1))

def scalar_times_world(a,b):
    """Product of a scalar two-jet and a vector two-jet in Cartesian material."""
    a=np.asarray(a);b=np.asarray(b)
    out=a[:,:1,None]*b
    for j in range(2):out[:,1+j]+=a[:,1+j,None]*b[:,0]
    for k,(i,j) in enumerate(PAIRS):
        out[:,3+k]+=a[:,3+k,None]*b[:,0]+a[:,1+i,None]*b[:,1+j]+a[:,1+j,None]*b[:,1+i]
    return out

def apply_flow_six(W,u,diagonal,center):
    W=np.asarray(W);u=np.asarray(u)
    diagonal=np.asarray(diagonal,float);center=np.asarray(center,float)
    relative=W.copy();relative[:,0]-=center
    e=np.empty_like(W);e[:,0]=np.exp(u[:,0,None]*diagonal)
    for j in range(2):e[:,1+j]=e[:,0]*diagonal*u[:,1+j,None]
    for k,(i,j) in enumerate(PAIRS):
        e[:,3+k]=e[:,0]*(diagonal*u[:,3+k,None]+diagonal**2*u[:,1+i,None]*u[:,1+j,None])
    out=e[:,:1]*relative
    for j in range(2):out[:,1+j]+=e[:,1+j]*relative[:,0]
    for k,(i,j) in enumerate(PAIRS):
        out[:,3+k]+=e[:,3+k]*relative[:,0]+e[:,1+i]*relative[:,1+j]+e[:,1+j]*relative[:,1+i]
    out[:,0]+=center
    return out

def flow_column(W,scalar_jet,diagonal,center):
    velocity=np.asarray(W).copy();velocity[:,0]-=np.asarray(center)
    velocity*=np.asarray(diagonal)[None,None,:]
    return scalar_times_world(scalar_jet,velocity)

class FlowCarrier:
    def __init__(self,parent,field,diagonal,center):
        self.parent=parent;self.field=field
        self.diagonal=np.asarray(diagonal,float);self.center=np.asarray(center,float)
        if self.diagonal.shape!=(3,) or np.any(self.diagonal<=0):
            raise ArithmeticError("A single fixed positive diagonal flow is required")
        if self.center.shape!=(3,) or np.any(self.center!=0.):
            raise ArithmeticError("The actual three coordinate reflections require center zero")
    def __getattr__(self,name):return getattr(self.parent,name)
    def collar(self,z):return self.parent.collar(z)
    def affine_basis(self,z):
        ids,values=self.field.rows(np.asarray(z,complex))
        _,H=self.collar(z)
        v=np.stack(values,axis=1)
        out=H[:,:1,None]*v
        for j in range(2):out[:,1+j]+=H[:,1+j,None]*v[:,0]
        for k,(i,j) in enumerate(PAIRS):
            out[:,3+k]+=H[:,3+k,None]*v[:,0]+H[:,1+i,None]*v[:,1+j]+H[:,1+j,None]*v[:,1+i]
        return ids,out
    def scalar_six(self,z,coefficients=None):
        ids,weights=self.affine_basis(z)
        coeff=self.field.coefficients if coefficients is None else np.asarray(coefficients)
        return np.einsum("njs,ns->nj",weights,coeff[ids,0])
    def evaluate(self,z,hemisphere=1):
        base=self.parent.evaluate(z)
        if np.any(self.field.coefficients):
            out=apply_flow_six(base,self.scalar_six(z),self.diagonal,self.center)
        else:out=base
        if hemisphere!=1:out[:,:,1]*=hemisphere
        return out

def actual_increment(model,z,coefficients):
    W=model.carrier.evaluate(z)
    return flow_column(W,model.carrier.scalar_six(z,coefficients),
        model.carrier.diagonal,model.carrier.center)

def direction_increment(model,z,direction):
    return actual_increment(model,z,model.coefficient_increment(direction))

def direction_increment_at_feet(model,feet,direction):
    feet=np.asarray(feet,int);disk=feet<2*model.north_count
    out=np.zeros((len(feet),6,3))
    if np.any(disk):
        take=feet[disk];hemi=np.where(take<model.north_count,1.,-1.)
        value=direction_increment(model,model.z[take%model.north_count],direction)
        value[:,:,1]*=hemi[:,None];out[disk]=value
    return out

def finite_increment(model,z,base_W,coefficient_direction,factor):
    u=float(factor)*model.carrier.scalar_six(z,coefficient_direction)
    return apply_flow_six(base_W,u,model.carrier.diagonal,model.carrier.center)-base_W

def install(model,parent_path,cfg):
    with np.load(parent_path) as saved:
        if bool(saved.get("requires_physical_fine_bank_restoration",False)):
            raise ArithmeticError("This flow source cannot silently omit a saved finer physical bank")
        if bool(saved.get("requires_complete_exponential_flow_restoration",False)):
            cells=int(saved["flow_cells"])
            coefficients=np.array(saved["flow_coefficients"],float)
            diagonal=np.asarray(saved["flow_diagonal"],float)
            center=np.asarray(saved["flow_center"],float)
            if not np.array_equal(diagonal,np.asarray(cfg["positive_ray_diagonal"])):
                raise ArithmeticError("The saved physical flow generator changed")
            if not np.array_equal(center,np.asarray(cfg["positive_ray_center"])):
                raise ArithmeticError("The saved physical flow center changed")
        else:
            cells=int(cfg["physical_scalar_flow_cells"])
            coefficients=np.zeros(((cells+3)**2,3))
    if coefficients.shape!=((cells+3)**2,3) or np.any(coefficients[:,1:]!=0.):
        raise ArithmeticError("The saved scalar flow is not the prescribed one scalar field")
    parent_carrier=model.carrier;parent_field=model.field
    model.flow_parent_carrier=parent_carrier;model.flow_parent_field=parent_field
    field=CardinalDiskField(cells,coefficients)
    n=field.side
    ids=np.full((n,n,3),-1,dtype=np.int64);signs=np.zeros((n,n,3));keys={}
    for i in range(n):
        for j in range(n):
            key=(min(i,n-1-i),min(j,n-1-j))
            if key not in keys:keys[key]=len(keys)
            ids[i,j,0]=keys[key];signs[i,j,0]=1.
    raw=field.coefficients.copy()
    field.reflect_coefficients(np.ones((2,3)))
    if np.max(abs(field.coefficients-raw),initial=0.)>2e-14:
        raise ArithmeticError("The actual scalar height lost a coordinate reflection")
    field.coefficients=raw
    model.field=field;model.ids=ids.reshape(-1,3);model.signs=signs.reshape(-1,3)
    model.size=len(keys)
    model.carrier=FlowCarrier(parent_carrier,field,cfg["positive_ray_diagonal"],cfg["positive_ray_center"])
    frozen_waist=model.waist_parameters.copy()
    def fixed_waist(parameters):
        if not np.array_equal(np.asarray(parameters),frozen_waist):
            raise ArithmeticError("This scalar-flow subfamily keeps its actual open waist fixed")
    model.set_waist_parameters=fixed_waist
    model.waist_columns=lambda z:np.zeros((2,len(z),6,3))
    model.waist_columns_at_feet=lambda feet:np.zeros((2,len(feet),6,3))
    P.actual_increment=actual_increment
    P.O.actual_increment=actual_increment
    P.direction_increment=direction_increment
    P.direction_increment_at_feet=direction_increment_at_feet
    P.local_sparse=local_sparse
    P.pair_jacobian=pair_jacobian
    P.contact_center_quadratics=contact_center_quadratics
    return dict(parent_physical_cells=parent_field.cells,
        actual_scalar_flow_cells=cells,actual_scalar_physical_parameters=len(keys),
        physical_height_even_in_both_original_disk_coordinates=True,
        complete_saved_parent_evaluator_retained=True,
        open_waist_and_its_parameters_fixed_in_this_subfamily=True,
        scalar_space_not_claimed_to_equal_the_previous_finite_vector_space=True)

def local_sparse(model,z,cfg,gamma=None,gamma_radius=None,center_gamma=None,center_gamma_radius=None):
    W=model.carrier.evaluate(z)
    normal=model.carrier.outward_sign*P.unit(np.cross(W[:,1],W[:,2]))
    focal=FiniteFocalReserve(W,model.r,cfg.get("focal_radius_upper_bound",model.r),
        tangent_norm_bound=cfg["tangent_frobenius_trust"],
        gamma=cfg["initial_focal_gamma"] if gamma is None else gamma,
        gamma_radius=cfg["initial_focal_gamma_radius"] if gamma_radius is None else gamma_radius)
    geometry=P.CapsuleGeometry(W,normal,rank_floor=0.,support_floor=cfg["support_floor"],
        half_length=cfg["capsule_half_length"]).linearize(W,model.d)
    center=FiniteBallCenterReserve(focal,outward_sign=model.carrier.outward_sign,
        gamma=cfg["initial_center_gamma"] if center_gamma is None else center_gamma,
        gamma_radius=cfg["initial_center_gamma_radius"] if center_gamma_radius is None else center_gamma_radius)
    ids,weights=model.carrier.affine_basis(z);n=len(z)
    widths=dict(focal=6,quadratic=12,tangent=4,world=3,scalars=3,center_linear=3,center_quadratic=7)
    data={key:([],[],[]) for key in widths}
    def values(dW,dd):
        f=focal.linear_fields(dW,.1*dd);c=center.linear_fields(dW,.1*dd)
        _,g=geometry.jvp(dW,dd)
        return dict(focal=triplet(f["linear_pencil_increment"]).reshape(n,6),
            quadratic=f["convex_quadratic_coordinates"],tangent=f["A"].reshape(n,4),
            world=dW[:,0],scalars=g/np.array([model.d,model.d,model.r]),
            center_linear=c["center_linear_increment"][:,0],
            center_quadratic=c["convex_quadratic_coordinates"])
    for slot in range(ids.shape[1]):
        columns=model.ids[ids[:,slot],0]
        dW=flow_column(W,weights[:,:,slot],model.carrier.diagonal,model.carrier.center)
        for name,value in values(dW,0.).items():
            width=widths[name];rr=np.arange(n)[:,None]*width+np.arange(width)[None,:]
            cc=np.broadcast_to(columns[:,None],rr.shape);keep=(cc>=0)&(value!=0)
            data[name][0].append(rr[keep]);data[name][1].append(cc[keep]);data[name][2].append(value[keep])
    jac={}
    for name,width in widths.items():
        rr,cc,vv=data[name]
        jac[name]=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
            shape=(n*width,model.size))
    diameter=getattr(model,"diameter_parameter_index",None)
    if diameter is not None:
        for name,value in values(np.zeros_like(W),1.).items():
            jac[name]=P.add_column(jac[name],value,diameter)
    probe=.0001*np.sin(np.arange(model.size)+.4921)
    expected=values(direction_increment(model,z,probe),float(probe[diameter]) if diameter is not None else 0.)
    errors={name:float(np.max(abs(jac[name]@probe-v.ravel()),initial=0.)) for name,v in expected.items()}
    if max(errors.values())>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("Exact scalar-flow geometry columns disagree",errors))
    return dict(W=W,focal=focal,geometry=geometry,ball_center=center,
        jac=jac,ids=ids,weights=weights,audit=errors,z=z)

def pair_jacobian(model,full,pairs):
    if not pairs:return sparse.csc_matrix((0,model.size)),np.zeros(0)
    feet=np.unique(np.asarray([(i,j) for _,i,j,_ in pairs],int).ravel())
    lookup={int(k):i for i,k in enumerate(feet)}
    W,sign=model.pose_six(feet,full);disk=feet<2*model.north_count
    take=feet[disk];z=model.z[take%model.north_count]
    ids,weights=model.carrier.affine_basis(z)
    left=np.asarray([lookup[i] for _,i,j,_ in pairs],int)
    right=np.asarray([lookup[j] for _,i,j,_ in pairs],int)
    ii=np.asarray([i for _,i,j,_ in pairs],int);jj=np.asarray([j for _,i,j,_ in pairs],int)
    kind=np.asarray([k for k,i,j,_ in pairs])
    opp=kind=="opposite";inn=kind=="inner"
    mi=np.where(inn,-model.r,model.r);mj=np.where(opp,-model.r,0.)
    denom=np.where(opp,2*model.r,model.r)
    vector=(full["X"][ii]+mi[:,None]*full["N"][ii]-
        full["X"][jj]-mj[:,None]*full["N"][jj])
    direction=P.unit(vector)
    rhs=np.asarray([gap for _,i,j,gap in pairs])/denom
    rows=[];cols=[];vals=[]
    for slot in range(ids.shape[1]):
        columns=np.full(len(feet),-1,dtype=np.int64);columns[disk]=model.ids[ids[:,slot],0]
        dW=np.zeros_like(W);dW[disk]=flow_column(W[disk],weights[:,:,slot],
            model.carrier.diagonal,model.carrier.center)
        dN=P.normal_derivative(W,sign,dW)
        for indices,multiplier,side in ((left,mi,1.),(right,mj,-1.)):
            col=columns[indices]
            value=-side*P.dot(direction,dW[indices,0]+multiplier[:,None]*dN[indices])/denom
            keep=(col>=0)&(value!=0)
            rows.append(np.flatnonzero(keep));cols.append(col[keep]);vals.append(value[keep])
    slope=np.where(opp,P.dot(direction,full["N"][ii]+full["N"][jj])-2.,
        np.where(inn,-P.dot(direction,full["N"][ii])-1.,P.dot(direction,full["N"][ii])-1.))
    rows.append(np.arange(len(pairs)));cols.append(np.full(len(pairs),model.diameter_parameter_index))
    vals.append(-.1*slope/denom)
    return sparse.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
        shape=(len(pairs),model.size)),rhs

def contact_center_quadratics(model,full,pairs,cfg,pilot):
    selected=[];chosen=set();cutoff=cfg["minimum_reserved_contact_chord_factor"]*model.r
    for row,(kind,i,j,gap) in enumerate(pairs):
        if i==j or np.linalg.norm(full["X"][i]-full["X"][j])<cutoff:continue
        moving=(int(i),int(j)) if kind=="opposite" else (int(i),)
        selected.append((row,kind,moving));chosen.update(moving)
    feet=np.asarray(sorted(chosen),dtype=np.int64);count=len(feet)
    if not count:return dict(jac=sparse.csc_matrix((0,model.size)),feet=feet,
        selected=selected,lookup={},audit_error=0.)
    W,sign=model.pose_six(feet,full)
    focal=FiniteFocalReserve(W,model.r,cfg["focal_radius_upper_bound"],
        tangent_norm_bound=cfg["tangent_frobenius_trust"])
    center=FiniteBallCenterReserve(focal,outward_sign=sign,
        gamma=cfg["initial_center_gamma"],gamma_radius=cfg["initial_center_gamma_radius"])
    if pilot is not None:
        center.choose_majorizers_from_direction(direction_increment_at_feet(model,feet,pilot),
            .1*float(pilot[model.diameter_parameter_index]))
    disk=feet<2*model.north_count;take=feet[disk]
    ids,weights=model.carrier.affine_basis(model.z[take%model.north_count])
    rows=[];cols=[];vals=[]
    for slot in range(ids.shape[1]):
        columns=np.full(count,-1,dtype=np.int64);columns[disk]=model.ids[ids[:,slot],0]
        dW=np.zeros_like(W);dW[disk]=flow_column(W[disk],weights[:,:,slot],
            model.carrier.diagonal,model.carrier.center)
        value=center.linear_fields(dW,0.)["convex_quadratic_coordinates"]
        rr=np.arange(count)[:,None]*7+np.arange(7)[None]
        cc=np.broadcast_to(columns[:,None],rr.shape);keep=(cc>=0)&(value!=0)
        rows.append(rr[keep]);cols.append(cc[keep]);vals.append(value[keep])
    J=sparse.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
        shape=(count*7,model.size))
    J=P.add_column(J,center.linear_fields(np.zeros_like(W),.1)["convex_quadratic_coordinates"],
        model.diameter_parameter_index)
    probe=.0001*np.sin(np.arange(model.size)+.7189)
    exact=center.linear_fields(direction_increment_at_feet(model,feet,probe),
        .1*float(probe[model.diameter_parameter_index]))["convex_quadratic_coordinates"].ravel()
    error=float(np.max(abs(J@probe-exact),initial=0.))
    if error>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("Exact scalar-flow contact-center columns disagree",error))
    return dict(jac=J,feet=feet,selected=selected,lookup={int(k):j for j,k in enumerate(feet)},
        audit_error=error,actual_moving_waist_centers=0,
        waist_radius_variation_still_included=True)

def audit_actual_flow(model,cfg):
    take=np.unique(np.r_[np.linspace(0,len(model.z)-1,49,dtype=int),
        np.argsort(abs(abs(model.z)-np.exp(-model.carrier.sigma*
            (model.carrier.extension+model.carrier.transition))))[:48]])
    z=model.z[take];old=model.field.coefficients.copy()
    probe=.0001*np.sin(np.arange(model.size)+.371)
    direction=model.coefficient_increment(probe)
    base=model.carrier.evaluate(z);expected=actual_increment(model,z,direction)
    errors=[];finite_group=[]
    try:
        for epsilon in (1e-3,3e-4,1e-4):
            model.field.coefficients=old+epsilon*direction;plus=model.carrier.evaluate(z)
            model.field.coefficients=old-epsilon*direction;minus=model.carrier.evaluate(z)
            errors.append(float(np.max(abs((plus-minus)/(2*epsilon)-expected)/np.maximum(1.,abs(expected)))))
            predicted=apply_flow_six(base,epsilon*model.carrier.scalar_six(z,direction),
                model.carrier.diagonal,model.carrier.center)
            finite_group.append(float(np.max(abs(plus-predicted)/np.maximum(1.,abs(base)))))
    finally:model.field.coefficients=old
    if min(errors)>cfg["actual_flow_jet_finite_difference_tolerance"] or max(finite_group)>cfg["actual_affine_gate"]:
        raise ArithmeticError(("The true nonlinear flow jets failed independent checks",errors,finite_group))
    return dict(actual_material_points=len(z),epsilons=[1e-3,3e-4,1e-4],
        exact_parameter_two_jet_derivative_relative_errors=errors,
        exact_finite_flow_group_identity_relative_errors=finite_group,
        actual_parent_field_preserved_without_refitting=True,
        C2_scalar_field_and_fixed_ambient_linear_flow=True,
        global_continuous_transversality_not_inferred_from_finite_samples=True)
