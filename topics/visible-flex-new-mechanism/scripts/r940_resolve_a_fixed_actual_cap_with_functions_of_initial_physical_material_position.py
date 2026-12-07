"""Use initial physical material distances for a nested coordinate enrichment.

The complete final R301/H1617 actual radius and waist are restored without
another PDE march or another optimization. New C4 functions are restrictions
of fixed ambient functions of the initial true Cartesian map. The same
physical kernel is reusable for the newly certified rolling-crown input.
"""
from pathlib import Path
from types import SimpleNamespace
import argparse,hashlib,json,time,gc
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy import sparse as sp
from scipy.spatial import cKDTree
from scipy.signal import resample
import harmonic_study as hs
rj=hs.rj
fc=hs.fc
h=hs.h

def ambient_kernel_operators(initial_six,mask,centers,scales):
    """All derivatives use the same actual initial material two-jet."""
    n=len(initial_six);m=len(centers)
    tree=cKDTree(initial_six[:,0]);rows=[];cols=[]
    for j,(c,s) in enumerate(zip(centers,scales)):
        ids=tree.query_ball_point(c,s)
        rows.extend(ids);cols.extend([j]*len(ids))
    i=np.asarray(rows,dtype=int);j=np.asarray(cols,dtype=int)
    w=initial_six[i,0]-centers[j];scale=scales[j]
    q=np.maximum(1-np.sum(w*w,axis=1)/scale**2,0)
    dw=-10*q[:,None]**4*w/scale[:,None]**2
    H=80*q[:,None,None]**3*w[:,:,None]*w[:,None,:]/scale[:,None,None]**4
    H-=10*q[:,None,None]**4*np.eye(3)[None]/scale[:,None,None]**2
    T=initial_six[i,1:3]
    first=np.einsum("nij,nj->ni",T,dw)
    second=T@H@T.swapaxes(1,2)
    second=second[:,[0,0,1],[0,1,1]]+np.einsum("nij,nj->ni",initial_six[i,3:],dw)
    six=h.mul(mask[i],np.column_stack((q**5,first,second)))
    operators=[sp.coo_matrix((six[:,k],(i,j)),shape=(n,m)).tocsr() for k in range(6)]
    return operators

def polynomial_check(initial_six,mask,ids):
    # Independently multiply exact univariate polynomials on the actual
    # second-order material Taylor maps. No finite-difference scale enters.
    result=[];directions=((1.,0.),(0.,1.),(1.,1.))
    for row in ids:
        J=initial_six[row];M=mask[row];scale=.43
        center=J[0]+scale*np.array([.21,-.19,.17])
        operators=ambient_kernel_operators(initial_six[row:row+1],mask[row:row+1],
                                           center[None],np.array([scale]))
        direct=np.array([A[0,0] for A in operators])
        first=[];second=[];zero=[]
        for du,dv in directions:
            X1=du*J[1]+dv*J[2]
            X2=du*du*J[3]+2*du*dv*J[4]+dv*dv*J[5]
            m1=du*M[1]+dv*M[2]
            m2=du*du*M[3]+2*du*dv*M[4]+dv*dv*M[5]
            P=[Poly([J[0,k]-center[k],X1[k],.5*X2[k]]) for k in range(3)]
            q=Poly([1.])-sum((p*p for p in P),Poly([0.]))/scale**2
            value=Poly([M[0],m1,.5*m2])*q**5
            zero.append(value(0.));first.append(value.deriv(1)(0.));second.append(value.deriv(2)(0.))
        independent=np.array([zero[0],first[0],first[1],second[0],
                              .5*(second[2]-second[0]-second[1]),second[1]])
        error=float(np.max(abs(direct-independent))/max(1.,float(np.max(abs(independent)))))
        result.append(dict(material_row=int(row),relative_six_error=error))
        if error>2.e-11:raise ArithmeticError(("Initial physical C4 kernel chain rule",result[-1]))
    return result

def add_centers(points,order,previous,spacing,limit):
    if len(previous):
        distance=cKDTree(previous).query(points)[0]
    else:
        distance=np.full(len(points),np.inf)
    accepted=[]
    for i in order:
        if distance[i]<spacing:continue
        accepted.append(int(i))
        distance=np.minimum(distance,np.linalg.norm(points-points[i],axis=1))
        if len(accepted)>=limit:break
    return np.asarray(accepted,dtype=int),dict(
        selected=len(accepted),candidate_count=len(points),
        remaining_covering_distance=float(max(distance)) if len(points) else 0.,
        stopped_at_limit=len(accepted)>=limit)

