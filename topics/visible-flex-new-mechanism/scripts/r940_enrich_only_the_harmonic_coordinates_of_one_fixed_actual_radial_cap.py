"""Enrich only the global harmonic coordinate space at one fixed actual radius.

The retained whole-cap radial two-jet, original metric, hard six-jet and
material labels are unchanged. No previous radial or waist optimization is
repeated. Each larger space contains all retained harmonic functions.
"""
from pathlib import Path
from types import SimpleNamespace
import argparse,hashlib,json,time,gc
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.signal import resample
from scipy.spatial import cKDTree
import refined_joint as rj
fc=rj.fc
h=fc.h
old=fc.old

class Enriched:
    def __init__(self,old_basis,new_ops,centers,scales):
        self.op=[sp.hstack((a,b),format="csr") for a,b in zip(old_basis.op,new_ops)]
        self.dim=self.op[0].shape[1]
        self.centers=centers;self.scales=scales
    def apply(self,c):
        return np.stack([b@c for b in self.op],axis=1)

def coefficient_system(problem,B,r):
    p,q=r[:,1:3].T;a=np.sqrt(1-p*p-q*q);U,V=B.op[1:3]
    xx=(a+p*p/a)*problem.dA;xy=p*q/a*problem.dA;yy=(a+q*q/a)*problem.dA
    A=U.T@(old.mulrows(U,xx)+old.mulrows(V,xy))
    A+=V.T@(old.mulrows(U,xy)+old.mulrows(V,yy))
    rhs=-U.T@(xx[:,None]*problem.base[:,1]+xy[:,None]*problem.base[:,2])
    rhs-=V.T@(xy[:,None]*problem.base[:,1]+yy[:,None]*problem.base[:,2])
    p0,q0=problem.r0[:,1:3].T;a0=np.sqrt(1-p0*p0-q0*q0)
    xx0=(a0+p0*p0/a0)*problem.dA;xy0=p0*q0/a0*problem.dA;yy0=(a0+q0*q0/a0)*problem.dA
    rhs+=U.T@(xx0[:,None]*problem.xi[:,1]+xy0[:,None]*problem.xi[:,2])
    rhs+=V.T@(xy0[:,None]*problem.xi[:,1]+yy0[:,None]*problem.xi[:,2])
    reg=1.e-11*max(A.diagonal());K=(A+reg*sp.eye(B.dim)).tocsc()
    factor=splu(K);coeff=factor.solve(rhs)
    Z=problem.base+B.apply(coeff)
    return Z,coeff,dict(weak_residual=float(np.max(abs(K@coeff-rhs))),
        regularizer=float(reg),linear_dimension=B.dim,minimum_factor_diagonal=float(min(abs(factor.U.diagonal()))))

