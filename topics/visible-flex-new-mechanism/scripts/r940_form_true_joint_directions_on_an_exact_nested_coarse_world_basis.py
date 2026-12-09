"""New true joint directions use an exact nested coarse subspace of the saved XYZ lattice.

Construction Q and the physical shared Cauchy data are fixed. Comparison
Q and g are separate variables. Every acceptance is repriced with their
full nonlinear values on the retained material bank.
"""
import time
import clarabel
import numpy as np
from scipy import sparse
from regular_disk_caps import CardinalDiskField
from actual_old_world_optimizer import matrices,triplet
from finite_focal_reserve import FiniteFocalReserve
from fixed_core_comparison_maps import layer_rows,compose_layer,coefficient_trust_vector,CompleteTargetWithGradient
from free_complete_radial_comparison import polar_frame,sqrt_matrix

def comparison_jacobians(model,Q,white,material_ids,nmaterial,cells,cutoff_s,cfg):
    n=len(Q);q=Q[:,0];J=Q[:,1:3];M=white@J
    adapter=CompleteTargetWithGradient(model);H,gradient=adapter.at(q,True)
    cols,rows=layer_rows(CardinalDiskField(cells),q,cutoff_s)
    rr=[];cc=[];vv=[]
    for axis in range(2):
        for slot in range(16):
            column=material_ids[cols[:,slot],axis]
            DV=np.zeros((n,2,2));DV[:,:,axis]=rows[:,1:3,slot]
            change=DV@H+H@DV.swapaxes(1,2)+gradient[:,axis]*rows[:,0,slot,None,None]
            values=triplet(M@change@M.swapaxes(1,2))
            ri=3*np.arange(n)[:,None]+np.arange(3)[None,:];ci=np.broadcast_to(column[:,None],ri.shape)
            take=(ci>=0)&(values!=0);rr.append(ri[take]);cc.append(ci[take]);vv.append(values[take])
    material=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,nmaterial))
    s=np.minimum(np.sum(q*q,axis=1),1.);E=polar_frame(q)
    base=model.base.at(q);S=sqrt_matrix(E.swapaxes(1,2)@base@E);B=M@E@S
    basis=np.array([[[1.,0.],[0.,1.]],[[1.,0.],[0.,-1.]],[[0.,1.],[1.,0.]]])
    transform=np.stack([triplet(B@T@B.swapaxes(1,2)) for T in basis],axis=2)
    ri=(3*np.arange(n)[:,None,None]+np.arange(3)[None,:,None]+np.zeros((1,1,3),int)).ravel()
    ci=(3*np.arange(n)[:,None,None]+np.arange(3)[None,None,:]+np.zeros((1,3,1),int)).ravel()
    change=sparse.csc_matrix((transform.ravel(),(ri,ci)),shape=(3*n,3*n))
    metric=(change@model.control_rows(s)).tocsc()
    dt=1e-3;dm=1e-5*np.sin(np.arange(nmaterial)+.273)
    coeff=np.where(material_ids>=0,dm[np.maximum(material_ids,0)],0.)
    plus=compose_layer(Q,dt*coeff,cells,cutoff_s);minus=compose_layer(Q,-dt*coeff,cells,cutoff_s)
    actual=white@(model.pullback(plus)-model.pullback(minus))@white/(2*dt)
    maudit=float(np.max(abs(triplet(actual).ravel()-material@dm)))
    dp=1e-5*np.sin(np.arange(model.nv)+.519);old=model.parameter.copy()
    actual=white@(model.pullback(Q,old+dt*dp)-model.pullback(Q,old-dt*dp))@white/(2*dt)
    gaudit=float(np.max(abs(triplet(actual).ravel()-metric@dp)))
    if max(maudit,gaudit)>cfg["maximum_true_comparison_column_audit"]:
        raise ArithmeticError(("The actual joint comparison columns failed",maudit,gaudit))
    return material,metric,dict(material_column_audit=maudit,full_radial_tensor_column_audit=gaudit)

