"""Evaluate one focal witness for the selected integer-control spatial movie with rational arithmetic."""
from fractions import Fraction
from math import comb, isqrt
from pathlib import Path
import json
import numpy as np
import r940_rebuild_one_complete_periodic_spatial_torus_from_the_selected_four_physical_steps_and_enclose_its_own_endpoint_diameters as spatial

def jet(cell, a, b):
    controls = cell.astype(object)
    for axis, order in enumerate((a, b)):
        for n in range(order):
            controls = (5 - n) * np.diff(controls, axis=axis)
    z = Fraction(spatial.N**a * spatial.M**b, spatial.DEN * 2**(10-a-b))
    return [z * sum(comb(5-a,k)*comb(5-b,l)*int(controls[k,l,i])
                    for k in range(6-a) for l in range(6-b)) for i in range(3)]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def root_lower(q, n=10**10):
    return Fraction(isqrt(q.numerator*n*n//q.denominator),n)

def main():
    src=Path("parent")
    receipt=json.loads(next(src.glob("*.json")).read_text())
    with np.load(next(src.glob("*.npz"))) as f:
        i=int(receipt["worst_focal"]["phase"])
        factor=int(f["selected_spatial_mixed_fill"])
        nodes=f["world_normalized_jets"]
        cell=spatial.net(nodes[i],factor)[13,25]
        D2,_=spatial.farthest(nodes[0,:,:,0])
        D2=Fraction(D2,spatial.UNIT**2)
    uv=[(Fraction(k)+Fraction(1,2)+s)/n for k,s,n in zip((13,25),spatial.SHIFT,(spatial.N,spatial.M))]
    if i!=221 or max(abs(float(a)-b) for a,b in zip(uv,receipt["worst_focal"]["uv"]))>1e-12:
        raise ArithmeticError("wrong cell or material location")
    x,y=jet(cell,1,0),jet(cell,0,1)
    normal=cross(x,y);norm2=dot(normal,normal)
    G=[dot(x,x),dot(x,y),dot(y,y)]
    B=[dot(normal,jet(cell,a,b)) for a,b in ((2,0),(1,1),(0,2))]
    def ray(M,v):
        a,b=v
        return M[0]*a*a+2*M[1]*a*b+M[2]*b*b
    def numeric_triplet(M):
        a,b,c=map(float,M);return np.array([[a,b],[b,c]])
    chol=np.linalg.inv(np.linalg.cholesky(numeric_triplet(G)))
    eig,Q=np.linalg.eigh(chol@numeric_triplet(B)@chol.T)
    direction=chol.T@Q[:,np.argmax(abs(eig))]
    direction=tuple(map(int,np.rint(1e6*direction/max(abs(direction)))))
    k2=ray(B,direction)**2/(norm2*ray(G,direction)**2)
    excess=D2*k2/100-1
    if norm2<=0 or excess<=0:raise ArithmeticError("unresolved exact focal comparison")
    result=dict(source_run=48250666708,phase=i,cell=[13,25],uv=list(map(str,uv)),direction=direction,
                diameter_lower=str(root_lower(D2)),curvature_lower=str(root_lower(k2)),
                required_focal_factor_lower=str(root_lower(D2*k2/100)),squared_excess=str(excess),
                squared_initial_nodal_diameter=str(D2),squared_directional_curvature=str(k2))
    Path("integer-spatial-torus-focal-witness.json").write_text(json.dumps(result,indent=2))
    print("EXACT INTEGER FOCAL RADIUS EXCLUSION",json.dumps(result),flush=True)

if __name__=="__main__":
    main()
