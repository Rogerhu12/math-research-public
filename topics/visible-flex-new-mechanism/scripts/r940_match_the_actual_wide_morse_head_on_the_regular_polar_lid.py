"""Match the actual wide-head directions on the genuine regular-polar lid.

The actual wide-head input is fixed. Only the nine physical platform
controls are varied, subject to the same full-height and curvature budgets.
A conservative certified tail-height upper bound is used in every height
gate. Numerical shooting does not claim a directed root or nonlinear family.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import minimize
PARENT="r940_shoot_regular_polar_modes_through_physically_constrained_high_excess_lids.py"
spec=importlib.util.spec_from_file_location("regular_polar_definition",Path(__file__).with_name(PARENT))
shoot=importlib.util.module_from_spec(spec);spec.loader.exec_module(shoot)
def emit(tag,row):print("ACTUAL_WIDE_POLAR_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def configure(cfg,parentdir):
    sc=json.loads((parentdir/cfg["original_shooting_config"]).read_bytes())
    pc=json.loads((parentdir/sc["parent_config_name"]).read_bytes())
    sc.update(cfg["physical_control_parameters"])
    cut=float(cfg["actual_positive_cut_radius"])
    # The new exact cut lies on the straight falling ramp. Its value is an
    # input, not the root of the old end-transition slope equation.
    saved=shoot.brentq
    try:
        shoot.brentq=lambda function,a,b,**kwargs:cut
        s=shoot.Shooting(sc,pc)
    finally:shoot.brentq=saved
    target=np.array(cfg["actual_wide_tail_cut_lines"],dtype=float)
    s.right=[];s.suffix=[];s.boundary_report=[]
    for i,j in enumerate((2,3)):
        def rhs(r,v):
            n,d=s.nu(r,np.zeros(s.nc));k=r*d/(n*(1-n*n))
            return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
        sol=solve_ivp(rhs,[cut,s.u],[1.,target[i]],method="DOP853",
            rtol=2e-13,atol=2e-13,max_step=1/8192,dense_output=True)
        assert sol.success
        s.suffix.append(sol);s.right.append(s.fp_to_vz(s.u,sol.y[:,-1],j))
        s.boundary_report.append(dict(j=j,cut_target=float(target[i]),
            backpropagated_state=sol.y[:,-1].tolist(),unit_core_line=s.right[-1].tolist()))
    s.right=np.array(s.right)
    discarded=quad(lambda r:s.height_integrand(r,np.zeros(s.nc)),cut,1.,
                    epsabs=1e-14,epsrel=1e-12,points=[.997,.998],limit=100)[0]
    s.outside_h+=cfg["directed_tail_height_upper"]-discarded
    s.last_key=None
    return s,discarded

def price_upper(s,a,cfg):
    grid=np.unique(np.r_[np.geomspace(s.start,s.cut,4097),
        np.linspace(s.l,s.u,8193),np.linspace(s.u,s.cut,4097),s.start,s.l,s.u,s.cut])
    nu=np.array([s.nu(float(r),a)[0] for r in grid]);w=nu/np.sqrt(1-nu*nu)
    fields=[];arrays=dict(r=grid,nu=nu,coefficients=a)
    for j in (2,3):
        def rhs(r,v):
            n,d=s.nu(r,a);k=r*d/(n*(1-n*n))
            return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
        sol=solve_ivp(rhs,[s.start,s.cut],[1.,float(j)],method="DOP853",
            rtol=2e-13,atol=2e-13,max_step=1/32768,dense_output=True)
        assert sol.success
        f,p=sol.sol(grid);A=-w*(p-j*j*f)/(j*j-1)
        Y=np.sqrt(A*A+f*f);normalizer=float(Y.max())
        angular=np.sqrt(A*A*(j-1/j)**2+(j*f)**2)/grid
        fields.append(dict(j=j,actual_forward_cut_p_over_f=float(p[-1]/f[-1]),
            whole_cut_field_normalizer=normalizer,
            radius_of_field_max=float(grid[np.argmax(Y)]),
            normalized_cut_height=float(f[-1]/normalizer),
            normalized_cut_horizontal=float(A[-1]/normalizer),
            normalized_meridian_full_first=float(np.max(abs(p/grid))/normalizer),
            normalized_angular_full_first=float(angular.max()/normalizer),
            scope="Only the complete regular-polar part to the cut; full tail values are priced separately."))
        arrays["f"+str(j)]=f/normalizer;arrays["p"+str(j)]=p/normalizer;arrays["A"+str(j)]=A/normalizer
    return fields,arrays

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();s,discarded=configure(cfg,path.parent)
    a=np.array(cfg["actual_start_coefficients"],dtype=float);records=[]
    emit("BOUNDARY",dict(rows=s.boundary_report,cut=s.cut,
        old_tail_height_removed=discarded,new_certified_tail_height_upper=cfg["directed_tail_height_upper"]))
    for panels,iterations in cfg["working_stages"]:
        s.make_grid(panels)
        before=s.transfer(a)[0]
        result=minimize(lambda v:s.objective(v),a,jac=True,method="SLSQP",
            constraints=s.constraints(),
            bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
            options=dict(maxiter=iterations,ftol=1e-19,disp=False))
        feasible=s.feasible(result.x,1e-9)
        if feasible and np.linalg.norm(s.transfer(result.x)[0])<=np.linalg.norm(before):a=result.x
        res,J,_=s.exact_transfer(a,256)
        row=dict(panels=panels,iterations=int(result.nit),optimizer_success=bool(result.success),
            message=str(result.message),returned_feasible=bool(feasible),
            accepted_coefficients=a.tolist(),working_residual=s.transfer(a)[0].tolist(),
            true_residual=res.tolist(),true_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
            conservative_whole_height=s.exact_height(a))
        records.append(row);emit("STAGE",row)
        (out/"actual-wide-polar-partial.json").write_text(json.dumps(records,indent=2)+"\n")
    corrections=[]
    for iteration in range(cfg["maximum_true_corrections"]):
        r,J,_=s.exact_transfer(a,512)
        if np.max(abs(r))<cfg["true_residual_target"]:break
        delta=-J.T@np.linalg.solve(J@J.T,r)
        accepted=False
        for k in range(18):
            step=2.**(-k);candidate=a+step*delta
            if not s.feasible(candidate,1e-10):continue
            height=s.exact_height(candidate)
            if height>s.cfg["height_cap"]:continue
            rr,_,_=s.exact_transfer(candidate,512)
            if np.linalg.norm(rr)<np.linalg.norm(r):
                a=candidate;accepted=True
                row=dict(iteration=iteration,fraction=step,before=r.tolist(),after=rr.tolist(),
                         conservative_whole_height=height)
                corrections.append(row);emit("TRUE_CORRECTION",row);break
        if not accepted:break
    rr=np.unique(np.r_[np.linspace(0,s.cut,16385),np.linspace(s.l,s.u,16385),
        np.array(s.base.breakpoints)[np.array(s.base.breakpoints)<=s.cut],.03,.04])
    nd=np.array([s.nu(float(r),a) for r in rr])
    res,J,_=s.exact_transfer(a,1024)
    fields,arrays=price_upper(s,a,cfg)
    independent=dict(coefficients=a.tolist(),actual_cut_radius=s.cut,
        actual_tail_targets=cfg["actual_wide_tail_cut_lines"],true_control_residual=res.tolist(),
        true_control_jacobian_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
        conservative_whole_height=s.exact_height(a),sampled_normal_slope_max=float(nd[:,0].max()),
        sampled_meridian_curvature_max=float(abs(nd[:,1]).max()),
        sampled_platform_normal_slope_min=float(min(s.nu(float(r),a)[0] for r in np.linspace(s.l,s.u,16385))),
        sampled_parallel_curvature_max=float(max(s.nu(float(r),a)[0]/r for r in rr if r>0)),
        physical_sample_gate=bool(s.feasible(a,1e-10) and s.exact_height(a)<=s.cfg["height_cap"]),
        upper_field_prices=fields,actual_tail_geometry_certificate_run=48345137642,
        changed_lid_geometry_continuously_enclosed=False,shooting_root_directed=False,nonlinear_family=False)
    state=out/"actual-wide-polar-profile-and-cut-fields.npz";np.savez_compressed(state,**arrays)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),boundary=s.boundary_report,
        actual_stages=records,actual_true_corrections=corrections,independent=independent,
        array_sha256=digest(state),array_bytes=state.stat().st_size,
        wall_seconds=time.perf_counter()-began)
    target=out/"actual-wide-head-regular-polar-shooting.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("INDEPENDENT",independent)
    emit("SUMMARY",dict(output_sha256=digest(target),config_sha256=report["config_sha256"],
        array_sha256=report["array_sha256"],array_bytes=report["array_bytes"],wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
