"""Change the complete material registration on the actual eight-step world.

The physical image, complete target metric, true closed waist and panel clock
remain fixed. Each new layer is Id + H times an actual two-component cardinal
cubic spline. Exact binary-coefficient rational difference bounds certify a
global Lipschitz constant below one; H is zero on the same open hard collar.
The full 2x2 target pullback is differentiated and actually repriced at every
retained material point. Matrix cones are proposal linearizations only.
"""
import hashlib,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from finite_focal_reserve import triplet
from actual_local_world import ExactPrimitiveGamma
from actual_radial_tensor import RadialTensor
from actual_area_metric import AreaDensity,AngularRadius

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def invsqrt(G):
    e,V=np.linalg.eigh(G)
    if np.min(e)<=0:raise ArithmeticError("A true complete Gram is not positive")
    return np.einsum("nik,nk,njk->nij",V,1/np.sqrt(e),V)
def cutoff_six(q,R,e,tr):
    n=len(q);s=np.sum(q*q,axis=1);out=np.zeros((n,6))
    inner=np.exp(-2*(e+tr)/R);outer=np.exp(-2*e/R)
    out[s<=inner,0]=1.
    active=(s>inner)&(s<outer)
    if np.any(active):
        p=q[active];ss=s[active];ell=-.5*R*np.log(ss);u=(ell-e)/tr
        out[active,0]=u**3*(10-15*u+6*u*u)
        hp=30*u*u*(1-u)**2/tr;hpp=60*u*(1-u)*(1-2*u)/tr**2
        grad=-R*p/ss[:,None]
        Hess=np.empty((len(p),2,2));Hess[:]=2*R*p[:,:,None]*p[:,None,:]/ss[:,None,None]**2
        Hess[:,0,0]-=R/ss;Hess[:,1,1]-=R/ss
        out[active,1:3]=hp[:,None]*grad
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            out[active,3+k]=hpp*grad[:,a]*grad[:,b]+hp*Hess[:,a,b]
    return out
def layer_rows(field,q,R,e,tr):
    cols,raw=field.rows(q[:,0]+1j*q[:,1]);raw=np.stack(raw,axis=1)
    H=cutoff_six(q,R,e,tr);v=H[:,:1,None]*raw
    for a in range(2):v[:,1+a]+=H[:,1+a,None]*raw[:,0]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        v[:,3+k]+=H[:,3+k,None]*raw[:,0]+H[:,1+a,None]*raw[:,1+b]+H[:,1+b,None]*raw[:,1+a]
    return cols,v
def compose_layer(Q,coeff,cells,R,e,tr,chunk=18000):
    field=CardinalDiskField(cells,coeff);out=np.empty_like(Q)
    for start in range(0,len(Q),chunk):
        parent=Q[start:start+chunk];cols,rows=layer_rows(field,parent[:,0],R,e,tr)
        V=np.einsum("nks,nsc->nkc",rows,coeff[cols])
        T=V[:,1:3].copy();T[:,0,0]+=1;T[:,1,1]+=1
        part=out[start:start+len(parent)]
        part[:,0]=parent[:,0]+V[:,0];part[:,1:3]=parent[:,1:3]@T
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            part[:,3+k]=np.einsum("ni,nij->nj",parent[:,3+k],T)
            part[:,3+k]+=parent[:,1+a,0,None]*parent[:,1+b,0,None]*V[:,3]
            part[:,3+k]+=(parent[:,1+a,0]*parent[:,1+b,1]+parent[:,1+a,1]*parent[:,1+b,0])[:,None]*V[:,4]
            part[:,3+k]+=parent[:,1+a,1,None]*parent[:,1+b,1,None]*V[:,5]
    if np.max(np.linalg.norm(out[:,0],axis=1))>1+3e-12:raise ArithmeticError("The true new material map left the disk")
    return out
