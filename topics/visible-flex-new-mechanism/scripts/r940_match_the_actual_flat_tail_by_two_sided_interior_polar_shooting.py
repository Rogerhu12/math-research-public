"""Match the actual infinite-tail lines by two-sided interior shooting.

Continue the latest returned physical profile. A rejected height-coupled
state is not called a match. All whole-profile controls still change nu.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
from decimal import Decimal,localcontext
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize,LinearConstraint
NAME="r940_couple_the_true_mode_lines_and_height_on_the_actual_89th_polar_profile.py"
spec=importlib.util.spec_from_file_location("actual_coupled_parent",Path(__file__).with_name(NAME))
parent=importlib.util.module_from_spec(spec);spec.loader.exec_module(parent)
def emit(tag,x):print("ACTUAL_BILATERAL_POLAR_"+tag,json.dumps(x,allow_nan=False),flush=True)

def bilateral(s,a,match=.51,maxstep=512):
    nc=s.nc;ym=math.log(match);solutions=[];vectors=[];derivatives=[]
    for y0,state0 in [(s.yl,s.left),(s.yu,s.right)]:
        initial=np.zeros((2,2,1+nc));initial[:,:,0]=state0
        def rhs(y,state):
            r=math.exp(y);n,_=s.nu(r,a);w=n/math.sqrt(1-n*n)
            B,_=s.basis(r);dl=B[0]/(n*(1-n*n))
            P=w*r**(2*s.modes-1)/s.p0
            z=state.reshape(2,2,1+nc);out=np.empty_like(z)
            out[:,0,:]=z[:,1,:]/P[:,None]
            out[:,1,:]=-s.k[:,None]**2*P[:,None]*z[:,0,:]
            out[:,0,1:]-=(z[:,1,0]/P)[:,None]*dl
            out[:,1,1:]+=(-s.k**2*P*z[:,0,0])[:,None]*dl
            return out.ravel()
        sol=solve_ivp(rhs,[y0,ym],initial.ravel(),method="DOP853",
            rtol=3e-13,atol=2e-14,max_step=(s.yu-s.yl)/maxstep)
        assert sol.success
        raw=sol.y[:,-1].reshape(2,2,1+nc);v=raw[:,:,0];d=raw[:,:,1:]
        norm=np.linalg.norm(v,axis=1);v=v/norm[:,None]
        d=(d-v[:,:,None]*np.einsum("ij,ijk->ik",v,d)[:,None,:])/norm[:,None,None]
        vectors.append(v);derivatives.append(d)
    L,R=vectors;dL,dR=derivatives
    residual=L[:,0]*R[:,1]-L[:,1]*R[:,0]
    J=dL[:,0,:]*R[:,1,None]+L[:,0,None]*dR[:,1,:]-dL[:,1,:]*R[:,0,None]-L[:,1,None]*dR[:,0,:]
    return residual,J,dict(match=match,left_unit=L.tolist(),right_unit=R.tolist())

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    pconf=json.loads((cfgpath.parent/cfg["projected_parent_config"]).read_bytes())
    baseconf=json.loads((cfgpath.parent/pconf["parent_config_name"]).read_bytes())
    with localcontext() as dc:
        dc.prec=80
        midpoint=[(Decimal(l)+Decimal(u))/2 for l,u in cfg["actual_infinite_cut_intervals"]]
        pconf["target_p_over_f"]=[float(v) for v in midpoint]
        target_rounding=[str(abs(Decimal.from_float(float(v))-v)) for v in midpoint]
    pconf["working_panels"]=8192;s=parent.parent.Shooting(pconf,baseconf)
    original=np.array(cfg["actual_parent_coefficients"],dtype=float);history=[];matched=None
    r,J,_=bilateral(s,original);h,dh,_=parent.continuous_height_and_derivative(s,original)
    rng=np.random.default_rng(2026120916);direction=rng.normal(size=s.nc);direction/=np.linalg.norm(direction)
    eps=cfg["derivative_check_step"]
    rp=bilateral(s,original+eps*direction)[0];rm=bilateral(s,original-eps*direction)[0]
    hp=parent.continuous_height_and_derivative(s,original+eps*direction)[0]
    hm=parent.continuous_height_and_derivative(s,original-eps*direction)[0]
    diagnostic=dict(parent_residual=r.tolist(),two_row_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
        three_row_singular_values=np.linalg.svd(np.vstack([J,dh]),compute_uv=False).tolist(),
        actual_mode_directional_derivative=(J@direction).tolist(),centered_mode_difference=((rp-rm)/(2*eps)).tolist(),
        actual_height_directional_derivative=float(dh@direction),centered_height_difference=(hp-hm)/(2*eps),
        height_tangent_gradient_norm=float(np.linalg.norm(dh-J.T@np.linalg.solve(J@J.T,J@dh))))
    emit("DERIVATIVE_DIAGNOSTIC",diagnostic)
    best=original.copy();best_score=float(np.linalg.norm(r));weight=np.r_[np.ones(9),np.full(s.nc-9,.05)]
    for beta in cfg["actual_parent_retained_fractions"]:
        a=beta*original
        for iteration in range(cfg["maximum_true_corrections"]):
            r,J,units=bilateral(s,a);h,dh,he=parent.continuous_height_and_derivative(s,a)
            physical=bool(np.max(s.linear.A@a-s.linear.ub)<2e-9 and h<=pconf["height_cap"]+1e-9)
            row=dict(retained_fraction=beta,iteration=iteration,coefficients=a.tolist(),
                true_bilateral_residual=r.tolist(),height=h,physical_sample_gate=physical,
                singular_values=np.linalg.svd(J,compute_uv=False).tolist())
            history.append(row);emit("ACTUAL_STATE",row)
            if physical and np.linalg.norm(r)<best_score:best=a.copy();best_score=float(np.linalg.norm(r))
            if physical and max(abs(r))<cfg["true_match_tolerance"]:
                matched=a.copy();break
            rownorm=np.linalg.norm(J,axis=1)
            equality=LinearConstraint(J/rownorm[:,None],-r/rownorm,-r/rownorm)
            A=np.vstack([s.linear.A,dh[None,:]])
            upper=np.r_[s.linear.ub-s.linear.A@a,cfg["working_height_cap"]-h]
            qp=minimize(lambda d:(float(np.dot(d/weight,d))/2,d/weight),np.zeros(s.nc),jac=True,
                method="SLSQP",constraints=[equality,LinearConstraint(A,np.full(len(upper),-np.inf),upper)],
                bounds=[(-cfg["maximum_coefficient_step"],cfg["maximum_coefficient_step"])]*s.nc,
                options=dict(maxiter=100,ftol=1e-14,disp=False))
            moved=False
            for halving in range(12):
                alpha=2.**(-halving);candidate=a+alpha*qp.x
                if np.max(s.linear.A@candidate-s.linear.ub)>2e-9:continue
                rr,_,_=bilateral(s,candidate)
                hh,_,_=parent.continuous_height_and_derivative(s,candidate)
                if hh>pconf["height_cap"]+1e-9:continue
                if np.linalg.norm(rr/rownorm)<np.linalg.norm(r/rownorm):
                    a=candidate;moved=True;emit("ACCEPTED_TRUE_STEP",dict(beta=beta,iteration=iteration,
                        alpha=alpha,qp_success=bool(qp.success)));break
            (out/"actual-bilateral-polar-checkpoint.json").write_text(json.dumps(dict(
                actual_coefficients=a.tolist(),best_coefficients=best.tolist(),last_state=row),indent=2)+"\n")
            if not moved:break
        if matched is not None:break
    a=best if matched is None else matched
    independent,_=s.independent(a);checks=[]
    for match in cfg["independent_match_radii"]:
        r,J,units=bilateral(s,a,match,1024)
        checks.append(dict(radius=match,residual=r.tolist(),
            singular_values=np.linalg.svd(J,compute_uv=False).tolist()))
    fields,arr=parent.prices(s,a,out)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),diagnostic=diagnostic,
        target_rounding_absolute_prices=target_rounding,
        actual_history=history,independent=independent,independent_bilateral_checks=checks,
        full_field_prices=fields,numerical_true_match_retained=bool(matched is not None),
        **arr,wall_seconds=time.perf_counter()-began,
        scope="Actual two-sided interior matching and true derivative checks on changed physical coefficients. Infinite cut targets are rigorously enclosed elsewhere. This numerical solve is not an interval root or nonlinear family.")
    path=out/"actual-bilateral-polar-summary.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("INDEPENDENT",dict(profile=independent,checks=checks,fields=fields,
        numerical_true_match_retained=report["numerical_true_match_retained"]))
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],**arr))
if __name__=="__main__":main()