def cardinal_hessian_control_rows(ids,signs,nworld,cells):
    """True uniform cardinal second-difference controls of the raw XYZ increment.

    These globally bound the Cartesian field before the Cauchy blend.
    The complete blended physical jets retain their own focal constraints.
    """
    side=int(cells)+3
    if ids.shape!=(side*side,3) or signs.shape!=ids.shape:
        raise ArithmeticError("The actual Cartesian coefficient lattice changed")
    grid=np.arange(side*side).reshape(side,side)
    groups=((np.stack((grid[:-2,:],grid[1:-1,:],grid[2:,:]),axis=-1).reshape(-1,3),
             np.array([1.,-2.,1.])),
            (np.stack((grid[:-1,:-1],grid[1:,:-1],grid[:-1,1:],grid[1:,1:]),axis=-1).reshape(-1,4),
             np.array([1.,-1.,-1.,1.])),
            (np.stack((grid[:,:-2],grid[:,1:-1],grid[:,2:]),axis=-1).reshape(-1,3),
             np.array([1.,-2.,1.])))
    rr=[];cc=[];vv=[];offset=0;h=2./cells
    counts=[]
    for nodes,weights in groups:
        count=len(nodes);counts.append(count)
        for axis in range(3):
            columns=ids[nodes,axis];values=signs[nodes,axis]*weights[None,:]*(cells*cells/4.)
            rows=np.broadcast_to(3*(offset+np.arange(count))[:,None]+axis,columns.shape)
            take=(columns>=0)&(values!=0)
            rr.append(rows[take]);cc.append(columns[take]);vv.append(values[take])
        offset+=count
    A=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*offset,nworld))
    A.sum_duplicates()
    keep=np.flatnonzero(np.asarray(abs(A).sum(axis=1)).ravel().reshape(-1,3).sum(axis=1)>0)
    rows=(3*keep[:,None]+np.arange(3)[None,:]).ravel()
    return A[rows].tocsc(),dict(untrimmed_stencils=counts,retained_nonzero_vector_stencils=len(keep),
                              physical_grid_cells=int(cells),Cartesian_knot_spacing=h)

def rescale_finite_radius_columns(f,j,W,r,cfg):
    # The original world columns already use the true local connection.
    # Only the positive quadratic weights change when dr is released.
    actual=FiniteFocalReserve(W,r,r,tangent_norm_bound=cfg["tangent_trust"],
        gamma=cfg["focal_gamma"],gamma_radius=cfg["focal_radius_gamma"])
    scales=np.concatenate((np.repeat(np.sqrt(actual.wb/f.wb)[:,None],2,axis=1),
        np.repeat(np.sqrt(actual.wd/f.wd)[:,None],9,axis=1),
        np.sqrt(actual.wr/f.wr)[:,None]),axis=1).ravel()
    j=dict(j);j["quadratic"]=sparse.diags(scales,format="csc")@j["quadratic"]
    zero=np.zeros_like(W);v=actual.linear_fields(zero,.1)
    diameter_columns=dict(focal=triplet(v["linear_pencil_increment"]).reshape(len(W),6),
                          quadratic=v["convex_quadratic_coordinates"])
    return actual,j,diameter_columns

def nested_cardinal_refinement(coarse_cells,fine_cells):
    """Exact dyadic two-scale inclusion, including the boundary knot support."""
    coarse_cells=int(coarse_cells);fine_cells=int(fine_cells)
    if coarse_cells<4 or fine_cells<=coarse_cells:
        raise ArithmeticError("A genuinely coarser positive lattice is required")
    R=sparse.eye(coarse_cells+3,format="csc");current=coarse_cells
    while current<fine_cells:
        if 2*current>fine_cells:raise ArithmeticError("The actual cell ratio is not a power of two")
        rr=[];cc=[];vv=[]
        for i in range(current+3):
            for k,numerator in enumerate((1,4,6,4,1)):
                j=2*i-3+k
                if 0<=j<2*current+3:
                    rr.append(j);cc.append(i);vv.append(numerator/8.)
        step=sparse.csc_matrix((vv,(rr,cc)),shape=(2*current+3,current+3))
        R=(step@R).tocsc();current*=2
    if current!=fine_cells:raise ArithmeticError("The nested grids did not meet")
    two=sparse.kron(R,R,format="csc")
    sums=np.asarray(two.sum(axis=1)).ravel()
    if np.any(sums<0) or np.any(sums>1+1e-15):
        raise ArithmeticError("The coefficient trust is not preserved by a convex refinement")
    return two