def physical(problem,r,Z):
    F,N,error,curvature,support=h.geometry(problem.j,r,Z.transpose(2,0,1))
    G=F[:,1:3]@F[:,1:3].transpose(0,2,1)
    second=np.einsum("nka,na->nk",F[:,3:],N)
    II=second[:,[0,1,1,2]].reshape(-1,2,2)
    edge=rj.native_world(problem,F)
    target=problem.hard[::len(problem.hard)//len(problem.ref.s)]
    parts={}
    for k in range(4):
        ids=problem.ref.labels==k
        parts[str(k)]=dict(gram=float(max(error[ids])),curvature=float(max(curvature[ids])),
            support=float(min(support[ids])),points=int(sum(ids)))
    bins={}
    for a,b in zip((0,.5,.85,.95,.99),(.5,.85,.95,.99,1.0000001)):
        ids=(problem.level>=a)&(problem.level<b)
        if np.any(ids):bins[str(a)+":"+str(b)]=dict(points=int(sum(ids)),gram=float(max(error[ids])),curvature=float(max(curvature[ids])))
    det=np.linalg.det(Z[:,1:3])*np.sign(np.linalg.det(problem.xi[:,1:3]))
    out=dict(gram=float(max(error)),curvature=float(max(curvature)),support=float(min(support)),
        sphere_chart_minimum_jacobian=float(min(det)),
        actual_hard_six=np.max(np.linalg.norm(edge-target,axis=2),axis=0).tolist(),
        positive_focal_min=float(np.min(np.linalg.eigvalsh(G+problem.rho*II))),
        negative_focal_min=float(np.min(np.linalg.eigvalsh(G-problem.rho*II))),
        upper_positive_B_max=float(np.max(np.linalg.eigvalsh(II[problem.ref.labels>0]))),
        metric_objective=float(.5*np.sum(problem.W[:,None,None]*(G-np.eye(2))**2)),parts=parts,radial_level_bins=bins)
    return out,(F,N,error,curvature,support,edge)

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    baseline_build={}
    if cfg.get("fixed_input")=="corrected_retained_joint_baseline":
        joint=rj.RefinedJoint(cfg["baseline_joint_config"])
        diagnostic,fields=joint.cap.diagnostics(joint.current)
        joint.cap.checkpoint(joint.c,joint.current,fields,-1)
        saved=np.load("out/actual-focal-cap-current.npz")
        hard_state={"hard_six":joint.hard0fine.copy()}
        ref=joint.cap.ref
        baseline_build=dict(restoration=joint.restoration,diagnostic=diagnostic,
            actual_belt_pde_calls=joint.belt_calls)
        del joint
        gc.collect()
    else:
        saved=np.load("retained/actual-focal-cap-current.npz")
        hard_state=np.load("retained/actual-joint-waist-cap-state.npz")
        ref=h.surf.Reference(.025)
    j,native,A,_,frame=rj.actual_reference(ref)
    r0,xi=h.stereographic(j)
    n=rj.math.lcm(len(ref.s),len(hard_state["hard_six"]))
    hard=resample(hard_state["hard_six"],n,axis=0)
    bound=rj.ex.ExactSixBoundary(ref.raw[0],hard)
    mask,D=bound.lifts(xi,bound.Zdata,True)
    base=xi+np.stack(D,axis=2)
    dA,area=h.weights(xi,bound);W=.75*dA/sum(dA)
    for k in range(4):
        ids=ref.labels==k;W[ids]+=.25/(4*sum(ids))
    r=saved["radial_two_jet"].copy()
    problem=SimpleNamespace(ref=ref,j=j,native_to_orthogonal=A,r0=r0,xi=xi,hard=hard,
        base=base,dA=dA,W=W,level=bound.radial_level(xi[:,0]),rho=float(cfg["rho"]))
    oldbasis=rj.FixedBasis(xi,mask,saved["old_centers"],2.7*.115)
    extra=fc.kernel_operators(xi,mask,saved["extra_centers"],saved["extra_scales"])
    B=fc.CombinedBasis(oldbasis,extra,saved["extra_centers"],saved["extra_scales"])
    restored=base+B.apply(saved["harmonic_coefficients"])
    restoration=float(np.max(abs(restored-saved["sphere_chart_two_jets"])))
    if restoration>float(cfg["restoration_gate"]):
        raise ArithmeticError(("The retained sphere chart changed before enrichment",restoration))
    baseline,fields=physical(problem,r,restored)
    rows=[dict(stage=0,dimension=B.dim,**baseline)]
    print("ACTUAL_FIXED_RADIUS_HARMONIC_BASELINE",json.dumps(dict(restoration=restoration,frame=frame,physical=rows[0])),flush=True)
    centers=np.vstack((saved["old_centers"],saved["extra_centers"]))
    scales=np.r_[np.full(len(saved["old_centers"]),2.7*.115),saved["extra_scales"]]
    for stage,spacing in enumerate(cfg["spacings"],1):
        v=np.arange(-1.,1.0000001,float(spacing));points=np.stack(np.meshgrid(v,v,indexing="ij"),axis=-1).reshape(-1,2)
        points=points[bound.radial_level(points)<1.11]
        # Keep the exact old functions and only omit near duplicate new centers.
        points=points[cKDTree(centers).query(points)[0]>float(spacing)*.12]
        support=np.full(len(points),2.7*float(spacing))
        operators=fc.kernel_operators(xi,mask,points,support)
        centers=np.vstack((centers,points));scales=np.r_[scales,support]
        B=Enriched(B,operators,centers,scales)
        Z,coeff,linear=coefficient_system(problem,B,r)
        info,fields=physical(problem,r,Z)
        row=dict(stage=stage,spacing=float(spacing),new_centers=len(points),dimension=B.dim,**linear,**info)
        rows.append(row)
        F,N,error,curvature,support,edge=fields
        np.savez_compressed("out/actual-fixed-radius-enriched-harmonic-"+str(stage)+".npz",
            six=F,N=N,gram_error=error,curvature=curvature,support=support,edge_six=edge,
            radial_two_jet=r,sphere_chart_two_jets=Z,harmonic_coefficients=coeff,
            centers=centers,scales=scales,labels=ref.labels)
        fc.dump("out/actual-fixed-radius-harmonic-progress.json",dict(restoration=restoration,steps=rows))
        print("ACTUAL_FIXED_RADIUS_ENRICHED_HARMONIC",json.dumps(row),flush=True)
        gc.collect()
    summary=dict(baseline_build=baseline_build,restoration=restoration,initial_frame=frame,area=area,steps=rows,
        fixed_radial_field=True,fixed_actual_hard_six=True,fixed_original_metric=True,
        prior_radial_or_waist_optimization_steps_repeated=0,prior_belt_pde_calls=0,
        seconds=time.perf_counter()-start,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Nested enrichment of only the two harmonic coordinate spaces at one retained complete actual radial field. Physical metric and curvature errors decide its use; no claim of an all-phase fixed-metric closed family.")
    fc.dump("out/actual-fixed-radius-harmonic-summary.json",summary)
    print("ACTUAL_FIXED_RADIUS_HARMONIC_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()))