def worst_points(problem,fields,count=5):
    F,N,error,curvature,support,edge=fields
    out={}
    for label in range(4):
        ids=np.flatnonzero(problem.ref.labels==label)
        selected=ids[np.argsort(-error[ids])[:count]]
        out[str(label)]=[dict(row=int(i),initial_xyz=problem.j[i,0].tolist(),
            initial_spherical_coordinate=problem.xi[i,0].tolist(),
            initial_boundary_level=float(problem.level[i]),
            actual_xyz=F[i,0].tolist(),gram=float(error[i]),
            curvature=float(curvature[i]),support=float(support[i])) for i in selected]
    return out

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    saved=np.load("retained/actual-focal-cap-current.npz")
    hard_state=np.load("retained/actual-joint-waist-cap-state.npz")
    if not bool(saved["separate_radial_and_harmonic_spaces"]):
        raise ArithmeticError("The saved actual field is not the independent-space field")
    ref=h.surf.Reference(.025)
    j,native,A,_,frame=rj.actual_reference(ref)
    r0,xi=h.stereographic(j)
    n=rj.math.lcm(len(ref.s),len(hard_state["hard_six"]))
    hard=resample(hard_state["hard_six"],n,axis=0)
    bound=rj.ex.ExactSixBoundary(ref.raw[0],hard)
    mask,D=bound.lifts(xi,bound.Zdata,True)
    base=xi+np.stack(D,axis=2)
    dA,area=h.weights(xi,bound);W=.75*dA/sum(dA)
    for label in range(4):
        ids=ref.labels==label;W[ids]+=.25/(4*sum(ids))
    r=saved["radial_two_jet"].copy()
    problem=SimpleNamespace(ref=ref,j=j,native_to_orthogonal=A,r0=r0,xi=xi,hard=hard,
        base=base,dA=dA,W=W,level=bound.radial_level(xi[:,0]),rho=float(cfg["rho"]))
    oldbasis=rj.FixedBasis(xi,mask,saved["old_centers"],2.7*.115)
    extra=fc.kernel_operators(xi,mask,saved["extra_centers"],saved["extra_scales"])
    B=fc.CombinedBasis(oldbasis,extra,saved["extra_centers"],saved["extra_scales"])
    coordinate_centers=saved["harmonic_added_centers"].copy()
    coordinate_scales=saved["harmonic_added_scales"].copy()
    extra=fc.kernel_operators(xi,mask,coordinate_centers,coordinate_scales)
    B=hs.Enriched(B,extra,coordinate_centers,coordinate_scales)
    restored=base+B.apply(saved["harmonic_coefficients"])
    difference=float(np.max(abs(restored-saved["sphere_chart_two_jets"])))
    if difference>float(cfg["restoration_gate"]):
        raise ArithmeticError(("The preceding H1617 actual field changed",difference))
    baseline,fields=hs.physical(problem,r,restored)
    checkrows=np.r_[np.arange(0,len(j),max(1,len(j)//9)),
                    [int(np.argmax(fields[2])),int(np.argmax(fields[3]))]]
    fc.dump("out/actual-physical-basis-prior-restoration.json",dict(restoration=difference,frame=frame,physical=baseline))
    checks=polynomial_check(j,mask,np.unique(checkrows))
    rows=[dict(stage=0,dimension=B.dim,**baseline)]
    reports=[worst_points(problem,fields)]
    print("ACTUAL_PHYSICAL_BASIS_RESTORED",json.dumps(dict(
        restoration=difference,frame=frame,kernel_checks=checks,physical=rows[0],
        actual_belt_pde_calls=0,old_optimization_steps_repeated=0)),flush=True)
    # All candidate sites and their ranking refer to this single retained field.
    candidate_ids=np.flatnonzero(((ref.labels==2)|((ref.labels>0)&(fields[2]>.04)))&(mask[:,0]>1.e-6))
    candidate_points=j[candidate_ids,0]
    order=np.argsort(-fields[2][candidate_ids])
    centers=np.empty((0,3));scales=np.empty(0);center_reports=[]
    for stage,spacing in enumerate(cfg["physical_spacings"],1):
        ids,selection=add_centers(candidate_points,order,centers,float(spacing),int(cfg["maximum_new_centers"]))
        points=candidate_points[ids]
        supports=np.full(len(points),float(cfg["support_factor"])*float(spacing))
        if not len(points):raise ArithmeticError("A declared new physical scale added no function")
        extra=ambient_kernel_operators(j,mask,points,supports)
        B=hs.Enriched(B,extra,points,supports)
        centers=np.vstack((centers,points));scales=np.r_[scales,supports]
        center_reports.append(dict(stage=stage,spacing=float(spacing),**selection,
                                   operator_entries=[int(a.nnz) for a in extra]))
        Z,coeff,linear=hs.coefficient_system(problem,B,r)
        info,fields=hs.physical(problem,r,Z)
        row=dict(stage=stage,physical_spacing=float(spacing),new_centers=len(points),
                 dimension=B.dim,**linear,**info)
        rows.append(row);reports.append(worst_points(problem,fields))
        F,N,error,curvature,support,edge=fields
        np.savez_compressed("out/actual-fixed-radius-physical-basis-"+str(stage)+".npz",
            six=F,N=N,gram_error=error,curvature=curvature,support=support,edge_six=edge,
            radial_two_jet=r,sphere_chart_two_jets=Z,harmonic_coefficients=coeff,
            old_centers=saved["old_centers"],extra_centers=saved["extra_centers"],
            extra_scales=saved["extra_scales"],harmonic_added_centers=coordinate_centers,
            harmonic_added_scales=coordinate_scales,physical_added_centers=centers,
            physical_added_scales=scales,initial_actual_six=j,labels=ref.labels)
        fc.dump("out/actual-physical-basis-progress.json",
                dict(restoration=difference,steps=rows,centers=center_reports,worst_points=reports))
        print("ACTUAL_PHYSICAL_BASIS_ENRICHED",json.dumps(row),flush=True)
        gc.collect()
    summary=dict(restoration=difference,initial_frame=frame,kernel_checks=checks,
        fixed_initial_metric=True,fixed_radius=True,fixed_actual_waist=True,
        fixed_actual_hard_six=True,actual_belt_pde_calls=0,
        previous_optimization_steps_repeated=0,previous_H1617_solve_repeated=0,
        source_actual_artifact=16021181649,area=area,steps=rows,centers=center_reports,
        worst_points=reports,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Only a new initial-physical-coordinate harmonic enrichment at one fixed actual field. No new isometric closed family is claimed.")
    fc.dump("out/actual-physical-basis-summary.json",summary)
    print("ACTUAL_PHYSICAL_BASIS_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()))
