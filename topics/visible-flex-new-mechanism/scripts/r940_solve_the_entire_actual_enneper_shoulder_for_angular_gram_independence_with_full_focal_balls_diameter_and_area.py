"""Joint angular Gram and whole physical geometry on retained complete Enneper shoulders.

The inputs are the saved stage-0 and stage-2 actual fields from run 47743081454.
No original seed or geometry-only optimization is repeated. All six physical
jets, hard disks, curvature, opposite balls, and the complete diameter are real.
The radial metric remains free until a successful candidate is explicitly frozen.
"""
from pathlib import Path
import hashlib,json,sys,time,traceback
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import simpson
import template as base
import geometry as geo
from tensor import TensorBasis,AngleGram,derivative_check,gram

L=6.2;Q=1.15;RAD=.49;D_MAX=4.9
CORE_AREA=np.pi*(Q**2+Q**4+Q**6/3)
DISK_AREA=np.pi*.25**2
AREA_LIMIT=(428*np.pi/3)*RAD**2

def save_json(path,obj):
    path.write_text(json.dumps(obj,indent=2)+"\n")

def insert_once(t,c,x,p=5):
    # Boehm's knot insertion, with x strictly inside an old nonzero knot span.
    k=int(np.searchsorted(t,x,side="right")-1)
    if np.any(abs(t-x)<1e-15):raise ValueError("The requested knot already exists")
    out=np.zeros((len(c)+1,)+c.shape[1:])
    out[:k-p+1]=c[:k-p+1];out[k+1:]=c[k:]
    for i in range(k-p+1,k+1):
        a=(x-t[i])/(t[i+p]-t[i])
        out[i]=a*c[i]+(1-a)*c[i-1]
    return np.insert(t,k+1,x),out

def nested_prolong(c,old,new):
    if new.spans%old.spans or new.modes<old.modes:
        raise ValueError("Only nested complete spaces may prolong the retained field")
    coeff=np.zeros((len(old.knots)-6,1+2*new.modes,3))
    coeff[old.free,:1+2*old.modes]=np.asarray(c).reshape(old.shape)
    knots=old.knots.copy()
    for j in range(1,new.spans):
        x=j/new.spans
        if np.min(abs(knots-x))<1e-15:continue
        knots,coeff=insert_once(knots,coeff,x)
    if len(knots)!=len(new.knots) or np.max(abs(knots-new.knots))>2e-15:
        raise ArithmeticError("Nested knots do not coincide")
    if np.max(abs(np.r_[coeff[:3].ravel(),coeff[-3:].ravel()]))>1e-14:
        raise ArithmeticError("Prolongation changes a hard two-jet")
    return coeff[new.free]

def radial_summary(W,u,L):
    G=gram(W);M=G.mean(axis=1);E,F,Gg=M[:,0,0],M[:,0,1],M[:,1,1]
    fs,ft,fss,fst,ftt=[W[:,:,i] for i in range(1,6)]
    ep=2*np.mean(np.sum(fs*fss,axis=2),axis=1)
    fp=np.mean(np.sum(fss*ft+fs*fst,axis=2),axis=1)
    gp=2*np.mean(np.sum(ft*fst,axis=2),axis=1)
    gpp=2*np.mean(np.sum(fst*fst-ftt*fss,axis=2),axis=1)
    A=E-F*F/Gg
    ap=ep-2*F*fp/Gg+F*F*gp/Gg**2
    K=-gpp/(2*Gg*A)+gp*gp/(4*Gg*Gg*A)+gp*ap/(4*Gg*A*A)
    return dict(mean_quotient_length=float(simpson(np.sqrt(A),x=u*L)),
                mean_circumference_radius_range=[float(np.sqrt(Gg).min()),float(np.sqrt(Gg).max())],
                mean_metric_curvature_range=[float(K.min()),float(K.max())],
                scope="Curvature of the angular-mean metric; only a diagnostic until the full angular Gram residual vanishes.")

