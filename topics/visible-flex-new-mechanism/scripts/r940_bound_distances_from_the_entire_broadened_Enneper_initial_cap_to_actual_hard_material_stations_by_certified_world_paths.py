"""Directed bounds for genuine initial distances from every stored zero and every possible complementary tetrahedron."""
import itertools,json,math,ast,time
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree,distance
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
ctx.prec=128
Q=25*2**18
def hi(x):
    n=math.ceil(float(x.upper()))+1
    if not x<=n:raise ArithmeticError("upward lattice bound")
    return n
def root(x):
    v=np.floor(np.sqrt(x)).astype(np.int64);v-=v*v>x;v+=(v+1)*(v+1)<=x
    if np.any(v*v>x) or np.any((v+1)*(v+1)<=x):raise ArithmeticError("square root")
    return v
def point(p,a,t):
    u=a+t;h_re=p*u.cos()-p**3*(3*u).cos()/3;h_im=p*u.sin()+p**3*(3*u).sin()/3
    X=[t.cos()*h_re+t.sin()*h_im,-t.sin()*h_re+t.cos()*h_im,p**2*(2*u).cos()]
    N=[-2*p*(u+t).cos()/(1+p*p),2*p*(u+t).sin()/(1+p*p),(1-p*p)/(1+p*p)]
    return X,N
def center(x):
    c=np.array([round(float(a)*Q) for a in x],np.int64)
    if not all(abs(a*Q-int(b))<1 for a,b in zip(x,c)):raise ArithmeticError("world center rounding")
    return c
