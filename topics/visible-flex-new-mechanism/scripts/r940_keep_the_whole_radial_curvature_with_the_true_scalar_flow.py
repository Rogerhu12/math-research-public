"""An actual intrinsic-curvature gate for the complete scalar-flow problem.

The exact function exp(h)/r^2 is jointly convex in h and r>0. Its supporting
plane gives two genuine sufficient linear rows, including the true radius
variation. A whole-domain directed certificate decides each actual trial.
"""
import hashlib,json,math,shutil
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from flint import arb,ctx
from actual_radial_target import ActualRadialTarget,exact,high,bounds


def parameters(model):
    return dict(radial_log_density_knots=np.asarray(model.radial.knots,float),
        radial_log_density_coefficients=np.asarray(model.radial.coefficients,float),
        period=np.asarray(model.period),extension=np.asarray(model.carrier.extension),
        transition=np.asarray(model.carrier.transition),radius=np.asarray(model.r),
        diameter_bound=np.asarray(model.d))


def identity(values):
    digest=hashlib.sha256()
    for key in ("radial_log_density_knots","radial_log_density_coefficients","period","extension","transition"):
        value=np.asarray(values[key],dtype="<f8")
        digest.update(key.encode()+b"\0"+str(value.shape).encode()+b"\0"+value.tobytes())
    return digest.hexdigest()


def design(target,s):
    s=np.asarray(s,float);safe=np.maximum(s,1e-200)
    u=np.clip((-.5*np.log(safe)/target.sigma-target.extension)/target.transition,0.,1.)
    H=u**3*(10-15*u+6*u*u)
    base=-(1-H)*(2*np.log(target.sigma)+np.log(safe))
    B=BSpline.design_matrix(s,target.knots,3,extrapolate=False).tocsr()
    A=B.multiply(H[:,None]).tocsr()
    spline=BSpline(target.knots,np.eye(len(target.coefficients)),3,extrapolate=False)
    Bp=spline(s,nu=1);Bpp=spline(s,nu=2)
    L=H[:,None]*(Bp+s[:,None]*Bpp);lb=np.zeros(len(s))
    active=(u>0)&(u<1);z=s[active];v=u[active]
    Hu=30*v*v*(1-v)**2;Huu=60*v*(1-v)*(1-2*v)
    c2=Huu/(4*target.sigma**2*target.transition**2*z);c1=-Hu/(target.sigma*target.transition)
    b=-2*np.log(target.sigma)-np.log(z)
    L[active]+=c2[:,None]*B[active].toarray()+c1[:,None]*Bp[active]
    lb[active]=-c2*b+c1/z
    return base,A,lb,sparse.csr_matrix(L)


def initial_sites(target,count):
    joins=[math.exp(-2*target.sigma*(target.extension+v*target.transition)) for v in (0,1)]
    pieces=[np.linspace(a,b,17) for a,b in zip(target.knots[:-1],target.knots[1:]) if b>a]
    return np.unique(np.r_[np.linspace(0,1,count),np.geomspace(1e-12,1,513),joins,*pieces])


