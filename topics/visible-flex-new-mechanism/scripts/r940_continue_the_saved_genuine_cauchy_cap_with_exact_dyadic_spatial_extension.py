"""Continue the saved genuine-shoulder world in a strictly larger physical spline space.

Only this new physical representation is optimized. Q64, all sixteen
complete material layers and the full target are retained. Every numerical
world two-jet is differentiated from one position interpolant. The error
from that interpolant to the exact Cauchy reference is reported separately.
"""
import gc,hashlib,json,math,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from actual_local_world import ExactPrimitiveGamma,geometry
from actual_old_world_optimizer import matrices,triplet,transform_six,invsqrt,prices
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier,outer_fit

def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,data):Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
def scalars(d):return {k:float(v) for k,v in d.items() if np.isscalar(v)}
def refine_cardinal_once(cells,coeff):
    """The exact cubic cardinal two-scale identity, with no interpolation."""
    side=cells+3;newside=2*cells+3
    R=np.zeros((newside,side))
    for j in range(side):
        for k,w in enumerate((1,4,6,4,1)):
            i=2*j-3+k
            if 0<=i<newside:R[i,j]+=w/8
    if np.max(abs(R.sum(axis=1)-1))!=0:raise ArithmeticError("The exact refinement partition changed")
    a=np.asarray(coeff).reshape(side,side,3)
    return np.einsum("ia,jb,abc->ijc",R,R,a).reshape(newside**2,3)