def rational_layer_certificate(coeff,cells,R,e,tr):
    # e^-x >= 1-x gives r_inner > 1-.254/3; the quintic H has
    # |grad H| <= (15/8)*3.006/(.239*(1-.254/3)) < 32.
    if not (3<=R<3.006 and 0<=e<=.013 and .239<=tr<=.241):
        raise ArithmeticError("The explicit whole-cutoff derivative bound is inapplicable")
    n=cells+3;a=np.asarray(coeff).reshape(n,n,2)
    f=[[[Fraction.from_float(float(a[i,j,k])) for k in range(2)] for j in range(n)] for i in range(n)]
    M=max(sum(abs(x) for x in f[i][j]) for i in range(n) for j in range(n))
    dx=max(sum(abs(f[i+1][j][k]-f[i][j][k]) for k in range(2)) for i in range(n-1) for j in range(n))*Fraction(cells,2)
    dy=max(sum(abs(f[i][j+1][k]-f[i][j][k]) for k in range(2)) for i in range(n) for j in range(n-1))*Fraction(cells,2)
    L=dx+dy+32*M
    return dict(exact_Lipschitz_upper_numerator=str(L.numerator),exact_Lipschitz_upper_denominator=str(L.denominator),
        Lipschitz_upper=float(np.nextafter(float(L),np.inf)),global_C2_diffeomorphism=bool(L<1),
        fixed_open_hard_collar=True,coefficient_l1_upper=float(M)),L
class Target:
    def __init__(self,density,angular,w,cross):
        self.density=density;self.angular=angular;self.w=np.asarray(w);self.cross=np.asarray(cross)
        self.wspline=BSpline(angular.knots,self.w,5,extrapolate=False)
        self.cspline=BSpline(density.model.knots,self.cross,3,extrapolate=False)
        self.rho0=float(np.exp(density.alpha(np.array([0.]))[0]))
    def at(self,q,gradient=False):
        s=np.sum(q*q,axis=1)
        if np.max(s)>1+1e-10:raise ArithmeticError("Target evaluated outside its material disk")
        s=np.clip(s,0,1);d=self.density;R=d.model.R;e=d.model.e;tr=d.model.tr
        Hjet=cutoff_six(np.column_stack((np.sqrt(s),np.zeros(len(s)))),R,e,tr)
        H=Hjet[:,0];Hs=np.zeros_like(s);nz=s>1e-24
        Hs[nz]=Hjet[nz,1]/(2*np.sqrt(s[nz]))
        raw=d.spline(s);raws=d.spline(s,1);safe=np.maximum(s,1e-300);flat=np.log(R*R/safe)
        alpha=H*raw+(1-H)*flat;rho=np.exp(alpha)
        A=d.at(s);x=np.minimum(A/d.Af,1.);W=self.wspline(x)
        zeta=H*self.cspline(s);b=s*zeta;c=np.empty_like(s)
        c[nz]=W[nz]/s[nz];c[~nz]=self.rho0
        if np.min(c)<=0:raise ArithmeticError("The frozen complete metric lost positivity")
        a=(rho*rho+b*b)/c;g=np.empty((len(s),2,2));g[:,0,0]=a;g[:,1,1]=c;g[:,0,1]=g[:,1,0]=b
        E=np.zeros_like(g);E[~nz,0,0]=1;E[~nz,1,1]=1
        E[nz,:,0]=q[nz]/np.sqrt(s[nz,None]);E[nz,0,1]=-E[nz,1,0];E[nz,1,1]=E[nz,0,0]
        C=E@g@E.swapaxes(1,2)
        if not gradient:return C
        alphas=H*raws+Hs*(raw-flat)-(1-H)/safe
        rhos=rho*alphas;bs=zeta+s*(Hs*self.cspline(s)+H*self.cspline(s,1))
        Ws=self.wspline(x,1)*np.pi*rho/d.Af;Ws[A>=d.Af]=0.
        cs=np.empty_like(s);cs[nz]=(Ws[nz]*s[nz]-W[nz])/s[nz]**2
        WA2=float(self.wspline(0.,2))/d.Af**2
        cs[~nz]=.5*self.rho0*float(d.spline(0.,1))+.5*WA2*np.pi**2*self.rho0**2
        aa=(2*rho*rhos+2*b*bs-a*cs)/c
        gs=np.empty_like(g);gs[:,0,0]=aa;gs[:,1,1]=cs;gs[:,0,1]=gs[:,1,0]=bs
        radial=E@gs@E.swapaxes(1,2)
        omega=np.array([[0.,-1.],[1.,0.]]);angular=omega@C-C@omega
        grad=np.zeros((len(s),2,2,2));angle=np.zeros_like(q)
        angle[nz,0]=-q[nz,1]/s[nz];angle[nz,1]=q[nz,0]/s[nz]
        for axis in range(2):grad[:,axis]=2*q[:,axis,None,None]*radial+angle[:,axis,None,None]*angular
        grad[~nz]=0.
        return C,grad
    def pullback(self,Q):
        H=self.at(Q[:,0]);return Q[:,1:3]@H@Q[:,1:3].swapaxes(1,2)
