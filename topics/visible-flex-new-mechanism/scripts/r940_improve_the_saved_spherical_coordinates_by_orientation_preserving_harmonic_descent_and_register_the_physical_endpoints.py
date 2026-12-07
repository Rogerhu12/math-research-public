"""Correct only saved spherical coordinates while preserving every face orientation.

No physical field, analytic reference or FLASH calculation is repeated. Both
endpoint coordinates start from the saved valid final sphere map. A finite
element harmonic-energy descent fixes three separated sphere vertices (the
six-dimensional conformal gauge), and accepts only decreasing-energy maps whose
entire signed spherical mesh stays positive. All coordinate errors remain
reported; this is not a continuous conformal-map certificate.
"""
from pathlib import Path
import hashlib,json,math,sys,time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from lapy import TriaMesh,Solver,conformal
import original_uniformize as U
from reference_build import named

def stable_sphere_area(Q,F):
    a,b,c=[Q[F[:,j]] for j in range(3)]
    determinant=np.einsum("ij,ij->i",a,np.cross(b-a,c-a))
    denominator=1+np.einsum("ij,ij->i",a,b)+np.einsum("ij,ij->i",b,c)+np.einsum("ij,ij->i",c,a)
    return 2*np.arctan2(determinant,denominator)

def fixed_three(Q):
    first=int(np.argmax(Q[:,2]))
    second=int(np.argmin(Q@Q[first]))
    score=np.minimum(np.linalg.norm(Q-Q[first],axis=1),np.linalg.norm(Q-Q[second],axis=1))
    third=int(np.argmax(score))
    return np.array([first,second,third],int)

