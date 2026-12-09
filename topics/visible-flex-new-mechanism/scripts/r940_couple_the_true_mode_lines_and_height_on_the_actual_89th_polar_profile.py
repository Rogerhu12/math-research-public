"""Continue the actual 89th physical profile with a coupled true-ODE/height correction.

This is a new continuation of the returned coefficients, not a replay of the
89 steps. The target lines remain finite physical Morse-prefix data. No
continuous geometry, infinite tail or nonlinear family is asserted here.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import quad_vec,solve_ivp
from scipy.optimize import minimize,LinearConstraint
PARENT="r940_project_true_two_mode_equalities_while_changing_a_smooth_partition_of_the_outer_profile.py"
spec=importlib.util.spec_from_file_location("actual_returned_partition_profile",Path(__file__).with_name(PARENT))
parent=importlib.util.module_from_spec(spec);spec.loader.exec_module(parent)
def emit(tag,row):print("ACTUAL_COUPLED_POLAR_"+tag,json.dumps(row,allow_nan=False),flush=True)

def continuous_height_and_derivative(s,a):
    def rhs(r):
        n,_=s.nu(float(r),a);B,_=s.basis(float(r));den=math.sqrt(1-n*n)
        return np.r_[n/den,B[0]/den**3]
    knots=np.linspace(s.base.peakright,s.u,s.nc-9+2)
    points=sorted(set([s.l,s.u,s.base.rl-s.base.blend,s.base.rl,s.base.rr,
        s.base.rr+s.base.blend,*knots]))
    total=np.zeros(1+s.nc);error=0.
    for l,r in zip(points[:-1],points[1:]):
        if l<s.l or r>s.u:continue
        value,e=quad_vec(rhs,l,r,epsabs=3e-11,epsrel=3e-11,limit=300)
        total+=value;error+=e
    return s.outside_h+float(total[0]),total[1:],float(error)

def prices(s,a,out):
    grid=np.unique(np.r_[np.geomspace(s.start,s.cut,2049),np.linspace(s.l,s.u,8193),
                           np.linspace(s.u,s.cut,2049),s.start,s.l,s.u,s.cut])
    val=np.array([s.nu(float(r),a) for r in grid]);n=val[:,0];w=n/np.sqrt(1-n*n)
    arrays={};rows=[]
    for j in (2,3):
        def rhs(r,v):
            nu,d=s.nu(r,a);k=r*d/(nu*(1-nu*nu))
            return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
        sol=solve_ivp(rhs,[s.start,s.cut],[1.,float(j)],method="DOP853",
            rtol=8e-13,atol=8e-13,max_step=1/16384,dense_output=True)
        assert sol.success
        f,p=sol.sol(grid);A=-w*(p-j*j*f)/(j*j-1);norm=float(np.hypot(f,A).max())
        # The physical meridian unit derivative includes ds/dr=sqrt(1+w^2).
        fr=p/grid;Ar=w*fr
        meridian=np.sqrt(fr*fr+Ar*Ar)/np.sqrt(1+w*w)/norm
        angular=np.sqrt(A*A*(j-1/j)**2+(j*f)**2)/grid/norm
        arrays["j"+str(j)+"_f"]=f/norm;arrays["j"+str(j)+"_A"]=A/norm
        arrays["j"+str(j)+"_p"]=p/norm
        rows.append(dict(j=j,actual_forward_cut_p_over_f=float(p[-1]/f[-1]),
            cut_target=s.cfg["target_p_over_f"][0 if j==2 else 1],
            field_normalizer=norm,radius_of_field_max=float(grid[np.argmax(np.hypot(f,A))]),
            normalized_cut_height=float(f[-1]/norm),normalized_cut_horizontal=float(A[-1]/norm),
            normalized_meridian_first_derivative_max=float(meridian.max()),
            normalized_angular_first_derivative_max=float(angular.max())))
    path=out/"actual-coupled-polar-fields.npz"
    np.savez_compressed(path,r=grid,coefficients=a,nu=n,nu_r=val[:,1],**arrays)
    return rows,dict(array_bytes=path.stat().st_size,array_sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    pconf=json.loads((cfgpath.parent/cfg["projected_parent_config"]).read_bytes())
    oldbase=json.loads((cfgpath.parent/pconf["parent_config_name"]).read_bytes())
    pconf["working_panels"]=8192
    s=parent.Shooting(pconf,oldbase);a=np.array(cfg["actual_parent_coefficients"],dtype=float)
    history=[];target=cfg["height_target"];weight=np.r_[np.ones(9),np.full(s.nc-9,.05)]
    for iteration in range(cfg["maximum_coupled_steps"]):
        residual,J,_=s.exact_transfer(a,512)
        h,dh,qerr=continuous_height_and_derivative(s,a)
        err=np.r_[residual,h-target];scales=np.array([1e-5,1e-5,.001])
        row=dict(iteration=iteration,true_ode_residual=residual.tolist(),height=h,
                 height_quadrature_error_estimate=qerr,coefficients=a.tolist())
        history.append(row);emit("TRUE_STATE",row)
        if np.max(abs(residual))<2e-11 and abs(h-target)<2e-10:break
        C=np.vstack([J,dh[None,:]]);cn=np.linalg.norm(C,axis=1)
        equal=LinearConstraint(C/cn[:,None],-err/cn,-err/cn)
        upper=s.linear.ub-s.linear.A@a
        upper[:len(s.cr)]-=cfg["normal_slope_reserve"]
        physical=LinearConstraint(s.linear.A,np.full(len(upper),-np.inf),upper)
        qp=minimize(lambda d:(float(np.dot(d/weight,d))/2,d/weight),np.zeros(s.nc),jac=True,
            method="SLSQP",constraints=[equal,physical],bounds=[(-.05,.05)]*s.nc,
            options=dict(maxiter=100,ftol=1e-14,disp=False))
        moved=False
        for halving in range(18):
            alpha=2.**(-halving);candidate=a+alpha*qp.x
            if np.max(s.linear.A@candidate-s.linear.ub)>2e-9:continue
            rr,_,_=s.exact_transfer(candidate,512)
            hh,_,_=continuous_height_and_derivative(s,candidate)
            if hh>pconf["height_cap"]+1e-8:continue
            if np.linalg.norm(np.r_[rr,hh-target]/scales)<np.linalg.norm(err/scales):
                a=candidate;moved=True
                emit("ACTUAL_ACCEPTED_COUPLED_STEP",dict(iteration=iteration,alpha=alpha,
                    qp_success=bool(qp.success),qp_message=str(qp.message)))
                break
        (out/"actual-coupled-polar-checkpoint.json").write_text(json.dumps(dict(
            coefficients=a.tolist(),last_state=row,accepted=moved),indent=2)+"\n")
        if not moved:
            emit("STATIONARY",dict(iteration=iteration,qp_message=str(qp.message)));break
    independent,_=s.independent(a)
    residual,_,_=s.exact_transfer(a,2048)
    h,_,e=continuous_height_and_derivative(s,a)
    independent["finer_true_ode_line_residual"]=residual.tolist()
    independent["continuous_quadrature_height"]=h
    independent["height_target"]=target
    independent["all_three_equations_numerically_met"]=bool(max(abs(residual))<1e-9 and abs(h-target)<1e-9)
    fields,arr=prices(s,a,out)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),actual_parent_run=cfg["actual_parent_run"],
        actual_history=history,independent=independent,full_field_prices=fields,**arr,
        wall_seconds=time.perf_counter()-began,
        scope="True variational ODE and height are corrected together on the actual 89th profile. Finite-prefix target, numerical geometry, no nonlinear family.")
    path=out/"actual-coupled-polar-summary.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("INDEPENDENT",independent);emit("FIELD_PRICES",fields)
    emit("SUMMARY",dict(output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],**arr))
if __name__=="__main__":main()