def main():
    cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True);tick=time.perf_counter()
    ref=np.load(next(Path("world").rglob("whole-continuous-cap-directed-world-points-and-normals.npz")))
    pot=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    X=ref["position_base"].copy();err=np.maximum(ref["positive_t"],ref["negative_t"]);nw=len(X)
    q=arb(43)/40;r=arb(4299)/10000;levels=cfg["rings"];labels=[];native=[]
    times=cfg["phase_micro"];centers=[];normals=[];rad=[]
    for pt in times:
        t=arb(int(pt))/1000000;H=[];N=[];cs=[]
        for kr,nu in levels:
            p=q*kr/100
            for ku in range(nu):
                a=arb.pi()*2*ku/nu
                if pt==0:labels.append([kr,ku,nu]);native.append([p*a.cos(),p*a.sin()]);rad.append(p)
                v,n=point(p,a,t);H.append(center(v));N.append(center(n))
        centers.append(H);normals.append(N)
    centers=np.array(centers);normals=np.array(normals);K=len(centers[0]);hard=np.arange(nw,nw+K)
    X=np.vstack([X,centers[0]]);err=np.r_[err,np.full(K,2,np.int64)]
    # Every value is a rigorous upper path price, in integer multiples of 1/Q.
    # The graph ledger can be reconstructed from its vertices, edges and upward weights.
    pairs=cKDTree(X/Q).query_pairs(cfg["link_radius"],output_type="ndarray");a,b=pairs.T
    nr=len(X);di=X[a]-X[b];d2=np.sum(di*di,axis=1);d=1+root(d2)+err[a]+err[b]
    step=128
    # On a link of upper length d the excess 2r asin(d/2r)-d increases with d.
    def extras(last):
        base=[]
        for j in range(last+1):
            z=arb(j*step)/Q
            if not z<2*r:raise ArithmeticError("no short-geodesic bound")
            base.append(max(0,hi(Q*(2*r*(z/(2*r)).asin()-z))))
        return np.array(base,dtype=np.int64)
    arc=extras(int((d.max()+step-1)//step)+1000);cost=d+arc[(d+step-1)//step]
    # Any two hard labels can alternatively use a straight material segment.
    sp=[];pr=[]
    for j in range(K):
        x,y=native[j]
        for m in range(j):
            x1,y1=native[m];dx=abs(x-x1).upper();dy=abs(y-y1).upper()
            L=(dx*dx+dy*dy).sqrt()*(1+(rad[j]**2+rad[m]**2+x*x1+y*y1)/3)
            sp.append([hard[m],hard[j]]);pr.append(hi(Q*L))
    pp=np.vstack([pairs,np.array(sp)]);price=np.r_[cost,pr];code=pp[:,0]*nr+pp[:,1];order=np.argsort(code)
    keys,beg=np.unique(code[order],return_index=True);price=np.minimum.reduceat(price[order],beg)
    a=keys//nr;b=keys%nr;graph=coo_matrix((price,(a,b)),shape=(nr,nr)).tocsr();graph=graph+graph.T
    outdist=np.empty((nr,K),np.int32)
    for j in range(0,K,12):
        ds=dijkstra(graph,directed=False,indices=hard[j:j+12])
        if not np.isfinite(ds).all() or ds.max()>50*Q or np.any(ds!=np.floor(ds)):raise ArithmeticError("invalid integer-length graph distance")
        outdist[:,j:j+len(ds)]=ds.T
    # True diameter lower and resulting normal radius lower for any 1:10 completion of this fixed shape.
    corners=ConvexHull(X[:nw]/Q).vertices;dmax=-1;best=None
    for pos in range(0,len(corners),200):
        aa=corners[pos:pos+200];dd=X[aa,None]-X[corners][None];s2=(dd*dd).sum(axis=2)
        lb=root(s2)-err[aa,None]-err[corners][None];m=int(np.argmax(lb));ii,jj=np.unravel_index(m,lb.shape)
        if int(lb[ii,jj])>dmax:dmax=int(lb[ii,jj]);best=(int(aa[ii]),int(corners[jj]))
    # Every possible free zero lies inside one of these tetrahedra. A short chain through
    # any enclosed world zero yields a valid upper distance to every target hard mark.
    dep=int(pot["depth"]);cubes=pot["cube_indices"];active=pot["cone"][:,0]!=0;ind=np.flatnonzero(active);perm=np.array(list(itertools.permutations(range(3))))
    h=16*Q//(1<<dep);I=cubes[ind//6];order=perm[ind%6]
    base=(I-(1<<(dep-1)))*h;V=np.repeat(base[:,None,:],4,axis=1)
    for j in range(3):V[np.arange(len(I)),j+1,order[:,j]]+=h;V[:,j+2:]+=V[:,j+1,None,:]-V[:,j,None,:]
    # Independent cumulative-coordinate control on every corner.
    if np.any(V[:,0]!=base) or np.any(V[:,3]!=base+h):raise ArithmeticError("tetrahedron registration")
    tree=cKDTree(X[:nw]/Q);_,near=tree.query(V.mean(axis=1)/Q,k=cfg["tile_sites"])
    local=np.empty_like(near,dtype=np.int32)
    for j in range(near.shape[1]):
        ids=near[:,j];delta=V-X[ids,None,:];dist=1+root(np.max(np.sum(delta*delta,axis=2),axis=1))+err[ids]
        if dist.max()>=2*float(r)*Q:raise ArithmeticError("an entire candidate tetrahedron lacks a nearby actual surface site")
        if int((dist.max()+step-1)//step)>=len(arc):arc=extras(int((dist.max()+step-1)//step)+1)
        local[:,j]=dist+arc[(dist+step-1)//step]
    np.savez_compressed(out/"all-directed-closed-Enneper-world-to-hard-distance-brackets.npz",Q=Q,world_centers=X,world_error=err,
      source_distance_upper=outdist,closed_world_count=nw,whole_world_vertex_index=ref["whole_world_vertex_index"],
      complete_free_chart_vertex_index=ref["complete_free_chart_vertex_index"],hard_indices=hard,hard_registration=labels,
      phase_micro=times,world_hard=centers,world_outward=normals,hard_coordinate_and_normal_error=2,diameter_lower=dmax,diameter_pair=best)
    np.savez_compressed(out/"every-possible-complementary-Enneper-material-tetrahedron-and-nearby-actual-marks.npz",Q=Q,depth=dep,
      tetrahedron_id=ind,integer_grid_vertices=V,nearby_world_site=near,verified_world_distance_upper=local)
    np.savez_compressed(out/"directed-graph-edges-on-the-whole-continuous-reference.npz",left=a.astype(np.int32),right=b.astype(np.int32),length_upper=price.astype(np.int32),Q=Q)
    print("CLOSED_ENNEPER_COMPLETE_MATERIAL_TO_HARD_BANK",json.dumps(dict(actual_world=nw,hard=K,possible_free_tetrahedra=len(ind),
      graph_edges=len(price),max_short_attachment=float(local.max()/Q),max_path_world=float(outdist.max()/Q),
      directed_diameter_lower=dmax/Q,diameter_pair=best,necessary_reach_lower=dmax/(10*Q),seconds=time.perf_counter()-tick)),flush=True)
if __name__=="__main__":main()
