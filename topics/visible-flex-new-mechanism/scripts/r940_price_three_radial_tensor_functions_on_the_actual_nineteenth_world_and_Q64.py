"""Price the complete rotational tensor on the unchanged real nineteenth body.

No physical, material or nearest-foot optimization is repeated.  Restore the
actual complete body and its actual Q64 derivative values, fit three radial
log-tensor functions, and price the true relative Gram and intrinsic curvature.
The fit is a finite candidate, not a continuous isometry certificate.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss

def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def save(p,x):Path(p).write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def emit(tag,**x):print(tag,json.dumps(x,allow_nan=False),flush=True)
def log_spd(G):
    val,vec=np.linalg.eigh(G)
    if np.min(val)<=0:raise ArithmeticError("The actual physical Gram is not positive")
    return np.einsum("nik,nk,njk->nij",vec,np.log(val),vec)
def exp_sym(L):
    val,vec=np.linalg.eigh(L)
    return np.einsum("nik,nk,njk->nij",vec,np.exp(val),vec)
def jm(a,b):
    return np.array([a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]])
def jl(a):
    return np.array([np.log(a[0]),a[1]/a[0],a[2]/a[0]-.5*(a[1]/a[0])**2])
def jp(a,n):
    z=np.zeros_like(a);z[0]=1
    for _ in range(n):z=jm(z,a)
    return z
class RadialTensor:
    def __init__(self,count,R,e,tr):
        self.count=count;self.R=R;self.e=e;self.tr=tr
        self.knots=np.r_[np.zeros(4),np.linspace(0,1,count-2)[1:-1],np.ones(4)]
        self.spline=BSpline(self.knots,np.eye(count),3,extrapolate=False)
    def design(self,s):
        s=np.asarray(s);B=BSpline.design_matrix(s,self.knots,3,extrapolate=False).tocsr()
        length=-.5*self.R*np.log(np.maximum(s,1e-300))
        u=np.clip((length-self.e)/self.tr,0,1);H=u**3*(10-15*u+6*u*u)
        base=-(1-H)*(np.log(np.maximum(s,1e-300))-2*np.log(self.R))
        return base,B.multiply(H[:,None]).tocsr()
    def jets(self,s,coeff):
        s=np.asarray(s);n=len(s);one=np.zeros((3,n));one[0]=1
        sj=np.array([s,np.ones(n),np.zeros(n)])
        H=one.copy();base=np.zeros_like(H)
        active=s>np.exp(-2*(self.e+self.tr)/self.R)
        if np.any(active):
            q=s[active];logj=np.array([np.log(q),1/q,-.5/q**2])
            ell=-.5*self.R*logj;u=(ell-self.e*one[:,active])/self.tr
            collar=ell[0]<=self.e
            u[0]=np.clip(u[0],0,1);u[:,collar]=0
            u2=jm(u,u);u3=jm(u2,u)
            H[:,active]=jm(u3,10*one[:,active]-15*u+6*u2)
            base[:,active]=-jm(one[:,active]-H[:,active],logj-2*np.log(self.R)*one[:,active])
        raw=np.array([self.spline(s)@coeff.T,self.spline(s,1)@coeff.T,.5*self.spline(s,2)@coeff.T])
        fields=[base+jm(H,raw[:,:,0]),jm(H,raw[:,:,1]),jm(H,raw[:,:,2])]
        alpha,beta,gamma=fields
        u=jm(sj,beta);v=jm(sj,gamma);Z=jm(u,u)+jm(v,v)
        if np.max(np.sqrt(Z[0]))>30:raise ArithmeticError("The supplied finite tensor exceeds its stable evaluation range")
        C=one.copy();S=one.copy();term=one.copy()
        for k in range(1,65):
            term=jm(term,Z)/((2*k-1)*(2*k))
            C+=term;S+=term/(2*k+1)
        T=C-jm(u,S)
        if np.min(T[0])<=0:raise ArithmeticError("Loss of the positive tangential tensor component")
        d=jl(T);f=alpha+d
        K=-2*np.exp(d[0]-alpha[0])*(f[1]+2*s*f[2]+d[1]*(1+s*f[1]))
        slope=-np.exp(d[0])*(1+s*f[1])
        return dict(alpha=alpha,beta=beta,gamma=gamma,d=d,K=K,
            inward_warp_derivative=slope,
            radial_speed=np.exp(.5*(alpha[0]-d[0])),
            angular_radius=np.sqrt(s)*np.exp(.5*(alpha[0]+d[0])))
    def log_values(self,s,coeff):
        base,B=self.design(s);field=B@coeff.T;alpha=base+field[:,0]
        u=s*field[:,1];v=s*field[:,2]
        L=np.zeros((len(s),2,2));L[:,0,0]=alpha+u;L[:,1,1]=alpha-u;L[:,0,1]=L[:,1,0]=v
        return L

def solve(model,s,logG,ids,cfg):
    m=model.count;n=len(ids);base,B=model.design(s[ids]);S=B.multiply(s[ids,None]).tocoo();B=B.tocoo()
    M=.5*(logG[ids,0,0]+logG[ids,1,1])
    T=.5*(logG[ids,0,0]-logG[ids,1,1]);V=logG[ids,0,1]
    rr=[];cc=[];vv=[];right=[];cones=[]
    for side in (-1,1):
        off=len(right)*3
        rr.extend((off+3*B.row,off+3*S.row+1,off+3*S.row+2,off+3*np.arange(n)))
        cc.extend((B.col,m+S.col,2*m+S.col,np.full(n,3*m)))
        vv.extend((side*B.data,S.data,S.data,-np.ones(n)))
        right.extend(np.column_stack((side*(M-base),T,V)).tolist())
        cones.extend(clarabel.SecondOrderConeT(3) for _ in range(n))
    nv=3*m+1;A=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(6*n,nv))
    b=np.asarray(right).ravel()
    box=sparse.hstack((sparse.eye(3*m,format="csc"),sparse.csc_matrix((3*m,1))),format="csc")
    A=sparse.vstack((A,box,-box),format="csc");b=np.r_[b,np.full(6*m,cfg["coefficient_absolute_bound"])]
    cones.append(clarabel.NonnegativeConeT(6*m))
    objective=np.zeros(nv);objective[-1]=1
    P=sparse.diags(np.r_[np.full(3*m,1e-12),0.],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    out=clarabel.DefaultSolver(P,objective,A,b,cones,settings).solve()
    if out.x is None or str(out.status) not in ("Solved","AlmostSolved"):
        raise ArithmeticError(("No actual rotational tensor minimax direction",str(out.status)))
    x=np.asarray(out.x);slack=b-A@x
    ns=slack[:6*n].reshape(-1,3);violation=max(float(np.max(np.linalg.norm(ns[:,1:],axis=1)-ns[:,0])),
        float(np.max(-slack[6*n:])),0.)
    if violation>cfg["maximum_raw_cone_violation"]:raise ArithmeticError(("Actual cone residual",violation))
    return x[:-1].reshape(3,m),dict(status=str(out.status),working_points=n,
        minimax_log_difference_epigraph=float(x[-1]),raw_cone_violation=violation,
        solver_iterations=int(out.iterations),solver_seconds=float(out.solve_time))
def price(model,s,G,logG,coeff):
    L=model.log_values(s,coeff)
    log_error=np.max(abs(np.linalg.eigvalsh(logG-L)),axis=1)
    white=exp_sym(-.5*L);relative=white@G@white
    ev=np.linalg.eigvalsh(relative)
    return dict(log_matrix_difference=log_error,
        true_relative_error=np.max(abs(ev-1),axis=1),
        true_relative_log_error=np.max(abs(np.log(ev)),axis=1),eig=ev)
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(exist_ok=True,parents=True)
    began=time.perf_counter();member=root/cfg["complete_member"]
    if sha(member)!=cfg["complete_parameter_sha256"]:raise ArithmeticError("A different real nineteenth world or material map was supplied")
    with np.load(member,allow_pickle=False) as p:
        if int(p["total_joint_steps"])!=19:raise ArithmeticError("Only the nineteenth physical endpoint is permitted")
        z=np.asarray(p["z"]);W=np.asarray(p["north_six"]);Q=np.asarray(p["full_north_disk_material_chart_six"])
        oldh=np.asarray(p["full_north_disk_log_density"])
        D=float(p["diameter_bound"]);old_radius=float(p["radius"]);e=float(p["extension"]);tr=float(p["transition"])
        world=np.asarray(p["coefficients"]);chart=np.asarray(p["material_chart_coefficients"])
        oldknots=np.asarray(p["radial_log_density_knots"]);oldrho=np.asarray(p["radial_log_density_coefficients"])
        retained_chart_certificate=json.loads(str(p["actual_base_chart_certificate_json"]))
    if Q.shape!=(len(z),6,2) or W.shape!=(len(z),6,3):raise ArithmeticError("The full saved actual two-jet interface is incomplete")
    table=root/cfg["primitive_member"]
    if sha(table)!=cfg["primitive_sha256"]:raise ArithmeticError("A different exact closed waist was supplied")
    with np.load(table,allow_pickle=False) as p:R=float(np.mean(p["R"]));Rbounds=np.asarray(p["R"]).tolist()
    J=Q[:,1:3];det=np.linalg.det(J)
    if np.min(det)<=0:raise ArithmeticError("The actual saved Q64 has a nonpositive sampled determinant")
    inv=np.linalg.inv(J);physical=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    G=inv@physical@inv.swapaxes(1,2)
    s=np.sum(Q[:,0]**2,axis=1)
    if np.max(s)>1+1e-12:raise ArithmeticError("The actual Q64 left its whole certified material disk")
    s=np.clip(s,0,1);r=np.sqrt(s);er=np.zeros((len(s),2));nz=r>0;er[nz]=Q[nz,0]/r[nz,None];er[~nz]=[1.,0.]
    E=np.empty((len(s),2,2));E[:,:,0]=er;E[:,0,1]=-er[:,1];E[:,1,1]=er[:,0]
    G=E.swapaxes(1,2)@G@E;logG=log_spd(G)
    oldev=np.linalg.eigvalsh(np.exp(-oldh)[:,None,None]*G)
    oldlog=float(np.max(abs(np.log(oldev))));oldrel=float(np.max(abs(oldev-1)))
    if abs(oldlog-cfg["expected_old_log_peak"])>2e-9 or abs(oldrel-cfg["expected_old_relative_peak"])>2e-9:
        raise ArithmeticError(("The complete real Q64/world identity audit failed",oldlog,oldrel))
    model=RadialTensor(cfg["radial_coefficient_count"],R,e,tr)
    oldscore=np.max(abs(np.log(oldev)),axis=1)
    initial=np.unique(np.r_[np.arange(0,len(z),cfg["initial_station_stride"]),
        np.argpartition(oldscore,-cfg["initial_hot_points"])[-cfg["initial_hot_points"]:]])
    ids=initial;history=[];coeff=None
    for iteration in range(cfg["maximum_exchange_rounds"]):
        coeff,rec=solve(model,s,logG,ids,cfg);p=price(model,s,G,logG,coeff)
        rec.update(iteration=iteration,full_points=len(z),
            full_log_matrix_difference=float(np.max(p["log_matrix_difference"])),
            full_true_relative_gram_error=float(np.max(p["true_relative_error"])),
            full_true_relative_log_error=float(np.max(p["true_relative_log_error"])))
        history.append(rec);save(out/"candidate-history.json",history)
        np.savez_compressed(out/"actual-complete-rotational-tensor-candidate.npz",coefficients=coeff,knots=model.knots,
            degree=3,R_bounds=Rbounds,extension=e,transition=tr,world_sha256=cfg["complete_parameter_sha256"],
            primitive_sha256=cfg["primitive_sha256"],working_ids=ids,
            full_material_points=Q[:,0],old_physical_points=z,
            definition="log g=alpha(s)I+beta(s)(2qq^T-sI)+gamma(s)(q(Jq)^T+(Jq)q^T), s=|q|^2")
        emit("ACTUAL_NINETEENTH_ROTATIONAL_TENSOR_EXCHANGE",**rec)
        gap=rec["full_log_matrix_difference"]-rec["minimax_log_difference_epigraph"]
        if gap<=cfg["full_exchange_tolerance"]:break
        score=p["log_matrix_difference"];new=np.argpartition(score,-cfg["new_hot_points"])[-cfg["new_hot_points"]:]
        nextids=np.unique(np.r_[ids,new])
        if len(nextids)==len(ids):break
        ids=nextids
    # This computes the intrinsic curvature of this new actual tensor, including
    # its two anisotropic radial functions. It is a finite screen, not an Arb proof.
    regular=np.linspace(0,1,cfg["curvature_stations"])
    collar=np.exp(-2*np.linspace(e,e+tr,4097)/R)
    ss=np.unique(np.r_[regular,collar,model.knots,np.nextafter(model.knots,0),np.nextafter(model.knots,1)])
    ss=np.clip(ss,0,1);jet=model.jets(ss,coeff);K=jet["K"]
    quadrature,weights=leggauss(32);area=0.;cuts=np.unique(np.r_[model.knots,np.exp(-2*np.array([e,e+tr])/R)])
    for a,b in zip(cuts[:-1],cuts[1:]):
        q=(a+b)/2+(b-a)*quadrature/2
        alpha=model.jets(q,coeff)["alpha"][0]
        area+=np.pi*(b-a)/2*float(weights@np.exp(alpha))
    worst=np.argsort(p["true_relative_error"])[-cfg["saved_worst_points"]:]
    np.savez_compressed(out/"actual-rotational-tensor-full-screen.npz",s=ss,curvature=K,
        angular_radius=jet["angular_radius"],inward_warp_derivative=jet["inward_warp_derivative"],
        worst_physical_points=z[worst],worst_material_points=Q[worst,0],actual_gram=G[worst],
        true_relative_eigenvalues=p["eig"][worst])
    result=dict(status="completed",actual_physical_joint_steps=19,actual_material_chart="the retained continuously certified Q64",
        whole_saved_north_points=len(z),expected_parent_world_sha256=cfg["complete_parameter_sha256"],
        primitive_sha256=cfg["primitive_sha256"],old_scalar_target_log_peak=oldlog,old_scalar_target_relative_peak=oldrel,
        radial_functions=3,coefficients_per_function=model.count,exchange_history=history,
        new_true_relative_gram_peak=float(np.max(p["true_relative_error"])),
        new_true_relative_log_peak=float(np.max(p["true_relative_log_error"])),
        sampled_intrinsic_curvature_min=float(np.min(K)),sampled_intrinsic_curvature_max=float(np.max(K)),
        sampled_intrinsic_curvature_maximum_absolute=float(np.max(abs(K))),
        curvature_station_count=len(ss),target_half_area_quadrature=float(area),
        unchanged_diameter_bound=D,unchanged_old_work_radius=old_radius,
        exact_cylindrical_collar_and_pole_smoothness_preserved=True,
        rotational_positive_definiteness_is_algebraic=True,
        original_physical_coefficients_material_maps_and_all_foot_pairs_unchanged=True,
        physical_optimizer_inverse_map_PDE_KD_or_old_cover_repeated=False,
        log_difference_objective_is_not_substituted_for_the_actual_relative_gram=True,
        arbitrary_registration_or_target_nonexistence_claimed=False,
        complete_curvature_certificate_claimed=False,common_metric_isometry_claimed=False,
        completion_claimed=False,candidate_parameter_sha256=sha(out/"actual-complete-rotational-tensor-candidate.npz"),
        seconds=time.perf_counter()-began)
    save(out/"summary.json",result);emit("ACTUAL_NINETEENTH_COMPLETE_ROTATIONAL_TENSOR_SCREEN",**result)
if __name__=="__main__":main()
