"""Test the complete registered two-mark distance on the saved physical torus using finite chains of short ambient chords."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb,isqrt
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

R=Q(9,10);U=10**11
OUT="marked-distance-and-short-reach-chains-on-the-complete-four-stage-torus-table"
def down_sqrt(v):
    return Q(isqrt(v.numerator*U**2//v.denominator),U)
def up(v):
    return Q(-((-v.numerator*U)//v.denominator),U)
def upper_sqrt(v):
    d=down_sqrt(v);return d if d*d==v else d+Q(1,U)
def sq(x,y):
    return sum((Q.from_float(float(a))-Q.from_float(float(b)))**2 for a,b in zip(x,y))
def exact_edge(x,y,error):
    d=upper_sqrt(sq(x,y))+2*error;z=(d/(2*R))**2
    if z>=1:return None
    # In the arcsine Taylor expansion every omitted coefficient is <= the first omitted one.
    N=34
    def coefficient(k):return Q(comb(2*k,k),4**k*(2*k+1))
    poly=coefficient(N)/(1-z)
    for k in reversed(range(N)):poly=coefficient(k)+z*poly
    return up(d*poly)
def chain(X,first,last):
    edges=cKDTree(X).query_pairs(1.69,output_type="ndarray")
    i,j=edges.T;d=np.linalg.norm(X[i]-X[j],axis=1);cost=1.8*np.arcsin(d/1.8)
    A=coo_matrix((cost,(i,j)),shape=(len(X),len(X))).tocsr()
    val,back=dijkstra(A,directed=False,indices=first,return_predecessors=True)
    if not np.isfinite(val[last]):return None
    p=[last]
    while p[-1]!=first:
        v=int(back[p[-1]])
        if v<0 or v in p:raise ArithmeticError("invalid predecessor")
        p.append(v)
    p=p[::-1];return float(val[last]),p
def main():
    path=Path("parent")
    with np.load(next(path.glob("*.npz"))) as f:
        W=f["final_six"][:,:,:,0:3];times=f["phases"];X=W[:,:,0,:]
    if X.shape!=(241,2125,3):raise ArithmeticError("wrong physical parent bank")
    initial=X[0]
    i=int(np.argmax(np.sum((initial-initial[0])**2,axis=1)));j=int(np.argmax(np.sum((initial-initial[i])**2,axis=1)))
    diameter=down_sqrt(sq(initial[i],initial[j]))
    far=int(np.argmax(np.linalg.norm(X[:,1]-X[:,0],axis=1)))
    longest=down_sqrt(sq(X[far,0],X[far,1]))
    best=None;observed=[]
    for t,row in enumerate(X):
        d=chain(row,0,1)
        if d is None:continue
        value,trace=d;observed.append(value)
        if best is None or value<best[0]:best=value,t,trace
    if best is None:raise ArithmeticError("no complete marked chain")
    val,t,trace=best;res=[]
    for e in (Q(0),Q(1,10000),Q(1,1000),Q(1,100)):
        if diameter-2*e<10*R:continue
        segments=[exact_edge(X[t,i],X[t,j],e) for i,j in zip(trace,trace[1:])]
        if any(r is None for r in segments):continue
        bound=sum(segments,Q(0));lo=longest-2*e
        eps=max(Q(0),(lo**2-bound**2)/(lo**2+bound**2))
        res.append(dict(point_position_error_allowance=str(e),initial_diameter_lower=str(diameter-2*e),
                       short_chain_intrinsic_upper=str(bound),other_material_chord_lower=str(lo),epsilon_lower=str(eps),
                       display=[float(bound),float(lo),float(eps)],per_link_upper=list(map(str,segments))))
    obj=dict(parent=48248867071,material_ids=[0,1],initial_diameter_pair=[i,j],initial_diameter_lower=str(diameter),
      required_radius_used=str(R),max_chord_phase=far,min_chain_phase=t,phase_values=[float(times[k]) for k in (far,t)],
      chain=trace,numerical_short_chain_minimum=val,full_phases_priced=len(observed),exact_binary_and_conditional_coordinate_error=res,
      scope="The zero-error statement concerns the exact saved binary positions. Other rows are sufficient implications for a true body once those finitely many positions are enclosed. A zero lower bound is an inconclusive test.")
    Path(OUT+".json").write_text(json.dumps(obj,indent=2))
    print("ACTUAL FULL MOVIE MARKED REACH CHAIN",json.dumps({k:v for k,v in obj.items() if k!="exact_binary_and_conditional_coordinate_error"}),flush=True)
    print("CHECKED CHAIN RADIUS TABLE",[x["display"] for x in res],flush=True)
if __name__=="__main__":
    main()
