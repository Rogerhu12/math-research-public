"""Rebuild the whole source sphere at each working radius and measure the physical cap paths."""
import itertools,json,math,time,subprocess
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import prepare as base

def macro(T,q=1.075):
    a=q**3/3
    return min(2*q*q*math.sin(T),2*q*q*math.cos(T),
               math.sqrt(2)*abs(q-a*np.exp(2j*T)),math.sqrt(2)*abs(q+a*np.exp(2j*T)))

def phase(D):
    lo,hi=.50,.625
    if macro(hi)<.3*D+.001:return None
    for _ in range(36):
        m=(lo+hi)/2
        if macro(m)<.3*D+.001:lo=m
        else:hi=m
    return hi

def calc_d(A,R):
    H=A[ConvexHull(A).vertices]
    return float(2*R+math.sqrt(pdist(H,"sqeuclidean").max()))

def main():
    out=Path("out");out.mkdir(exist_ok=True)
    base.extract("paths.py",["query"])
    base.extract("dual.py",["subsimplices","dual_envelope"])
    base.extract("smaller.py",["circles","hard"])
    geo=np.load(next(Path("original").rglob("complete-positive-geometry-sites.npz")))
    world=np.load(next(Path("original").rglob("whole-physical-world-and-short-route-refinements.npz")))
    old=geo["A"];nh=22529;q=1.075
    hx,hn,_=base.hard(q,88,256);cx,cn,_=base.hard(q,352,1024)
    # The stored hard normal convention and the order are tested before use.
    if hx.shape!=(nh,3):raise ValueError(("hard registration count",hx.shape,nh))
    mismatch=cKDTree(hx-.5*hn).query(old[:nh])[0].max()
    reverse=cKDTree(old[:nh]).query(hx-.5*hn)[0].max()
    if max(mismatch,reverse)>3e-5:raise ValueError(("original physical registration",mismatch,reverse))
    C0=old[nh:]
    # Each of the free centers already cleared every continuous exterior sphere at R=.5.
    # The resulting margin is at least .5-R minus the free displacement. The finer sampled
    # exterior bank may additionally allow movement using its separate .017 cover guard.
    Y=world["Y"];N=world["oracle"][:,1:4]
    working=base.Material(Y,N,.086);independent=base.Material(Y,N,.061)
    rows=[];winner=None
    for R,shrink,bias in [(.465,0.,0.),(.465,.028,0.),(.45,0.,0.),(.45,.035,0.),(.44,.04,0.),(.45,.025,.030),(.455,.030,-.025)]:
        base.R=R
        v=-shrink*(C0-np.mean(C0,axis=0))
        # The bias changes only material under the old return, with both axial copies preserved.
        v[:,2]+=bias*np.clip(-C0[:,2]-.45,0,1.)
        ds=np.linalg.norm(v,axis=1)
        bank=cKDTree(cx+R*cn)
        allowed=np.maximum(.5-R-7e-5,bank.query(C0)[0]-(2*R+.017))
        v*=np.minimum(1.,np.maximum(allowed,0.)/np.maximum(ds,1e-11))[:,None]
        A=np.vstack([hx-R*hn,C0+v])
        D=calc_d(A,R);T=phase(D)
        label=f"R{R:.3f}-contract{shrink:.3f}-bias{bias:.3f}"
        row=dict(tag=label,R=R,contract=shrink,bias=bias,diameter=D,phase=T,max_free_change=float(np.max(np.linalg.norm(v,axis=1))))
        if T is None:
            row["rejected"]="macro budget";rows.append(row);continue
        result,data=base.dual_envelope(A,R,164920,retain=True)
        centers=data["A"]
        D=calc_d(centers,R);T=phase(D)
        rad=float(result["global_gradient_radius"])
        row.update(diameter=D,phase=T,macro=macro(T),radius=rad,margin=rad-D/10,topology=result["finite_topology"])
        # Use a conservative price on the genuine finite surface. The original zero graph
        # is re-rooted at the present radius and only afterward are route lengths queried.
        base.ROUTE_R=min(.42,.998*rad)
        for mat in (working,independent):
            mat.test_radius=D/10
            mat.ht=np.array([base.field(*mat.uv.T,t) for t in np.linspace(0,T,17)])
            mat.chord=np.max(np.linalg.norm(mat.ht[:,:,None]-mat.ht[:,None],axis=3),axis=0)
        try:
            work=base.measure(working,centers,False)
            row["work"]=work[1]
            if rad>D/10 and (winner is None or work[1]["largest_squared_excess"]<winner):
                h=base.measure(independent,centers,False);row["held"]=h[1]
                winner=work[1]["largest_squared_excess"]
                np.savez_compressed(out/"complete-smaller-working-radius-current-best.npz",A=A,evaluated=centers,
                    Y=h[2],material_ids=independent.ids,hard_tags=independent.uv,R=R,D=D,T=T,rad=rad)
        except (ValueError,RuntimeError) as ex:row["unresolved_actual_graph"]=str(ex)
        rows.append(row);(out/"new-working-radii.json").write_text(json.dumps(rows,indent=2))
        print("NEW_TRUE_WORKING_RADIUS_BODY",json.dumps(row),flush=True)
    if not rows:raise ArithmeticError("missing complete working-radius bodies")
if __name__=="__main__":main()
