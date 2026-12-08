"""Price one already certified intrinsic target on the actual nineteenth physical field.

No world step, material map, Green solve, cone, or nearest-foot search is replayed.
The complete retained world six-jets and actual Q six-jets are the inputs.
"""
import ast,hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx

def sha(path):
    with Path(path).open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()

def exact(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d

def write(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")

def metric_eigenvalues(W,Q,h):
    tang=W[:,1:3];G=tang@tang.swapaxes(1,2)
    J=Q[:,1:3];H=np.exp(h)[:,None,None]*(J@J.swapaxes(1,2))
    if np.any(np.linalg.det(J)<=0):raise ArithmeticError("The retained material chart lost orientation")
    L=np.linalg.inv(np.linalg.cholesky(H))
    eig=np.linalg.eigvalsh(L@G@L.swapaxes(1,2))
    if np.any(eig<=0) or not np.isfinite(eig).all():raise ArithmeticError("The actual complete Gram lost rank")
    return eig

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes())
    out.mkdir(exist_ok=True,parents=True);began=time.perf_counter();ctx.prec=192
    parent=root/cfg["parent_member"];fullpath=root/cfg["complete_member"];targetpath=root/cfg["target_member"]
    if sha(parent)!=cfg["parent_parameter_sha256"]:raise ArithmeticError("The actual nineteenth parameter identity changed")
    module=Path(__file__).with_name("whole_flux_curvature_metric.py")
    tree=ast.parse(module.read_text());node=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="CurvatureMetric")
    scope={"np":np,"BSpline":BSpline,"arb":arb,"ctx":ctx}
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(module),"exec"),scope)
    CM=scope["CurvatureMetric"];target=CM()
    with np.load(targetpath,allow_pickle=False) as data:
        knots=np.asarray(data["knots"],float);coeff=np.asarray(data["coeff"],float);free=np.asarray(data["independent_coeff"],float)
        if not np.array_equal(knots,target.knots) or coeff.shape!=(27,) or free.shape!=(21,):
            raise ArithmeticError("The retained globally screened target has a different finite definition")
        if np.any(coeff[:3]!=0) or not np.array_equal(coeff[3:-3],free):
            raise ArithmeticError("The actual free target coefficients changed")
        if float(data["R"])!=target.R or float(data["b"])!=5 or float(data["polar_t"])!=target.t0:
            raise ArithmeticError("The actual pole or period convention changed")
    target.coeff=coeff.copy();target.coeff[-3:]=target.last(target.R,knots,np.log)
    endpoint_rebuild=float(np.max(abs(target.coeff-coeff)))
    if endpoint_rebuild>1e-12:raise ArithmeticError("The exact endpoint convention changed")
    pi=arb.pi()
    R=(pi-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/pi
    ak=list(map(exact,knots));ac=list(map(exact,target.coeff))
    ac[-3:]=target.last(R,ak,lambda x:arb(x).log())
    coefficient_roundoff=max(float((a-exact(b)).abs_upper()) for a,b in zip(ac,target.coeff))
    with np.load(parent,allow_pickle=False) as p:
        if int(p["total_joint_steps"])!=19:raise ArithmeticError("A different physical endpoint was supplied")
        P=float(p["period"]);e=float(p["extension"]);height=float(p["h"])
        diameter=float(p["diameter_bound"]);radius=float(p["radius"])
        if not bool(p["complete_material_chart_continuously_certified"]):raise ArithmeticError("The actual Q has no retained continuous inverse proof")
        chartproof=json.loads(str(p["actual_base_chart_certificate_json"]))
        if chartproof["exact_base_parameter_identity_sha256"]!=cfg["actual_Q_identity"]:
            raise ArithmeticError("The actual nineteenth material map was replaced")
    relative_period_error=abs(P/(2*np.pi)/target.R-1)
    if relative_period_error>3e-15 or e!=cfg["expected_true_extension"] or height!=cfg["expected_half_waist_height"]:
        raise ArithmeticError("The physical and intrinsic period or true collar conventions differ")
    cut=np.exp(-2*e/target.R)
    spline=BSpline(knots,target.coeff,3,extrapolate=False)
    def a_fields(t):
        t=np.asarray(t,float);at=np.clip(t,target.t0,1)
        C=spline(at);Cp=spline(at,1);Cpp=spline(at,2)
        C=np.where(t<target.t0,0.,C);Cp=np.where(t<target.t0,0.,Cp);Cpp=np.where(t<target.t0,0.,Cpp)
        a=np.log(5.)+2*np.log1p(target.g*t)+C
        ap=2*target.g/(1+target.g*t)+Cp
        app=-2*target.g**2/(1+target.g*t)**2+Cpp
        return a,ap,app
    def fields(s):
        s=np.asarray(s,float)
        if np.any(s<0) or np.max(s)>1+5e-13:raise ArithmeticError("The retained Q left the full material disk")
        s=np.clip(s,0,1);t=np.minimum(s/cut,1.)
        a,ap,app=a_fields(t)
        h=2*np.log(target.R)-np.log(cut)+a
        hs=ap/cut;hss=app/(cut*cut)
        wall=s>=cut
        safe=np.maximum(s,cut)
        return (np.where(wall,2*np.log(target.R)-np.log(safe),h),
                np.where(wall,-1/safe,hs),np.where(wall,1/safe**2,hss))
    derivative_probes=np.r_[0.,cut*target.t0/2,cut*(knots[3:-4]+knots[4:-3])/2,cut,1.]
    h,hp,hpp=fields(derivative_probes)
    jets=dict(at_pole=[float(a[0]) for a in (h,hp,hpp)],at_true_cap_seam=[float(a[-2]) for a in (h,hp,hpp)],
        at_original_disk_boundary=[float(a[-1]) for a in (h,hp,hpp)])
    aa,ap,app=a_fields(np.array([1.]))
    endpoint_errors=[float(abs(aa[0])),float(abs(ap[0]+1)),float(abs(app[0]-1))]
    if max(endpoint_errors)>2e-10:raise ArithmeticError("The true C2 flat seam was not retained numerically")
    # This is a numerical price of the exact analytic target; its all-domain
    # curvature/flux proof is inherited via the proved cylinder insertion.
    with np.load(fullpath,allow_pickle=False) as f:
        W=np.asarray(f["north_six"]);Q=np.asarray(f["full_north_disk_material_chart_six"])
        z=np.asarray(f["z"]);old_h=np.asarray(f["full_north_disk_log_density"])
        if len(W)!=cfg["actual_north_points"] or Q.shape!=(len(W),6,2) or W.shape!=(len(W),6,3):
            raise ArithmeticError("An incomplete physical or material point bank was supplied")
        if not np.array_equal(z,np.asarray(f["material_metric_check_points"])):
            raise ArithmeticError("The true original material points changed")
        parent_eig=metric_eigenvalues(W,Q,old_h)
        parent_log=float(np.max(abs(np.log(parent_eig))))
        if abs(parent_log-cfg["expected_old_log_peak"])>2e-11:
            raise ArithmeticError(("The complete saved world and Q failed their actual parent identity",parent_log))
        ss=np.einsum("ni,ni->n",Q[:,0],Q[:,0])
        newh,newhs,newhss=fields(ss);eig=metric_eigenvalues(W,Q,newh)
        lp=np.max(abs(np.log(eig)),axis=1);gp=np.max(abs(eig-1),axis=1)
        order=np.argsort(lp)[-min(256,len(lp)):][::-1]
        worst=[dict(original_material=[float(z[j].real),float(z[j].imag)],
            actual_material_image=Q[j,0].tolist(),world=W[j,0].tolist(),
            eigenvalues=eig[j].tolist(),log_peak=float(lp[j])) for j in order]
        rcount,acount=map(int,cfg["original_whole_disk_grid"])
        nstructured=1+rcount*acount
        if nstructured>len(z):raise ArithmeticError("The original structured disk bank was truncated")
        zr=z[1:nstructured].reshape(rcount,acount)
        radii=abs(zr[:,0])
        if np.max(abs(abs(zr)-radii[:,None]))>2e-13 or abs(radii[-1]-1)>2e-13:
            raise ArithmeticError("The retained original polar quadrature does not have its asserted structure")
        area_density=np.linalg.norm(np.cross(W[:nstructured,1],W[:nstructured,2]),axis=1)
        mean=area_density[1:].reshape(rcount,acount).mean(axis=1)
        physical_cap_area=2*np.pi*np.trapezoid(np.r_[0.,radii*mean],np.r_[0.,radii])
        physical_half_area=physical_cap_area+P*height
    nodes,weights=np.polynomial.legendre.leggauss(48)
    edges=np.r_[0.,np.unique(knots)]
    integral=0.
    for lo,hi in zip(edges[:-1],edges[1:]):
        if hi<=lo:continue
        tt=(lo+hi)/2+(hi-lo)*nodes/2
        integral+=(hi-lo)/2*float(weights@np.exp(a_fields(tt)[0]))
    exact_target_area_price=np.pi*target.R**2*integral+P*(height+e)
    global_area=cfg["already_proved_target_half_area"]
    if not global_area[0]+P*e<=exact_target_area_price<=global_area[1]+P*e:
        raise ArithmeticError(("The full fixed metric area and disk conventions do not match",exact_target_area_price))
    record=dict(status="completed",original_joint_steps=19,new_physical_steps=0,new_material_steps=0,new_metric_optimization_steps=0,
        actual_north_points=len(W),all_saved_true_world_and_material_jets_retained=True,
        parent_parameter_sha256=sha(parent),complete_parameter_sha256=sha(fullpath),
        intrinsic_parameter_sha256=sha(targetpath),material_chart_identity=cfg["actual_Q_identity"],
        old_log_gram_peak=parent_log,new_log_gram_peak=float(lp.max()),new_relative_gram_peak=float(gp.max()),
        new_minimum_relative_eigenvalue=float(eig.min()),new_maximum_relative_eigenvalue=float(eig.max()),
        actual_diameter_bound=diameter,actual_normal_radius=radius,
        true_extra_product_collar=e,half_waist_height=height,period=P,target_R=target.R,
        relative_runtime_period_difference=relative_period_error,
        exact_endpoint_control_roundoff_upper=coefficient_roundoff,
        finite_endpoint_jet_errors=endpoint_errors,
        numerical_physical_half_area_on_original_polar_bank=float(physical_half_area),
        numerical_new_target_half_area=float(exact_target_area_price),
        directed_target_half_area_inherited_from_cylinder_insertion=[global_area[0]+P*e,global_area[1]+P*e],
        existing_world_geometry_unchanged=True,existing_material_chart_unchanged=True,
        original_PDE_cone_KD_or_inverse_proof_replayed=False,
        complete_continuous_metric_error_certified=False,completion_claimed=False,seconds=time.perf_counter()-began)
    write(out/"summary.json",record);write(out/"actual-new-fixed-metric-worst-points.json",worst)
    definition=dict(exact_R="(pi-31/1500-(3/25)*(1+1/300)+31/5+6/25)/pi",
        true_extension_hex=e.hex(),polar_t_hex=float(target.t0).hex(),knots_hex=[float(x).hex() for x in knots],
        independent_coefficient_hex=[float(x).hex() for x in free],
        constrained_controls="CurvatureMetric.last(exact R, exact dyadic knots, exact logarithm)",
        cylinder_insertion="c=exp(-2e/R); h=2logR-log(s) for s>=c; h=2logR-log(c)+a(s/c) for s<=c",
        target_proof_commit=cfg["target_proof_commit"],actual_target_run=cfg["target_run"],finite_boundary_jets=jets)
    write(out/"the-new-fixed-metric-with-the-actual-product-collar.json",definition)
    np.savez_compressed(out/"actual-new-fixed-metric-working-points.npz",z=z[order],eigenvalues=eig[order],
        Q=Q[order],world_six=W[order],target_h=newh[order],target_hs=newhs[order])
    print("ACTUAL_NINETEENTH_NEW_FULL_FLUX_METRIC_PRICE",json.dumps(record,allow_nan=False),flush=True)

if __name__=="__main__":main()
