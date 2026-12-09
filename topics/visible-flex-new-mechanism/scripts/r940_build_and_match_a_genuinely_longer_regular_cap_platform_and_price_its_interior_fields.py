"""Actual long-platform cap construction for the compact positive Morse tail.

The physical falling ramp is translated by .30. Matching is two-sided in
the interior in the physical (vertical, horizontal-radial) field norm.
The true height includes every critical normal-slope point. The actual
new cap, every proposal, and rejected trials are retained. No nonlinear
closed isometry or directed modal root is claimed here.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import minimize,LinearConstraint
from numpy.polynomial.legendre import leggauss
spec=importlib.util.spec_from_file_location("actual_physical_localization",
    Path(__file__).with_name("r940_change_the_actual_matched_cap_to_concentrate_both_physical_fields_in_its_interior.py"))
local=importlib.util.module_from_spec(spec);spec.loader.exec_module(local)
match=local.match;shoot=match.shoot
def emit(tag,row):print("ACTUAL_LONG_PLATFORM_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def configure(cfg,parentdir):
    sc=json.loads((parentdir/cfg["original_shooting_config"]).read_bytes())
    pc=json.loads((parentdir/sc["parent_config_name"]).read_bytes());pc.update(cfg["new_parent_profile_parameters"])
    sc.update(cfg["physical_control_parameters"]);cut=float(cfg["actual_positive_cut_radius"])
    saved=shoot.brentq
    try:
        shoot.brentq=lambda function,a,b,**kwargs:cut
        s=shoot.Shooting(sc,pc)
    finally:shoot.brentq=saved
    s.right=[];s.suffix=[];s.boundary_report=[]
    for i,j in enumerate((2,3)):
        target=float(cfg["actual_wide_tail_cut_lines"][i])
        def rhs(r,v):
            n,d=s.nu(r,np.zeros(s.nc));k=r*d/(n*(1-n*n))
            return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
        sol=solve_ivp(rhs,[cut,s.u],[1.,target],method="DOP853",
                      rtol=2e-13,atol=2e-13,max_step=1/8192,dense_output=True)
        assert sol.success
        s.suffix.append(sol);s.right.append(s.fp_to_vz(s.u,sol.y[:,-1],j))
        s.boundary_report.append(dict(j=j,target=target,actual_back_state=sol.y[:,-1].tolist()))
    s.right=np.array(s.right)
    points=[x for x in s.base.breakpoints if cut<x<s.base.R]
    discarded=quad(lambda r:s.height_integrand(r,np.zeros(s.nc)),cut,s.base.R,
                   epsabs=1e-14,epsrel=1e-12,points=points,limit=160)[0]
    s.outside_h+=cfg["directed_tail_height_upper"]-discarded
    # The height constraint is evaluated independently of the shooting mesh.
    # Eight-point physical Gauss quadrature also includes all old core joins.
    edges=np.unique(np.r_[np.linspace(s.l,s.u,cfg["height_gauss_panels"]+1),
        s.base.rl-s.base.blend,s.base.rl,s.base.rr,s.base.rr+s.base.blend])
    edges=edges[(edges>=s.l)&(edges<=s.u)]
    x,w=leggauss(8);rr=[];weights=[]
    for l,u in zip(edges[:-1],edges[1:]):
        rr.extend((l+u)/2+(u-l)*x/2);weights.extend((u-l)*w/2)
    rr=np.array(rr);weights=np.array(weights);bn=np.array([s.base_nu(float(r))[0] for r in rr]);B,_=s.basis(rr)
    def height(a):
        n=bn+B@a
        if np.any(n<=0) or np.any(n>=1):return 1e6,np.zeros(s.nc)
        den=np.sqrt(1-n*n)
        return s.outside_h+float(weights@(n/den)),(weights/den**3)@B
    s.height_and_gradient=height
    s.last_key=None
    return s,dict(new_parent_parameters=pc,actual_control_interval=[s.l,s.u],
        cut=cut,removed_old_end_height=discarded,new_tail_height_charge=cfg["directed_tail_height_upper"],
        height_quadrature_nodes=len(rr),boundary=s.boundary_report)

class BalancedMatch:
    def __init__(self,s):self.s=s;self.key=None
    def normalize(self,v,dv):
        n=np.linalg.norm(v,axis=1);u=v/n[:,None]
        du=(dv-u[:,:,None]*np.einsum("ij,ijk->ik",u,dv)[:,None,:])/n[:,None,None]
        return u,du
    def finish(self,left,dl,right,dr):
        s=self.s;r=math.sqrt(s.l*s.u)
        # Both entries are the full physical field components, with the
        # irrelevant common r^m removed. This scaling has no profile derivative.
        C=-s.p0*r**(1-2*s.modes)/(s.modes-1)
        scale=np.stack([np.ones(2),C],axis=1)
        left,dl=self.normalize(left*scale,dl*scale[:,:,None])
        right,dr=self.normalize(right*scale,dr*scale[:,:,None])
        res=left[:,0]*right[:,1]-left[:,1]*right[:,0]
        J=dl[:,0,:]*right[:,1,None]+left[:,0,None]*dr[:,1,:]-dl[:,1,:]*right[:,0,None]-left[:,1,None]*dr[:,0,:]
        return res,J
    def working(self,a):
        s=self.s;key=(s.N,np.asarray(a).tobytes())
        if key==self.key:return self.value
        n=s.bn+s.B@a;invalid=(n<=1e-8)|(n>=1-1e-12);n=np.clip(n,1e-8,1-1e-12)
        P=(n/np.sqrt(1-n*n))[:,None]*s.rpower
        dl=s.B/(n*(1-n*n))[:,None];dl[invalid]=0
        mid=s.N//2;assert mid*2==s.N
        def march(initial,indices,sign):
            v=initial.copy();dv=np.zeros((2,2,s.nc))
            for i in indices:
                b=sign*s.si/(s.k*P[i]);d=-sign*s.k*P[i]*s.si
                f,z=v[:,0].copy(),v[:,1].copy();df,dz=dv[:,0,:].copy(),dv[:,1,:].copy()
                v=np.stack([s.co*f+b*z,d*f+s.co*z],axis=1)
                dv=np.stack([s.co[:,None]*df+b[:,None]*dz-(b*z)[:,None]*dl[i],
                    d[:,None]*df+s.co[:,None]*dz+(d*f)[:,None]*dl[i]],axis=1)
                v,dv=self.normalize(v,dv)
            return v,dv
        l,ld=march(s.left,range(mid),1)
        r,rd=march(s.right,range(s.N-1,mid-1,-1),-1)
        ans=self.finish(l,ld,r,rd);self.key=key;self.value=ans;return ans
    def true(self,a,divisor):
        s=self.s;ym=(s.yl+s.yu)/2
        def rhs(y,state):
            r=math.exp(y);n,_=s.nu(r,a);w=n/math.sqrt(1-n*n)
            B,_=s.basis(r);dl=B[0]/(n*(1-n*n));P=w*r**(2*s.modes-1)/s.p0
            v=state.reshape(2,2,1+s.nc);out=np.empty_like(v)
            out[:,0,:]=v[:,1,:]/P[:,None];out[:,1,:]=-s.k[:,None]**2*P[:,None]*v[:,0,:]
            out[:,0,1:]-=(v[:,1,0]/P)[:,None]*dl
            out[:,1,1:]+=(-s.k**2*P*v[:,0,0])[:,None]*dl
            return out.ravel()
        ends=[]
        for initial,edge in ((s.left,s.yl),(s.right,s.yu)):
            v=np.zeros((2,2,1+s.nc));v[:,:,0]=initial
            sol=solve_ivp(rhs,[edge,ym],v.ravel(),method="DOP853",
                rtol=2e-11,atol=1e-12,max_step=(s.yu-s.yl)/divisor)
            assert sol.success
            z=sol.y[:,-1].reshape(2,2,1+s.nc);ends.append((z[:,:,0],z[:,:,1:]))
        return self.finish(*ends[0],*ends[1])

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();s,definition=configure(cfg,path.parent);balanced=BalancedMatch(s)
    price=local.PhysicalPrice(s,cfg);emit("ACTUAL_INPUT",definition)
    history=(out/"every-long-platform-proposal.jsonl").open("w");evaluations=0;records=[]
    def write(b,kind):
        nonlocal evaluations
        r,J=balanced.working(b);evaluations+=1
        n=s.cn[:,0]+s.cb@b;d=s.cn[:,1]+s.cdb@b
        history.write(json.dumps(dict(evaluation=evaluations,kind=kind,panels=s.N,coefficients=b.tolist(),
            balanced_residual=r.tolist(),height=s.height_and_gradient(b)[0],
            nu_min=float(n.min()),nu_max=float(n.max()),meridian_curvature=float(abs(d).max())),allow_nan=False)+"\n")
        history.flush()
        return r,J
    def phase_objective(b):
        r,J=write(b,"phase");return float(r@r),2*r@J
    def geometry(a):return local.physical(s,a,cfg)
    def price_true(a,divisor=1024):
        v=price.true(a,divisor);r,J=balanced.true(a,divisor)
        v["balanced_residual"]=r;v["balanced_singular_values"]=np.linalg.svd(J,compute_uv=False)
        return v
    def accept_phase(a,proposed,label):
        before,_=balanced.true(a,1024);best=float(before@before);trials=[]
        for k in range(25):
            fraction=2.**(-k);b=a+fraction*(proposed-a);g=geometry(b)
            row=dict(fraction=fraction,coefficients=b.tolist(),geometry=g)
            if not g["feasible"]:trials.append(row);continue
            try:r,J=balanced.true(b,1024)
            except (AssertionError,ValueError,OverflowError):row["true_integration_failed"]=True;trials.append(row);continue
            row["true_balanced_residual"]=r.tolist();trials.append(row)
            if float(r@r)<best:
                return b,dict(label=label,accepted_fraction=fraction,trials=trials)
        return a,dict(label=label,accepted_fraction=0.,trials=trials)
    # All starting profiles are new physical long-platform profiles. None is
    # asserted to inherit the old short-platform root or geometry.
    best=None;seedrows=[]
    for depth in cfg["initial_valley_depths"]:
        a=np.zeros(s.nc);a[0]=-depth/(2*s.scale);a[1]=depth/(2*s.scale)
        g=geometry(a);row=dict(depth=depth,coefficients=a.tolist(),geometry=g)
        if not g["feasible"]:seedrows.append(row);emit("SEED",row);continue
        s.make_grid(cfg["phase_working_stages"][0][0])
        initial,J=balanced.true(a,1024);row["initial_true_residual"]=initial.tolist()
        if best is None:
            checks=[];rng=np.random.default_rng(2026120920);work,dwork=balanced.working(a)
            for k in range(3):
                direction=rng.normal(size=s.nc);direction/=np.linalg.norm(direction);h=2e-6
                fd=(balanced.working(a+h*direction)[0]-balanced.working(a-h*direction)[0])/(2*h)
                exact=dwork@direction;err=float(np.max(abs(fd-exact)/(1+abs(exact))))
                checks.append(dict(fd=fd.tolist(),derivative=exact.tolist(),relative_error=err));assert err<2e-5
            emit("VARIATION_CHECK",checks)
        opt=minimize(phase_objective,a,jac=True,method="SLSQP",constraints=s.constraints(),
            bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
            options=dict(maxiter=cfg["initial_phase_iterations"],ftol=1e-21,disp=False))
        accepted,step=accept_phase(a,opt.x,"new_seed")
        v=price_true(accepted)
        row.update(optimizer_success=bool(opt.success),message=str(opt.message),iterations=int(opt.nit),
            proposed_coefficients=opt.x.tolist(),proposed_geometry=geometry(opt.x),true_step=step,
            accepted_coefficients=accepted.tolist(),actual_price=local.summary(v))
        seedrows.append(row);emit("SEED",row)
        score=float(v["balanced_residual"]@v["balanced_residual"])
        if best is None or score<best[0]:best=(score,accepted.copy())
        (out/"long-platform-seeds.json").write_text(json.dumps(seedrows,indent=2,allow_nan=False)+"\n")
        if score<1e-18:break
    assert best is not None,"No physically feasible new starting cap"
    a=best[1]
    for N,it in cfg["phase_working_stages"][1:]:
        s.make_grid(N)
        opt=minimize(phase_objective,a,jac=True,method="SLSQP",constraints=s.constraints(),
            bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
            options=dict(maxiter=it,ftol=1e-22,disp=False))
        a,step=accept_phase(a,opt.x,"phase_refinement")
        row=dict(panels=N,iterations=int(opt.nit),optimizer_success=bool(opt.success),message=str(opt.message),
            proposed_coefficients=opt.x.tolist(),proposed_geometry=geometry(opt.x),
            true_step=step,coefficients=a.tolist(),actual_price=local.summary(price_true(a)))
        records.append(row);emit("PHASE",row)
    def polish(a,label):
        changes=[]
        for iteration in range(cfg["maximum_true_corrections"]):
            r,J=balanced.true(a,1536)
            if np.max(abs(r))<cfg["true_residual_target"]:break
            face=LinearConstraint(s.linear.A,s.linear.lb-s.linear.A@a,s.linear.ub-s.linear.A@a)
            geo=geometry(a);h=geo["whole_height"];_,dh=s.height_and_gradient(a)
            hc=dict(type="ineq",fun=lambda d:s.cfg["height_cap"]-h-float(dh@d),jac=lambda d:-dh)
            trust=cfg["true_step_component_bound"]
            bounds=[(max(-trust,-cfg["coefficient_bound"]-v),min(trust,cfg["coefficient_bound"]-v)) for v in a]
            def objective(d):
                v=r+J@d;return float(v@v),2*J.T@v
            opt=minimize(objective,np.zeros(s.nc),jac=True,method="SLSQP",constraints=[face,hc],bounds=bounds,
                options=dict(maxiter=120,ftol=1e-25,disp=False))
            b,step=accept_phase(a,a+opt.x,label)
            row=dict(iteration=iteration,before=r.tolist(),direction=opt.x.tolist(),true_step=step,
                coefficients=b.tolist(),geometry=geometry(b))
            changes.append(row);emit("TRUE_CORRECTION",row)
            a=b
            if not step["accepted_fraction"]:break
        return a,changes
    a,first_polish=polish(a,"after_phase")
    localrows=[]
    if np.max(abs(balanced.true(a,1536)[0]))<cfg["maximum_balanced_residual_before_localization"]:
        for N,it in cfg["localization_stages"]:
            s.make_grid(N);old=a.copy();before=price_true(a,1536)
            def objective(b):
                write(b,"localization");v=price.working(b);return v["cost"],v["gradient"]
            eq=dict(type="eq",fun=lambda b:balanced.working(b)[0],jac=lambda b:balanced.working(b)[1])
            opt=minimize(objective,a,jac=True,method="SLSQP",constraints=s.constraints()+[eq],
                bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
                options=dict(maxiter=it,ftol=1e-11,disp=False))
            trials=[];fraction=0.
            merit0=before["cost"]+cfg["true_residual_penalty"]*float(before["balanced_residual"]@before["balanced_residual"])
            for k in range(25):
                f=2.**(-k);b=old+f*(opt.x-old);g=geometry(b);row=dict(fraction=f,coefficients=b.tolist(),geometry=g)
                if not g["feasible"]:trials.append(row);continue
                try:v=price_true(b,1024)
                except (AssertionError,ValueError,OverflowError):row["true_integration_failed"]=True;trials.append(row);continue
                row["actual_price"]=local.summary(v);trials.append(row)
                merit=v["cost"]+cfg["true_residual_penalty"]*float(v["balanced_residual"]@v["balanced_residual"])
                if merit<merit0-1e-10:a=b;fraction=f;break
            a,corrections=polish(a,"after_localization")
            row=dict(panels=N,iterations=int(opt.nit),optimizer_success=bool(opt.success),message=str(opt.message),
                proposed_coefficients=opt.x.tolist(),proposed_geometry=geometry(opt.x),trials=trials,
                accepted_fraction=fraction,corrections=corrections,coefficients=a.tolist(),
                actual_price=local.summary(price_true(a,1536)))
            localrows.append(row);emit("LOCALIZATION",row)
    final=price_true(a,2048);geo=geometry(a);fields,arrays=match.price_upper(s,a,cfg)
    rr=np.unique(np.r_[np.linspace(0,s.cut,32769),np.linspace(s.l,s.u,32769),geo.get("critical_radii",[])])
    vals=np.array([s.nu(float(r),a) for r in rr])
    state=out/"actual-long-platform-cap-and-complete-linear-fields.npz";np.savez_compressed(state,**arrays)
    independent=dict(coefficients=a.tolist(),actual_price=local.summary(final),geometry=geo,full_cap_fields=fields,
        independent_meridian_curvature=float(abs(vals[:,1]).max()),independent_nu_max=float(vals[:,0].max()),
        independent_parallel_curvature=float(np.max(np.divide(vals[:,0],rr,out=np.zeros_like(rr),where=rr>0))),
        height_gauss=s.height_and_gradient(a)[0],actual_tail_parent=cfg["actual_tail_numerical_run"],
        numerical_kernel_candidate=bool(np.max(abs(final["balanced_residual"]))<cfg["maximum_balanced_residual_before_localization"]),
        continuous_reference_cap_geometry=False,directed_kernel_root=False,nonlinear_family=False)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),definition=definition,seeds=seedrows,
        phase_stages=records,true_polish=first_polish,localization=localrows,independent=independent,
        evaluations=evaluations,wall_seconds=time.perf_counter()-began)
    target=out/"actual-long-platform-cap-matching-and-localization.json";target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    history.close();emit("INDEPENDENT",independent)
    emit("SUMMARY",dict(report_sha256=digest(target),config_sha256=report["config_sha256"],
        history_sha256=digest(out/"every-long-platform-proposal.jsonl"),array_sha256=digest(state),
        array_bytes=state.stat().st_size,evaluations=evaluations,wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
