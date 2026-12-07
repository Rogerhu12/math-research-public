"""Uniformize two saved whole physical spheres without prescribing their material map.

The exact closed fields and completed physical updates are restored. Only the
previously unqueried vertices of the original closed mesh are projected to the
same fixed analytic reference. Conformal coordinates are computed by the pinned
LaPy implementation of Choi--Lam--Lui's FLASH method. Their actual degree,
flips and conformal distortion are measured; no library success flag is a
common-metric or continuous-geometry certificate.
"""
from pathlib import Path
import hashlib,json,math,subprocess,sys,time
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from scipy.optimize import minimize
from lapy import TriaMesh
from lapy import conformal
from entropy_field import EntropyWells,reference_six
from ambient_basis import WholeAmbientBasis
from endpoint_family import RawGeometryInequalities
from reference_build import sharp_oracle,named

def save(path,data):
    Path(path).write_text(json.dumps(data,indent=2)+"\n")

def emit(tag,data):
    print(tag,json.dumps(data),flush=True)

def areas(V,F):
    return np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2

def sphere_area(Q,F):
    a,b,c=[Q[F[:,j]] for j in range(3)]
    det=np.einsum("ij,ij->i",a,np.cross(b,c))
    den=1+np.einsum("ij,ij->i",a,b)+np.einsum("ij,ij->i",b,c)+np.einsum("ij,ij->i",c,a)
    return 2*np.arctan2(det,den)

def map_report(V,F,Q):
    norm=np.linalg.norm(Q,axis=1)
    omega=sphere_area(Q,F)
    e=np.stack([V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]],axis=2)
    d=np.stack([Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]],axis=2)
    center=Q[F].mean(axis=1);radius=np.linalg.norm(center,axis=1);center/=radius[:,None]
    # True derivative of the normalized linear spherical element at its barycenter.
    d=(d-center[:,:,None]*np.einsum("ni,nik->nk",center,d)[:,None,:])/radius[:,None,None]
    G=np.einsum("nik,nil->nkl",e,e);H=np.einsum("nik,nil->nkl",d,d)
    ev,U=np.linalg.eigh(G)
    if ev.min()<=0:raise ArithmeticError("The physical mesh has a degenerate element")
    inv=np.einsum("nij,nj,nkj->nik",U,1/np.sqrt(ev),U)
    B=inv@H@inv;sv=np.sqrt(np.maximum(np.linalg.eigvalsh(B),0))
    mu=(sv[:,1]-sv[:,0])/np.maximum(sv.sum(axis=1),1e-300)
    area=areas(V,F);w=area/area.sum()
    return dict(vertices=len(V),triangles=len(F),degree=float(omega.sum()/(4*np.pi)),
        nonpositive_spherical_triangles=int(np.sum(omega<=0)),
        minimum_signed_spherical_area=float(omega.min()),maximum_signed_spherical_area=float(omega.max()),
        sphere_norm_error=float(np.max(abs(norm-1))),minimum_world_triangle_area=float(area.min()),
        maximum_element_Beltrami_magnitude=float(mu.max()),
        area_weighted_Beltrami_RMS=float(np.sqrt(w@(mu*mu))),
        element_Beltrami_quantiles=np.quantile(mu,[.5,.9,.99,.999]).tolist(),
        physical_area=float(area.sum()),conformal_coordinates_directedly_certified=False)

class SphereInterpolation:
    def __init__(self,Q,F,value):
        self.Q=Q;self.F=F;self.value=np.asarray(value)
        center=Q[F].mean(axis=1);center/=np.linalg.norm(center,axis=1)[:,None]
        self.tree=cKDTree(center)
        self.inverse=np.linalg.inv(np.transpose(Q[F],(0,2,1)))
        self.max_candidates=0

    def __call__(self,query):
        query=np.asarray(query);result=np.empty((len(query),)+self.value.shape[1:])
        remaining=np.arange(len(query))
        for k in (12,48,192):
            if not len(remaining):break
            _,tri=self.tree.query(query[remaining],k=min(k,len(self.F)))
            tri=np.asarray(tri).reshape(len(remaining),-1)
            ray=np.einsum("nkij,nj->nki",self.inverse[tri],query[remaining])
            total=ray.sum(axis=2);weights=ray/np.where(abs(total)>1e-20,total,1)[:,:,None]
            score=np.where(total>0,weights.min(axis=2),-np.inf)
            best=np.argmax(score,axis=1);good=score[np.arange(len(remaining)),best]>=-2e-9
            if np.any(good):
                ii=np.flatnonzero(good);face=tri[ii,best[ii]]
                bary=weights[ii,best[ii]]
                values=self.value[self.F[face]]
                result[remaining[ii]]=np.einsum("nk,nk...->n...",bary,values)
            self.max_candidates=max(self.max_candidates,k)
            remaining=remaining[~good]
        if len(remaining):
            raise ArithmeticError(("Actual spherical triangles did not cover query rays",len(remaining)))
        return result

