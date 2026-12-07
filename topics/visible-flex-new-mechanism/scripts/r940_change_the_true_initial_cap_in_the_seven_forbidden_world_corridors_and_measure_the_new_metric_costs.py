"""Change the initial cap in the proven shortcut corridors using real extra interior spheres; reprice the new surface."""
import hashlib
import io
import json
import sys
import time
import zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from r940_extract_the_entire_finite_nonradial_wells_surface_and_price_its_actual_marked_orbit_paths import PhysicalSkin
from r940_complete_the_nonradial_twisted_shoulder_by_admissible_hull_layers_and_refine_the_same_free_centers_through_nine_material_phases import compress
from r940_measure_the_complete_zero_set_variance_of_the_wells_envelope_of_actual_nonreal_donor_tangent_balls import dual_envelope,far_diam

def archive(path,c):
    b=Path(path).read_bytes()
    assert len(b)==c[0] and hashlib.sha256(b).hexdigest()==c[1]
    z=zipfile.ZipFile(io.BytesIO(b))
    def rd(n):
        raw=z.read(next(i for i in z.namelist() if i==n or i.endswith("/"+n)))
        return json.loads(raw) if n.endswith(".json") else np.load(io.BytesIO(raw))
    return rd

def new_components(A,X,N,fill,S,Btrees,world,nworld,routes,R,goal):
    center=(A.min(axis=0)+A.max(axis=0))/2
    pt=np.vstack([r[1:-1] for r in routes]);tr=cKDTree(pt)
    d=tr.query(world)[0];dh=cKDTree(X).query(world)[0]
    candidates={}
    # Rays start at real old-boundary tangency points and develop coherent new backside ridges.
    near=np.where((d<2.9)&(dh>.19))[0]
    V=world[near];N0=nworld[near];dv=d[near];dh=dh[near]
    avg=nworld[cKDTree(world).query(pt)[1]].mean(axis=0)
    avg/=np.linalg.norm(avg)
    # A fixed chord-normal plane offers an independent common direction if old normals splay.
    pair=routes[-1][-1]-routes[-1][0];pair/=np.linalg.norm(pair)
    lateral=np.cross(pair,avg);lateral/=np.linalg.norm(lateral)
    hm=A[ConvexHull(A).vertices];limit=goal-2*R
    params=[("normal",1.15,.85),("normal",1.95,.85),("normal",2.75,1.30),("normal",3.50,2.0),
            ("mean",1.90,1.45),("mean",3.10,2.25),("oblique+",2.70,1.80),("oblique-",2.70,1.80),
            ("twin",2.75,1.55),("cap",3.30,2.65)]
    def inside_ok(y):
        if not len(y):return y
        ok=np.ones(len(y),dtype=bool)
        for bt in Btrees:ok&=bt.query(y)[0]>2*R+.036
        y=y[ok];pieces=[]
        for group in np.array_split(y,max(1,len(y)//192+1)):
            if len(group):
                dx=group[:,None]-hm[None];pieces.append(group[np.max(np.sum(dx*dx,axis=2),axis=1)<(limit-1e-4)**2])
        return np.vstack(pieces) if pieces else np.empty((0,3))
    for mode,amp,width in params:
        sign=np.sign((V-pt.mean(axis=0))@lateral)
        if mode=="normal":direction=N0.copy()
        elif mode=="mean":direction=N0*.35+avg
        elif mode=="oblique+":direction=N0*.3+avg+.8*lateral
        elif mode=="oblique-":direction=N0*.3+avg-.8*lateral
        elif mode=="twin":direction=N0*.5+avg+.95*sign[:,None]*lateral
        else:direction=N0*.8+avg*.25
        direction/=np.linalg.norm(direction,axis=1)[:,None]
        profile=np.exp(-.5*(dv/width)**4)*np.minimum(1.,dh/.70)
        target=[];root=V-R*N0
        for t in (.18,.36,.54,.72,.9,1):
            target.append(root+t*amp*profile[:,None]*direction)
        y=compress(np.vstack(target),.23)
        # Independently enforce new-new distances using a prospective ball, and old-new by true hull.
        ball_center=center+avg*(.35 if amp<2 else .85)
        y=y[np.linalg.norm(y-ball_center,axis=1)<limit/2-1e-4]
        y=inside_ok(y);y=y[cKDTree(np.vstack([A,fill])).query(y)[0]>.105]
        candidates[(mode,amp,width)]=y
    return candidates

def surface_points(skin,starts,maxstep=.36):
    v=starts.copy()
    for k in range(10):
        q=skin.oracle(v);g=q[:,1:4];ng=np.linalg.norm(g,axis=1);h=q[:,0]
        if k==9 or np.all((np.abs(h)<3e-7)|(ng<.05)):break
        t=np.clip(h/np.maximum(ng,1e-6),-maxstep,maxstep)
        v-=t[:,None]*g/np.maximum(ng[:,None],1e-6)
    good=(np.abs(q[:,0])<3e-5)&(np.sqrt(2*q[:,5])<.001)&(ng>.45)
    return v[good],np.abs(q[good,0])/np.maximum(ng[good]-.005,.01)+1e-5

def price(skin,graphworld,adds,Xfull):
    # Actual new zero points on the old cloud and near the newly added exposed spherical pieces.
    ang=np.arange(20)*np.pi*(3-np.sqrt(5));z=1-2*(np.arange(20)+.5)/20
    unit=np.column_stack([np.sqrt(1-z*z)*np.cos(ang),np.sqrt(1-z*z)*np.sin(ang),z])
    starts=graphworld
    if len(adds):
        new=compress((adds[:,None]+skin.R*unit).reshape(-1,3),.20)
        starts=np.vstack([starts,new])
    cloud,e=surface_points(skin,starts)
    _,pick=np.unique(np.floor(cloud/.14).astype(int),axis=0,return_index=True)
    cloud=cloud[pick];e=e[pick]
    space=np.array([(l,u) for l in range(8,65,8) for u in range(0,256,4)])
    ii=1+(space[:,0]-1)*256+space[:,1];points=Xfull[ii]
    # Xfull comes from finer immutable hard geometry; find actual points of this candidate near it.
    p0,err=surface_points(skin,points)
    if len(p0)!=len(points):raise ArithmeticError("some sampled source has no nearby candidate zero")
    allp=np.vstack([p0,cloud]);errs=np.r_[err,e];tree=cKDTree(allp)
    pairs=tree.query_pairs(.60,output_type="ndarray");d,ids=tree.query(allp,k=min(180,len(allp)))
    aa=np.broadcast_to(np.arange(len(allp))[:,None],ids.shape);mask=aa<ids
    pairs=np.unique(np.vstack([pairs,np.column_stack([aa[mask],ids[mask]])]),axis=0)
    L=np.linalg.norm(allp[pairs[:,0]]-allp[pairs[:,1]],axis=1)+errs[pairs].sum(axis=1)
    rs=.727;keep=L<1.9*rs;pairs=pairs[keep];weights=2*rs*np.arcsin(L[keep]/(2*rs))
    graph=coo_matrix((weights,(pairs[:,0],pairs[:,1])),shape=(len(allp),len(allp))).tocsr()
    dd,prev=dijkstra(graph+graph.T,directed=False,indices=np.arange(len(points)),return_predecessors=True)
    costs=dd[:,:len(points)]*np.sqrt(1.000001/.999999)
    rows=[]
    for j in range(1,9):
        target=Xfull[1+(space[:,0]-1)*256+(space[:,1]+4*j)%256]
        cc=np.linalg.norm(target[:,None]-target[None],axis=2)
        gap=cc-costs;np.fill_diagonal(gap,-np.inf)
        a,b=np.unravel_index(np.argmax(gap),gap.shape)
        i=b;route=[i]
        while i!=a:
            i=int(prev[a,i]);
            if i<0:raise ArithmeticError("disconnected price graph")
            route.append(i)
        rows.append(dict(t=j,hard=[int(ii[a]),int(ii[b])],excess=float(gap[a,b]),initial_price=float(costs[a,b]),
                         terminal_chord=float(cc[a,b]),route=np.asarray(allp[route[::-1]]).tolist()))
    return rows,allp,errs
def main(c,out):
    start=time.perf_counter();source=archive("input-original.zip",c["original"])
    n=source("true-phase-0-refined-finite-mixed-complex.npz")
    Xfull=n["hardX"];Nfull=n["hardN"];fill=n["fill"];R=float(n["R"])
    di=[0,*[1+(l-1)*256+u for l in range(4,65,4) for u in range(0,256,2)],
          *[1+64*256+j*256+u for j in range(2) for u in range(0,256,2)]]
    X,N=Xfull[di],Nfull[di];A=X-R*N
    allphase=archive("input-shoulder.zip",c["shoulder"]);Btrees=[cKDTree(Xfull+R*Nfull)]
    for i in range(1,9):
        W=allphase(f"all-real-nonradial-shoulder-{i:02d}.npz")["W"][1:3,::4]
        nv=np.cross(W[:,:,1],W[:,:,2]);nv/=np.linalg.norm(nv,axis=2)[...,None]
        Btrees.append(cKDTree((W[:,:,0]+R*nv).reshape(-1,3)))
    mesh=archive("input-old-paths.zip",c["mesh"]);g=mesh("actual-hard-orbit-short-path-graph.npz")
    world=g["allp"];old=mesh("whole-projected-finite-wells-surface.npz")
    nearest=cKDTree(old["V"]).query(world)[1];nworld=old["N"][nearest]
    reports=mesh("summary.json")["paths"]["phases"];routes=[world[v["route"]] for v in reports[2:]]
    # Downsample the previous closed surface for the new evaluations, retaining every forbidden waypoint.
    orig_graph=compress(np.concatenate([*routes,world]),.21)
    params=new_components(A,X,N,fill,None,Btrees,world,nworld,routes,R,8.15)
    rows=[];best=None
    for (mode,amp,width),adds in params.items():
        if not len(adds):
            print("NO_ADMISSIBLE_NEW_RIDGE",mode,amp,flush=True);continue
        centers=np.vstack([A,fill,adds])
        D=far_diam(centers)+2*R
        rec,_=dual_envelope(centers,R,940,False)
        skin=PhysicalSkin(centers,R)
        tubes=[]
        for route in routes:
            q=skin.oracle(route[1:-1])
            # Sufficient depth away from the entire new level via the global quadratic inequality.
            v=np.linalg.norm(q[:,1:4],axis=1)+np.sqrt(2*q[:,5])/R
            lower=R*(np.sqrt(v*v+2*np.maximum(0,np.abs(q[:,0])-q[:,5]/(2*R))/R)-v)
            tubes.append(float(lower.max()))
        priced,allp,errs=price(skin,orig_graph,adds,Xfull)
        mx=max(p["excess"] for p in priced)
        record=dict(mode=mode,amplitude=amp,width=width,added=len(adds),D=D,mark_margin=2.452416319041-.3*D,
                    radius=rec["global_gradient_radius"],focal_margin=rec["global_gradient_radius"]-.1*D,
                    boundary_components=rec["finite_topology"]["regular_boundary_components"],
                    face_route_depth=tubes,worst_excess=mx,paths=priced)
        rows.append(record)
        score=mx+max(0,-record["focal_margin"])*4+max(0,-record["mark_margin"])*3
        if best is None or score<best[0]:
            best=(score,len(rows)-1)
            np.savez_compressed(out/"selected-corridor-altering-physical-cap.npz",centers=centers,extra=adds,fill=fill,
                                hardX=X,hardN=N,R=R,allp=allp,ep=errs)
        print("TRUE_NEW_CAP_PRICE",mode,amp,width,len(adds),D,record["radius"],min(tubes),mx,
              priced[-1]["initial_price"],priced[-1]["terminal_chord"],flush=True)
    result=dict(rows=rows,best=best,seconds=time.perf_counter()-start,
                scope="Physically changed candidate caps. The graph produces sampled path upper bounds. Passage of all such tests would not prove an isometry.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("ALTERED_ACTUAL_INITIAL_CAP_COMPLETE",best,result["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
