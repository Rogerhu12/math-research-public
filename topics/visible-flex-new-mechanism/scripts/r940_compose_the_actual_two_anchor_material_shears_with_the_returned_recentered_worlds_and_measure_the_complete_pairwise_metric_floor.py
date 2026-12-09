"""Compose actual material and physical successors of exactly the same affine torus."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.linalg import eigh
import r940_relabel_the_actual_affine_torus_by_two_globally_positive_periodic_shears_fixing_both_certified_landmarks as shear

raw=shear.raw
tr=shear.tr
S=shear.OUTPUT
H="recentered-affine-worlds-under-the-genuine-middle-registered-normal-and-rolling-chords"
OUT="joined-material-shears-and-recentered-true-affine-torus-worlds"
def gram(W):return W[:,:,1:3]@tr(W[:,:,1:3])
def logs(g,h):
    X=np.linalg.inv(np.linalg.cholesky(h))
    c=X[None]@g@tr(X)[None]
    return np.log(np.linalg.eigvalsh(c))
def det(x):return x[...,0,0]*x[...,1,1]-x[...,0,1]**2
def cost(values,w):
    p=abs(values)
    site=np.unravel_index(p.argmax(),p.shape)
    return dict(max_log=float(p[site]),distributed_rms=float(np.sqrt(np.sum(values**2*w[:,:,None])/2)),
                site=list(map(int,site)),negative_extreme=float(values.min()),positive_extreme=float(values.max()))
def pair_floor(G,W):
    # All times, both extreme directions: transposition of the time pair covers the reciprocal.
    at=None;best=1.
    n=len(G)
    for p in range(G.shape[1]):
        f=G[:,p];d=det(f)
        a,b,c=f[:,0,0],f[:,0,1],f[:,1,1]
        q=a[:,None]*c[None,:]+c[:,None]*a[None,:]-2*b[:,None]*b[None,:]
        rr=(q+np.sqrt(np.maximum(0,q*q-4*d[:,None]*d[None,:])))/(2*d[:,None])
        i,j=np.unravel_index(rr.argmax(),rr.shape)
        if rr[i,j]>best:
            best=float(rr[i,j]);at=(int(p),int(i),int(j))
    p,i,j=at
    v=eigh(G[j,p],G[i,p])[1][:,-1]
    v/=np.max(abs(v));v=np.rint(v*2**26).astype(np.int64)
    def mag(t):
        z=[sum((int(k)*Q(*float(a).as_integer_ratio()) for k,a in zip(v,r)),Q(0)) for r in W[t,p,1:3].T]
        return sum(k*k for k in z)
    z=mag(j)/mag(i);e=(z-1)/(z+1)
    return dict(material=p,phases=[i,j],tangent_test_numerator=v.tolist(),tangent_direction_denominator=2**26,
               pair_eigenvalue=best,exact_quadratic_ratio=str(z),necessary_epsilon_on_saved_table=str(e),
               display_epsilon=float(e),no_continuous_field_interval_claim=True)
def aim(G,h0,h1,weights):
    def value(x):return cost(logs(G,((1-x)*h0+x*h1)[:,0]),weights)
    def one(x):return value(x)['max_log']
    result=minimize_scalar(one,method="bounded",bounds=(0.,1.),options=dict(xatol=1e-7,maxiter=45))
    candidates=[(0.,value(0.)),(1.,value(1.))]
    q=round(result.x*2**24)/2**24
    candidates.append((q,value(q)))
    theta,price=min(candidates,key=lambda a:(a[1]["max_log"],a[1]["distributed_rms"]))
    h=(1-theta)*h0+theta*h1
    K,da=raw.surface.intrinsic_curvature(h)
    return h,dict(global_blend=theta,**price,target_finite_K=[float(K.min()),float(K.max())],endpoint_metrics=candidates[:2])

def main():
    one=raw.receipt.unique
    rep=json.loads(one(S+".json").read_text());phys=json.loads(one(H+".json").read_text())
    if rep["accepted_count"]!=1 or phys["parent"]!=48229319216 or not phys["complete"]:
        raise ArithmeticError("both original experiments must have complete compatible sources")
    with np.load(one(S+".npz")) as a,np.load(one(H+".npz")) as b,np.load(one(shear.PARENT+".npz")) as old:
        t=a["phases"];z=a["material"];W0=a["final_six"];Ws=old["final_six"];h0=a["final_common_two"]
        co=a["two_shear_free_coefficients"];layers=b["extra_local_affine_layers"];metrics=b["extra_common_tensor_layers"]
        last=b["final_six"];hstar=b["final_common_two"]
        if not np.array_equal(z,b["material"]) or not np.array_equal(t,b["phases"]) or not np.array_equal(z[:2],a["material_marks"]):
            raise ArithmeticError("the material or time registries differ")
    if len(layers)!=phys["child_affine_layers"] or len(layers)!=len(metrics):raise ArithmeticError("invalid physical layer history")
    if len(layers)==0:raise ValueError("the independent experiment did not select a new physical shape")
    weights=shear.material_weights(t,z);phi=shear.TwoAnchors(z[:2]);lower=phi.positive(co)
    if min(lower)<=0:raise ArithmeticError("noninvertible time-dependent material map")
    tm=shear.tensor.times(t,13)
    shears=np.einsum("tk,kfc->tfc",tm,co,optimize=True)
    new=[np.zeros_like(W0) for _ in layers];control_errors=[];h=h0.copy();hs=[]
    for i,hc in enumerate(metrics):
        h=raw.surface.metric_correction(h,z,hc.reshape(9,6,3),True)
        hs.append(h)
    target_error=float((abs(h-hstar)/(1+abs(hstar))).max())
    if target_error>1e-10:raise ArithmeticError(("selected continuous target chain",target_error))
    parent_basis=shear.tensor.fit.spline_all(z,15,9)[:6]
    for j,cs in enumerate(shears):
        zz,J,S2=phi.map(z,cs);zz[:2]=z[:2]
        b=shear.tensor.fit.spline_all(zz,15,9)[:6]
        w=W0[j];base=Ws[j]
        for i,cc in enumerate(layers):
            v=np.einsum("k,kab->ab",tm[j],cc,optimize=True)
            A=np.eye(3)+v[135:];C=v[:135]
            w=w@A+shear.pullback(np.stack([v0@C for v0 in b],axis=1),J,S2)
            new[i][j]=w
            base=base@A+np.stack([v0@C for v0 in parent_basis],axis=1)
        control_errors.append(float((abs(base-last[j])/(1+abs(last[j]))).max()))
    if max(control_errors)>1e-9:raise ArithmeticError(("physical reconstruction on the unchanged material map",max(control_errors)))
    result=[];candidate=None;best=None
    for i,(W,H1) in enumerate(zip(new,hs,strict=True)):
        G=gram(W);h,stats=aim(G,h0,H1,weights)
        vr=pair_floor(G,W)
        kine=[raw.metrics(w,h[:,0]) for w in W]
        score=(stats["max_log"],stats["distributed_rms"])
        geo=phys["histories"][i]["best"]["directed_endpoints"]
        result.append(dict(stage=i+1,common=stats,all_time_pairs=vr,selected_directed_physical_endpoints=geo,
                    sampled_maximum_focal=max(a["focal"] for a in kine),sampled_maximum_rolling=max(a["rolling"] for a in kine)))
        if best is None or score<best:
            best=score;candidate=(i,W,h)
        print("COMPOSED GENUINE MATERIAL AND WORLD",json.dumps(result[-1]),flush=True)
    i,W,h=candidate
    np.savez_compressed(OUT+".npz",phases=t,material=z,final_six=W,final_common_two=h,
          selected_physical_stage=i+1,physical_layers=layers[:i+1],shared_metric_layers=metrics[:i+1],
          material_shear_coefficients=co,comparison_blend=result[i]["common"]["global_blend"],
          pivots=phi.piv,free_basis=phi.free)
    report=dict(source_physical=phys['parent'],physical_successor_job=48231774356,material_successor_job=48230976636,
          selected_stage=i+1,material_jacobian_component_bounds=list(map(str,lower)),time_count=len(t),material_sites=len(z),
          comparison_reconstruction_error=target_error,max_reconstruction_error=max(control_errors),results=result,
          all_time_rolling_reach_and_ppm_not_certified=True)
    Path(OUT+".json").write_text(json.dumps(report,indent=2))
    print("RESULT "+json.dumps(report,separators=(",",":")),flush=True)

if __name__=="__main__":
    main()