def vertex_log_density(V,F,Q):
    a=areas(V,F);omega=sphere_area(Q,F)
    mass=np.zeros(len(V));solid=np.zeros(len(V))
    for j in range(3):
        np.add.at(mass,F[:,j],a/3);np.add.at(solid,F[:,j],omega/3)
    if np.min(solid)<=0:raise ArithmeticError("Nonpositive vertex round area")
    return np.log(mass/solid)

def fibonacci(n,offset=.5):
    i=np.arange(n)+offset;z=1-2*i/n;u=i*np.pi*(3-np.sqrt(5))
    r=np.sqrt(np.maximum(0,1-z*z))
    return np.c_[r*np.cos(u),r*np.sin(u),z]

def mobius(parameters,Q):
    z=np.asarray(parameters);x=Rotation.from_rotvec(z[:3]).apply(Q)
    b=z[3:];length=np.linalg.norm(b)
    v=np.tanh(length)*b/max(length,1e-300)
    square=float(v@v);dot=x@v;den=1+square+2*dot
    y=((1-square)*x+2*(1+dot)[:,None]*v)/den[:,None]
    return y,np.log(max(1-square,1e-300))-np.log(den)

def procrustes(X,Y,weights):
    out=[]
    for spec in weights:
        w=np.asarray(spec["weights"]);b=spec["orientation"]
        xc=X-w@X;yc=Y-w@Y;C=xc.T@(w[:,None]*yc)
        U,s,Vh=np.linalg.svd(C);d=np.ones(3);d[-1]=b*np.linalg.det(Vh.T@U.T)
        Q=(Vh.T*d)@U.T;r=yc-xc@Q.T
        out.append(float(np.sum(w[:,None]*r*r)))
    return np.asarray(out)

def map_material_labels(V,F,Q,labels):
    center=V[F].mean(axis=1);tree=cKDTree(center)
    _,ids=tree.query(labels,k=32);found=[];errors=[]
    for x,faces in zip(labels,ids):
        best=None
        for face in faces:
            a,b,c=V[F[face]]
            E=np.c_[b-a,c-a]
            uv=np.linalg.lstsq(E,x-a,rcond=None)[0]
            w=np.r_[1-uv.sum(),uv]
            w=np.maximum(w,0);w/=w.sum()
            y=w@V[F[face]];err=float(np.linalg.norm(x-y))
            if best is None or err<best[0]:best=(err,w@Q[F[face]])
        q=best[1]/np.linalg.norm(best[1]);found.append(q);errors.append(best[0])
    return np.asarray(found),errors