class CoarseAffineDirectionCarrier:
    """The parent world is untouched; only its new affine direction is coarse."""
    def __init__(self,parent,cells):
        self.parent=parent;self.raw=CardinalDiskField(cells)
    def affine_basis(self,z):
        _,H,_,_=self.parent.prepare(z)
        cols,raw=self.raw.rows(z);v=np.stack(raw,axis=1)
        out=H[:,:1,None]*v
        for a in range(2):out[:,1+a]+=H[:,1+a,None]*v[:,0]
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[:,3+k]+=H[:,3+k,None]*v[:,0]+H[:,1+a,None]*v[:,1+b]+H[:,1+b,None]*v[:,1+a]
        return cols,out

def prepare_actual_nested_direction(parent,z,fine_ids,fine_signs,fine_variables,cfg):
    from prior_physical_world import world_variables
    coarse=int(cfg["coarse_world_control_cells"]);fine=int(cfg["world_control_cells"])
    refinement=nested_cardinal_refinement(coarse,fine)
    ids,signs,nworld=world_variables(coarse,0.)
    present=fine_ids>=0
    if len(np.unique(fine_ids[present]))!=fine_variables or np.any(fine_signs[present]!=1):
        raise ArithmeticError("The saved full XYZ variable lattice must be unaliased")
    carrier=CoarseAffineDirectionCarrier(parent,coarse)
    # Audit all six actual blended slots against a genuinely refined fine
    # coefficient field. This tests the new boundary indexing and product
    # derivatives, not an old world or an old optimization proposal.
    probe=1e-6*np.sin(np.arange(nworld)+.237)
    dc=np.where(ids>=0,probe[np.maximum(ids,0)]*signs,0.)
    refined=np.asarray(refinement@dc)
    fine_coeff=np.where(present,refined,0.)
    c,w=carrier.affine_basis(z);coarse_jet=np.einsum("nks,nsc->nkc",w,dc[c])
    c,w=parent.affine_basis(z);fine_jet=np.einsum("nks,nsc->nkc",w,fine_coeff[c])
    error=np.max(abs(coarse_jet-fine_jet),axis=(0,2))
    if float(np.max(error))>2e-10:raise ArithmeticError(("Nested actual six-jet audit failed",error.tolist()))
    report=dict(coarse_cells=coarse,fine_cells=fine,coarse_world_variables=nworld,
        actual_fine_world_variables=fine_variables,refinement_nonzeros=refinement.nnz,
        actual_blended_six_slot_refinement_errors=error.tolist(),
        same_parent_world_is_not_coarsened_or_refitted=True,
        every_accepted_world_is_stored_and_repriced_on_the_original_fine_lattice=True,
        no_previous_cone_or_physical_proposal_replayed=True)
    return carrier,ids,signs,nworld,refinement,report

