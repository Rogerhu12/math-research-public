"""Upper-price actual closed-surface paths for the oblique labels left by the lower certificates."""
import json, math, time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
ctx.prec=128
def upper(x,n):
    v=math.ceil(float(x.upper())*n)+1
    if not x<=arb(v)/n:raise ArithmeticError("uncertified upward rounding")
    return v
def rim_values(i,n,t=0):
    q=arb(43)/40;u=arb.pi()*(2*int(i)+1)/n+t
    return [q*u.cos()-q**3*(3*u).cos()/3,q*u.sin()+q**3*(3*u).sin()/3,q*q*(2*u).cos()]
def directions(i,j,n,T):
    u=np.pi*(2*i+1)/n;v=np.pi*(2*j+1)/n
    t=((np.pi-2*(u+v))%(2*np.pi))/4
    return sorted(set([0,T]+([round(t*10**9)] if 0<t<T/10**9 else [])))
def main():
    inp=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True);tick=time.perf_counter()
    data=np.load(next(Path("world").rglob("whole-continuous-cap-directed-world-points-and-normals.npz")))
    src=np.load(next(Path("angles").rglob("continuous-residual-angle-rectangles-3-5-4096.npz")))
    ii,jj=src["i"],src["j"];df=(src["upper_center_chord"]+int(src["endpoint_cover_cost"])-src["lower_center_cap"])/int(src["scale"])
    # Select the worst and dispersed residuals. These are genuine newly tested material stations.
    n=4096;measure=df.copy();pairs=[]
    circ=lambda v:np.minimum(abs(v),n-abs(v))
    for k in range(inp["pairs"]):
        p=int(np.argmax(measure));a,b=int(ii[p]),int(jj[p]);pairs.append((a,b))
        sep=np.minimum(np.maximum(circ(ii-a),circ(jj-b)),np.maximum(circ(ii-b),circ(jj-a)))
        measure[df<=0]=-np.inf;measure-=.32*np.maximum(0.,1-sep/120.);measure[p]=-np.inf
    Q=int(data["Q"]);X=data["position_base"].copy();err=np.maximum(data["positive_t"],data["negative_t"]);labels=np.unique(pairs);idx={}
    append=[];ex=[]
    for a in labels:
        z=rim_values(a,n);y=[round(float(c)*Q) for c in z];e=upper(sum((c*Q-v)**2 for c,v in zip(z,y)).sqrt(),1)
        idx[int(a)]=len(X)+len(append);append.append(y);ex.append(e)
    X=np.vstack([X,append]);err=np.r_[err,ex];P=X/Q;rr=arb(4299)/10000
    # Verify an upper bound on each selected path using integer centers and Arb.
    node_edges=cKDTree(P).query_pairs(inp["connection_radius"],output_type="ndarray");a,b=node_edges.T
    dd=np.linalg.norm(P[a]-P[b],axis=1)+(err[a]+err[b])/Q
    ll=2*float(rr)*np.arcsin(np.minimum(.999999,dd/(2*float(rr))));nr=len(P)
    cost=coo_matrix((ll,(a,b)),shape=(nr,nr)).tocsr();cost=cost+cost.T
    rows=[];witnesses=[]
    for aid,targets in sorted((v,[b for a,b in pairs if a==v]) for v in set(a for a,b in pairs)):
        dist,pred=dijkstra(cost,indices=idx[aid],return_predecessors=True)
        for bid in targets:
            j=idx[bid];path=[j]
            if not np.isfinite(dist[j]):raise ArithmeticError("world points disconnected")
            while j!=idx[aid]:
                j=int(pred[j])
                if j<0 or len(path)>nr:raise ArithmeticError("missing route from claimed material source")
                path.append(j)
            path=path[::-1];L=arb(0);maxd=arb(0)
            for k,m in zip(path,path[1:]):
                D=[int(x)-int(y) for x,y in zip(X[k],X[m])]
                c=(arb(sum(x*x for x in D)).sqrt()+int(err[k])+int(err[m]))/Q
                if not c<2*rr:raise ArithmeticError("edge has no short-geodesic price")
                L+=2*rr*(c/(2*rr)).asin();maxd=max(maxd,c)
            row=dict(i=aid,j=bid,segments=len(path)-1,initial_path_length_upper=upper(L,10**9),max_link_upper=upper(maxd,10**9))
            for tmax in (590000000,600000000,620000000):
                values=[]
                for ts in directions(aid,bid,n,tmax):
                    t=arb(int(ts))/10**9;z0=rim_values(aid,n,t);z1=rim_values(bid,n,t);d=sum((a-b)**2 for a,b in zip(z0,z1)).sqrt()
                    values.append((-upper(-d,10**9),ts))
                c,t=max(values);row[str(tmax)]=[c,t,c-row["initial_path_length_upper"]]
            rows.append(row);witnesses.append(path)
    idxs=np.argsort([row["600000000"][2] for row in rows])[::-1]
    for name in ("590000000","600000000","620000000"):
        b=max(rows,key=lambda row:row[name][2]);print("TRUE_CLOSED_SPHERE_ROUTE_AND_MATERIAL_CHORD",name,len(rows),json.dumps(b),flush=True)
    for i in idxs[:16]:
        row=rows[i];ix=witnesses[i];np.savez_compressed(out/f"directed-actual-initial-route-{row['i']}-{row['j']}.npz",
              point_indices=ix,integer_world_centers=X[ix],euclidean_error=err[ix],Q=Q,angular_divisions=n,material_pair=[row["i"],row["j"]])
    (out/"genuine-oblique-upper-routes-and-three-time-chord-lower-bounds.json").write_text(json.dumps(rows))
    print("COMPLETE_NEW_PATH_AUDIT",len(X),len(node_edges),len(rows),time.perf_counter()-tick,flush=True)
if __name__=="__main__":main()
