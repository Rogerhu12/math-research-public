"""Select a complete rotational metric by its actual area and curvature mass.

The real nineteen-plus-two world and Q64 remain fixed. The new radial tensor
has exact determinant exp(2 alpha), angular radius squared W(A), and curvature
-2 pi^2 W_AA. Whole spline second-derivative controls constrain the candidate
before its complete actual Gram is priced. Numerical fitting is not a proof.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import brentq
from scipy.sparse.linalg import spsolve
from numpy.polynomial.legendre import leggauss
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from actual_local_world import ExactPrimitiveGamma
from actual_radial_tensor import RadialTensor

def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def save(p,x):Path(p).write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def emit(tag,**x):print(tag,json.dumps(x,allow_nan=False),flush=True)
def cutoff(s,R,e,tr):
    s=np.asarray(s);ell=-.5*R*np.log(np.maximum(s,1e-300))
    u=np.clip((ell-e)/tr,0,1)
    return u**3*(10-15*u+6*u*u)
def weighted_fit(B,y,w,penalty):
    w=w/np.sum(w);n=B.shape[1];D=sparse.diags([np.ones(n-2),-2*np.ones(n-2),np.ones(n-2)],[0,1,2],shape=(n-2,n),format="csc")
    lhs=B.T@B.multiply(w[:,None])+penalty*(D.T@D)+1e-13*sparse.eye(n,format="csc")
    return spsolve(lhs.tocsc(),np.asarray(B.T@(w*y)).ravel())
class AreaDensity:
    def __init__(self,model,coeff):
        self.model=model;self.coeff=coeff
        self.spline=BSpline(model.knots,coeff,3,extrapolate=False)
        self.sf=float(np.exp(-2*model.e/model.R))
        self.cuts=np.unique(np.r_[model.knots,np.exp(-2*(model.e+model.tr)/model.R),self.sf])
        self.cuts=self.cuts[(self.cuts>=0)&(self.cuts<=1)]
        t,w=leggauss(32);self.gx=[];self.gw=[]
        for a,b in zip(self.cuts[:-1],self.cuts[1:]):
            self.gx.extend(((a+b)/2+(b-a)*t/2).tolist())
            self.gw.extend((np.pi*(b-a)*w/2).tolist())
        self.gx=np.asarray(self.gx);self.gw=np.asarray(self.gw)
    def alpha(self,s):
        s=np.asarray(s);H=cutoff(s,self.model.R,self.model.e,self.model.tr)
        return H*self.spline(s)+(1-H)*np.log(self.model.R**2/np.maximum(s,1e-300))
    def integral(self,end=1.,shift=0.):
        # Independent 32-point Gauss value on every actual smooth knot segment.
        if end==1:
            return float(self.gw@np.exp(self.alpha(self.gx)+shift*cutoff(self.gx,self.model.R,self.model.e,self.model.tr)))
        t,w=leggauss(32);total=0.
        for a,b in zip(self.cuts[:-1],self.cuts[1:]):
            if a>=end:break
            b=min(b,end);s=(a+b)/2+(b-a)*t/2
            total+=np.pi*(b-a)/2*float(w@np.exp(self.alpha(s)+shift*cutoff(s,self.model.R,self.model.e,self.model.tr)))
        return total
    def normalize(self,target):
        lo,hi=-1.,1.
        while self.integral(shift=lo)>target:lo*=2
        while self.integral(shift=hi)<target:hi*=2
        shift=brentq(lambda d:self.integral(shift=d)-target,lo,hi,xtol=1e-13,rtol=1e-13)
        self.coeff=self.coeff+shift;self.spline=BSpline(self.model.knots,self.coeff,3,extrapolate=False)
        return float(shift)
    def prepare_primitive(self):
        self.sol=[];v=0.
        for a,b in zip(self.cuts[:-1],self.cuts[1:]):
            run=solve_ivp(lambda x,y:np.array([np.pi*np.exp(self.alpha(np.array([x]))[0])]),
                (a,b),[v],method="DOP853",rtol=3e-13,atol=2e-13,dense_output=True)
            if not run.success:raise ArithmeticError("The candidate exact-integral numerical evaluator failed")
            v=float(run.y[0,-1]);self.sol.append(run.sol)
        self.numerical_end=v
        self.Af=float(self.at(np.array([self.sf]))[0]);self.Astar=float(self.at(np.array([1.]))[0])
        self.quadrature_disagreement=max(abs(self.Af-self.integral(self.sf)),abs(self.Astar-self.integral()))
        if self.quadrature_disagreement>2e-8:raise ArithmeticError(("Independent candidate area integrators disagree",self.quadrature_disagreement))
    def at(self,s):
        s=np.asarray(s);answer=np.empty_like(s);idx=np.minimum(np.searchsorted(self.cuts[1:],s,side="left"),len(self.sol)-1)
        for k in np.unique(idx):
            take=idx==k;answer[take]=self.sol[int(k)](s[take])[0]
        return answer
class AngularRadius:
    def __init__(self,count,Af,R,cfg):
        self.count=count;self.Af=Af;self.R=R
        self.knots=np.r_[np.zeros(6),np.linspace(0,1,count-4)[1:-1],np.ones(6)]
        self.basis=BSpline(self.knots,np.eye(count),5,extrapolate=False)
        tau=np.array([0.,1/3,2/3,1.])
        bern=np.column_stack(((1-tau)**3,3*tau*(1-tau)**2,3*tau*tau*(1-tau),tau**3))
        rows=[];cuts=np.unique(self.knots)
        for a,b in zip(cuts[:-1],cuts[1:]):
            # W_xx is a cubic on each open knot span; continuous endpoint values agree.
            rows.append(np.linalg.solve(bern,self.basis(a+(b-a)*tau,2)))
        self.curvature_controls=-2*np.pi**2/Af**2*np.vstack(rows)
        fixed=np.r_[0,1,np.arange(count-4,count)].astype(int)
        values=np.r_[0.,Af/np.pi*(cuts[1]-cuts[0])/5,np.full(4,R*R)]
        self.fixed=fixed;self.fixed_values=values
        # A prescribed genuine negative collar, not a curvature sign sample.
        # W(A)=R^2+eta(A_f-A)^4 on all final knot spans.
        # eta=lambda^2/(96 pi^4 R^2), so K=-lambda^2((A_f-A)/(2 pi R))^2.
        self.tail_start=cuts[-cfg["negative_tail_spans"]-1]
        self.tail_eta=cfg["negative_tail_lambda"]**2/(96*np.pi**4*R**2)
        tail_ids=np.flatnonzero(self.knots[6:]>self.tail_start)
        polynomial=[]
        for i in tail_ids:
            u=1-self.knots[i+1:i+6]
            e4=sum(float(np.prod(np.delete(u,j))) for j in range(5))
            polynomial.append(R*R+self.tail_eta*Af**4*e4/5)
        pairs={int(i):float(v) for i,v in zip(fixed,values)}
        pairs.update({int(i):float(v) for i,v in zip(tail_ids,polynomial)})
        self.fixed=np.array(sorted(pairs),int);self.fixed_values=np.array([pairs[i] for i in self.fixed])
    def design(self,x):
        return BSpline.design_matrix(np.clip(x,0,1),self.knots,5,extrapolate=False).tocsr()
    def fit(self,B,desired,ids,cfg,previous=None):
        n=self.count;B0=B[ids].multiply(1/desired[ids,None]).tocsc();m=len(ids)
        equality=sparse.csc_matrix((np.ones(len(self.fixed)),(np.arange(len(self.fixed)),self.fixed)),shape=(len(self.fixed),n+1))
        rows=[equality];rhs=[self.fixed_values];cones=[clarabel.ZeroConeT(len(self.fixed))]
        epi=sparse.csc_matrix(-np.ones((m,1)))
        rows.extend((sparse.hstack((B0,epi),format="csc"),sparse.hstack((-B0,epi),format="csc")))
        rhs.extend((np.ones(m),-np.ones(m)))
        C=sparse.hstack((sparse.csc_matrix(self.curvature_controls),sparse.csc_matrix((len(self.curvature_controls),1))),format="csc")
        rows.extend((C,-C));rhs.extend((np.full(C.shape[0],cfg["curvature_upper"]),np.full(C.shape[0],-cfg["curvature_lower"])))
        box=sparse.hstack((sparse.eye(n,format="csc"),sparse.csc_matrix((n,1))),format="csc")
        lower=np.full(n,cfg["positive_W_control_floor"]);lower[0]=0.
        rows.extend((box,-box));rhs.extend((np.full(n,cfg["maximum_W_multiple"]*self.R**2),-lower))
        rows.append(sparse.csc_matrix(([1.],([0],[n])),shape=(1,n+1)));rhs.append(np.array([3.]))
        rows.append(sparse.csc_matrix(([-1.],([0],[n])),shape=(1,n+1)));rhs.append(np.array([0.]))
        A=sparse.vstack(rows,format="csc");b=np.concatenate(rhs);cones.append(clarabel.NonnegativeConeT(len(b)-len(self.fixed)))
        objective=np.zeros(n+1);objective[-1]=1.
        P=sparse.diags(np.r_[np.full(n,1e-12),0.],format="csc")
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
        settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
        out=clarabel.DefaultSolver(P,objective,A,b,cones,settings).solve()
        if out.x is None or str(out.status) not in ("Solved","AlmostSolved"):
            raise ArithmeticError(("No curvature-controlled angular-radius candidate",str(out.status)))
        raw=np.asarray(out.x);v=b-A@raw
        violation=max(float(np.max(abs(v[:len(self.fixed)]))),float(np.max(-v[len(self.fixed):])),0.)
        if violation>cfg["maximum_raw_constraint_violation"]:raise ArithmeticError(("Raw actual W constraints",violation))
        coeff=raw[:-1].copy();coeff[self.fixed]=self.fixed_values
        controls=self.curvature_controls@coeff
        return coeff,dict(status=str(out.status),working_points=m,minimax_relative_angular_square_error=float(raw[-1]),
            raw_constraint_violation=violation,solver_iterations=int(out.iterations),solver_seconds=float(out.solve_time),
            numerical_whole_Bernstein_curvature_min=float(np.min(controls)),numerical_whole_Bernstein_curvature_max=float(np.max(controls)))
def evaluate_target(density,Wmodel,Wcoeff,crosscoeff,s):
    alpha=density.alpha(s);rho=np.exp(alpha);A=density.at(s);x=A/density.Af
    W=np.asarray(Wmodel.design(x)@Wcoeff).ravel()
    _,B=density.model.design(s);b=s*np.asarray(B@crosscoeff).ravel()
    c=np.empty_like(s);nonzero=s>1e-20;c[nonzero]=W[nonzero]/s[nonzero]
    c[~nonzero]=np.exp(density.alpha(np.array([0.]))[0])
    if np.min(c)<=0:raise ArithmeticError("The true complete candidate lost positivity")
    a=(rho*rho+b*b)/c;g=np.empty((len(s),2,2));g[:,0,0]=a;g[:,1,1]=c;g[:,0,1]=g[:,1,0]=b
    return g,A,W
def price(g,G):
    L=np.linalg.cholesky(g);V=np.linalg.inv(L);ev=np.linalg.eigvalsh(V@G@V.swapaxes(1,2))
    return ev,np.max(abs(ev-1),axis=1),np.max(abs(np.log(ev)),axis=1)
def weak_arc_screen(model,coeff,R,radius,cfg):
    # Finite diagnostic of the registered C2 circular-Cauchy theorem, never a proof.
    x=np.linspace(1,0,cfg["weak_arc_screen_points"]);W=model.basis(x)@coeff
    WA=model.basis(x,1)@coeff/model.Af;K=-2*np.pi**2*(model.basis(x,2)@coeff)/model.Af**2
    significant=np.flatnonzero(abs(K)>1e-10)
    if not len(significant):return dict(status="no_nonflat_sample")
    start=int(significant[0])
    if K[start]>=0:return dict(status="first_nonflat_curvature_is_nonnegative",first_x=float(x[start]),first_K=float(K[start]))
    C=0.;length=0.;lastf=0.;lastl=1/(2*np.pi*np.sqrt(W[start]));first=None;maximum=0.;end="screen_grid_ended"
    for i in range(start,len(x)-1):
        if W[i]<=0:break
        if K[i]>=1e-10:end="negative_component_ended";break
        rad=(R/cfg["weak_arc_radius"])**2-np.pi**2*WA[i]**2
        if rad<=0:end="circular_development_square_root_failed";break
        n=-np.sqrt(rad/W[i]);m=K[i]/n
        f=R*np.sqrt(max(0.,-K[i]))/(2*np.pi*np.sqrt(W[i])*np.sqrt(rad))
        ll=1/(2*np.pi*np.sqrt(W[i]));da=model.Af*(x[i-1]-x[i]) if i>start else 0.
        C+=.5*(lastf+f)*da;length+=.5*(lastl+ll)*da;lastf=f;lastl=ll
        maximum=max(maximum,radius*abs(m))
        if first is None and radius*abs(m)>1:
            first=dict(x=float(x[i]),K=float(K[i]),latitude_curvature=float(n),meridian_curvature=float(m),
                required_radius_times_meridian_curvature=float(radius*abs(m)),characteristic_half_width_used=float(C),
                inward_distance_after_flat_collar=float(length))
        if C>=cfg["weak_arc_half_length"]:end="characteristics_reached_the_weak_arc_end";break
    return dict(status=end,first_sampled_focal_failure=first,maximum_sampled_required_focal_ratio=float(maximum),
        last_characteristic_half_width=float(C),sampled_negative_entry_x=float(x[start]),
        exact_C2_Cauchy_theorem_required_before_any_exclusion_claim=True,numerical_quadrature_not_a_certificate=True)
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(parents=True,exist_ok=True)
    began=time.perf_counter();world=root/cfg["world_member"];complete=root/cfg["complete_member"];table=root/cfg["primitive_member"]
    for p,want in ((world,cfg["world_sha256"]),(complete,cfg["complete_sha256"]),(table,cfg["primitive_sha256"])):
        if sha(p)!=want:raise ArithmeticError("A pinned actual physical or material input changed")
    with np.load(world,allow_pickle=False) as p:
        coeff=np.asarray(p["coefficients"]);cells=int(p["cells"]);h=float(p["h"]);e=float(p["extension"]);tr=float(p["transition"])
        D=float(p["diameter_bound"]);orientation=float(p["outward_sign"]);chart=np.asarray(p["material_chart_coefficients"])
        if int(p["total_joint_steps"])!=19 or int(p["new_annulus_geometry_restoration_steps"])!=2:raise ArithmeticError("This is not the actual twice-repaired nineteenth body")
    with np.load(complete,allow_pickle=False) as p:
        z=np.asarray(p["z"]);Q=np.asarray(p["full_north_disk_material_chart_six"]);oldh=np.asarray(p["full_north_disk_log_density"])
        oldcoeff=np.asarray(p["coefficients"])
        if not np.array_equal(chart,p["material_chart_coefficients"]):raise ArithmeticError("The actual certified Q64 changed")
        if np.array_equal(coeff,oldcoeff):raise ArithmeticError("The old uncorrected physical field was restored by mistake")
    with np.load(table,allow_pickle=False) as p:R=float(np.mean(p["R"]));Rbounds=np.asarray(p["R"]).tolist()
    curve=ExactPrimitiveGamma(table);carrier=ClosedDiskCarrier(curve,curve.period,h,e,tr,CardinalDiskField(cells,coeff))
    W=carrier.evaluate(z)
    if W.shape!=(len(z),6,3) or Q.shape!=(len(z),6,2):raise ArithmeticError("Incomplete actual material/world two-jet bank")
    nr,na=cfg["quadrature_grid"];regular=1+nr*na
    expected=np.r_[0j,((np.arange(1,nr+1)/nr)[:,None]*np.exp(2j*np.pi*np.arange(na)/na)).ravel()]
    if len(z)<regular or np.max(abs(z[:regular]-expected))>5e-15:raise ArithmeticError("The saved full-grid prefix is not its actual polar quadrature")
    J=Q[:,1:3];detQ=np.linalg.det(J)
    if np.min(detQ)<=0:raise ArithmeticError("The true retained Q64 is not positively oriented at a saved point")
    T=W[:,1:3];physical=T@T.swapaxes(1,2);inv=np.linalg.inv(J);G=inv@physical@inv.swapaxes(1,2)
    s=np.sum(Q[:,0]**2,axis=1)
    if np.max(s)>1+1e-12:raise ArithmeticError("The actual material map left its certified disk")
    s=np.clip(s,0,1);rr=np.sqrt(s);er=np.zeros((len(s),2));nonzero=rr>0;er[nonzero]=Q[nonzero,0]/rr[nonzero,None];er[~nonzero]=[1.,0.]
    E=np.empty((len(s),2,2));E[:,:,0]=er;E[:,0,1]=-er[:,1];E[:,1,1]=er[:,0];G=E.swapaxes(1,2)@G@E
    rho_actual=np.sqrt(np.linalg.det(G));log_actual=np.log(rho_actual)
    previous=json.loads((root/cfg["previous_summary_member"]).read_bytes())
    saved=root/cfg["previous_metric_member"]
    if sha(saved)!=cfg["previous_metric_sha256"] or previous["actual_physical_parameter_sha256"]!=cfg["world_sha256"]:
        raise ArithmeticError("The already computed density/cross fields belong to a different real world")
    area=previous["actual_cap_area_quadrature"];coarse_area=previous["coarser_actual_cap_area_quadrature"]
    gauss_mass=previous["actual_cap_Gauss_mass_quadrature"];flat_q_area=previous["flat_Q_area_quadrature"]
    radial=RadialTensor(cfg["density_coefficient_count"],R,e,tr)
    with np.load(saved,allow_pickle=False) as p:
        alpha=np.asarray(p["density_coefficients"]);cross=np.asarray(p["cross_coefficients"])
        if not np.array_equal(p["density_knots"],radial.knots):raise ArithmeticError("The retained radial density basis changed")
    density=AreaDensity(radial,alpha);area_shift=0.;density.prepare_primitive()
    if abs(density.Astar-previous["new_target_cap_area_quadrature"])>2e-10:
        raise ArithmeticError("The inherited exact area-density candidate changed")
    rho=np.exp(density.alpha(s));ratio=rho/rho_actual
    target_W=s*ratio*G[:,1,1]
    area_values=density.at(s);x=area_values/density.Af;angular=AngularRadius(cfg["W_coefficient_count"],density.Af,R,cfg);BW=angular.design(x)
    eligible=np.flatnonzero(s>1e-10)
    ids=np.unique(np.r_[eligible[::cfg["initial_station_stride"]],eligible[np.argsort(abs(log_actual[eligible]-density.alpha(s[eligible])))[-cfg["initial_hot_points"]:]]])
    history=[];Wcoeff=None
    for iteration in range(cfg["maximum_exchange_rounds"]):
        Wcoeff,rec=angular.fit(BW,target_W,ids,cfg,Wcoeff)
        g,Avalues,Wvalues=evaluate_target(density,angular,Wcoeff,cross,s);ev,err,logerr=price(g,G)
        angular_error=np.zeros(len(s));angular_error[eligible]=abs(Wvalues[eligible]/target_W[eligible]-1)
        rec.update(iteration=iteration,full_points=len(s),full_relative_angular_square_error=float(np.max(angular_error)),
            full_actual_relative_Gram_error=float(np.max(err)),full_actual_relative_log_error=float(np.max(logerr)))
        history.append(rec);save(out/"candidate-history.json",history);emit("ACTUAL_AREA_COORDINATE_METRIC_EXCHANGE",**rec)
        if rec["full_relative_angular_square_error"]-rec["minimax_relative_angular_square_error"]<=cfg["full_exchange_tolerance"]:break
        new=np.argpartition(angular_error,-cfg["new_hot_points"])[-cfg["new_hot_points"]:]
        nextids=np.unique(np.r_[ids,new[s[new]>1e-10]])
        if len(nextids)==len(ids):break
        ids=nextids
    actual_old_ev=np.linalg.eigvalsh(np.exp(-oldh)[:,None,None]*G)
    old_relative=float(np.max(abs(actual_old_ev-1)))
    controls=angular.curvature_controls@Wcoeff
    screen=weak_arc_screen(angular,Wcoeff,R,D/10,cfg)
    weakgrid=np.linspace(0,1,cfg["weak_arc_screen_points"])
    WW=angular.basis(weakgrid)@Wcoeff;KK=-2*np.pi**2*(angular.basis(weakgrid,2)@Wcoeff)/density.Af**2
    worst=np.argsort(err)[-cfg["saved_worst_points"]:]
    np.savez_compressed(out/"actual-area-coordinate-complete-metric-candidate.npz",
        density_coefficients=density.coeff,density_knots=radial.knots,cross_coefficients=cross,
        W_coefficients=Wcoeff,W_knots=angular.knots,W_degree=5,
        W_dependent_endpoint_indices=angular.fixed,W_dependent_endpoint_values=angular.fixed_values,
        exact_endpoint_definition="A_f=pi integral_0^exp(-2e/R) exp(alpha(s))ds; W0=0; W1=(A_f/pi)*first_knot_span/5; on final seven knot spans W=R^2+lambda^2(A_f-A)^4/(96 pi^4 R^2), coefficients are exact polynomial blossom values",
        negative_tail_lambda=cfg["negative_tail_lambda"],negative_tail_start_x=angular.tail_start,negative_tail_eta=angular.tail_eta,
        numerical_Af=density.Af,numerical_Astar=density.Astar,R_bounds=Rbounds,extension=e,transition=tr,
        exact_physical_parameter_sha256=cfg["world_sha256"],exact_material_parent_sha256=cfg["complete_sha256"],
        exact_primitive_parameter_sha256=cfg["primitive_sha256"],working_ids=ids)
    np.savez_compressed(out/"actual-area-coordinate-complete-metric-screen.npz",area_normalized_grid=weakgrid,
        angular_radius_squared=WW,curvature=KK,whole_Bernstein_curvature_controls=controls,
        worst_physical_material_points=z[worst],worst_Q64_points=Q[worst,0],actual_Gram=G[worst],target_Gram=g[worst],relative_eigenvalues=ev[worst])
    result=dict(status="completed",actual_world_joint_steps=19,actual_new_local_geometry_steps=2,
        actual_full_saved_north_points=len(s),actual_quadrature_points=regular,
        actual_physical_parameter_sha256=cfg["world_sha256"],actual_Q64_and_material_circle_action_unchanged=True,
        actual_cap_area_quadrature=area,coarser_actual_cap_area_quadrature=coarse_area,
        actual_cap_Gauss_mass_quadrature=gauss_mass,flat_Q_area_quadrature=float(flat_q_area),
        new_target_cap_area_quadrature=density.Astar,new_target_pre_flat_collar_area=density.Af,
        density_coefficient_area_shift=area_shift,
        prior_density_cross_area_and_Gauss_quadrature_inherited_without_refitting=True,
        negative_tail_start_x=float(angular.tail_start),negative_tail_lambda=cfg["negative_tail_lambda"],negative_tail_eta=float(angular.tail_eta),independent_area_evaluator_difference=density.quadrature_disagreement,
        target_moment_endpoint_errors=[float(Wcoeff[0]),float((angular.basis(0.,1)@Wcoeff)/density.Af-1/np.pi),
            float(angular.basis(1.)@Wcoeff-R*R),float(angular.basis(1.,1)@Wcoeff)],
        numerical_whole_Bernstein_curvature_min=float(np.min(controls)),numerical_whole_Bernstein_curvature_max=float(np.max(controls)),
        true_full_Gram_error_of_retired_scalar_target_on_repaired_world=old_relative,
        new_true_full_relative_Gram_error=float(np.max(err)),new_true_full_relative_log_error=float(np.max(logerr)),
        relative_eigenvalue_min=float(np.min(ev)),relative_eigenvalue_max=float(np.max(ev)),
        weak_arc_Cauchy_finite_screen=screen,exchange_history=history,
        diameter_bound=D,required_radius=D/10,
        density_cross_and_W_are_three_complete_tensor_functions=True,
        whole_curvature_constraints_are_Bernstein_controls_not_finite_K_samples=True,
        exact_endpoint_integrals_must_be_directedly_evaluated_before_a_certificate=True,
        numerical_curvature_constraints_are_not_claimed_as_an_interval_certificate=True,
        world_material_map_previous_optimizer_or_nearest_foot_search_repeated=False,
        exact_common_metric_realization_or_completion_claimed=False,
        candidate_sha256=sha(out/"actual-area-coordinate-complete-metric-candidate.npz"),
        seconds=time.perf_counter()-began)
    save(out/"summary.json",result);emit("ACTUAL_REPAIRED_NINETEENTH_NEGATIVE_TAIL_AREA_METRIC",**result)
if __name__=="__main__":main()
