"""Certify the returned mixed-jet fit at its actual off-knot focal point."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import json
import numpy as np
import r940_fit_the_missing_mixed_jets_of_a_complete_periodic_torus_to_true_irregular_spatial_data_and_a_curvature_reserve as fit
import r940_compare_one_exact_principal_curvature_ray_of_the_returned_spatial_torus_with_its_actual_initial_diameter as exact

sp=fit.sp
def basis(degree,x):
    return [comb(degree,i)*x**i*(1-x)**(degree-i) for i in range(degree+1)]
def jet(B,x,y,a,b):
    controls=B.astype(object)
    for axis,m in enumerate((a,b)):
        for d in range(m):
            controls=(5-d)*np.diff(controls,axis=axis)
    u=basis(5-a,x);v=basis(5-b,y);scale=Q(sp.N**a*sp.M**b,sp.DEN)
    return [scale*sum(u[i]*v[j]*int(controls[i,j,k]) for i in range(len(u)) for j in range(len(v))) for k in range(3)]
def current_physical_floor():
    directory=Path("current")
    data=json.loads(next(directory.glob("*.json")).read_text())
    if not data["complete"] or data["accepted"]!=2:raise ValueError("wrong two-step world")
    with np.load(next(directory.glob("*.npz"))) as f:
        w=f["final_six"];z=f["material"];phase=f["phases"]
        chol=np.linalg.cholesky(f["final_common_two"][:,0])
    T=w[:,:,1:3];G=T@np.swapaxes(T,-1,-2);directions=np.linalg.inv(np.swapaxes(chol,-1,-2))
    best=(0.,None,None,None,None)
    for angle in np.arange(64)*np.pi/64:
        v=directions@np.array([np.cos(angle),np.sin(angle)])
        g=G[:,:,0,0]*v[:,0]**2+2*G[:,:,1,0]*v[:,0]*v[:,1]+G[:,:,1,1]*v[:,1]**2
        lo=np.argmin(g,axis=0);hi=np.argmax(g,axis=0);index=np.arange(len(lo))
        price=g[hi,index]/g[lo,index];p=int(np.argmax(price))
        if price[p]>best[0]:best=(float(price[p]),int(lo[p]),int(hi[p]),p,v[p].copy())
    _,lo,hi,p,v=best;a,b=map(int,np.rint(2**24*v/abs(v).max()))
    def square(at):
        raw=T[at,p];return sum((a*Q.from_float(float(x))+b*Q.from_float(float(y)))**2 for x,y in raw.T)
    l,u=square(lo),square(hi);e=(u-l)/(u+l)
    stages=[j["selected"] for j in data["history"] if j["selected"]]
    curvature=data["selected_curvature_integrals"]
    audits=[j["finite_row_identity"]["maximum_identity_error"] for k in data["history"] for j in k["trace"]]
    result=dict(source_run=48261160693,scope="exact stored binary tangents at a single registered material; no true-evaluation enclosure",
          material=p,uv=z[p].tolist(),phase=[float(phase[lo]),float(phase[hi])],ray=[a,b],
          ordinary_relative_floor=str(e),floor=float(e),physical_steps=[j["alpha"] for j in stages],
          endpoint=data["endpoint_certificate"],maximum_finite_support_identity_error=max(audits),
          mean_curvature={k:{i:v[i] for i in ("endpoints","spread","gauss_bonnet_error","dilation_variation_error")} for k,v in curvature.items() if isinstance(v,dict)})
    Path("actual-two-step-torus-directed-binary-floor-and-genuine-endpoint-budget.json").write_text(json.dumps(result,indent=2))
    print("TWO STEP WORLD AND SHARED TENSOR RECEIPT",json.dumps(result),flush=True)
def main():
    current_physical_floor()
    directory=Path("fitted")
    data=json.loads(next(directory.glob("*.json")).read_text())
    _,index,proposal,_=data["worst_focal"]
    uv=[Q(s).limit_denominator(10**9) for s in proposal]
    cell=[];local=[]
    for u,n,s in zip(uv,(sp.N,sp.M),sp.SHIFT):
        q=u*n-s;cell.append(int(q//1)%n);local.append(q-q//1)
    with np.load(next(directory.glob("*.npz"))) as f:
        world=f["world_normalized_jets"];mixed=f["world_mixed_correction"]
        B=fit.extended_net()(world[index],2,mixed[index])[tuple(cell)]
        dsq,_=sp.farthest(world[0,:,:,0]);dsq=Q(dsq,sp.UNIT**2);t=int(f["phase_integer_over_768"][index])
    u,v=[jet(B,*local,i,j) for i,j in ((1,0),(0,1))]
    n=exact.cross(u,v);n2=exact.dot(n,n)
    G=[exact.dot(u,u),exact.dot(u,v),exact.dot(v,v)]
    C=[exact.dot(n,jet(B,*local,i,j)) for i,j in ((2,0),(1,1),(0,2))]
    def mat(m):
        a,b,c=map(float,m);return np.array([[a,b],[b,c]])
    l=np.linalg.inv(np.linalg.cholesky(mat(G)));k,V=np.linalg.eigh(l@mat(C)@l.T)
    v=l.T@V[:,np.argmax(abs(k))];a,b=map(int,np.rint(10**6*v/abs(v).max()))
    def value(M):return M[0]*a*a+2*M[1]*a*b+M[2]*b*b
    k2=value(C)**2/(n2*value(G)**2);ratio=dsq*k2/100
    if n2<=0 or ratio<=1:raise ArithmeticError("one selected ray is inconclusive")
    result=dict(source_run=48261161201,phase=t,coefficient_index=index,cell=cell,material=list(map(str,uv)),direction=[a,b],
                initial_diameter_lower=str(exact.root_lower(dsq)),directional_curvature_lower=str(exact.root_lower(k2)),
                required_focal_lower=str(exact.root_lower(ratio)),positive_squared_gap=str(ratio-1))
    Path("exact-returned-mixed-jet-level-focal-ray.json").write_text(json.dumps(result,indent=2))
    print("TRUE CAPPED FIT FOCAL EXCLUSION",json.dumps(result),flush=True)
if __name__=="__main__":
    main()