def propose_true_joint_with_diameter(carrier,z,W,Q,model,white,world_ids,signs,nworld,
                       material_ids,nmaterial,material_cells,cutoff_s,
                       r,D,orientation,ray,old_error,cfg):
    started=time.perf_counter();n=len(z);ng=model.nv
    original_ids=world_ids;original_signs=signs;original_nworld=nworld
    carrier,world_ids,signs,nworld,refinement,nested_report=prepare_actual_nested_direction(
        carrier,z,world_ids,signs,nworld,cfg)
    cfg=dict(cfg);cfg["world_control_cells"]=int(cfg["coarse_world_control_cells"])
    nm=n;nv=nworld+nmaterial+ng+1;mstart=nworld;gstart=nworld+nmaterial;dindex=nv-1
    f,j,G,audit=matrices(carrier,z,W,np.arange(n),white,world_ids,signs,nworld,r,D,orientation,ray,cfg)
    f,j,dcolumn=rescale_finite_radius_columns(f,j,W,r,cfg)
    # Test the newly released dr together with a true affine world
    # increment on these actual spatial jets, without repeating an old solve.
    cols,weights=carrier.affine_basis(z)
    probe=1e-6*np.sin(np.arange(nworld)+.427)
    coefficients=np.where(world_ids>=0,probe[np.maximum(world_ids,0)]*signs,0.)
    delta=np.einsum("nks,nsc->nkc",weights,coefficients[cols]);probeD=-1e-5
    exact=f.linear_fields(delta,.1*probeD)
    joint_column_audit=max(float(np.max(abs((j["focal"]@probe).reshape(n,6)+probeD*dcolumn["focal"]-
                                           triplet(exact["linear_pencil_increment"]).reshape(n,6)))),
                           float(np.max(abs((j["quadratic"]@probe).reshape(n,12)+probeD*dcolumn["quadratic"]-
                                           exact["convex_quadratic_coordinates"]))))
    finite_radius_audit=f.actual_step_report(delta,.1*probeD)
    if joint_column_audit>2e-9 or finite_radius_audit["trust_or_radius_failures"] or finite_radius_audit["minimum_proved_matrix_difference"]< -2e-10 or finite_radius_audit["inner_pass_but_actual_fail"]:
        raise ArithmeticError(("The true physical/radius finite columns failed",joint_column_audit,finite_radius_audit))
    jm,jg,caudit=comparison_jacobians(model,Q,white,material_ids,nmaterial,material_cells,cutoff_s,cfg)
    target_jac=sparse.hstack((sparse.csc_matrix((3*n,nworld)),jm,jg,sparse.csc_matrix((3*n,1))),format="csc")
    fepi=nv;mepi=nv+n;total=nv+2*n+2;eps=total-2;geo=total-1
    blocks=[];rhs=[];cones=[]
    def block(a,b,cone):
        blocks.append(a);rhs.append(np.asarray(b).ravel());cones.extend(cone)
    def extend(a):return sparse.hstack((a,sparse.csc_matrix((a.shape[0],total-a.shape[1]))),format="csc")
    q=sparse.hstack((j["focal"],sparse.csc_matrix((6*n,nmaterial+ng)),sparse.csc_matrix(dcolumn["focal"].reshape(-1,1))),format="csc").tocoo()
    rr=np.r_[q.row,6*np.arange(n),6*np.arange(n)+3,6*np.arange(n),6*np.arange(n)+3]
    cc=np.r_[q.col,fepi+np.arange(n),fepi+np.arange(n),np.full(2*n,geo)]
    vv=np.r_[-q.data,np.ones(2*n),-np.ones(2*n)]
    block(sparse.csc_matrix((vv,(rr,cc)),shape=(6*n,total)),
          triplet(f.base-cfg["desired_focal_margin"]*np.eye(2)[None,None]),
          [clarabel.SecondOrderConeT(3) for _ in range(2*n)])
    def square_epigraph(key,width,count,start,scale):
        raw=j[key]
        if key=="quadratic":
            raw=sparse.hstack((raw,sparse.csc_matrix((width*n,nmaterial+ng)),sparse.csc_matrix(dcolumn[key].reshape(-1,1))),format="csc")
        q=raw.tocoo()
        rr=np.r_[(width+2)*(q.row//width)+2+q.row%width,(width+2)*np.arange(count),(width+2)*np.arange(count)+1]
        cc=np.r_[q.col,start+np.arange(count),start+np.arange(count)]
        vv=np.r_[-2*np.sqrt(scale)*q.data,-np.ones(2*count)]
        b=np.zeros((count,width+2));b[:,0]=scale;b[:,1]=-scale
        block(sparse.csc_matrix((vv,(rr,cc)),shape=((width+2)*count,total)),
              b,[clarabel.SecondOrderConeT(width+2) for _ in range(count)])
    square_epigraph("quadratic",12,n,fepi,cfg["focal_epigraph_scale"])
    gm=triplet(G);eye=np.array([1.,0.,0.])
    physical=sparse.hstack((j["metric"],sparse.csc_matrix((3*n,nmaterial+ng+1))),format="csc")
    for side in (-1,1):
        # Upper: (1+eps)I-G-dGphysical+(1+old_error)dGtarget-qI >=0.
        # Lower: G+dGphysical-(1-eps)I-(1-old_error)dGtarget >=0.
        # The omitted mixed eps*target and map nonlinearities are repriced
        # on the entire actual bank before any acceptance.
        combined=(side*physical-side*(1+side*old_error)*target_jac).tocoo()
        rr=[combined.row,3*np.arange(n)];cc=[combined.col,np.full(n,eps)];vv=[combined.data,-np.ones(n)]
        if side==1:
            rr.append(3*np.arange(n));cc.append(mepi+np.arange(n));vv.append(np.ones(n))
        A=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,total))
        block(A,side*(eye-gm),[clarabel.SecondOrderConeT(3) for _ in range(n)])
    square_epigraph("metric_tangent",6,n,mepi,cfg["metric_epigraph_scale"])
    for key,width,limit in (("world",3,cfg["world_trust"]),("tangent",6,cfg["tangent_trust"])):
        q=j[key].tocoo();b=np.zeros((n,width+1));b[:,0]=limit
        A=sparse.csc_matrix((-q.data,((width+1)*(q.row//width)+1+q.row%width,q.col)),shape=((width+1)*n,total))
        block(A,b,[clarabel.SecondOrderConeT(width+1) for _ in range(n)])
    hessian_report=None
    if cfg.get("world_Hessian_control_trust",0)>0:
        HC,hessian_report=cardinal_hessian_control_rows(world_ids,signs,nworld,cfg["world_control_cells"])
        count=HC.shape[0]//3;hq=HC.tocoo()
        hb=np.zeros((count,4));hb[:,0]=cfg["world_Hessian_control_trust"]
        HA=sparse.csc_matrix((-hq.data,(4*(hq.row//3)+1+hq.row%3,hq.col)),shape=(4*count,total))
        block(HA,hb,[clarabel.SecondOrderConeT(4) for _ in range(count)])
        hessian_report["raw_Cartesian_second_derivative_vector_trust"]=cfg["world_Hessian_control_trust"]
        hessian_report["not_a_substitute_for_the_blended_physical_focal_cones"]=True
    q=j["world"].tocoo();b=np.empty((n,4));b[:,0]=D/2;b[:,1:]=W[:,0]
    point_rows=np.r_[4*(q.row//3)+1+q.row%3,4*np.arange(n)]
    point_cols=np.r_[q.col,np.full(n,dindex)]
    point_values=np.r_[-q.data,-.5*np.ones(n)]
    block(sparse.csc_matrix((point_values,(point_rows,point_cols)),shape=(4*n,total)),
          b,[clarabel.SecondOrderConeT(4) for _ in range(n)])
    N=orientation*f.normal;support=np.sum(N*(W[:,0]-r*N)*ray,axis=1)
    a=cfg["tangent_trust"];u=a/(1-a)
    remainder=np.linalg.norm((W[:,0]-2*r*N)*ray,axis=1)*(a*u+.5*u*u)+np.max(ray)*(cfg["world_trust"]*u+r*u*u)
    # Radius is allowed to decrease only. Keep a uniform finite bound for
    # the extra dr*(Nnew.A.Nnew-N.A.N) cross term as well.
    remainder+=.1*cfg["diameter_step_trust"]*np.max(ray)*(2*u+u*u)
    dsupport=-.1*np.sum(N*N*ray,axis=1)
    jsupport=sparse.hstack((j["support"],sparse.csc_matrix((n,nmaterial+ng)),
                           sparse.csc_matrix(dsupport[:,None])),format="csc")
    block(extend(-jsupport),support-remainder-cfg["support_floor"],[clarabel.NonnegativeConeT(n)])
    # One global radial tensor: a cone for each true control, not per-point
    # independently chosen SPD matrices.
    control=model.control_map.tocoo()
    A=sparse.csc_matrix((-control.data,(control.row,gstart+control.col)),shape=(3*model.count,total))
    oldcontrols=triplet(model.controls())
    block(A,oldcontrols-cfg["positive_control_floor"]*eye,[clarabel.SecondOrderConeT(3) for _ in range(model.count)])
    radial=np.unique(np.r_[0.,np.linspace(1e-4,1.,cfg["curvature_radial_points"]),np.unique(model.knots),np.unique(model.base.density.model.knots)])
    radial=radial[(radial>=0)&(radial<=1)]
    K,JK,kaudit=model.curvature_jacobian(radial);kk=sparse.coo_matrix(JK)
    Jwide=sparse.csc_matrix((kk.data,(kk.row,gstart+kk.col)),shape=(len(radial),total))
    bound=cfg["curvature_safety_factor"]/r**2
    dKbound=sparse.csc_matrix((np.full(len(radial),.2*cfg["curvature_safety_factor"]/r**3),
                             (np.arange(len(radial)),np.full(len(radial),dindex))),shape=(len(radial),total))
    # c/r^2 is convex in r. Its tangent is a lower bound; nonlinear
    # target curvature and the actual new radius are still fully repriced.
    block(sparse.vstack((Jwide+dKbound,-Jwide+dKbound),format="csc"),
          np.r_[bound-K,bound+K],[clarabel.NonnegativeConeT(2*len(radial))])
    trust_map=coefficient_trust_vector(material_ids,material_cells,cutoff_s,cfg["material_trust"])
    trust=np.r_[np.full(nworld,cfg["coefficient_trust"]),trust_map,np.full(ng,cfg["metric_parameter_trust"]),cfg["diameter_step_trust"]]
    box=sparse.hstack((sparse.eye(nv,format="csc"),sparse.csc_matrix((nv,total-nv))),format="csc")
    erow=sparse.csc_matrix(([-1.],([0],[eps])),shape=(1,total));grow=sparse.csc_matrix(([1.],([0],[geo])),shape=(1,total))
    drow=sparse.csc_matrix(([1.],([0],[dindex])),shape=(1,total))
    linear=sparse.vstack((box,-box,erow,-grow,grow,drow,-drow),format="csc")
    block(linear,np.r_[trust,trust,0.,0.,cfg["maximum_focal_epigraph"],0.,D-cfg["minimum_diameter_bound"]],
          [clarabel.NonnegativeConeT(2*nv+5)])
    A=sparse.vstack(blocks,format="csc");b=np.concatenate(rhs)
    objective=np.zeros(total);objective[eps]=1.;objective[geo]=cfg["geometry_objective_weight"]
    diameter_reward=float(cfg.get("diameter_objective_weight",0.))
    if not np.isfinite(diameter_reward) or diameter_reward<0:
        raise ArithmeticError("The true diameter reward must be finite and nonnegative")
    # dD<=0 is already an explicit cone constraint. This positive coefficient
    # rewards an actual smaller physical diameter, with r following dD/10.
    # The full nonlinear point, focal, map and common-metric gates still decide.
    objective[dindex]=diameter_reward
    objective[fepi:mepi]=1e-9;objective[mepi:eps]=1e-9
    diag=np.r_[np.full(nworld,1e-7),np.full(nmaterial,1e-5),np.full(ng,1e-5),1e-5,np.zeros(total-nv)]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    if hasattr(settings,"time_limit"):settings.time_limit=cfg["maximum_proposal_seconds"]
    answer=clarabel.DefaultSolver(sparse.diags(diag,format="csc"),objective,A,b,cones,settings).solve()
    report=dict(status=str(answer.status),working_geometry_points=n,working_metric_points=n,
                actual_nested_physical_direction=nested_report,
                actual_diameter_objective_weight=diameter_reward,diameter_reward_does_not_replace_any_nonlinear_gate=True,
                world_variables=nworld,material_variables=nmaterial,global_radial_metric_variables=ng,diameter_variables=1,
                current_diameter_bound=D,current_normal_radius=r,radius_diameter_derivative=.1,
                diameter_step_trust=cfg["diameter_step_trust"],minimum_diameter_bound=cfg["minimum_diameter_bound"],
                cone_rows=A.shape[0],nonzeros=A.nnz,actual_world_column_audit=audit,
                actual_joint_physical_radius_column_audit=joint_column_audit,actual_finite_radius_audit=finite_radius_audit,whole_raw_increment_Hessian_controls=hessian_report,**caudit,
                actual_curvature_column_audit=kaudit,curvature_radial_points=len(radial),
                proposal_seconds=time.perf_counter()-started)
    if answer.x is None:return None,report
    x=np.asarray(answer.x)
    if not np.all(np.isfinite(x)):return None,report
    slack=b-A@x;offset=0;violation=0.
    for cone in cones:
        v=slack[offset:offset+cone.dim];offset+=cone.dim
        violation=max(violation,float(np.linalg.norm(v[1:])-v[0] if isinstance(cone,clarabel.SecondOrderConeT) else -np.min(v)))
    report.update(raw_cone_violation=violation,complete_relative_Gram_epigraph=float(x[eps]),
                  focal_relaxation_epigraph=float(x[geo]),solver_iterations=int(answer.iterations),
                  no_solver_optimality_claimed=True)
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    coarse_coefficients=np.where(world_ids>=0,x[np.maximum(world_ids,0)]*signs,0.)
    fine_coefficients=np.asarray(refinement@coarse_coefficients)
    actual_fine_increment=np.zeros(original_nworld)
    active=original_ids>=0
    actual_fine_increment[original_ids[active]]=fine_coefficients[active]/original_signs[active]
    report["maximum_actual_fine_coefficient_increment"]=float(np.max(abs(actual_fine_increment)))
    if report["maximum_actual_fine_coefficient_increment"]>cfg["coefficient_trust"]+2e-10:
        raise ArithmeticError("The actual fine increment exceeded the original coefficient trust")
    return dict(world=actual_fine_increment,material=x[mstart:gstart],metric=x[gstart:dindex],diameter=float(x[dindex])),report
