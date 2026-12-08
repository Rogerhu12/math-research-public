"""Repair the real nineteenth annulus using actual affine world coefficients.

The exact closed waist, open collar, material map and diameter stay fixed.
Only spline coefficients with support outside the central radius are allowed.
Every retained strict witness participates; complete finite focal/ray checks
replace no continuous certificate, and unchanged regions are identified.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from finite_focal_reserve import FiniteFocalReserve,transform_six,triplet

def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(p,v):Path(p).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
class ExactPrimitiveGamma:
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as p:
            self.ends=np.asarray(p["endpoints"]).mean(axis=-1)
            self.coeff=np.asarray(p["coefficients"]).mean(axis=-1)
            self.quarter=float(np.mean(p["quarter"]));self.period=4*self.quarter
    def __call__(self,s):
        s=np.mod(np.asarray(s,float),self.period);quadrant=np.minimum((s/self.quarter).astype(int),3)
        local=np.where(quadrant==0,s,np.where(quadrant==1,2*self.quarter-s,np.where(quadrant==2,s-2*self.quarter,4*self.quarter-s)))
        local=np.clip(local,0,self.quarter);ids=np.searchsorted(self.ends[:,1],local,side="left")
        ids=np.minimum(ids,len(self.ends)-1);h=local-self.ends[ids,0]
        signs=np.column_stack((np.where((quadrant==1)|(quadrant==2),-1.,1.),np.where(quadrant>=2,-1.,1.)))
        ds=np.where((quadrant==0)|(quadrant==2),1.,-1.)
        answer=[]
        for order in range(3):
            value=np.zeros((len(s),2))
            for n in range(self.coeff.shape[2]-1,order-1,-1):
                value=value*h[:,None]+self.coeff[ids,:,n]*math.factorial(n)/math.factorial(n-order)
            value*=signs
            if order==1:value*=ds[:,None]
            out=np.zeros((len(s),3));out[:,[0,2]]=value;answer.append(out)
        return tuple(answer)
def geometry(W,r,D,sign,ray):
    T=W[:,1:3];G=T@T.swapaxes(1,2);ev,V=np.linalg.eigh(G)
    if np.min(ev)<=0:return None
    L=np.einsum("nik,nk,njk->nij",V,1/np.sqrt(ev),V)
    normal=np.cross(T[:,0],T[:,1]);normal*=sign/np.linalg.norm(normal,axis=1)[:,None]
    b=np.einsum("nic,nc->ni",W[:,3:],normal);II=np.empty_like(G)
    II[:,0,0]=b[:,0];II[:,0,1]=II[:,1,0]=b[:,1];II[:,1,1]=b[:,2]
    curv=np.linalg.eigvalsh(L@II@L);focal=r*np.max(abs(curv),axis=1)-1
    support=np.sum(normal*(W[:,0]-r*normal)*ray,axis=1)
    point=2*np.linalg.norm(W[:,0],axis=1)-D
    return dict(focal=focal,support=support,point=point,curvature=curv,
        maximum_focal_ratio=float(1+np.max(focal)),minimum_support=float(np.min(support)),
        maximum_centered_point_diameter=float(D+np.max(point)),
        minimum_gram_eigenvalue=float(np.min(ev)))
def make_variables(cells,central):
    side=cells+3;ids=np.full((side,side,3),-1,int);signs=np.zeros((side,side,3));mapping={}
    minimum=100.;active=[]
    def distance(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    for i in range(side):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(side):
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            d2=distance(x0,x1)**2+distance(y0,y1)**2
            if d2<central**2+1e-12 or d2>=1:continue
            minimum=min(minimum,math.sqrt(d2));active.append(i*side+j)
            for c in range(3):
                if (i==side-1-i and c==0) or (j==side-1-j and c==2):continue
                key=(min(i,side-1-i),min(j,side-1-j),c)
                if key not in mapping:mapping[key]=len(mapping)
                ids[i,j,c]=mapping[key]
                signs[i,j,c]=(-1. if i>side-1-i and c==0 else 1.)*(-1. if j>side-1-j and c==2 else 1.)
    return ids.reshape(-1,3),signs.reshape(-1,3),len(mapping),active,minimum
def directions(carrier,z,W,ids,signs,nv,r,D,outward,ray,cfg):
    focal=FiniteFocalReserve(W,r,r,tangent_norm_bound=cfg["tangent_trust"],
        gamma=cfg["focal_gamma"],gamma_radius=1e5)
    cols,weights=carrier.affine_basis(z);n=len(z)
    dims=dict(focal=6,quadratic=12,tangent=6,world=3,support=1);data={k:([],[],[]) for k in dims}
    N=outward*focal.normal;h=(W[:,0]-2*r*N)*ray
    for axis in range(3):
        for slot in range(16):
            cc=ids[cols[:,slot],axis];sg=signs[cols[:,slot],axis]
            dW=np.zeros_like(W);dW[:,:,axis]=weights[:,:,slot]*sg[:,None]
            f=focal.linear_fields(dW,0);dnormal=-outward*np.einsum("ni,nic->nc",f["b"],focal.T)
            values=dict(focal=triplet(f["linear_pencil_increment"]).reshape(n,6),
                quadratic=f["convex_quadratic_coordinates"],tangent=transform_six(dW,focal.L)[:,1:3].reshape(n,6),
                world=dW[:,0],support=(np.sum(N*dW[:,0]*ray,axis=1)+np.sum(h*dnormal,axis=1))[:,None])
            for key,width in dims.items():
                rr=width*np.arange(n)[:,None]+np.arange(width)[None,:];c=np.broadcast_to(cc[:,None],rr.shape)
                value=values[key];keep=(c>=0)&(value!=0)
                data[key][0].append(rr[keep]);data[key][1].append(c[keep]);data[key][2].append(value[keep])
    jac={k:sparse.csc_matrix((np.concatenate(v[2]),(np.concatenate(v[0]),np.concatenate(v[1]))),
        shape=(n*dims[k],nv)) for k,v in data.items()}
    # One true joint direction checks all assembled columns without re-solving
    # any earlier optimization or synthetic algebra suite.
    probe=1e-6*np.sin(np.arange(nv)+.713)
    dc=np.where(ids>=0,probe[np.maximum(ids,0)]*signs,0.)
    direct=np.einsum("nks,nsc->nkc",weights,dc[cols])
    ff=focal.linear_fields(direct,0.)
    errors=[np.max(abs(jac["world"]@probe-direct[:,0].ravel())),
        np.max(abs(jac["focal"]@probe-triplet(ff["linear_pencil_increment"]).ravel())),
        np.max(abs(jac["quadratic"]@probe-ff["convex_quadratic_coordinates"].ravel()))]
    if max(errors)>2e-9:raise ArithmeticError(("The actual localized world columns changed",errors))
    return focal,jac,float(max(errors))
def propose(carrier,z,W,ids,signs,nv,r,D,orientation,ray,cfg):
    started=time.perf_counter();n=len(z);f,j,audit=directions(carrier,z,W,ids,signs,nv,r,D,orientation,ray,cfg)
    count=nv+n+1;blocks=[];rhs=[];cones=[]
    q=j["focal"].tocoo()
    fr=np.r_[q.row,6*np.arange(n),6*np.arange(n)+3,6*np.arange(n),6*np.arange(n)+3]
    fc=np.r_[q.col,nv+np.arange(n),nv+np.arange(n),np.full(n,count-1),np.full(n,count-1)]
    fv=np.r_[-q.data,np.ones(2*n),-np.ones(2*n)]
    blocks.append(sparse.csc_matrix((fv,(fr,fc)),shape=(6*n,count)))
    rhs.append(triplet(f.base-cfg["desired_focal_margin"]*np.eye(2)[None,None]).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*n))
    q=j["quadratic"].tocoo();sigma=cfg["focal_epigraph_scale"]
    rows=np.r_[14*(q.row//12)+2+q.row%12,14*np.arange(n),14*np.arange(n)+1]
    cols=np.r_[q.col,nv+np.arange(n),nv+np.arange(n)]
    val=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(2*n)]
    blocks.append(sparse.csc_matrix((val,(rows,cols)),shape=(14*n,count)))
    b=np.zeros((n,14));b[:,0]=sigma;b[:,1]=-sigma;rhs.append(b.ravel());cones.extend(clarabel.SecondOrderConeT(14) for _ in range(n))
    for key,width,limit in (("world",3,cfg["world_trust"]),("tangent",6,cfg["tangent_trust"])):
        q=j[key].tocoo();blocks.append(sparse.csc_matrix((-q.data,((width+1)*(q.row//width)+1+q.row%width,q.col)),shape=((width+1)*n,count)))
        b=np.zeros((n,width+1));b[:,0]=limit;rhs.append(b.ravel());cones.extend(clarabel.SecondOrderConeT(width+1) for _ in range(n))
    q=j["world"].tocoo()
    blocks.append(sparse.csc_matrix((-q.data,(4*(q.row//3)+1+q.row%3,q.col)),shape=(4*n,count)))
    b=np.empty((n,4));b[:,0]=D/2;b[:,1:]=W[:,0];rhs.append(b.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(n))
    N=orientation*f.normal;support=np.sum(N*(W[:,0]-r*N)*ray,axis=1)
    a=cfg["tangent_trust"];u=a/(1-a)
    remainder=np.linalg.norm((W[:,0]-2*r*N)*ray,axis=1)*(a*u+.5*u*u)+np.max(ray)*(cfg["world_trust"]*u+r*u*u)
    sm=sparse.hstack((-j["support"],sparse.csc_matrix((n,n+1))),format="csc")
    box=sparse.hstack((sparse.eye(nv,format="csc"),sparse.csc_matrix((nv,n+1))),format="csc")
    mrow=sparse.csc_matrix(([-1.],([0],[count-1])),shape=(1,count))
    linear=sparse.vstack((sm,box,-box,mrow),format="csc")
    lb=np.r_[support-remainder-cfg["support_floor"],np.full(2*nv,cfg["coefficient_trust"]),0.]
    blocks.append(linear);rhs.append(lb);cones.append(clarabel.NonnegativeConeT(len(lb)))
    A=sparse.vstack(blocks,format="csc");b=np.concatenate(rhs);objective=np.zeros(count);objective[-1]=1
    objective[nv:nv+n]=1e-8
    quad=sparse.diags(np.r_[np.full(nv,1e-6),np.zeros(n+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    solution=clarabel.DefaultSolver(quad,objective,A,b,cones,settings).solve()
    report=dict(status=str(solution.status),working_points=n,actual_world_variables=nv,
        rows=A.shape[0],nonzeros=A.nnz,actual_column_audit=audit,seconds=time.perf_counter()-started)
    if solution.x is None or str(solution.status) not in ("Solved","AlmostSolved"):return None,report
    x=np.asarray(solution.x);slack=b-A@x;offset=0;violation=0
    for cone in cones:
        z=slack[offset:offset+cone.dim];offset+=cone.dim
        violation=max(violation,float(np.linalg.norm(z[1:])-z[0]) if isinstance(cone,clarabel.SecondOrderConeT) else float(-np.min(z)))
    report.update(raw_cone_violation=violation,focal_restoration_epigraph=float(x[-1]))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    return x[:nv],report
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(exist_ok=True,parents=True)
    started=time.perf_counter();parent=root/cfg["parent_member"];table=root/cfg["primitive_member"]
    if sha(parent)!=cfg["parent_parameter_sha256"] or sha(table)!=cfg["primitive_sha256"]:raise ArithmeticError("The physical parent or exact waist changed")
    with np.load(parent,allow_pickle=False) as p:data={k:np.asarray(p[k]) for k in p.files}
    if int(data["total_joint_steps"])!=19:raise ArithmeticError("The exact nineteenth physical seed is required")
    original=np.array(data["coefficients"],copy=True);cells=int(data["cells"])
    curve=ExactPrimitiveGamma(table);field=CardinalDiskField(cells,original.copy())
    carrier=ClosedDiskCarrier(curve,curve.period,float(data["h"]),float(data["extension"]),float(data["transition"]),field)
    r=float(data["radius"]);D=float(data["diameter_bound"]);orientation=float(data["outward_sign"])
    ray=np.asarray(cfg["positive_ray_numerators"],float)/2**20
    ids,signs,nv,active,central=make_variables(cells,cfg["unchanged_central_radius"])
    witness_records=[json.loads(line) for line in (root/cfg["witness_jet_member"]).read_text().splitlines() if line.strip()]
    records=witness_records[:-2];bad=np.array([p["x"]+1j*p["y"] for p in records])
    interval=np.asarray([p["actual_two_jet"] for p in records]);probe=carrier.evaluate(bad)
    discrepancy=np.max(np.maximum(np.maximum(interval[...,0]-probe,probe-interval[...,1]),0))
    if discrepancy>cfg["maximum_exact_world_interface_difference"]:raise ArithmeticError(("Exact waist and real physical evaluator disagree",float(discrepancy)))
    radii=np.linspace(cfg["unchanged_central_radius"],1,cfg["annular_radii"])
    angles=2*np.pi*(np.arange(cfg["annular_angles"])+.371)/cfg["annular_angles"]
    polar=(radii[:,None]*np.exp(1j*angles)).ravel()
    grid=np.linspace(-1,1,4*cells+1);cart=(grid[:,None]+1j*grid[None,:]).ravel()
    cart=cart[(abs(cart)>=cfg["unchanged_central_radius"])&(abs(cart)<=1)]
    z=np.unique(np.r_[bad,polar,cart]);W=carrier.evaluate(z);state=geometry(W,r,D,orientation,ray)
    if state is None:raise ArithmeticError("The actual parent annulus is not immersed on the complete finite bank")
    def merit(g):return max(0.,float(np.max(g["focal"]+cfg["desired_focal_margin"])),
        float(np.max(g["point"])/D),float((cfg["support_floor"]-np.min(g["support"]))/r))
    history=[];accepted=0;work=np.unique(np.r_[np.arange(0,len(z),cfg["initial_stride"]),
        np.searchsorted(z,bad),np.argsort(state["focal"])[-cfg["new_hot_points"]:]])
    initial={k:v for k,v in state.items() if np.isscalar(v)};initial["merit"]=merit(state)
    emit("ACTUAL_NINETEENTH_LOCAL_WORLD_REPAIR_STARTED",**initial,full_points=len(z),
        restored_exact_focal_witnesses=len(bad),active_coefficient_nodes=len(active),actual_variables=nv,
        exact_unchanged_central_radius_lower=central,exact_world_interface_error=float(discrepancy))
    for iteration in range(cfg["maximum_steps"]):
        if time.perf_counter()-started>cfg["seconds_budget"]:break
        base=field.coefficients.copy();old=merit(state)
        direction,rec=propose(carrier,z[work],W[work],ids,signs,nv,r,D,orientation,ray,cfg)
        rec.update(iteration=iteration,old_full_merit=old);history.append(rec)
        if direction is None:
            save(out/"repair-history.json",history);break
        delta=np.where(ids>=0,direction[np.maximum(ids,0)]*signs,0.)
        np.savez_compressed(out/("actual-outer-world-direction-%03d.npz"%iteration),base=base,delta=delta,
            working_points=z[work],normal_radius=r,diameter_bound=D)
        rec["trials"]=[];chosen=None;failed=[]
        for power in range(cfg["line_search_steps"]):
            step=2.**(-power);field.coefficients=base+step*delta
            trialW=carrier.evaluate(z);trial=geometry(trialW,r,D,orientation,ray)
            value=merit(trial) if trial is not None else 1e100
            row=dict(step=step,full_merit=value)
            if trial is not None:row.update({k:v for k,v in trial.items() if np.isscalar(v)})
            rec["trials"].append(row)
            if trial is not None:
                failed.append(np.argsort(trial["focal"])[-cfg["new_hot_points"]:])
            if value<=cfg["finite_goal"] or value<old-max(cfg["minimum_absolute_decrease"],cfg["minimum_relative_decrease"]*old):
                chosen=(trialW,trial);rec["accepted_step"]=step;break
        if chosen is None:
            field.coefficients=base
            work=np.unique(np.r_[work,*failed]);rec["accepted_step"]=0.
            save(out/"repair-history.json",history);emit("ACTUAL_NINETEENTH_LOCAL_WORLD_REPAIR_STEP",**rec)
            if iteration>=cfg["maximum_failed_exchanges"]:break
            continue
        W,state=chosen;accepted+=1
        work=np.unique(np.r_[work,*failed,np.argsort(state["focal"])[-cfg["new_hot_points"]:]])
        changed=np.flatnonzero(np.any(field.coefficients!=original,axis=1))
        if any(k not in set(active) for k in changed):raise ArithmeticError("A physical coefficient outside the selected annulus changed")
        data["coefficients"]=field.coefficients.copy()
        data["new_annulus_geometry_restoration_steps"]=np.asarray(accepted)
        data["total_geometry_steps"]=np.asarray(int(data["total_geometry_steps"])+1)
        data["old_scalar_target_is_retired_and_not_optimized"]=np.asarray(True)
        data["continuous_reach_for_changed_regions_not_yet_certified"]=np.asarray(True)
        np.savez_compressed(out/"latest-actual-nineteenth-field-after-local-annulus-geometry-restoration.npz",**data)
        np.savez_compressed(out/"actual-local-annulus-restoration-state.npz",physical_points=z,north_six=W,
            active_coefficient_nodes=np.asarray(active),actually_changed_nodes=changed,working_ids=work,
            exact_unchanged_central_radius_lower=central,positive_ray_diagonal=ray)
        save(out/"repair-history.json",history);emit("ACTUAL_NINETEENTH_LOCAL_WORLD_REPAIR_STEP",**rec)
        if merit(state)<=cfg["finite_goal"]:break
    result=dict(status="completed",initial=initial,final={k:v for k,v in state.items() if np.isscalar(v)},
        final_full_merit=merit(state),actual_new_geometry_steps=accepted,old_physical_joint_steps=19,
        full_new_finite_annulus_points=len(z),all_restored_strict_witnesses=len(bad),
        active_coefficient_nodes=len(active),actual_world_variables=nv,
        exact_unchanged_central_radius_lower=central,working_points=len(work),normal_radius=r,diameter_bound=D,
        true_waist_material_map_panel_and_initial_diameter_bound_unchanged=True,
        previous_positive_boxes_outside_changed_basis_supports_can_be_reused=True,
        previous_complete_core_certificate_cannot_be_transferred_to_its_changed_outer_ring=True,
        no_previous_nearest_foot_optimizer_or_interval_cover_repeated=True,
        full_continuous_reach_or_common_metric_claimed=False,completion_claimed=False,
        seconds=time.perf_counter()-started)
    if accepted:result["actual_new_parameter_sha256"]=sha(out/"latest-actual-nineteenth-field-after-local-annulus-geometry-restoration.npz")
    save(out/"summary.json",result);emit("ACTUAL_NINETEENTH_LOCAL_WORLD_REPAIR_RESULT",**result)
if __name__=="__main__":main()