def area_terms(W,quadrature,weight=1.):
    """Actual and angular-mean full areas, with the exact mean-area load."""
    T=W[:,:,1:3];G=gram(W);mean=G.mean(axis=1)
    det=np.linalg.det(mean)
    if np.min(det)<=0:raise ArithmeticError("The angular mean loses positive definiteness")
    a=np.sqrt(det);cross=np.cross(T[:,:,0],T[:,:,1])
    actual=np.linalg.norm(cross,axis=2)
    real=CORE_AREA+DISK_AREA+2*np.pi*np.sum(quadrature*actual.mean(axis=1))
    averaged=CORE_AREA+DISK_AREA+2*np.pi*np.sum(quadrature*a)
    residual=max(0.,averaged/AREA_LIMIT-1)
    loads=np.zeros_like(W)
    factor=weight*residual/AREA_LIMIT
    loads[:,:,1:3]=factor*(2*np.pi*quadrature*a/W.shape[1])[:,None,None,None]*np.einsum("uij,utjx->utix",np.linalg.inv(mean),T)
    return .5*weight*residual**2,loads,dict(actual_closed_area=float(real),
            angular_mean_closed_area=float(averaged),closed_area_necessary_limit=float(AREA_LIMIT),
            mean_area_excess=float(averaged-AREA_LIMIT))