def improve(X,F,seed,cfg,out,index):
    Q=seed.copy();Q/=np.linalg.norm(Q,axis=1)[:,None]
    original_area=stable_sphere_area(Q,F)
    if original_area.min()<=0 or abs(original_area.sum()/(4*np.pi)-1)>1e-8:
        raise ArithmeticError("The retained seed is not an orientation-preserving degree-one sphere")
    tria=TriaMesh(X,F);L=Solver(tria).stiffness.tocsc()
    mass=np.zeros(len(X));face_area=U.areas(X,F)
    for j in range(3):np.add.at(mass,F[:,j],face_area/3)
    if mass.min()<=0:raise ArithmeticError("Nonpositive physical lumped mass")
    pins=fixed_three(Q);free=np.setdiff1d(np.arange(len(Q)),pins)
    fixed=Q[pins].copy()
    Lff=L[free][:,free].tocsc();Lfp=L[free][:,pins].tocsc()
    M=sparse.diags(mass[free],format="csc")
    energy=lambda V:.5*float(np.sum(V*(L@V)))
    current=energy(Q);initial=current
    report0=U.map_report(X,F,Q);history=[];accepted=0;backtracks=0
    tau=float(cfg["initial_harmonic_step"]);small=0
    stop="accepted-step budget"
    while accepted<cfg["maximum_harmonic_steps"]:
        if tau<cfg["minimum_harmonic_step"]:
            stop="orientation or energy requires a smaller step than the configured floor";break
        A=M+tau*Lff;factor=splu(A.tocsc())
        rhs=mass[free,None]*Q[free]-tau*(Lfp@fixed)
        candidate=Q.copy();candidate[free]=factor.solve(rhs)
        norms=np.linalg.norm(candidate[free],axis=1)
        if np.min(norms)<1e-10 or not np.all(np.isfinite(norms)):
            tau*=.5;backtracks+=1;continue
        candidate[free]/=norms[:,None];candidate[pins]=fixed
        omega=stable_sphere_area(candidate,F)
        ratio=float(np.min(omega/original_area))
        value=energy(candidate)
        ok=bool(np.all(np.isfinite(candidate)) and omega.min()>0 and
            ratio>=cfg["minimum_relative_spherical_face_area"] and
            abs(omega.sum()/(4*np.pi)-1)<1e-8 and value<=current-1e-14)
        if not ok:
            tau*=.5;backtracks+=1
            if backtracks>cfg["maximum_harmonic_backtracks"]:
                stop="backtrack budget";break
            continue
        change=float(np.sqrt(np.sum(mass[:,None]*(candidate-Q)**2)/mass.sum()))
        decrease=current-value
        Q=candidate;current=value;accepted+=1
        row=dict(step=accepted,time_step=tau,energy=current,energy_decrease=decrease,
                 physical_area_weighted_coordinate_change=change,
                 minimum_spherical_area=float(omega.min()),minimum_relative_spherical_area=ratio)
        history.append(row)
        np.savez_compressed(out/("latest-positive-spherical-endpoint-"+str(index)+".npz"),
            physical_vertices=X,faces=F,sphere=Q,fixed_vertices=pins)
        U.save(out/("positive-spherical-history-"+str(index)+".json"),history)
        if accepted==1 or accepted%10==0:
            U.emit("ACTUAL_POSITIVE_SPHERICAL_HARMONIC_STEP",dict(endpoint=index,**row))
        small=small+1 if decrease<cfg["harmonic_energy_tolerance"] else 0
        if small>=5:
            stop="small energy decrease at five consecutive accepted steps";break
        tau=min(cfg["maximum_harmonic_step"],tau*1.35)
    final=U.map_report(X,F,Q)
    result=dict(endpoint=index,initial_energy=initial,final_energy=current,accepted_steps=accepted,
        total_backtracks=backtracks,stop=stop,initial_coordinates=report0,final_coordinates=final,
        fixed_vertex_ids=pins.tolist(),original_final_map_reused_as_positive_seed=True)
    U.save(out/("positive-spherical-result-"+str(index)+".json"),result)
    U.emit("ACTUAL_POSITIVE_SPHERICAL_HARMONIC_RESULT",result)
    return Q,result

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    dep=Path(conformal.__file__).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(dep)).encode()+bytes([0])+dep).hexdigest()
    if blob!=cfg["lapy_conformal_blob"]:raise ArithmeticError(("Unpinned primary implementation",blob))
    fields=[np.load(named(root,"saved-physical-endpoint-"+str(i)+".npz")) for i in (0,1)]
    saved=np.load(named(root,"actual-spherical-conformal-endpoint-1.npz"))
    F=np.asarray(saved["faces"],int);seed=np.asarray(saved["sphere"])
    if any(not np.array_equal(F,f["faces"]) for f in fields):raise ArithmeticError("Retained physical topology changed")
    old_area=U.sphere_area(seed,F);stable=stable_sphere_area(seed,F)
    area_audit=dict(maximum_spherical_area_formula_difference=float(np.max(abs(old_area-stable))),
        positive_faces_old=int(np.sum(old_area>0)),positive_faces_stable=int(np.sum(stable>0)),
        preserved_original_faces=len(F),new_analytic_queries=0,original_FLASH_calls=0)
    U.save(out/"stable-spherical-area-audit.json",area_audit)
    U.emit("ACTUAL_RETAINED_SPHERE_ORIENTATION_AUDIT",area_audit)
    U.sphere_area=stable_sphere_area
    X=[np.asarray(f["physical_six"])[:,0] for f in fields]
    maps=[];reports=[]
    for i in (0,1):
        Q,report=improve(X[i],F,seed,cfg,out,i)
        maps.append(Q);reports.append(report)
    family=np.load(named(root,cfg["physical_family_member"]))
    labels=np.asarray(family["material_positions"])[0,-8:]
    registration=U.register(X[0],X[1],F,maps[0],maps[1],labels,cfg,out)
    result=dict(seconds=time.perf_counter()-began,coordinate_reports=reports,registration=registration,
        finite_coordinate_errors_still_present=True,physical_geometry_changed=False,
        original_analytic_queries_repeated=False,original_FLASH_repeated=False,
        original_optimization_repeated=False,full_common_metric_proved=False,completion_claimed=False)
    U.save(out/"summary.json",result);U.emit("ACTUAL_POSITIVE_SPHERICAL_REGISTRATION",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
