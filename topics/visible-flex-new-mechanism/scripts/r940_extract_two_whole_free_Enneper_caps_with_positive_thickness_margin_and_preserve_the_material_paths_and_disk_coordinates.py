"""Retain actual world surface fields, shortest paths and a whole Cartesian free-cap chart."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import paths
import uv

OUT=Path("out")


def field(p,u):
    p,u=np.broadcast_arrays(p,u);c=np.cos(u);s=np.sin(u);z=np.zeros_like(p);w=1+p*p
    col=lambda x,y,z:np.stack((x,y,z),-1)
    C=np.cos(3*u);T=np.sin(3*u)
    P=col(p*c-p**3*C/3,p*s+p**3*T/3,p*p*np.cos(2*u))
    dp=col(c-p*p*C,s+p*p*T,2*p*np.cos(2*u));du=col(-p*s+p**3*T,p*c+p**3*C,-2*p*p*np.sin(2*u))
    pp=col(-2*p*C,2*p*T,2*np.cos(2*u));pu=col(-s+3*p*p*T,c+3*p*p*C,-4*p*np.sin(2*u))
    uu=col(-p*c+3*p**3*C,-p*s-3*p**3*T,-4*p*p*np.cos(2*u))
    W=np.stack((P,dp/w[...,None],du,pp/w[...,None]**2-(2*p/w**3)[...,None]*dp,
                pu/w[...,None],uu),-2)
    N=col(-2*p*c/w,2*p*s/w,(1-p*p)/w)
    return W,N


def native(X,q):
    # Work in the nondegenerate Cartesian coordinates of the Enneper parameter plane.
    h=np.linspace(-q-.18,q+.18,120);xx,yy=np.meshgrid(h,h,indexing="ij")
    grid=np.c_[xx.ravel(),yy.ravel()];grid=grid[np.linalg.norm(grid,axis=1)<q+.19]
    p,u=np.linalg.norm(grid,axis=1),np.arctan2(grid[:,1],grid[:,0])
    index=cKDTree(field(p,u)[0][:,0]);a,b=grid[index.query(X)[1]].T.copy()
    xyz=lambda x,y:np.c_[x-x**3/3+x*y*y,y+x*x*y-y**3/3,x*x-y*y]
    for _ in range(11):
        d=X-xyz(a,b);xa=np.c_[1-a*a+b*b,2*a*b,2*a];xb=np.c_[2*a*b,1+a*a-b*b,-2*b]
        w=(1+a*a+b*b)**2
        da=(xa*d).sum(1)/w;db=(xb*d).sum(1)/w
        a+=np.clip(da,-.09,.09);b+=np.clip(db,-.09,.09)
        scale=np.minimum(1.,(q+.20)/np.maximum(1e-10,np.hypot(a,b)));a*=scale;b*=scale
    return np.hypot(a,b),np.arctan2(b,a),np.linalg.norm(xyz(a,b)-X,axis=1)


def chart(Y,F,data,tag):
    q=float(data.get("q",1.15));p,u,d=native(Y,q)
    # The complete material rim is intersected in its own tubular neighborhood.
    # Any false far-away part of the Enneper continuation is excluded by the distance cutoff.
    lev=np.minimum(q-p,.055-d)
    V,T,_=uv.trim_closed_mesh(Y,F,lev);ring,_=uv.boundary_cycle(T,len(V))
    r,ang,gap=native(V[ring],q)
    if gap.max()>.025 or max(abs(r-q))>.015:raise ArithmeticError(("wrong rim component",gap.max(),max(abs(r-q))))
    out=uv.tutte_material_disk(V,T,ang)
    # Preserve the mesh as measured, plus an exact hard rim replacing its interpolated edge for fits.
    out["mesh_xyz"]=V;out["faces"]=T;out["ring_xyz"]=V[ring]
    out["ring_native_angle"]=ang
    W,N=field(np.full(len(ang),q),out["angles"]);out["ring_target_six"]=W;out["ring_outward_normal"]=N
    a=2*np.pi*np.arange(1024)/1024
    out["boundary_six"],out["boundary_normal"]=field(np.full(len(a),q),a)
    out["boundary_angle"]=a
    out["mesh_normal"]=paths.query(V)[:,1:4];out["mesh_normal"]/=np.linalg.norm(out["mesh_normal"],axis=1)[:,None]
    out["max_native_rim_displacement"]=np.linalg.norm(V[ring]-W[:,0],axis=1).max()
    np.savez_compressed(OUT/("whole-free-material-disk-"+tag+".npz"),**out)
    print("COMPLETE_CARTESIAN_DISK_MAP",len(T),len(ring),out["minimum_integer_area"],out["dyadic_bits"],out["angular_correction"],out["max_native_rim_displacement"],flush=True)


def evaluate(data,tag):
    q=float(data.get("q",1.15));R=paths.R=float(data["R"]);A=data["A"]
    rr=float(data["global_gradient_radius"])-.00008
    np.savetxt("sites.txt",A,header=f"{len(A)} {R}",comments="",fmt="%.17g")
    tags=np.vstack((np.zeros((1,2)),np.concatenate([np.c_[np.full(64,p*q),2*np.pi*np.arange(64)/64] for p in (.35,.60,.80,.90,1.)])))
    X0=field(tags[:,0],tags[:,1])[0][:,0]
    Y,F,v=paths.build_stations(A,X0,.066)
    n=len(X0);F=F-n
    # The PL mesh is just a scaffold. The cost of every edge uses the individual
    # projected physical points and the measured reach of the complete zero set.
    pair=cKDTree(Y).query_pairs(min(.235,.94*rr),output_type="ndarray");p,j=pair.T
    d=np.linalg.norm(Y[p]-Y[j],axis=1)+4e-8
    costs=2*rr*np.arcsin(d/(2*rr))
    graph=coo_matrix((np.r_[costs,costs],(np.r_[p,j],np.r_[j,p])),shape=(len(Y),len(Y))).tocsr()
    dists,prev=dijkstra(graph,directed=False,indices=np.arange(n),return_predecessors=True)
    U=dists[:,:n];err=np.linalg.norm(Y[:n]-X0,axis=1)
    dmax=np.zeros_like(U);phase=np.zeros_like(U)
    for t in np.linspace(0,.70,57):
        X=field(tags[:,0],tags[:,1]+t)[0][:,0];D=np.linalg.norm(X[:,None]-X[None],axis=-1)
        phase[D>dmax]=t;dmax=np.maximum(dmax,D)
    gap=dmax*np.sqrt((1-1e-6)/(1+1e-6))-U
    iu,ju=np.triu_indices(n,1)
    rows=[];pathsaved={}
    for label,flt in [("all",np.ones_like(gap,bool)),("bare",dmax>2.0),("rim",np.isclose(tags[:,0,None],q)&np.isclose(tags[None,:,0],q))]:
        i,j=iu[np.argmax(np.where(flt[iu,ju],gap[iu,ju],-np.inf))],ju[np.argmax(np.where(flt[iu,ju],gap[iu,ju],-np.inf))]
        order=[int(j)]
        while order[-1]!=i:
            b=prev[i,order[-1]]
            if b<0:raise ArithmeticError("disconnected material graph")
            order.append(int(b))
        order=order[::-1];pathsaved[label]=np.array(order)
        row=dict(pair=[int(i),int(j)],labels=tags[[i,j]].tolist(),phase=phase[i,j],terminal_chord=dmax[i,j],
                 initial_route=U[i,j],surplus=gap[i,j],stations=len(order))
        print("TRUE_FREE_CAP_PATH",tag,label,row,flush=True);rows.append(row)
    rim=n-64
    print("BOTH_WEAK_AXES",tag,[(U[rim+i,rim+i+32],dmax[rim+i,rim+i+32],gap[rim+i,rim+i+32]) for i in (0,16)],flush=True)
    np.savez_compressed(OUT/("complete-world-zero-and-321-label-prices-"+tag+".npz"),Y=Y,F=F+n,oracle=v,tags=tags,
            X0=X0,U=U,terminal_chord=dmax,phase=phase,q=q,global_gradient_radius=rr,work_R=R,**pathsaved)
    (OUT/("path-results-"+tag+".json")).write_text(json.dumps(dict(maximum_projection=float(err.max()),minimum_radius=rr,rows=rows),indent=2))
    # Preserve the coarse chart also if an angular pair obstructs holding this entire
    # finite reference metric fixed. It can still initialize a changed physical cap.
    if rows[0]["surplus"]<.10 or json.loads(Path("input.json").read_text()).get("coarse_reference_chart",False):
        try:chart(Y[n:],F,data,tag)
        except (ValueError,ArithmeticError) as e:print("WHOLE_FREE_CHART_CHECK",str(e),flush=True)


def main():
    OUT.mkdir(exist_ok=True);cfg=json.loads(Path("input.json").read_text());key=cfg["case"]
    z=np.load(next(Path("skin").rglob(cfg["members"][key])))
    evaluate(z,key)

if __name__=="__main__":main()