def restore(model,parent_path,root,out,cfg):
    ctx.prec=cfg["radial_curvature_precision_bits"]
    model.radial_curvature_certificates={}
    target=ActualRadialTarget(parameters(model))
    model.radial_curvature_sites=initial_sites(target,cfg["radial_curvature_work_sites"])
    proof=json.loads((root/cfg["radial_target_certificate_member"]).read_bytes())
    parameter_path=root/cfg["radial_target_parameters_member"]
    with parameter_path.open("rb") as stream:
        if hashlib.file_digest(stream,"sha256").hexdigest()!=proof["parameter_sha256"]:
            raise ArithmeticError("The actual radial curvature proof parameter changed")
    with np.load(parameter_path,allow_pickle=False) as certified:
        for key in ("radial_log_density_knots","radial_log_density_coefficients","period","extension","transition"):
            if not np.array_equal(np.asarray(parameters(model)[key]),certified[key]):
                raise ArithmeticError(("The actual radial proof is for a different target",key))
    if not proof["whole_radial_domain_certified"]:raise ArithmeticError("No complete incoming radial curvature certificate")
    for member in (cfg["radial_target_parameters_member"],cfg["radial_target_cover_member"],cfg["radial_target_certificate_member"]):
        shutil.copyfile(root/member,out/Path(member).name)
    proof=dict(proof,parameter_member=Path(cfg["radial_target_parameters_member"]).name,
        curvature_cover_member=Path(cfg["radial_target_cover_member"]).name,
        target_identity=identity(parameters(model)),incoming_proof_reused=True)
    model.radial_curvature_certificates[proof["target_identity"]]=proof
    with np.load(parent_path,allow_pickle=False) as parent:
        model.curvature_target_replacements=int(parent.get("curvature_feasible_target_replacement_count",0))
    accepted,current=certify(model,out,"initial-current-radius",cfg)
    if not accepted:raise ArithmeticError(("The actual incoming new target is not certified at its current radius",current))
    return current


def sufficient_rows(model,nv,cfg):
    """Return A*d <= b, with the true radius derivative dr=.1*dD."""
    target=ActualRadialTarget(parameters(model))
    s=model.radial_curvature_sites;base,A,lb,L=design(target,s)
    coeff=model.radial.coefficients;h=base+A@coeff;lap=lb+L@coeff
    weight=(cfg["radial_curvature_linear_ratio"]/2)*np.exp(h)/model.r**2
    # For new h and r, exp(h_new)/r_new^2 is above
    # exp(h)/r^2*(1+dh-2*dr/r). Both signs are required.
    density=sparse.vstack([L-A.multiply(weight[:,None]),-L-A.multiply(weight[:,None])],format="coo")
    rows=density.row;cols=model.physical_size+density.col;data=density.data
    m=2*len(s)
    rad=np.r_[.2*weight/model.r,.2*weight/model.r]
    rr=np.r_[rows,np.arange(m)];cc=np.r_[cols,np.full(m,model.diameter_parameter_index)]
    vv=np.r_[data,rad]
    matrix=sparse.csc_matrix((vv,(rr,cc)),shape=(m,nv));rhs=np.r_[weight-lap,weight+lap]
    derivative=BSpline(target.knots,np.eye(len(coeff)),3)(0.,nu=1)
    pole=sparse.csc_matrix((-derivative,(np.zeros(len(coeff),dtype=int),
        model.physical_size+np.arange(len(coeff)))),shape=(1,nv))
    matrix=sparse.vstack([matrix,pole],format="csc")
    rhs=np.r_[rhs,float(derivative@coeff)-cfg["minimum_negative_pole_log_derivative"]]
    return matrix,rhs


def current(model,cfg):
    ctx.prec=cfg["radial_curvature_precision_bits"]
    key=identity(parameters(model));proof=model.radial_curvature_certificates.get(key)
    if proof is None or not proof.get("whole_radial_domain_certified"):
        raise ArithmeticError("This actual target has no complete curvature certificate")
    upper=exact(proof["maximum_curvature_upper_on_all_successful_intervals"])
    product=upper*exact(model.r)**2
    if not product<exact(cfg["radial_curvature_actual_ratio"]):
        raise ArithmeticError("The actual radius exceeds the saved target curvature certificate")
    return dict(proof,current_normal_radius=model.r,
        current_radius_squared_times_curvature_upper=high(product),
        actual_radius_condition_proved=True)


