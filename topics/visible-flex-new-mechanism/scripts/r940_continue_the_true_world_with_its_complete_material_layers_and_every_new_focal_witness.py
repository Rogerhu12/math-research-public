"""Continue the actual world after its complete, globally invertible material layers.

Every optimization variable changes an actual three-component Cartesian
spline coefficient. The true target Q64 pullback is fixed. Both relative
Gram inequalities use complete 2x2 matrix cones; the upper one pays the exact
quadratic tangent remainder. Both focal signs, point ball and positive-flow
support are constrained simultaneously. Accept only a complete finite reprice.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from finite_focal_reserve import FiniteFocalReserve,transform_six,triplet
from actual_local_world import ExactPrimitiveGamma,geometry
from actual_radial_tensor import RadialTensor
from actual_area_metric import AreaDensity,AngularRadius,evaluate_target
from actual_complete_material_layers import compose_layer

def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(p,v):Path(p).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def invsqrt(G):
    e,V=np.linalg.eigh(G)
    if np.min(e)<=0:raise ArithmeticError("A true target or physical Gram is not positive")
    return np.einsum("nik,nk,njk->nij",V,1/np.sqrt(e),V)
def variables(cells):
    side=cells+3;ids=np.full((side,side,3),-1,int);sg=np.zeros_like(ids,float);keys={}
    def dist(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    for i in range(side):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(side):
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            if dist(x0,x1)**2+dist(y0,y1)**2>=1:continue
            for c in range(3):
                if (i==side-1-i and c==0) or (j==side-1-j and c==2):continue
                key=(min(i,side-1-i),min(j,side-1-j),c)
                if key not in keys:keys[key]=len(keys)
                ids[i,j,c]=keys[key]
                sg[i,j,c]=(-1. if i>side-1-i and c==0 else 1.)*(-1. if j>side-1-j and c==2 else 1.)
    return ids.reshape(-1,3),sg.reshape(-1,3),len(keys)
def matrices(carrier,z,W,metric_ids,target_white,ids,sg,nv,r,D,orientation,ray,cfg):
    n=len(z);nm=len(metric_ids)
    f=FiniteFocalReserve(W,r,r,tangent_norm_bound=cfg["tangent_trust"],gamma=cfg["focal_gamma"],gamma_radius=1e5)
    cols,weights=carrier.affine_basis(z)
    N=orientation*f.normal;h=(W[:,0]-2*r*N)*ray
    Tm=target_white@W[metric_ids,1:3];Gm=Tm@Tm.swapaxes(1,2)
    dims=dict(focal=(n,6),quadratic=(n,12),tangent=(n,6),world=(n,3),support=(n,1),metric=(nm,3),metric_tangent=(nm,6))
    values={key:([],[],[]) for key in dims}
    for axis in range(3):
        for slot in range(16):
            cc=ids[cols[:,slot],axis];sign=sg[cols[:,slot],axis]
            dW=np.zeros_like(W);dW[:,:,axis]=weights[:,:,slot]*sign[:,None]
            v=f.linear_fields(dW,0.);dN=-orientation*np.einsum("ni,nic->nc",v["b"],f.T)
            dTm=target_white@dW[metric_ids,1:3]
            dG=dTm@Tm.swapaxes(1,2)+Tm@dTm.swapaxes(1,2)
            fields=dict(focal=triplet(v["linear_pencil_increment"]).reshape(n,6),
                quadratic=v["convex_quadratic_coordinates"],tangent=transform_six(dW,f.L)[:,1:3].reshape(n,6),
                world=dW[:,0],support=(np.sum(N*dW[:,0]*ray,axis=1)+np.sum(h*dN,axis=1))[:,None],
                metric=triplet(dG),metric_tangent=dTm.reshape(nm,6))
            for key,(nr,width) in dims.items():
                ccol=cc[metric_ids] if key.startswith("metric") else cc
                rr=width*np.arange(nr)[:,None]+np.arange(width)[None,:];c=np.broadcast_to(ccol[:,None],rr.shape)
                a=fields[key];take=(c>=0)&(a!=0)
                values[key][0].append(rr[take]);values[key][1].append(c[take]);values[key][2].append(a[take])
    jac={key:sparse.csc_matrix((np.concatenate(v[2]),(np.concatenate(v[0]),np.concatenate(v[1]))),
        shape=(dims[key][0]*dims[key][1],nv)) for key,v in values.items()}
    probe=1e-6*np.sin(np.arange(nv)+.381);dc=np.where(ids>=0,probe[np.maximum(ids,0)]*sg,0.)
    exact=np.einsum("nks,nsc->nkc",weights,dc[cols]);df=f.linear_fields(exact,0.)
    dt=target_white@exact[metric_ids,1:3];dg=dt@Tm.swapaxes(1,2)+Tm@dt.swapaxes(1,2)
    error=max(float(np.max(abs(jac["world"]@probe-exact[:,0].ravel()))),
        float(np.max(abs(jac["focal"]@probe-triplet(df["linear_pencil_increment"]).ravel()))),
        float(np.max(abs(jac["metric"]@probe-triplet(dg).ravel()))),
        float(np.max(abs(jac["metric_tangent"]@probe-dt.ravel()))))
    if error>2e-9:raise ArithmeticError(("The actual matrix-cone world columns disagree",error))
    return f,jac,Gm,error
def propose(carrier,z,W,metric_ids,target_white,ids,sg,nv,r,D,orientation,ray,cfg):
    began=time.perf_counter();n=len(z);nm=len(metric_ids)
    f,j,G,audit=matrices(carrier,z,W,metric_ids,target_white,ids,sg,nv,r,D,orientation,ray,cfg)
    fepi=nv;mepi=nv+n;total=nv+n+nm+1;eps=total-1
    blocks=[];rhs=[];cones=[]
    def block(a,b,cone):
        blocks.append(a);rhs.append(np.asarray(b).ravel());cones.extend(cone)
    q=j["focal"].tocoo()
    rr=np.r_[q.row,6*np.arange(n),6*np.arange(n)+3]
    cc=np.r_[q.col,fepi+np.arange(n),fepi+np.arange(n)]
    vv=np.r_[-q.data,np.ones(2*n)]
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
    linear=sparse.vstack((sm,box,-box,erow),format="csc")
    b=np.r_[support-remainder-cfg["support_floor"],np.full(2*nv,cfg["coefficient_trust"]),0.]
    block(linear,b,[clarabel.NonnegativeConeT(len(b))])
    A=sparse.vstack(blocks,format="csc");b=np.concatenate(rhs)
    objective=np.zeros(total);objective[eps]=1.;objective[fepi:mepi]=1e-9;objective[mepi:eps]=1e-9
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
    report.update(raw_cone_violation=violation,complete_relative_Gram_epigraph=float(x[eps]),solver_iterations=int(answer.iterations))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    return x[:nv],report
def prices(W,white,metric_count,r,D,orientation,ray):
    g=geometry(W,r,D,orientation,ray)
    if g is None:return None
    T=white@W[:metric_count,1:3];ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
    g["relative_error"]=np.max(abs(ev-1),axis=1);g["relative_log_error"]=np.max(abs(np.log(ev)),axis=1)
    g["relative_eigenvalue_min"]=float(np.min(ev));g["relative_eigenvalue_max"]=float(np.max(ev))
    g["complete_relative_Gram_error"]=float(np.max(g["relative_error"]));g["complete_relative_log_error"]=float(np.max(g["relative_log_error"]))
    return g
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(parents=True,exist_ok=True)
    began=time.perf_counter();parent=root/cfg["world_member"];complete=root/cfg["complete_member"];table=root/cfg["primitive_member"];target=root/cfg["target_member"]
    for path,want in ((parent,cfg["world_sha256"]),(complete,cfg["complete_sha256"]),(table,cfg["primitive_sha256"]),(target,cfg["target_sha256"])):
        if sha(path)!=want:raise ArithmeticError("The actual physical, map or fixed complete metric input changed")
    keys=["coefficients","cells","period","h","extension","transition","outward_sign","reflections","waist_parameters","diameter_bound","radius",
        "material_chart_coefficients","material_chart_cells","material_map_composition_json","total_geometry_steps","total_joint_steps",
        "new_annulus_geometry_restoration_steps","actual_base_chart_certificate_json"]
    with np.load(parent,allow_pickle=False) as p:data={key:np.asarray(p[key]) for key in keys if key in p}
    with np.load(complete,allow_pickle=False) as p:
        oldz=np.asarray(p["z"]);Q=np.asarray(p["full_north_disk_material_chart_six"])
        if not np.array_equal(data["material_chart_coefficients"],p["material_chart_coefficients"]):raise ArithmeticError("The actual Q64 changed")
    with np.load(root/cfg["actual_annulus_state_member"],allow_pickle=False) as p:extra=np.asarray(p["physical_points"])
    layer_file=root/cfg["material_registration_member"]
    if sha(layer_file)!=cfg["material_registration_sha256"]:raise ArithmeticError("The accepted complete material layers changed")
    with np.load(layer_file,allow_pickle=False) as p:
        layers=np.asarray(p["layer_coefficients"]);layer_cells=int(p["layer_cells"])
        layer_R=float(p["cutoff_R"]);layer_e=float(p["cutoff_extension"]);layer_tr=float(p["cutoff_transition"])
        certificates=json.loads(str(p["global_layer_certificate_json"]))
        if str(p["frozen_complete_metric_sha256"])!=cfg["target_sha256"]:raise ArithmeticError("The layers used another complete metric")
        if str(p["base_Q64_complete_sha256"])!=cfg["complete_sha256"]:raise ArithmeticError("The actual base Q64 changed")
        if len(layers)!=len(certificates):raise ArithmeticError("Missing exact layer inverse certificate")
        for proof in certificates:
            if not proof["global_C2_diffeomorphism"] or not proof["fixed_open_hard_collar"]:raise ArithmeticError("Uncertified material layer")
            if int(proof["exact_Lipschitz_upper_numerator"])>=int(proof["exact_Lipschitz_upper_denominator"]):
                raise ArithmeticError("The complete material layer is not globally invertible")
    for coeff in layers:Q=compose_layer(Q,coeff,layer_cells,layer_R,layer_e,layer_tr)
    data["material_registration_layer_coefficients"]=layers.copy()
    data["material_registration_layer_cells"]=np.asarray(layer_cells)
    data["material_registration_cutoff_R"]=np.asarray(layer_R)
    data["material_registration_cutoff_extension"]=np.asarray(layer_e)
    data["material_registration_cutoff_transition"]=np.asarray(layer_tr)
    data["material_registration_global_certificate_json"]=np.asarray(json.dumps(certificates))
    data["current_complete_material_registration_sha256"]=np.asarray(cfg["material_registration_sha256"])
    extra_new=[]
    for member in cfg["new_independent_geometry_members"]:
        with np.load(root/member,allow_pickle=False) as p:extra_new.append(np.asarray(p["material_points"],complex).reshape(-1))
    if extra_new:
        fresh=np.setdiff1d(np.unique(np.concatenate(extra_new)),np.r_[oldz,extra])
        extra=np.r_[extra,fresh]
    with np.load(root/cfg["prior_world_witness_member"],allow_pickle=False) as p:
        prior_work=np.asarray(p["working_ids"],int)
    prior_world_steps=int(cfg["prior_actual_world_steps"])
    with np.load(table,allow_pickle=False) as p:R=float(np.mean(p["R"]))
    with np.load(target,allow_pickle=False) as p:
        ac=np.asarray(p["density_coefficients"]);wc=np.asarray(p["W_coefficients"]);cross=np.asarray(p["cross_coefficients"])
        numerical_Af=float(p["numerical_Af"]);wk=np.asarray(p["W_knots"]);dk=np.asarray(p["density_knots"])
        if str(p["exact_physical_parameter_sha256"])!=cfg["target_selected_on_world_sha256"]:raise ArithmeticError("The fixed target lost its recorded selection mother")
    radial=RadialTensor(len(ac),R,float(data["extension"]),float(data["transition"]))
    if not np.array_equal(dk,radial.knots):raise ArithmeticError("The retained complete density definition changed")
    density=AreaDensity(radial,ac);density.prepare_primitive();angular=AngularRadius(len(wc),density.Af,R)
    if abs(density.Af-numerical_Af)>2e-10 or not np.array_equal(wk,angular.knots):raise ArithmeticError("The fixed area-coordinate target changed")
    s=np.clip(np.sum(Q[:,0]**2,axis=1),0,1);g,_,_=evaluate_target(density,angular,wc,cross,s)
    er=np.zeros((len(s),2));nonzero=s>0;er[nonzero]=Q[nonzero,0]/np.sqrt(s[nonzero,None]);er[~nonzero]=[1.,0.]
    E=np.empty((len(s),2,2));E[:,:,0]=er;E[:,0,1]=-er[:,1];E[:,1,1]=er[:,0]
    material_g=E@g@E.swapaxes(1,2);J=Q[:,1:3];pullback=J@material_g@J.swapaxes(1,2);white=invsqrt(pullback)
    metric_count=len(oldz);z=np.r_[oldz,extra]
    field=CardinalDiskField(int(data["cells"]),np.array(data["coefficients"],copy=True));curve=ExactPrimitiveGamma(table)
    carrier=ClosedDiskCarrier(curve,curve.period,float(data["h"]),float(data["extension"]),float(data["transition"]),field)
    D=float(data["diameter_bound"]);r=float(cfg["normal_radius"]);orientation=float(data["outward_sign"])
    if not r>D/10:raise ArithmeticError("The complete true world step relaxed the tenth-diameter tube requirement")
    ray=np.asarray(cfg["positive_ray_numerators"],float)/2**20
    ids,sg,nv=variables(int(data["cells"]));W=carrier.evaluate(z);state=prices(W,white,metric_count,r,D,orientation,ray)
    if state is None:raise ArithmeticError("The actual current world is not immersed on its full bank")
    if abs(state["complete_relative_Gram_error"]-cfg["expected_parent_Gram_error"])>2e-9:raise ArithmeticError("The exact frozen complete target price changed")
    def merit(g):
        if g is None:return 1e100
        return max(0.,float(np.max(g["focal"])),float(np.max(g["point"])/D),
            float((cfg["support_floor"]-np.min(g["support"]))/r))
    def hot(g):
        return np.unique(np.r_[np.argsort(g["focal"])[-cfg["new_geometry_hot_points"]:],
            np.argsort(g["point"])[-cfg["new_geometry_hot_points"]//4:],
            np.argsort(g["relative_error"])[-cfg["new_metric_hot_points"]:]])
    initial={k:v for k,v in state.items() if np.isscalar(v)};initial["geometry_merit"]=merit(state)
    if np.min(prior_work,initial=0)<0 or np.max(prior_work,initial=0)>=len(z):raise ArithmeticError("Retained actual witness indices changed")
    work=np.unique(np.r_[prior_work,np.arange(0,len(z),cfg["initial_stride"]),hot(state)])
    emit("ACTUAL_NEGATIVE_COLLAR_WORLD_STEP_START",**initial,full_metric_points=metric_count,full_geometry_points=len(z),actual_world_variables=nv)
    history=[];accepted=0
    for iteration in range(cfg["maximum_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        base=field.coefficients.copy();old_error=state["complete_relative_Gram_error"]
        local_metric=np.flatnonzero(work<metric_count);metric_global=work[local_metric]
        direction,record=propose(carrier,z[work],W[work],local_metric,white[metric_global],ids,sg,nv,r,D,orientation,ray,cfg)
        record.update(iteration=iteration,parent_full_Gram_error=old_error);history.append(record)
        if direction is None:save(out/"true-world-history.json",history);break
        delta=np.where(ids>=0,direction[np.maximum(ids,0)]*sg,0.)
        np.savez_compressed(out/("actual-world-direction-%03d.npz"%iteration),base_coefficients=base,actual_delta_coefficients=delta,
            working_points=z[work],fixed_metric_sha256=cfg["target_sha256"])
        trials=[];failed=[];chosen=None
        for power in range(cfg["line_search_steps"]):
            step=2.**(-power);field.coefficients=base+step*delta
            trialW=carrier.evaluate(z);trial=prices(trialW,white,metric_count,r,D,orientation,ray)
            row=dict(step=step,geometry_merit=merit(trial))
            if trial is not None:
                row.update({k:v for k,v in trial.items() if np.isscalar(v)});failed.append(hot(trial))
            trials.append(row)
            if trial is not None and merit(trial)<=cfg["maximum_finite_geometry_violation"] and trial["complete_relative_Gram_error"]<old_error-cfg["minimum_Gram_decrease"]:
                chosen=(trialW,trial);record["accepted_step"]=step;break
        record["trials"]=trials
        if chosen is None:
            field.coefficients=base;record["accepted_step"]=0.;work=np.unique(np.r_[work,*failed]);save(out/"true-world-history.json",history)
            emit("ACTUAL_NEGATIVE_COLLAR_WORLD_STEP",**record)
            if iteration>=cfg["maximum_failed_exchanges"]:break
            continue
        W,state=chosen;accepted+=1;work=np.unique(np.r_[work,*failed,hot(state)])
        data["coefficients"]=field.coefficients.copy();data["total_geometry_steps"]=np.asarray(int(data["total_geometry_steps"])+1)
        data["actual_world_steps_against_negative_collar_metric"]=np.asarray(prior_world_steps+accepted)
        data["fixed_complete_metric_sha256"]=np.asarray(cfg["target_sha256"]);data["actual_Q64_parent_sha256"]=np.asarray(cfg["complete_sha256"])
        data["exact_waist_primitive_sha256"]=np.asarray(cfg["primitive_sha256"])
        data["normal_radius_checked_for_this_real_step"]=np.asarray(r)
        data["old_continuous_caps_not_inherited_for_the_new_physical_coefficients"]=np.asarray(True)
        np.savez_compressed(out/"latest-actual-world-against-the-fixed-negative-collar-metric.npz",**data)
        worst=np.argsort(state["relative_error"])[-1024:]
        np.savez_compressed(out/"latest-full-actual-geometry-and-metric-witnesses.npz",working_ids=work,working_material_points=z[work],
            worst_metric_material_points=z[worst],actual_relative_errors=state["relative_error"][worst],
            worst_focal_material_points=z[np.argsort(state["focal"])[-2048:]],
            worst_point_ball_material_points=z[np.argsort(state["point"])[-512:]])
        save(out/"true-world-history.json",history);emit("ACTUAL_NEGATIVE_COLLAR_WORLD_STEP",**record)
    result=dict(status="completed",initial=initial,final={k:v for k,v in state.items() if np.isscalar(v)},
        actual_accepted_world_steps=accepted,total_actual_world_steps_against_negative_collar_metric=prior_world_steps+accepted,
        frozen_complete_material_layer_count=len(layers),frozen_complete_material_registration_sha256=cfg["material_registration_sha256"],
        previous_actual_world_working_witnesses_retained=len(prior_work),
        final_finite_geometry_merit=merit(state),full_metric_points=metric_count,
        full_geometry_points=len(z),actual_world_variables=nv,final_working_points=len(work),normal_radius=r,diameter_bound=D,
        actual_parent_world_sha256=cfg["world_sha256"],fixed_complete_metric_sha256=cfg["target_sha256"],
        actual_base_Q64_all_accepted_material_layers_waist_and_material_clock_fixed=True,
        complete_actual_material_pullback_not_replaced_by_the_old_Q64=True,
        whole_initial_negative_Cauchy_collar_preserved_in_target=True,
        complete_two_sided_Gram_matrix_cones_used=True,upper_Gram_quadratic_tangent_remainder_paid=True,
        both_actual_focal_signs_point_ball_and_positive_flow_support_constrained=True,
        no_old_geometry_proof_is_transferred_to_the_changed_world=True,
        whole_continuous_reach_or_common_metric_claimed=False,completion_claimed=False,
        seconds=time.perf_counter()-began)
    if accepted:result["actual_new_world_parameter_sha256"]=sha(out/"latest-actual-world-against-the-fixed-negative-collar-metric.npz")
    save(out/"summary.json",result);emit("ACTUAL_NEGATIVE_COLLAR_COMPLETE_METRIC_WORLD_RESULT",**result)
if __name__=="__main__":main()