def physical_scene(u,theta,B):
    baseline=base.seed(u,theta,L,Q,.25,-2.5)
    hardX,hardN,core,disk=geo.parts(theta,max(19,(len(u)+1)//2),10)
    guide=(Q*(1+Q*Q)*(1-u)+.25*u)[:,None]
    rq=simpson(np.eye(len(u)),x=u*L,axis=0)
    if np.min(rq)<=0:raise ArithmeticError("Use positive complete radial quadrature")
    return baseline,hardX,hardN,core,disk,guide,rq

def all_diagnostics(W,u,theta,scene,angle,weights,triangles=False):
    baseline,hardX,hardN,core,disk,guide,rq=scene
    physical,_,stats=geo.objective(W,guide,hardX,hardN,weights,rq)
    _,_,ar=area_terms(W,rq)
    metric=angle.diagnose(W)
    stats.update(ar);stats.update(metric);stats.update(radial_summary(W,u,L))
    stats["complete_boundary_six_error"]=float(np.max(abs(W[[0,-1]]-baseline[[0,-1]])))
    if triangles:stats["triangles"]=geo.tri_audit([*core[:-1],*W[:,:,0],*disk[1:]])
    stats["physical_objective"]=float(physical)
    return stats

def differential_audit(fun,x,rng):
    perturb=rng.normal(size=x.size);perturb/=np.linalg.norm(perturb)
    testpoint=x+2.e-4*perturb;value,grad=fun(testpoint);out=[]
    for j in range(2):
        direction=rng.normal(size=x.size);direction/=np.linalg.norm(direction)
        exact=float(grad@direction)
        for h in (2.e-5,2.e-6):
            fd=(fun(testpoint+h*direction)[0]-fun(testpoint-h*direction)[0])/(2*h)
            out.append(dict(direction=j,step=h,finite_difference=float(fd),adjoint=exact,
                            normalized_error=float(abs(fd-exact)/max(1.,abs(fd),abs(exact)))))
    return out

def find_retained(root,stage):
    paths=list(root.rglob("physical-stage-"+str(stage)+".npz"))
    if len(paths)!=1:raise ArithmeticError(("Expected one saved complete physical field",stage,paths))
    with np.load(paths[0]) as z:
        return {k:z[k].copy() for k in ("coeff","t","theta","six")},paths[0]

def main(cfg,out,retained):
    start=time.perf_counter();out.mkdir(exist_ok=True)
    geo.base=base;geo.TensorBasis=TensorBasis
    rng=np.random.default_rng(193704)
    u=np.linspace(0,1,int(cfg["work_radial_nodes"]));theta=2*np.pi*np.arange(int(cfg["work_angle_nodes"]))/int(cfg["work_angle_nodes"])
    B=TensorBasis(u,theta,L,spans=int(cfg["radial_spans"]),modes=int(cfg["angle_modes"]))
    scene=physical_scene(u,theta,B);W0=scene[0]
    weights=dict(focal=9.,pencil=8.,rank=5.,ordinary=240.,opposite=150.,diameter=75.,length=.35)
    all_runs=[]
    for source_stage in cfg["source_stages"]:
        history=[];prefix="from-geometry-stage-"+str(source_stage)
        try:
            old,oldpath=find_retained(retained,source_stage)
            oldB=TensorBasis(old["t"],old["theta"],L,spans=18,modes=6)
            before=base.seed(old["t"],old["theta"],L,Q,.25,-2.5)+oldB.eval(old["coeff"])
            field_error=float(np.max(abs(before-old["six"])))
            if field_error>3.e-10:raise ArithmeticError(("Saved complete field differs",field_error))
            c=nested_prolong(old["coeff"],oldB,B)
            audit_u=np.r_[0.,(np.arange(233)+.371)/233,1.]
            audit_theta=2*np.pi*(np.arange(101)+.193)/101
            old_a=TensorBasis(audit_u,audit_theta,L,spans=18,modes=6)
            new_a=TensorBasis(audit_u,audit_theta,L,spans=B.spans,modes=B.modes)
            transfer_error=float(np.max(abs(old_a.eval(old["coeff"])-new_a.eval(c))))
            if transfer_error>5.e-10:raise ArithmeticError(("Nested physical two-jet prolongation failed",transfer_error))
            initial=W0+B.eval(c);angle=AngleGram(initial,u,L)
            reference_area=float(np.sum(angle.weight**2)*len(theta))
            norm=np.sqrt(reference_area)
            check=derivative_check(B,angle,initial,seed=917263+int(source_stage))
            provenance=dict(retained_file=oldpath.name,retained_file_sha256=hashlib.sha256(oldpath.read_bytes()).hexdigest(),
                            retained_actual_two_jet_error=field_error,nested_complete_two_jet_error=transfer_error,
                            work_shape=[len(u),len(theta)],tensor_shape=list(B.shape),
                            reference_area=reference_area,adjoint_check=check)
            save_json(out/(prefix+"-provenance.json"),provenance)
            print("JOINT_SHOULDER_SOURCE",json.dumps(dict(source_stage=source_stage,**provenance)),flush=True)
            first=all_diagnostics(initial,u,theta,scene,angle,weights,triangles=True)
            print("JOINT_SHOULDER_INITIAL",json.dumps(dict(source_stage=source_stage,**first)),flush=True)
            save_json(out/(prefix+"-initial.json"),first)
            forward,adjoint=geo.prep(B,L)
            for level,lev in enumerate(cfg["joint_stages"]):
                anchor=c.copy();calls=0;accepted=0;last={}
                multiplier=float(lev["angle_weight"]);area_weight=float(lev.get("area_weight",8.))
                def fun(x):
                    nonlocal calls,last
                    C=anchor+forward(x)
                    W=W0+B.eval(C)
                    cost,loads,stats=geo.objective(W,scene[5],scene[1],scene[2],weights,scene[6])
                    residual=angle.residual(W)/norm
                    metric_cost=.5*float(np.sum(residual**2))
                    loads+=multiplier*angle.field_adjoint(W,residual/norm)
                    ac,al,ast=area_terms(W,scene[6],area_weight)
                    loads+=al
                    value=cost+multiplier*metric_cost+ac
                    grad=adjoint(B.transpose(loads))
                    if not np.isfinite(value) or not np.all(np.isfinite(grad)):
                        raise ArithmeticError("Nonfinite actual joint field or gradient")
                    calls+=1
                    last=dict(evaluations=calls,total=float(value),angle_cost=metric_cost,
                              physical_cost=float(cost),area_cost=float(ac),
                              curvature=stats["max_abs_k"],diameter=stats["point_D"],
                              opposite=max(stats["opposite_plus"],stats["opposite_minus"]),
                              **ast)
                    return value,grad
                zero=np.zeros(B.size)
                if level==0:
                    diff=differential_audit(fun,zero,rng)
                    save_json(out/(prefix+"-joint-directional-check.json"),diff)
                    print("JOINT_SHOULDER_DIRECTIONAL",json.dumps(dict(source_stage=source_stage,checks=diff)),flush=True)
                def callback(x):
                    nonlocal accepted
                    accepted+=1
                    if accepted%25==0:
                        print("JOINT_SHOULDER_STEP",json.dumps(dict(source_stage=source_stage,level=level,accepted=accepted,**last)),flush=True)
                        C=anchor+forward(x)
                        np.savez_compressed(out/(prefix+"-latest.npz"),coeff=C,u=u,theta=theta,L=L,shoulder_six=W0+B.eval(C))
                ans=minimize(fun,zero,jac=True,method="L-BFGS-B",callback=callback,
                             options=dict(maxiter=int(lev["iterations"]),maxls=35,maxcor=35,ftol=2.e-13,gtol=2.e-8))
                c=anchor+forward(ans.x);W=W0+B.eval(c)
                report=all_diagnostics(W,u,theta,scene,angle,weights,triangles=True)
                report.update(source_stage=int(source_stage),level=level,angle_weight=multiplier,
                              iterations=int(ans.nit),evaluations=int(ans.nfev),message=str(ans.message),
                              actual_solve_calls=calls,full_joint_objective=float(ans.fun))
                np.savez_compressed(out/(prefix+"-level-"+str(level)+".npz"),coeff=c,u=u,theta=theta,L=L,shoulder_six=W,
                                    mean_metric=gram(W).mean(axis=1),radial_spans=B.spans,angle_modes=B.modes)
                history.append(report);save_json(out/(prefix+"-levels.json"),history)
                print("JOINT_SHOULDER_LEVEL",json.dumps(report),flush=True)
                # Same coefficients, same physical function, no interpolation of jets.
                hu=np.linspace(0,1,int(cfg["held_radial_nodes"]));ht=2*np.pi*np.arange(int(cfg["held_angle_nodes"]))/int(cfg["held_angle_nodes"])
                HB=TensorBasis(hu,ht,L,spans=B.spans,modes=B.modes);hs=physical_scene(hu,ht,HB)
                HW=hs[0]+HB.eval(c);ha=AngleGram(HW,hu,L)
                held=all_diagnostics(HW,hu,ht,hs,ha,weights,triangles=True)
                held.update(source_stage=int(source_stage),level=level,actual_grid=[len(hu),len(ht)])
                save_json(out/(prefix+"-held-"+str(level)+".json"),held)
                np.savez_compressed(out/(prefix+"-held-"+str(level)+".npz"),coeff=c,u=hu,theta=ht,L=L,
                                    shoulder_six=HW,mean_metric=gram(HW).mean(axis=1),radial_spans=B.spans,angle_modes=B.modes)
                print("JOINT_SHOULDER_HELD",json.dumps(held),flush=True)
            all_runs.append(dict(source_stage=source_stage,status="completed",history=history))
        except BaseException as exc:
            traceback.print_exc()
            failure=dict(source_stage=source_stage,status="partial",error=repr(exc),history=history)
            all_runs.append(failure);print("JOINT_SHOULDER_FAILURE",json.dumps(failure),flush=True)
            save_json(out/(prefix+"-failure.json"),failure)
    result=dict(runs=all_runs,seconds=time.perf_counter()-start,
                old_geometry_optimizations_repeated=0,original_seed_computations_repeated=0,
                frozen_common_metric=False,whole_continuum_tube_claimed=False,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    save_json(out/"summary.json",result)
    print("JOINT_SHOULDER_FINAL",json.dumps(result),flush=True)

if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    main(cfg,Path(sys.argv[3]),Path(sys.argv[2]))