def world_variables(cells,central):
    side=cells+3;ids=np.full((side,side,3),-1,int);sg=np.zeros_like(ids,float);nv=0
    def distance(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    for i in range(side):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(side):
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            radius2=distance(x0,x1)**2+distance(y0,y1)**2
            if central**2<=radius2<1:
                ids[i,j]=np.arange(nv,nv+3);sg[i,j]=1.;nv+=3
    return ids.reshape(-1,3),sg.reshape(-1,3),nv
def merit(g,r,D,floor):
    if g is None:return 1e100
    return max(0.,g["maximum_focal_ratio"]-1,(g["maximum_centered_point_diameter"]-D)/D,
               (floor-g["minimum_support"])/r)
def new_bank(nr,na,offset=0.):
    rad=(np.arange(nr)+1.)/nr
    angle=2*np.pi*(np.arange(na)+offset)/na
    return np.r_[0j,(rad[:,None]*np.exp(1j*angle)).ravel()]
def hot(g):
    return np.unique(np.r_[np.argsort(g["focal"])[-512:],np.argsort(g["relative_error"])[-1024:],
        np.argsort(g["point"])[-128:],np.argsort(g["support"])[:128]])

def propose_joint(carrier,z,W,metric_ids,target_white,ids,sg,nv,r,D,orientation,ray,cfg):
    began=time.perf_counter();n=len(z);nm=len(metric_ids)
    f,j,G,audit=matrices(carrier,z,W,metric_ids,target_white,ids,sg,nv,r,D,orientation,ray,cfg)
    fepi=nv;mepi=nv+n;total=nv+n+nm+2;eps=total-2;geo=total-1
    blocks=[];rhs=[];cones=[]
    def block(a,b,cone):
        blocks.append(a);rhs.append(np.asarray(b).ravel());cones.extend(cone)
    q=j["focal"].tocoo()
    rr=np.r_[q.row,6*np.arange(n),6*np.arange(n)+3,6*np.arange(n),6*np.arange(n)+3]
    cc=np.r_[q.col,fepi+np.arange(n),fepi+np.arange(n),np.full(2*n,geo)]
    vv=np.r_[-q.data,np.ones(2*n),-np.ones(2*n)]
    block(sparse.csc_matrix((vv,(rr,cc)),shape=(6*n,total)),
        triplet(f.base-cfg["desired_focal_margin"]*np.eye(2)[None,None]),
        [clarabel.SecondOrderConeT(3) for _ in range(2*n)])
    def square_epigraph(key,width,nn,start,scale):
        q=j[key].tocoo()
        rr=np.r_[(width+2)*(q.row//width)+2+q.row%width,(width+2)*np.arange(nn),(width+2)*np.arange(nn)+1]
        cc=np.r_[q.col,start+np.arange(nn),start+np.arange(nn)]
        vv=np.r_[-2*np.sqrt(scale)*q.data,-np.ones(2*nn)]
        b=np.zeros((nn,width+2));b[:,0]=scale;b[:,1]=-scale
        block(sparse.csc_matrix((vv,(rr,cc)),shape=((width+2)*nn,total)),b,[clarabel.SecondOrderConeT(width+2) for _ in range(nn)])
    square_epigraph("quadratic",12,n,fepi,cfg["focal_epigraph_scale"])
    gm=triplet(G);eye=np.array([1.,0.,0.])
    for side in (-1,1):
        # side=+1: (1+epsilon-q_m)I-G-dG >=0.
        # side=-1: G+dG-(1-epsilon)I >=0; the true quadratic is PSD.
        q=j["metric"].tocoo();rr=[q.row,3*np.arange(nm)];cc=[q.col,np.full(nm,eps)];vv=[side*q.data,-np.ones(nm)]
        if side==1:
            rr.append(3*np.arange(nm));cc.append(mepi+np.arange(nm));vv.append(np.ones(nm))
        A=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*nm,total))
        block(A,side*(eye-gm),[clarabel.SecondOrderConeT(3) for _ in range(nm)])
    square_epigraph("metric_tangent",6,nm,mepi,cfg["metric_epigraph_scale"])
    for key,width,limit in (("world",3,cfg["world_trust"]),("tangent",6,cfg["tangent_trust"])):
        q=j[key].tocoo();b=np.zeros((n,width+1));b[:,0]=limit
        block(sparse.csc_matrix((-q.data,((width+1)*(q.row//width)+1+q.row%width,q.col)),shape=((width+1)*n,total)),
            b,[clarabel.SecondOrderConeT(width+1) for _ in range(n)])
    q=j["world"].tocoo();b=np.empty((n,4));b[:,0]=D/2;b[:,1:]=W[:,0]
    block(sparse.csc_matrix((-q.data,(4*(q.row//3)+1+q.row%3,q.col)),shape=(4*n,total)),b,[clarabel.SecondOrderConeT(4) for _ in range(n)])
    N=orientation*f.normal;support=np.sum(N*(W[:,0]-r*N)*ray,axis=1)
    a=cfg["tangent_trust"];u=a/(1-a)
    remainder=np.linalg.norm((W[:,0]-2*r*N)*ray,axis=1)*(a*u+.5*u*u)+np.max(ray)*(cfg["world_trust"]*u+r*u*u)
    pad=total-nv
    sm=sparse.hstack((-j["support"],sparse.csc_matrix((n,pad))),format="csc")
    box=sparse.hstack((sparse.eye(nv,format="csc"),sparse.csc_matrix((nv,pad))),format="csc")
    erow=sparse.csc_matrix(([-1.],([0],[eps])),shape=(1,total))
    grow=sparse.csc_matrix(([1.],([0],[geo])),shape=(1,total))
    linear=sparse.vstack((sm,box,-box,erow,-grow,grow),format="csc")
    b=np.r_[support-remainder-cfg["support_floor"],np.full(2*nv,cfg["coefficient_trust"]),0.,0.,cfg["maximum_focal_epigraph"]]
    block(linear,b,[clarabel.NonnegativeConeT(len(b))])
    A=sparse.vstack(blocks,format="csc");b=np.concatenate(rhs)
    objective=np.zeros(total);objective[eps]=1.;objective[geo]=cfg["geometry_objective_weight"];objective[fepi:mepi]=1e-9;objective[mepi:eps]=1e-9
    P=sparse.diags(np.r_[np.full(nv,1e-7),np.zeros(total-nv)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    answer=clarabel.DefaultSolver(P,objective,A,b,cones,settings).solve()
    report=dict(status=str(answer.status),working_geometry_points=n,working_metric_points=nm,world_variables=nv,
        cone_rows=A.shape[0],nonzeros=A.nnz,actual_world_column_audit=audit,proposal_seconds=time.perf_counter()-began)
    if answer.x is None or str(answer.status) not in ("Solved","AlmostSolved"):return None,report
    x=np.asarray(answer.x);slack=b-A@x;offset=0;violation=0.
    for cone in cones:
        v=slack[offset:offset+cone.dim];offset+=cone.dim
        value=np.linalg.norm(v[1:])-v[0] if isinstance(cone,clarabel.SecondOrderConeT) else -np.min(v)
        violation=max(violation,float(value))
    report.update(raw_cone_violation=violation,complete_relative_Gram_epigraph=float(x[eps]),focal_relaxation_epigraph=float(x[geo]),solver_iterations=int(answer.iterations))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    return x[:nv],report

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","primitive","target","layers","bridge"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("A fixed actual input changed: "+key)
    shoulder_hashes={member:sha(root/member) for member in (cfg["shoulder_member"],cfg["comparison_shoulder_member"])}
    emit("ACTUAL_RETAINED_CONCENTRATED_SHOULDER_MEMBERS",sha256=shoulder_hashes)
    with np.load(root/cfg["world_member"],allow_pickle=False) as f:data={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["layers_member"],allow_pickle=False) as f:layers={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["bridge_member"],allow_pickle=False) as f:
        bridge={k:np.asarray(f[k]) for k in f}
    for key in ("material_chart_coefficients","material_chart_cells","material_map_composition_json","period","extension","transition"):
        if not np.array_equal(data[key],bridge[key]):raise ArithmeticError("The compact original material bridge differs: "+key)
    chart=CompleteMaterialChart(data,layers)
    check=chart.six(bridge["reference_points"])
    if np.max(abs(check-bridge["reference_complete_Q"]))>3e-9:
        raise ArithmeticError("The complete retained sixteen-layer map did not restore")
    target,R=load_target(root,cfg,data)
    coordinates=CanonicalNegativeCoordinates(target,R,cfg["lambda"],.45)
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"]);height=float(data["h"])+float(data["extension"])
    shoulder=PositionShoulder(root/cfg["shoulder_member"],gamma,height)
    node_audit=shoulder.node_audit()
    if max(node_audit)>2e-7:raise ArithmeticError(("The one-position Hermite field differs at its six prescribed traces",node_audit))
    if sha(root/cfg["continued_world_member"])!=cfg["continued_world_sha256"]:
        raise ArithmeticError("The actual saved successor world changed")
    previous=json.loads((root/cfg["continued_summary_member"]).read_text())
    with np.load(root/cfg["continued_world_member"],allow_pickle=False) as f:
        parent={k:np.asarray(f[k]) for k in f}
    for key,want in (("fixed_target_sha256",cfg["target_sha256"]),
                     ("retained_complete_material_layers_sha256",cfg["layers_sha256"]),
                     ("original_Q64_bridge_sha256",cfg["bridge_sha256"]),
                     ("exact_waist_primitive_sha256",cfg["primitive_sha256"])):
        if str(parent[key])!=want:raise ArithmeticError("The frozen world construction changed: "+key)
    if str(parent["shoulder_sha256"])!=shoulder_hashes[cfg["shoulder_member"]] or float(parent["exact_Cauchy_height"])!=height:
        raise ArithmeticError("The saved Cauchy world construction changed")
    if int(parent["free_world_cells"])!=32 or int(parent["outer_base_cells"])!=64:
        raise ArithmeticError("This new dyadic extension must start from the actual 32+64 parent")
    old_free=CardinalDiskField(32,parent["free_world_coefficients"])
    refined=refine_cardinal_once(32,parent["free_world_coefficients"])
    refined_field=CardinalDiskField(64,refined)
    refinement_error=np.max(abs(old_free.evaluate(bridge["reference_points"])-refined_field.evaluate(bridge["reference_points"])),axis=(0,2))
    if np.max(refinement_error)>2e-8:raise ArithmeticError(("The nested cubic identity failed",refinement_error.tolist()))
    base=parent["outer_base_coefficients"]+refined
    field=AdditiveCartesianField(64,base,cfg["free_world_cells"])
    begin=float(parent["blend_core"]);end=float(parent["blend_end"])
    if begin!=.02 or end!=.45:raise ArithmeticError("The saved fixed Cauchy core changed")
    carrier=GenuineShoulderCarrier(field,chart,coordinates,shoulder,begin,end)
    arrays=[new_bank(*cfg["whole_new_grid"]),bridge["reference_points"],parent["complete_new_working_points"]]
    for member in (cfg["continued_witness_member"],cfg["continued_independent_witness_member"]):
        with np.load(root/member,allow_pickle=False) as f:
            arrays.append(np.asarray(f["material_points"]))
            if "working_points" in f:arrays.append(np.asarray(f["working_points"]))
    with np.load(root/cfg["old_witness_member"],allow_pickle=False) as f:
        arrays.extend(np.asarray(f[k]) for k in ("working_material_points","worst_metric_material_points",
                      "worst_focal_material_points","worst_point_ball_material_points"))
    with np.load(root/cfg["independent_focal_member"],allow_pickle=False) as f:arrays.append(np.asarray(f["material_points"]))
    z=np.unique(np.concatenate(arrays));N=len(z);Q=chart.six(z);white=invsqrt(target.pullback(Q))
    global_depth=coordinates.depth(np.sum(Q[:,0]**2,axis=1))
    r=float(cfg["normal_radius"]);D=float(cfg["diameter_bound"]);orientation=float(data["outward_sign"])
    ray=np.asarray(cfg["positive_ray_numerators"],float)/2**20
    candidates=[];fit_report=dict(no_initializer_repeated=True,parent_sha256=cfg["continued_world_sha256"])
    same_position_difference=np.asarray(previous["independent_Cauchy_grid_six_difference"])
    derivative_audit=previous["physical_first_second_derivative_audit"]
    emit("ACTUAL_SAVED_GENUINE_SHOULDER_WORLD_EXTENDED_BY_THE_EXACT_CARDINAL_IDENTITY",
         parent_sha256=cfg["continued_world_sha256"],old_free_cells=32,new_free_cells=64,
         six_slot_refinement_error=refinement_error.tolist(),
         exact_unaltered_world_before_new_proposal=True,
         unchanged_central_radius=cfg["free_physical_central_radius"],
         construction_Q_and_g_frozen=True)
    W=carrier.evaluate(z);state=prices(W,white,N,r,D,orientation,ray)
    initial=scalars(state);initial["geometry_merit"]=merit(state,r,D,cfg["support_floor"])
    core=global_depth<=begin
    initial["immutable_numerical_core_focal_ratio"]=float(1+np.max(state["focal"][core]))
    initial["immutable_numerical_core_Gram_error"]=float(np.max(state["relative_error"][core]))
    core_bad=initial["immutable_numerical_core_focal_ratio"]>1+cfg["maximum_finite_geometry_violation"]
    ids,sg,nv=world_variables(field.cells,cfg["free_physical_central_radius"])
    old_work=np.searchsorted(z,parent["complete_new_working_points"])
    if not np.array_equal(z[old_work],parent["complete_new_working_points"]):
        raise ArithmeticError("A retained actual working foot was dropped")
    work=np.unique(np.r_[np.arange(0,N,cfg["initial_stride"]),old_work,hot(state)])
    history=[];accepted=0
    def snapshot():
        dataout=dict(outer_base_cells=np.asarray(field.base.cells),outer_base_coefficients=field.base.coefficients,
            free_world_cells=np.asarray(field.cells),free_world_coefficients=field.coefficients,
            shoulder_member=np.asarray(cfg["shoulder_member"]),shoulder_sha256=np.asarray(shoulder_hashes[cfg["shoulder_member"]]),
            comparison_shoulder_member=np.asarray(cfg["comparison_shoulder_member"]),comparison_shoulder_sha256=np.asarray(shoulder_hashes[cfg["comparison_shoulder_member"]]),
            blend_core=np.asarray(begin),blend_end=np.asarray(end),exact_Cauchy_height=np.asarray(height),
            normal_radius=np.asarray(r),diameter_bound=np.asarray(D),outward_sign=np.asarray(orientation),
            positive_ray_numerators=np.asarray(cfg["positive_ray_numerators"]),fixed_target_sha256=np.asarray(cfg["target_sha256"]),
            retained_complete_material_layers_sha256=np.asarray(cfg["layers_sha256"]),
            original_Q64_bridge_sha256=np.asarray(cfg["bridge_sha256"]),initial_world_seed_sha256=np.asarray(cfg["world_sha256"]),
            exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),complete_new_working_points=z[work],
            accepted_new_world_steps=np.asarray(int(parent["accepted_new_world_steps"])+accepted),
            immediate_parent_world_sha256=np.asarray(cfg["continued_world_sha256"]),
            new_world_steps_in_this_continuation=np.asarray(accepted),numerical_world_is_one_position_interpolant=np.asarray(True),
            exact_Cauchy_reference_error_still_requires_certification=np.asarray(True))
        np.savez_compressed(out/"actual-genuine-quartic-shoulder-and-Cartesian-cap-world.npz",**dataout)
        worst=hot(state)
        np.savez_compressed(out/"actual-new-Cauchy-cap-full-witnesses.npz",material_points=z[worst],
                           complete_relative_errors=state["relative_error"][worst],focal_ratios=1+state["focal"][worst],
                           world_points=W[worst,0],working_points=z[work])
        save(out/"actual-new-Cauchy-cap-history.json",history)
    snapshot();emit("ACTUAL_NEW_CAUCHY_CAP_WORLD_START",**initial,full_points=N,free_full_XYZ_world_variables=nv)
    if core_bad:emit("IMMUTABLE_NUMERICAL_CORE_REQUIRES_RESOLVING_ITS_CAUCHY_INTERPOLATION_ERROR",**initial)
    for iteration in range(0 if core_bad else cfg["maximum_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        current_merit=merit(state,r,D,cfg["support_floor"]);current_error=state["complete_relative_Gram_error"]
        local=dict(cfg);local["maximum_focal_epigraph"]=0. if current_merit<=cfg["maximum_finite_geometry_violation"] else 1.1*current_merit+.001
        coeff=field.coefficients.copy();workQ=chart.six(z[work]);workwhite=invsqrt(target.pullback(workQ))
        direction,report=propose_joint(carrier,z[work],W[work],np.arange(len(work)),workwhite,
                                       ids,sg,nv,r,D,orientation,ray,local)
        record=dict(iteration=iteration,parent_geometry_merit=current_merit,parent_complete_Gram_error=current_error,proposal=report)
        history.append(record)
        if direction is None:
            record["accepted"]=False;snapshot();emit("ACTUAL_NEW_CAUCHY_CAP_WORLD_PROPOSAL",**record);break
        delta=np.where(ids>=0,np.asarray(direction)[np.maximum(ids,0)]*sg,0.)
        np.savez_compressed(out/("actual-new-Cauchy-cap-direction-%03d.npz"%iteration),
                            world_coefficient_increment=delta,working_points=z[work],parent_free_coefficients=coeff)
        trials=[];failure=[];chosen=None
        for power in range(cfg["line_search_steps"]):
            alpha=2.**(-power);field.coefficients=coeff+alpha*delta
            trialW=carrier.evaluate(z);trial=prices(trialW,white,N,r,D,orientation,ray)
            if trial is None:
                trials.append(dict(step=alpha,immersed=False));continue
            gm=merit(trial,r,D,cfg["support_floor"]);er=trial["complete_relative_Gram_error"]
            rec=dict(step=alpha,geometry_merit=gm,**scalars(trial));trials.append(rec)
            if current_merit<=cfg["maximum_finite_geometry_violation"]:
                good=gm<=cfg["maximum_finite_geometry_violation"] and er<current_error-cfg["minimum_Gram_decrease"]
            else:
                good=(gm<current_merit-cfg["minimum_geometry_decrease"] and
                      er<=current_error+cfg["maximum_metric_cost_for_geometry_repair"] and
                      er+cfg["geometry_objective_weight"]*gm<current_error+cfg["geometry_objective_weight"]*current_merit-1e-6)
            if good:chosen=(trialW,trial,alpha);break
            failure.extend(hot(trial).tolist())
        record["actual_trials"]=trials
        if chosen is None:
            field.coefficients=coeff;record["accepted"]=False
            more=np.setdiff1d(np.unique(failure),work);work=np.unique(np.r_[work,more])
            record["new_failed_true_points"]=len(more);snapshot();emit("ACTUAL_NEW_CAUCHY_CAP_WORLD_PROPOSAL",**record)
            if len(more)==0:break
            continue
        W,state,alpha=chosen;accepted+=1;record["accepted"]=True;record["accepted_step"]=alpha
        work=np.unique(np.r_[work,hot(state)]);snapshot()
        emit("ACTUAL_NEW_CAUCHY_CAP_WORLD_ACCEPTED",**record)
    fine=new_bank(*cfg["independent_final_grid"],offset=.419)
    fineQ=chart.six(fine);finewhite=invsqrt(target.pullback(fineQ));fineW=carrier.evaluate(fine)
    fineprice=prices(fineW,finewhite,len(fine),r,D,orientation,ray)
    extra=hot(fineprice);np.savez_compressed(out/"independent-new-Cauchy-cap-witnesses.npz",
          material_points=fine[extra],complete_relative_errors=fineprice["relative_error"][extra],
          focal_ratios=1+fineprice["focal"][extra])
    result=dict(actual_accepted_world_steps=accepted,initial=initial,final=scalars(state),
        final_geometry_merit=merit(state,r,D,cfg["support_floor"]),whole_new_points=N,
        independent_new_points=len(fine),independent=scalars(fineprice),
        independent_geometry_merit=merit(fineprice,r,D,cfg["support_floor"]),
        selected_blend=[begin,end],candidates=candidates,outer_fit=fit_report,node_six_audit=node_audit,
        independent_Cauchy_grid_six_difference=same_position_difference.tolist(),
        physical_first_second_derivative_audit=derivative_audit,
        derivative_audit_is_inherited_for_the_unchanged_position_algorithm=True,
        exact_dyadic_refinement_six_audit=refinement_error.tolist(),
        immediate_parent_world_sha256=cfg["continued_world_sha256"],
        total_world_steps=int(parent["accepted_new_world_steps"])+accepted,full_free_XYZ_variables=nv,
        fixed_complete_material_chart_and_full_target=True,all_position_derivatives_from_one_function=True,
        exact_Cauchy_reference_error_requires_separate_certification=True,
        no_old_continuous_geometry_certificate_inherited=True,continuous_completion_claimed=False,
        actual_new_world_sha256=sha(out/"actual-genuine-quartic-shoulder-and-Cartesian-cap-world.npz"),
        shoulder_member_sha256=shoulder_hashes,wall_seconds=time.perf_counter()-began)
    save(out/"actual-new-Cauchy-cap-summary.json",result);emit("ACTUAL_NEW_CAUCHY_CAP_WORLD_RESULT",**result)

if __name__=="__main__":main()