def register(V0,V1,F,Q0,Q1,labels,cfg,out):
    sample=fibonacci(cfg["registration_points"])
    check=fibonacci(cfg["registration_held_points"],.317)
    I0=SphereInterpolation(Q0,F,vertex_log_density(V0,F,Q0))
    I1=SphereInterpolation(Q1,F,vertex_log_density(V1,F,Q1))
    world1=SphereInterpolation(Q1,F,V1)
    target=I0(sample);heldtarget=I0(check)
    marks,markererr=map_material_labels(V0,F,Q0,labels)
    def residual(p,points=sample,values=target):
        y,logk=mobius(p,points)
        return I1(y)+2*logk-values
    def fun(p):
        r=residual(p);return .5*float(r@r)/len(r)
    def macro(p):
        y,_=mobius(p,marks)
        return procrustes(labels,world1(y),cfg["macro_weights"])
    C=Q0.T@Q1;U,sv,Vh=np.linalg.svd(C);dd=np.ones(3);dd[-1]=np.linalg.det(Vh.T@U.T)
    R=(Vh.T*dd)@U.T
    base=np.r_[Rotation.from_matrix(R).as_rotvec(),np.zeros(3)]
    answer=minimize(fun,base,method="BFGS",
        options=dict(maxiter=cfg["unconstrained_registration_iterations"],gtol=1e-7))
    candidates=[answer.x.copy(),base.copy()]
    rng=np.random.default_rng(202612071103)
    for k in range(cfg["rotation_starts"]):
        rotation=Rotation.random(random_state=rng).as_rotvec()
        boost=np.zeros(3) if k%2==0 else rng.normal(size=3)*.25
        candidates.append(np.r_[rotation,boost])
    trials=[]
    for p in candidates:
        e=macro(p);trials.append(dict(parameters=p.tolist(),cost=fun(p),
            squared_branch_minima=e.tolist(),macro=float(np.sqrt(max(0.,e.min())))))
    save(out/"actual-spherical-Mobius-starts.json",trials)
    feasible=sorted([x for x in trials if x["macro"]>=cfg["macro_target"]],key=lambda x:x["cost"])
    chosen=[]
    for seed in feasible[:cfg["constrained_registration_starts"]]:
        target2=cfg["macro_target"]**2
        opt=minimize(fun,np.asarray(seed["parameters"]),method="SLSQP",
            constraints=[dict(type="ineq",fun=lambda p:macro(p)-target2)],
            bounds=[(-np.pi,np.pi)]*3+[(-1.2,1.2)]*3,
            options=dict(maxiter=cfg["constrained_registration_iterations"],ftol=1e-11,disp=False))
        rr=residual(opt.x,check,heldtarget);e=macro(opt.x)
        row=dict(parameters=opt.x.tolist(),optimizer_success=bool(opt.success),message=str(opt.message),
            iterations=int(opt.nit),work_cost=fun(opt.x),held_log_density_RMS=float(np.sqrt(np.mean(rr*rr))),
            maximum_held_absolute_log_density=float(np.max(abs(rr))),
            squared_branch_minima=e.tolist(),finite_macro=float(np.sqrt(max(0.,e.min()))))
        chosen.append(row);save(out/"actual-constrained-spherical-Mobius-registrations.json",chosen)
        emit("ACTUAL_SPHERICAL_MOBIUS_REGISTRATION",row)
    r=residual(answer.x,check,heldtarget)
    ans=dict(unconstrained=dict(parameters=answer.x.tolist(),success=bool(answer.success),
          message=str(answer.message),work_cost=fun(answer.x),
          held_log_density_RMS=float(np.sqrt(np.mean(r*r))),
          maximum_held_absolute_log_density=float(np.max(abs(r))),
          finite_macro=float(np.sqrt(max(0.,macro(answer.x).min())))),
        initial_material_label_mesh_errors=markererr,starts=trials,constrained=chosen,
        sphere_interpolation_maximum_candidates=max(I0.max_candidates,I1.max_candidates,world1.max_candidates),
        exact_Mobius_isometry_not_established=True,
        finite_conformal_chart_errors_must_be_paid=True,global_nonexistence_claimed=False)
    save(out/"spherical-Mobius-registration-summary.json",ans)
    return ans

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    dep=Path(conformal.__file__).read_bytes()
    actual=hashlib.sha1(b"blob "+str(len(dep)).encode()+bytes([0])+dep).hexdigest()
    if actual!=cfg["lapy_conformal_blob"]:raise ArithmeticError(("Unpinned conformal implementation",actual))
    (out/"runtime-freeze.txt").write_bytes(subprocess.check_output([sys.executable,"-m","pip","freeze"]))
    mesh=np.load(named(root,"whole-physical-world-and-short-route-refinements.npz"))
    old=np.load(named(root,"complete-geometry-preserving-material-map.npz"))
    previous=np.load(named(root,cfg["physical_family_member"]))
    V=np.asarray(mesh["Y"])[541:];F=np.asarray(mesh["F"],int)-541
    if V.shape!=(32210,3) or F.min()<0 or F.max()>=len(V):raise ArithmeticError("Original true mesh indices changed")
    ids=np.asarray(old["source_vertex_ids"],int)
    W=np.empty((len(V),6,3));means=np.empty((len(V),3))
    W[ids]=old["reference_six"][:-8];means[ids]=old["field_mean"][:-8]
    pending=np.setdiff1d(np.arange(len(V)),ids)
    A=np.asarray(old["centers"]);R=float(old["R"]);U=float(old["U"]);eps=float(old["epsilon"])
    field=EntropyWells(A,R,U,eps,mean_tolerance=cfg["mean_tolerance"])
    sharp,report=sharp_oracle(A,R,U,V[pending],out/"new-mesh-query-work",Path(cfg["oracle_executable"]).resolve())
    points,answer,history=field.project(V[pending],warm_mean=V[pending]-R*sharp[:,1:4],steps=8)
    W[pending],normal=reference_six(points,answer["gradient"],answer["hessian"])
    means[pending]=answer["mean"]
    if not np.array_equal(W[ids],old["reference_six"][:-8]):raise ArithmeticError("Completed reference points changed")
    if np.max(answer["mean_residual"])>2e-7:raise ArithmeticError("New mesh roots have unresolved means")
    if np.sum(np.einsum("ij,ij->i",W[F[:,0],0],np.cross(W[F[:,1],0],W[F[:,2],0])))<0:F=F[:,[0,2,1]]
    np.savez_compressed(out/"actual-analytic-reference-on-the-entire-original-closed-mesh.npz",
        reference_six=W,field_mean=means,faces=F,reused_vertex_ids=ids,new_vertex_ids=pending,
        basis_centers=old["basis_centers"],basis_support=old["basis_support"],
        basis_origin=old["basis_origin"],basis_linear_scale=old["basis_linear_scale"],
        basis_background=old["basis_background"],centers=A,R=R,U=U,epsilon=eps)
    projection=dict(reused_original_vertices=len(ids),new_actual_vertices=len(pending),
        original_reference_rows_bitwise_preserved=True,maximum_new_level_residual=float(np.max(abs(answer["value"]))),
        maximum_new_mean_residual=float(np.max(answer["mean_residual"])),projection_history=history,
        original_mesh_rebuilt=False,old_material_map_recomputed=False)
    save(out/"new-complete-mesh-reference-report.json",projection)
    emit("ACTUAL_COMPLETE_MESH_REFERENCE_REUSING_OLD_POINTS",projection)
    basis=WholeAmbientBasis(W,np.asarray(old["basis_centers"]),float(old["basis_support"]),
        origin=np.asarray(old["basis_origin"]),linear_scale=float(old["basis_linear_scale"]),
        background=float(old["basis_background"]))
    savedC=np.asarray(previous["actual_coefficients"])
    shape=[];maps=[];reports=[];geometry=[]
    for index,t in enumerate((0,len(savedC)-1)):
        E=W+basis.eval(savedC[t]);X=E[:,0]
        geom=RawGeometryInequalities(E,radius=cfg["radius"],
            diameter_limit=cfg["initial_diameter_limit"] if index==0 else None,
            neighbors=3,rank_floor=.04).diagnostics()
        geometry.append(geom);shape.append(X)
        emit("ACTUAL_SAVED_PHYSICAL_FIELD_ON_ALL_MESH_POINTS",dict(endpoint=index,geometry=geom))
        q=conformal.spherical_conformal_map(TriaMesh(X,F),use_cholmod=False)
        signed=sphere_area(q,F)
        if signed.sum()<0:q[:,2]*=-1
        row=map_report(X,F,q);maps.append(q);reports.append(row)
        np.savez_compressed(out/("actual-spherical-conformal-endpoint-"+str(index)+".npz"),
             physical_six=E,faces=F,sphere=q,log_density=vertex_log_density(X,F,q))
        save(out/"spherical-coordinate-quality.json",reports)
        emit("ACTUAL_WHOLE_SPHERE_CONFORMAL_COORDINATES",dict(endpoint=index,report=row))
    valid=all(abs(r["degree"]-1)<1e-8 and r["nonpositive_spherical_triangles"]==0 for r in reports)
    if valid:
        registration=register(shape[0],shape[1],F,maps[0],maps[1],
            np.asarray(previous["material_positions"])[0,-8:],cfg,out)
    else:
        registration=dict(performed=False,reason="The actual spherical coordinates have folds or incorrect degree")
    result=dict(seconds=time.perf_counter()-began,reference=projection,geometry=geometry,
        conformal_coordinates=reports,registration=registration,
        original_physical_coefficients_changed=False,original_updates_repeated=False,
        finite_diagnois_only=True,continuous_fixed_common_metric_proved=False,completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_COMPLETE_SPHERICAL_UNIFORMIZATION_DIAGNOSIS",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