def price(target,Q,G):
    P=target.pullback(Q);white=invsqrt(P);ev=np.linalg.eigvalsh(white@G@white)
    errors=np.max(abs(ev-1),axis=1)
    return dict(relative_errors=errors,complete_relative_Gram_error=float(np.max(errors)),
        complete_relative_log_error=float(np.max(abs(np.log(ev)))),
        relative_eigenvalue_min=float(np.min(ev)),relative_eigenvalue_max=float(np.max(ev)),
        finite_map_minimum_singular_value=float(np.min(np.linalg.svd(Q[:,1:3],compute_uv=False))))
def scalars(state):return {k:v for k,v in state.items() if np.isscalar(v)}
def variables(cells,R,e):
    n=cells+3;ids=np.full((n,n,2),-1,int);count=0
    def dist(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    outer=np.exp(-2*e/R)
    for i in range(n):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(n):
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            if dist(x0,x1)**2+dist(y0,y1)**2>=outer:continue
            for c in range(2):ids[i,j,c]=count;count+=1
    return ids.reshape(-1,2),count
def propose(target,Q,G,ids,nv,cells,R,e,tr,old_error,cfg):
    began=time.perf_counter();n=len(Q);white=invsqrt(G);M=white@Q[:,1:3]
    H,gradient=target.at(Q[:,0],True);C=M@H@M.swapaxes(1,2)
    cols,rows=layer_rows(CardinalDiskField(cells),Q[:,0],R,e,tr)
    rr=[];cc=[];vv=[]
    for axis in range(2):
        for slot in range(16):
            column=ids[cols[:,slot],axis]
            DV=np.zeros((n,2,2));DV[:,:,axis]=rows[:,1:3,slot]
            delta=DV@H+H@DV.swapaxes(1,2)+gradient[:,axis]*rows[:,0,slot,None,None]
            dC=M@delta@M.swapaxes(1,2);values=triplet(dC)
            rrr=3*np.arange(n)[:,None]+np.arange(3)[None,:];ccc=np.broadcast_to(column[:,None],rrr.shape)
            take=(ccc>=0)&(values!=0);rr.append(rrr[take]);cc.append(ccc[take]);vv.append(values[take])
    jac=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,nv))
    # A genuine central difference changes the full metric and Q's derivatives.
    probe=1e-5*np.sin(np.arange(nv)+.273);coeff=np.where(ids>=0,probe[np.maximum(ids,0)],0.)
    dt=1e-3
    plus=compose_layer(Q,dt*coeff,cells,R,e,tr);minus=compose_layer(Q,-dt*coeff,cells,R,e,tr)
    diff=white@(target.pullback(plus)-target.pullback(minus))@white/(2*dt)
    audit=float(np.max(abs(triplet(diff).ravel()-jac@probe)))
    if audit>cfg["maximum_true_column_audit"]:raise ArithmeticError(("True material columns disagree",audit))
    base=triplet(C);eye=np.array([1.,0.,0.]);epi=sparse.csc_matrix(-base.ravel()[:,None])
    # Linearize the true two-sided inequalities at the current epsilon.
    # Nonlinear products and target derivatives are then actually repriced.
    A=sparse.vstack((sparse.hstack((-(1+old_error)*jac,epi)),
        sparse.hstack(((1-old_error)*jac,epi))),format="csc")
    b=np.r_[(base-eye).ravel(),(eye-base).ravel()]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*n)]
    box=sparse.hstack((sparse.eye(nv,format="csc"),sparse.csc_matrix((nv,1))),format="csc")
    erow=sparse.csc_matrix(([-1.],([0],[nv])),shape=(1,nv+1))
    A=sparse.vstack((A,box,-box,erow),format="csc")
    b=np.r_[b,np.full(2*nv,cfg["coefficient_trust"]),0.]
    cones.append(clarabel.NonnegativeConeT(2*nv+1))
    objective=np.zeros(nv+1);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(nv,1e-5),0.],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    answer=clarabel.DefaultSolver(P,objective,A,b,cones,settings).solve()
    report=dict(status=str(answer.status),working_material_points=n,material_variables=nv,
        actual_full_tensor_column_audit=audit,proposal_seconds=time.perf_counter()-began)
    if answer.x is None or str(answer.status) not in ("Solved","AlmostSolved"):return None,report
    x=np.asarray(answer.x);slack=b-A@x;v=slack[:6*n].reshape(-1,3)
    violation=max(float(np.max(np.linalg.norm(v[:,1:],axis=1)-v[:,0])),
        float(np.max(-slack[6*n:])),0.)
    report.update(raw_cone_violation=violation,linearized_complete_Gram_epigraph=float(x[-1]),
        solver_iterations=int(answer.iterations))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    return np.where(ids>=0,x[np.maximum(ids,0)],0.),report
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(parents=True,exist_ok=True)
    began=time.perf_counter()
    for key in ("world","complete","primitive","target"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("An actual frozen input changed: "+key)
    with np.load(root/cfg["world_member"],allow_pickle=False) as p:data={k:np.asarray(p[k]) for k in p}
    with np.load(root/cfg["complete_member"],allow_pickle=False) as p:
        z=np.asarray(p["z"]);Q=np.asarray(p["full_north_disk_material_chart_six"])
        if not np.array_equal(data["material_chart_coefficients"],p["material_chart_coefficients"]):
            raise ArithmeticError("The complete true parent Q64 changed")
    with np.load(root/cfg["primitive_member"],allow_pickle=False) as p:R=float(np.mean(p["R"]))
    with np.load(root/cfg["target_member"],allow_pickle=False) as p:
        ac=np.asarray(p["density_coefficients"]);wc=np.asarray(p["W_coefficients"]);cross=np.asarray(p["cross_coefficients"])
        wk=np.asarray(p["W_knots"]);Af=float(p["numerical_Af"])
    e=float(data["extension"]);tr=float(data["transition"])
    density=AreaDensity(RadialTensor(len(ac),R,e,tr),ac);density.prepare_primitive()
    angular=AngularRadius(len(wc),density.Af,R)
    if not np.array_equal(wk,angular.knots) or abs(density.Af-Af)>2e-10:raise ArithmeticError("The full frozen target changed")
    target=Target(density,angular,wc,cross)
    field=CardinalDiskField(int(data["cells"]),data["coefficients"])
    curve=ExactPrimitiveGamma(root/cfg["primitive_member"])
    carrier=ClosedDiskCarrier(curve,curve.period,float(data["h"]),e,tr,field)
    W=carrier.evaluate(z);G=W[:,1:3]@W[:,1:3].swapaxes(1,2);del W
    state=price(target,Q,G)
    if abs(state["complete_relative_Gram_error"]-cfg["expected_parent_Gram_error"])>2e-9:
        raise ArithmeticError(("The actual new world/fixed target price changed",scalars(state)))
    cells=int(cfg["material_layer_cells"]);ids,nv=variables(cells,R,e)
    work=np.unique(np.r_[np.arange(0,len(z),cfg["initial_stride"]),
        np.argsort(state["relative_errors"])[-cfg["new_hot_points"]:]])
    initial=scalars(state);history=[];layers=[];certificates=[]
    emit("ACTUAL_COMPLETE_MATERIAL_LAYER_START",**initial,full_material_points=len(z),material_variables=nv)
    def snapshot():
        np.savez_compressed(out/"actual-complete-material-registration-layers.npz",
            layer_coefficients=np.asarray(layers) if layers else np.empty((0,(cells+3)**2,2)),
            layer_cells=np.asarray(cells),cutoff_R=np.asarray(R),cutoff_extension=np.asarray(e),cutoff_transition=np.asarray(tr),
            frozen_world_sha256=np.asarray(cfg["world_sha256"]),base_Q64_complete_sha256=np.asarray(cfg["complete_sha256"]),
            frozen_complete_metric_sha256=np.asarray(cfg["target_sha256"]),exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),
            global_layer_certificate_json=np.asarray(json.dumps(certificates)),
            original_material_base_certificate_json=np.asarray(data["actual_base_chart_certificate_json"]),
            original_Q64_material_composition_json=np.asarray(data["material_map_composition_json"]),
            working_ids=work,whole_physical_geometry_unchanged=np.asarray(True))
        hot=np.argsort(state["relative_errors"])[-2048:]
        np.savez_compressed(out/"actual-complete-material-layer-witnesses.npz",
            original_material_points=z[hot],actual_new_material_map_six=Q[hot],
            true_complete_relative_errors=state["relative_errors"][hot])
        save(out/"material-layer-history.json",history)
    for iteration in range(cfg["maximum_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        old_error=state["complete_relative_Gram_error"]
        coeff,record=propose(target,Q[work],G[work],ids,nv,cells,R,e,tr,old_error,cfg)
        record.update(iteration=iteration,parent_full_Gram_error=old_error);history.append(record)
        if coeff is None:snapshot();break
        np.savez_compressed(out/("actual-material-direction-%03d.npz"%iteration),
            proposed_coefficients=coeff,working_ids=work,actual_parent_layer_count=len(layers))
        trials=[];failed=[];chosen=None
        for power in range(cfg["line_search_steps"]):
            step=2.**(-power);actual=step*coeff
            certificate,L=rational_layer_certificate(actual,cells,R,e,tr)
            if L>=Fraction(3,4):
                trials.append(dict(step=step,rejected_global_Lipschitz_upper=certificate["Lipschitz_upper"]));continue
            candidate=compose_layer(Q,actual,cells,R,e,tr);trial=price(target,candidate,G)
            row=dict(step=step,global_layer_Lipschitz_upper=certificate["Lipschitz_upper"],**scalars(trial));trials.append(row)
            failed.append(np.argsort(trial["relative_errors"])[-cfg["new_hot_points"]:])
            if trial["complete_relative_Gram_error"]<old_error-cfg["minimum_Gram_decrease"]:
                chosen=(candidate,trial,actual,certificate);record["accepted_step"]=step;break
        record["trials"]=trials
        work=np.unique(np.r_[work,*failed])
        if chosen is None:
            record["accepted_step"]=0.;snapshot();emit("ACTUAL_COMPLETE_MATERIAL_LAYER_STEP",**record)
            if iteration>=cfg["maximum_failed_exchanges"]:break
            continue
        Q,state,actual,certificate=chosen;layers.append(actual);certificates.append(certificate)
        snapshot();emit("ACTUAL_COMPLETE_MATERIAL_LAYER_STEP",**record)
    result=dict(status="completed",initial=initial,final=scalars(state),actual_accepted_material_layers=len(layers),
        full_material_points=len(z),final_working_points=len(work),actual_frozen_world_sha256=cfg["world_sha256"],
        actual_complete_target_sha256=cfg["target_sha256"],actual_base_Q64_complete_sha256=cfg["complete_sha256"],
        true_world_waist_panel_clock_and_target_unchanged=True,full_two_component_material_layers_used=True,
        every_layer_global_C2_inverse_proved_by_exact_rational_bound=True,
        all_six_true_material_derivatives_composed=True,all_true_full_tensor_entries_repriced=True,
        no_old_continuous_geometry_certificate_transferred_to_the_eight_step_world=True,
        finite_relative_Gram_only=True,whole_continuous_common_metric_or_completion_claimed=False,seconds=time.perf_counter()-began)
    snapshot();result["actual_registration_parameter_sha256"]=sha(out/"actual-complete-material-registration-layers.npz")
    save(out/"summary.json",result);emit("ACTUAL_COMPLETE_NEGATIVE_COLLAR_MATERIAL_RESULT",**result)
if __name__=="__main__":main()
