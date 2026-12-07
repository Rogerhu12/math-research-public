"""Continue only the uncompleted spherical-coordinate stage of run 47808381167.

The complete 32,210-vertex analytic reference is restored bitwise. A positive
uniform chart scale makes LaPy's absolute small-area guard independent of units;
each actual planar determinant is first checked against its own roundoff scale.
Neither folded elements nor the already observed physical curvature failure are
removed. Original physical updates and analytic projections are not repeated.
"""
from pathlib import Path
import hashlib,json,math,subprocess,sys,time
import numpy as np
from lapy import TriaMesh,conformal
import original_uniformize as U
from ambient_basis import WholeAmbientBasis
from endpoint_family import RawGeometryInequalities
from reference_build import named

def install_chart_scale_adapters(out):
    original_mu=conformal.beltrami_coefficient
    original_solve=conformal.linear_beltrami_solver
    records=[]

    def normalized(tria,label):
        P=np.asarray(tria.v,float);F=np.asarray(tria.t,int)
        d1=P[F[:,1],:2]-P[F[:,0],:2]
        d2=P[F[:,2],:2]-P[F[:,0],:2]
        left=d1[:,0]*d2[:,1];right=d1[:,1]*d2[:,0]
        determinant=left-right
        product_scale=abs(left)+abs(right)
        bound=128*np.finfo(float).eps*product_scale+np.finfo(float).tiny
        good=np.isfinite(determinant)&(abs(determinant)>bound)
        row=dict(stage=label,triangles=len(F),nondegenerate_elements=int(good.sum()),
            minimum_absolute_double_area=float(np.min(abs(determinant))),
            maximum_absolute_double_area=float(np.max(abs(determinant))),
            minimum_determinant_to_product_ratio=float(np.min(abs(determinant)/np.maximum(product_scale,np.finfo(float).tiny))),
            absolute_default_isclose_count=int(np.sum(np.isclose(determinant,0))),
            negative_planar_faces=int(np.sum(determinant<0)))
        records.append(row)
        if not np.all(good):
            raise ArithmeticError(("Actual planar chart contains degenerate or unresolved triangles",row))
        scale=math.sqrt(.001/float(np.min(abs(determinant))))
        if not np.isfinite(scale) or scale<=0:raise ArithmeticError("Invalid positive chart normalization")
        T=TriaMesh(P*scale,F)
        row["positive_uniform_scale"]=scale
        row["minimum_normalized_double_area_target"]=.001
        return T,scale,row

    def checked_mu(tria,mapping):
        T,scale,row=normalized(tria,"Beltrami coefficient")
        result=original_mu(T,mapping)
        # Independent local derivative formula in the original unscaled chart.
        # Cross-product area avoids cancellation in sqrt(E*G-F*F).
        P=np.asarray(tria.v);F=np.asarray(tria.t);V=np.asarray(mapping)
        p=P[F[:,1],:2]-P[F[:,0],:2];q=P[F[:,2],:2]-P[F[:,0],:2]
        a=V[F[:,1]]-V[F[:,0]];b=V[F[:,2]]-V[F[:,0]]
        det=p[:,0]*q[:,1]-p[:,1]*q[:,0]
        du=(q[:,1,None]*a-p[:,1,None]*b)/det[:,None]
        dv=(-q[:,0,None]*a+p[:,0,None]*b)/det[:,None]
        E=np.einsum("ij,ij->i",du,du);G=np.einsum("ij,ij->i",dv,dv)
        mixed=np.einsum("ij,ij->i",du,dv)
        direct=(E-G+2j*mixed)/(E+G+2*np.linalg.norm(np.cross(du,dv),axis=1))
        error=float(np.max(abs(result-direct)))
        row["unscaled_independent_Beltrami_error"]=error
        row["maximum_Beltrami_magnitude"]=float(np.max(abs(result)))
        if not np.all(np.isfinite(result)) or error>2e-8:
            raise ArithmeticError(("Chart scaling changed the actual Beltrami coefficient",row))
        return result

    def checked_solve(tria,mu,landmark,target,use_cholmod=False):
        T,scale,row=normalized(tria,"Linear Beltrami solver")
        result=original_solve(T,mu,landmark,np.asarray(target)*scale,use_cholmod=use_cholmod)/scale
        row["returned_coordinates_finite"]=bool(np.all(np.isfinite(result)))
        if not row["returned_coordinates_finite"]:raise ArithmeticError(("Nonfinite actual Beltrami solve",row))
        return result

    conformal.beltrami_coefficient=checked_mu
    conformal.linear_beltrami_solver=checked_solve
    return records

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    dep=Path(conformal.__file__).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(dep)).encode()+bytes([0])+dep).hexdigest()
    if blob!=cfg["lapy_conformal_blob"]:raise ArithmeticError(("Unpinned primary source",blob))
    (out/"runtime-freeze.txt").write_bytes(subprocess.check_output([sys.executable,"-m","pip","freeze"]))
    retained=np.load(named(root,cfg["completed_reference_member"]))
    previous=np.load(named(root,cfg["physical_family_member"]))
    W=np.asarray(retained["reference_six"]);F=np.asarray(retained["faces"],int)
    if W.shape!=(32210,6,3) or F.shape!=(64416,3):raise ArithmeticError("Completed whole reference changed")
    projection=json.loads(named(root,"new-complete-mesh-reference-report.json").read_text())
    U.emit("ACTUAL_RESTORED_COMPLETED_ANALYTIC_MESH",dict(
        original_run=cfg["original_partial_run"],vertices=len(W),faces=len(F),
        restored_projection_report=projection,new_projection_queries=0))
    U.save(out/"restored-reference-report.json",projection)
    basis=WholeAmbientBasis(W,np.asarray(retained["basis_centers"]),float(retained["basis_support"]),
        origin=np.asarray(retained["basis_origin"]),linear_scale=float(retained["basis_linear_scale"]),
        background=float(retained["basis_background"]))
    C=np.asarray(previous["actual_coefficients"])
    geometry=[];shape=[];maps=[];reports=[]
    guard_records=install_chart_scale_adapters(out)
    try:
        for index,t in enumerate((0,len(C)-1)):
            E=W+basis.eval(C[t]);X=E[:,0]
            # Save the actual physical jet before a coordinate routine can fail.
            np.savez_compressed(out/("saved-physical-endpoint-"+str(index)+".npz"),
                physical_six=E,faces=F,actual_coefficients=C[t])
            if index==0:
                geom=cfg["original_initial_dense_geometry"]
                reused=True
            else:
                geom=RawGeometryInequalities(E,radius=cfg["radius"],diameter_limit=None,
                    neighbors=3,rank_floor=.04).diagnostics()
                reused=False
            geometry.append(geom);shape.append(X)
            U.emit("ACTUAL_RESTORED_OR_NEW_DENSE_PHYSICAL_GEOMETRY",dict(
                endpoint=index,reused_original_initial_diagnostic=reused,geometry=geom))
            U.save(out/"actual-dense-endpoint-geometry.json",geometry)
            q=conformal.spherical_conformal_map(TriaMesh(X,F),use_cholmod=False)
            signed=U.sphere_area(q,F)
            if signed.sum()<0:q[:,2]*=-1
            row=U.map_report(X,F,q);maps.append(q);reports.append(row)
            # Preserve even a folded finite map as an explicit failed result.
            np.savez_compressed(out/("actual-spherical-conformal-endpoint-"+str(index)+".npz"),
                physical_six=E,faces=F,sphere=q)
            U.save(out/"spherical-coordinate-quality.json",reports)
            U.emit("ACTUAL_WHOLE_SPHERE_CONFORMAL_COORDINATES",dict(endpoint=index,report=row))
        valid=all(abs(r["degree"]-1)<1e-8 and r["nonpositive_spherical_triangles"]==0 for r in reports)
        if valid:
            registration=U.register(shape[0],shape[1],F,maps[0],maps[1],
                np.asarray(previous["material_positions"])[0,-8:],cfg,out)
        else:
            registration=dict(performed=False,reason="Actual spherical coordinates have folds or incorrect degree")
        result=dict(seconds=time.perf_counter()-began,geometry=geometry,
            conformal_coordinates=reports,registration=registration,
            original_analytic_projection_repeated=False,original_optimization_repeated=False,
            physical_thickness_claimed=False,finite_diagnosis_only=True,
            continuous_common_metric_proved=False,completion_claimed=False)
        U.save(out/"summary.json",result);U.emit("ACTUAL_RESUMED_WHOLE_SPHERE_UNIFORMIZATION",result)
    finally:
        U.save(out/"positive-chart-scaling-and-independent-Beltrami-audits.json",guard_records)
        U.emit("ACTUAL_POSITIVE_CHART_SCALING_AUDITS",guard_records)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