def certify(model,out,tag,cfg):
    values=parameters(model);key=identity(values)
    old=model.radial_curvature_certificates.get(key)
    if old is not None:
        product=exact(old["maximum_curvature_upper_on_all_successful_intervals"])*exact(model.r)**2
        if product<exact(cfg["radial_curvature_actual_ratio"]):
            return True,current(model,cfg)
    target=ActualRadialTarget(values);ctx.prec=cfg["radial_curvature_precision_bits"]
    limit=exact(cfg["radial_curvature_actual_ratio"])/exact(model.r)**2
    _,sampled=target.floating(model.radial_curvature_sites)
    order=np.argsort(abs(sampled))[::-1]
    for j in order[:8]:
        s=Fraction(float(model.radial_curvature_sites[j]))
        for variant in target.sigmas:
            _,K=target.directed(s,s,variant)
            if abs(K)>limit:
                record=dict(whole_radial_domain_certified=False,strict_actual_point_violation=True,
                    s=float(s),K=bounds(K),specified_curvature_limit=bounds(limit),
                    actual_radius=model.r,variant=variant,target_identity=key)
                (out/("actual-radial-curvature-rejection-"+tag+".json")).write_text(json.dumps(record)+"\n")
                return False,record
    joins=[math.exp(-2*target.sigma*(target.extension+v*target.transition)) for v in (0,1)]
    cuts=sorted(set([Fraction(0),Fraction(1)]+[Fraction(float(v)) for v in target.knots if 0<v<1]+[Fraction(v) for v in joins if 0<v<1]))
    passed=[];todo=[];checks=0;maximum=0.;old_leaves_reused=0
    if old is not None and old.get("curvature_cover_member"):
        previous=json.loads((out/old["curvature_cover_member"]).read_bytes())
        for a,b,upper in previous["passed"]:
            if exact(upper)<limit:
                passed.append([a,b,upper]);maximum=max(maximum,upper);old_leaves_reused+=1
            else:todo.append((Fraction(a),Fraction(b)))
    else:todo=[(a,b) for a,b in zip(cuts[:-1],cuts[1:])]
    pending=[]
    while todo:
        a,b=todo.pop();checks+=1;enclosures={}
        for variant in target.sigmas:
            try:_,K=target.directed(a,b,variant);enclosures[variant]=K
            except ArithmeticError:enclosures[variant]=None
        if all(K is not None and abs(K)<limit for K in enclosures.values()):
            upper=max(high(abs(K)) for K in enclosures.values());maximum=max(maximum,upper)
            passed.append([str(a),str(b),upper]);continue
        # A midpoint is a true new radial row if the proposed function fails.
        midpoint=(a+b)/2;strict=False
        for variant in target.sigmas:
            _,K=target.directed(midpoint,midpoint,variant)
            if abs(K)>limit:strict=True;break
        if strict:
            model.radial_curvature_sites=np.unique(np.r_[model.radial_curvature_sites,float(midpoint)])
            pending.append([str(a),str(b)]);pending.extend([[str(c),str(d)] for c,d in todo]);todo.clear();break
        if checks>=cfg["radial_curvature_maximum_interval_checks"]:
            pending.append([str(a),str(b)]);pending.extend([[str(c),str(d)] for c,d in todo]);todo.clear();break
        todo.extend([(a,midpoint),(midpoint,b)])
    cover_member="actual-radial-curvature-cover-"+tag+".json"
    report=dict(whole_radial_domain_certified=not pending,checks=checks,successful_intervals=len(passed),
        unresolved_intervals=len(pending),maximum_curvature_upper_on_all_successful_intervals=maximum,
        exact_requested_curvature_limit=bounds(limit),precision_bits=ctx.prec,
        both_binary_runtime_and_exact_two_pi_scales=True,target_identity=key,
        reused_complete_intervals_of_the_same_target=old_leaves_reused,
        curvature_cover_member=cover_member,current_normal_radius=model.r)
    (out/cover_member).write_text(json.dumps(dict(report=report,passed=passed,unresolved=pending))+"\n")
    if pending:return False,report
    member="actual-radial-curvature-parameters-"+tag+".npz"
    np.savez_compressed(out/member,**values)
    with (out/member).open("rb") as stream:parameter_sha=hashlib.file_digest(stream,"sha256").hexdigest()
    report.update(parameter_member=member,parameter_sha256=parameter_sha)
    model.radial_curvature_certificates[key]=report
    (out/("actual-radial-curvature-certificate-"+tag+".json")).write_text(json.dumps(report,indent=2)+"\n")
    return True,current(model,cfg)
