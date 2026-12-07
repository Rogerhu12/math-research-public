"""Replace both tangent radii of the lengthened cap. Reconstruct the new sites, skin and path charges."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull,Delaunay,cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from r940_measure_the_complete_zero_set_variance_of_the_wells_envelope_of_actual_nonreal_donor_tangent_balls import far_diam,subsimplices,circles
from r940_extract_the_entire_finite_nonradial_wells_surface_and_price_its_actual_marked_orbit_paths import PhysicalSkin
from r940_change_the_true_initial_cap_in_the_seven_forbidden_world_corridors_and_measure_the_new_metric_costs import archive,price,surface_points
from r940_complete_the_nonradial_twisted_shoulder_by_admissible_hull_layers_and_refine_the_same_free_centers_through_nine_material_phases import compress
from r940_saturate_the_new_long_initial_cap_inside_its_actual_diameter_with_admissible_sites_near_every_limiting_mixed_cell import push_away

def asymmetric_decomposition(A,R,outer_radius,seed=940,retain=False):
    c=R/(R+outer_radius)
    # The explicitly stored small displacements make the finite Delaunay input generic.
    # The signed-ball and diameter checks on unperturbed input are reported separately.
    rng=np.random.default_rng(seed)
    X=A+rng.uniform(-1.,1.,A.shape)*3e-7
    dt=Delaunay(X,qhull_options="Qbb Qc Qz Q12")
    T=np.sort(dt.simplices,axis=1)
    tris,map_tet=subsimplices(T);edges,map_tri=subsimplices(tris)
    simplices={1:edges,2:tris,3:T};maps={2:map_tri,3:map_tet};pts={}
    tree=cKDTree(X)
    for dim,ii in simplices.items():
        centers,rho,inside=circles(X,ii)
        pts[dim]=dict(c=centers,rho=rho,inside=inside)
    pts[1]["M"]=pts[1]["rho"]
    for dim in (2,3):
        d=pts[dim]
        d["M"]=np.where(d["inside"],d["rho"],pts[dim-1]["M"][maps[dim]].max(axis=1))
    d=pts[3];d["lo"]=d["rho"].copy();d["hi"]=d["rho"].copy()
    # An unbounded Voronoi face is detected by incidence to one hull triangle.
    hulltri=(np.bincount(map_tet.ravel(),minlength=len(tris))==1)
    for dim in (2,1):
        d=pts[dim];m=maps[dim+1];higher=pts[dim+1]
        lo=np.full(len(d["rho"]),np.inf);hi=np.full(len(lo),-np.inf)
        np.minimum.at(lo,m.ravel(),np.repeat(higher["lo"],m.shape[1]))
        np.maximum.at(hi,m.ravel(),np.repeat(higher["hi"],m.shape[1]))
        # If the affine circumcenter belongs to the dual it minimizes the empty radius.
        near=tree.query(d["c"])[0]**2
        gab=near>=d["rho"]-1e-10*np.maximum(1,d["rho"])
        d["lo"]=np.where(gab,d["rho"],lo);d["hi"]=hi
        if dim==2:d["hi"][hulltri]=np.inf
    # Skin-body homotopy: use the unshrunk alpha complex of radius sqrt(2)R.
    threshold=R**2/c
    include={i:pts[i]["lo"]<=threshold for i in (1,2,3)}
    ee=edges[include[1]]
    b0=connected_components(coo_matrix((np.ones(len(ee)),(ee[:,0],ee[:,1])),shape=(len(X),len(X))),directed=False,return_labels=False)
    out_t=~include[3];rank=np.full(len(T),-1,dtype=int);rank[out_t]=np.arange(out_t.sum())
    beyond=int(out_t.sum())
    outside_ids=np.flatnonzero(out_t)
    first=np.full(len(tris),beyond,dtype=int);second=np.full(len(tris),beyond,dtype=int)
    flat=map_tet[out_t].ravel();owners=np.repeat(rank[outside_ids],4)
    order=np.argsort(flat,kind="stable");flat=flat[order];owners=owners[order]
    starts=np.r_[True,flat[1:]!=flat[:-1]]
    if len(flat):
        first[flat[starts]]=owners[starts];second[flat[~starts]]=owners[~starts]
    free=~include[2]
    cg=coo_matrix((np.ones(free.sum()),(first[free],second[free])),shape=(beyond+1,beyond+1))
    holes=int(connected_components(cg,directed=False,return_labels=False)-1)
    euler=int(len(X)-include[1].sum()+include[2].sum()-include[3].sum())
    topo=dict(alpha_counts=[len(X),*[int(include[i].sum()) for i in (1,2,3)]],b0=int(b0),b2=holes,
              b1=int(b0)+holes-euler,regular_boundary_components=int(b0)+holes)
    maxima=[];critical=[]
    for dim,(ii,d) in enumerate(zip(simplices.values(),pts.values()),start=1):
        vmax=np.minimum(d["M"],(R**2-c*c*d["lo"])/(c*(1-c)))
        vmin=np.maximum(0,(R**2-c*c*d["hi"])/(c*(1-c)))
        hit=vmax>=vmin-1e-12
        if not np.any(hit):continue
        ids=np.flatnonzero(hit)
        order=ids[np.argsort(-vmax[ids])[:12]]
        maxima.append(float(vmax[order[0]]))
        for idx in order:
            critical.append(dict(dim=dim,ids=ii[idx].tolist(),variance=float(vmax[idx]),
                                 alpha_min=float(d["lo"][idx]),mec2=float(d["M"][idx]),
                                 circumradius2=float(d["rho"][idx])))
    vv=max([0.]+maxima)
    r0=min(1.,outer_radius/R)*np.sqrt(max(0.,R*R-c*vv))
    finite=dict(vertices=len(X),edges=len(edges),triangles=len(tris),tetrahedra=len(T),
                all_dim_max=maxima,maximum_active_variance=vv,global_gradient_radius=float(r0),
                top_cells=sorted(critical,key=lambda v:-v["variance"])[:16],
                max_input_displacement=float(np.linalg.norm(X-A,axis=1).max()),finite_topology=topo)
    data=dict(A=X,T=T,tri=tris,edges=edges) if retain else {}
    return finite,data

def independent_high_paths(skin,graphworld,adds,Xfull):
    # Actual new zero points on the old cloud and near the newly added exposed spherical pieces.
    ang=np.arange(20)*np.pi*(3-np.sqrt(5));z=1-2*(np.arange(20)+.5)/20
    unit=np.column_stack([np.sqrt(1-z*z)*np.cos(ang),np.sqrt(1-z*z)*np.sin(ang),z])
    starts=graphworld
    if len(adds):
        new=compress((adds[:,None]+skin.R*unit).reshape(-1,3),.20)
        starts=np.vstack([starts,new])
    cloud,e=surface_points(skin,starts)
    _,pick=np.unique(np.floor(cloud/.10).astype(int),axis=0,return_index=True)
    cloud=cloud[pick];e=e[pick]
    space=np.array([(l,u) for l in range(4,65,4) for u in range(0,256,2)])
    ii=1+(space[:,0]-1)*256+space[:,1];points=Xfull[ii]
    # Xfull comes from finer immutable hard geometry; find actual points of this candidate near it.
    p0,err=surface_points(skin,points)
    if len(p0)!=len(points):raise ArithmeticError("some sampled source has no nearby candidate zero")
    allp=np.vstack([p0,cloud]);errs=np.r_[err,e];tree=cKDTree(allp)
    pairs=tree.query_pairs(.48,output_type="ndarray");d,ids=tree.query(allp,k=min(128,len(allp)))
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

class UnequalPhysicalSkin(PhysicalSkin):
    def __init__(self,A,R,Ro):
        self.A=A
        self.R=R
        self.Ro=Ro
        c=R/(R+Ro)
        if not 0<c<=.5:raise ValueError("inherited projection error assumes c <= .5")
        self.sites=Path("wells-unequal-tangent-sites.txt")
        np.savetxt(self.sites,A,fmt="%.17g",header=f"{len(A)} {R:.17g} {c:.17g}",comments="")

def normal(w):
    n=np.cross(w[...,1,:],w[...,2,:])
    return n/np.linalg.norm(n,axis=-1,keepdims=True)

def exterior_transport(A,N,R,Ro,B,tol,old):
    # Translation is only applied to the free centers. Registered donor centers are exact.
    free=push_away(old.copy(),B,(R+Ro)/2,tol)
    keep=B.query(free)[0]>=R+Ro+tol-2.e-6
    return np.vstack([A-R*N,free[keep]]),int(np.count_nonzero(~keep))

def main(c,out):
    started=time.perf_counter()
    saved=archive("input-long.zip",c["long"])("best-admissibly-filled-long-cap.npz")
    full=archive("input-native-finite.zip",c["base"])
    a0=full("true-phase-0-refined-finite-mixed-complex.npz")
    a8=full("true-phase-8-refined-finite-mixed-complex.npz")
    xf,nf=a0["hardX"],a0["hardN"]
    x,n=saved["hardX"],saved["hardN"]
    oldfree=saved["centers"][len(x):]
    orig=saved["full_graph_points"]
    rd=archive("input-shoulder.zip",c["shoulder"])
    sx=[xf];sn=[nf]
    for j in range(1,9):
        w=rd(f"all-real-nonradial-shoulder-{j:02d}.npz")["W"][1:3,::4]
        sx.append(w[...,0,:].reshape(-1,3));sn.append(normal(w).reshape(-1,3))
    bx,bn=np.vstack(sx),np.vstack(sn)
    rows=[];candidates=[]
    def score(row):
        if row["hard_margin"] < -2e-6 or row["free_margin"] < 0:
            return -1.+min(row["hard_margin"],row["free_margin"])
        return min(row["thickness_margin"],row["mark_margin"])
    def evaluate(p,xh,nh,R,Ro,label,phase,need_graph=False):
        rec,blocks=asymmetric_decomposition(p,R,Ro,retain=phase==0)
        D=far_diam(p)+2*R
        B=cKDTree(xh+Ro*nh)
        hard=float(B.query(xh-R*nh)[0].min()-R-Ro)
        fit=float(all_ext.query(p[len(xh):])[0].min()-R-Ro)
        actual=rec["global_gradient_radius"]
        row=dict(input=label,phase=phase,Ri=R,Ro=Ro,shrink=R/(R+Ro),sites=len(p),D=D,
                 finite_whole_radius=actual,thickness_margin=actual-D/10,
                 mark_margin=2.452416319041-.3*D,hard_margin=hard,free_margin=fit,
                 active_variance=rec["maximum_active_variance"],topology=rec["finite_topology"],
                 responsibility=rec["top_cells"],jitter=rec["max_input_displacement"])
        if need_graph:
            skin=UnequalPhysicalSkin(p,R,Ro)
            paths,world,errs=price(skin,compress(orig,.16),compress(p[len(xh):],.38),xf)
            row.update(paths=paths,maximum_path_excess=max(m["excess"] for m in paths))
            np.savez_compressed(out/f"unequal-radius-long-cap-{label}-{phase}.npz",centers=p,
                                  R_inside=R,R_outside=Ro,hardX=xh,hardN=nh,graphXYZ=world,graph_error=errs)
        rows.append(row)
        print("UNEQUAL_TANGENT_SKIN",label,phase,len(p),D,actual,row["thickness_margin"],row["mark_margin"],hard,fit,row.get("maximum_path_excess"),flush=True)
        return row,blocks
    for j,rr in enumerate(c["radii"]):
        R,Ro=map(float,rr)
        all_ext=cKDTree(bx+Ro*bn)
        p,removed=exterior_transport(x,n,R,Ro,all_ext,c["clearance"],oldfree)
        label=f"rad-{j:02d}"
        row,block=evaluate(p,x,n,R,Ro,label,0)
        row["removed_free"]=removed
        candidates.append((score(row),label,R,Ro,p))
    kept=sorted(candidates,key=lambda t:-t[0])[:3]
    for _,label,R,Ro,p in kept:
        all_ext=cKDTree(bx+Ro*bn)
        for phase,z in [(0,a0),(8,a8)]:
            xh,nh=z["hardX"],z["hardN"]
            af=np.vstack([xh-R*nh,p[len(x):]])
            row,blocks=evaluate(af,xh,nh,R,Ro,label,phase,need_graph=phase==0)
            if phase==8:
                np.savez_compressed(out/f"unequal-radius-long-cap-{label}-{phase}.npz",centers=af,
                                    R_inside=R,R_outside=Ro,hardX=xh,hardN=nh)
    valid=[z for z in rows if "maximum_path_excess" in z and z["mark_margin"]>=0 and z["hard_margin"]>=-2e-6]
    if valid:
        best=max(valid,key=lambda z:z["thickness_margin"]-max(0.,z["maximum_path_excess"]))
        if best["thickness_margin"]>=-.012:
            archive_file=out/f"unequal-radius-long-cap-{best['input']}-0.npz"
            with np.load(archive_file) as bb:
                aa=bb["centers"];xh=bb["hardX"];original_points=bb["graphXYZ"]
            Ri,Ro=best["Ri"],best["Ro"]
            skin=UnequalPhysicalSkin(aa,Ri,Ro)
            uu=np.arange(12)*2*np.pi/12
            height=np.linspace(-.9,.9,8)
            dz,phi=np.meshgrid(height,uu,indexing="ij")
            vec=np.stack([np.sqrt(1-dz**2)*np.cos(phi),np.sqrt(1-dz**2)*np.sin(phi),dz],axis=-1)
            extra=compress(aa[len(xh):],.49)
            initial=compress((extra[:,None]+Ri*vec.reshape(1,-1,3)).reshape(-1,3),.13)
            ww=np.vstack([original_points,initial])
            paths,cloud,err=independent_high_paths(skin,ww,np.empty((0,3)),xf)
            best["independent_2048_maximum"]=max(a["excess"] for a in paths)
            best["independent_2048_routes"]=paths
            np.savez_compressed(out/"independent-higher-long-cap-world-graph.npz",world=cloud,error=err)
            print("UNEQUAL_HIGH_2048",best["input"],len(cloud),best["independent_2048_maximum"],flush=True)
    result=dict(rows=rows,seconds=time.perf_counter()-started,
                scope="Finite Delaunay evaluations on the listed actual new asymmetric bodies. Registration in the continuum, all-time reach and a common metric require further work.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("UNEQUAL_TANGENT_RESULT",result["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))