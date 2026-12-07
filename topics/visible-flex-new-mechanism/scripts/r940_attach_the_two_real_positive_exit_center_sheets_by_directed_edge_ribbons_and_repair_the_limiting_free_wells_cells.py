"""Attach physical edge ribbons and adapt the actual initial center set at the limiting cells."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree, distance
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import close
from close import OUT, physical, regular_samples, picked_functions, price, diam
from routes import choose
import directed


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-13)


def center_field(r):
    a,nr,raw=directed.recover(".",32800,25300)
    low=np.load(next(Path("lowerbound").rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    X=np.r_[a[:,:3],low["X"]];N=np.r_[-a[:,3:6],low["N"]]
    dx=np.r_[a[:,12],low["position_error"]];dn=np.r_[a[:,13],low["normal_error"]]
    o=(r*N+500000)//1000000
    e=dx+(r*dn+999999)//1000000+2
    return X+o,X-o,e


def permissible(r,D,step):
    B,A,e=center_field(r)
    rng=np.random.default_rng(940)
    dirs=unit(rng.normal(size=(110,3)))
    shell=np.unique([np.argmax(A@axis) for axis in dirs])
    lim=D-2*r
    lo=np.max(A[shell]-lim-e[shell,None],axis=0)//step
    hi=np.min(A[shell]+lim+e[shell,None],axis=0)//step+1
    axes=[step*np.arange(i,j+1,dtype=np.int64) for i,j in zip(lo,hi)]
    v=np.stack(np.meshgrid(*axes,indexing="ij"),-1).reshape(-1,3)
    for i in shell:
        v=v[((v-A[i])**2).sum(axis=1)<=(lim+e[i])**2]
    # Only positive certification matters; candidate prefilters may discard valid points.
    v=v[cKDTree(B[::32]).query(v)[0]>=2*r+200]
    for C,threshold,far in [(B,2*r+400,False),(A,lim-400,True)]:
        tr,ids=directed.tree(C,e)
        ok,counts=price(v,C,e,tr,ids,threshold,far);v=v[ok>0]
        print("FULL_NEW_RIBBON_BUDGET_GRID",r,D,far,len(v),counts.tolist(),flush=True)
    return v/1e6


def orient_ports(X,N,r,z):
    center=X-r*N
    rim=center[-1];T=unit(rim-center[-2]);n=N[-1]
    dd,ii=cKDTree(rim).query(z,k=5)
    delta=(z[:,None,:]-rim[ii])/np.maximum(dd[:,:,None],1e-13)
    out=(T[ii]*delta).sum(2);side=(n[ii]*delta).sum(2)
    ans=[]
    for tilt in (0.,.65,1.6):
        align=(out-tilt*side)/(1+tilt**2)**.5
        ok=(dd>.025)&(dd<.22)&(align>.70)&(side<.36)
        cost=np.min(np.where(ok,dd*(1+.35*(1-align)),np.inf),axis=1)
        ans.append(cost)
    return ans


def route_paths(z,disks,r,h):
    port=[orient_ports(x,n,r,z) for x,n in disks]
    pairs=cKDTree(z).query_pairs(h*1.734,output_type="ndarray");i,j=pairs.T
    el=np.linalg.norm(z[i]-z[j],axis=1);nn=len(z)
    for case,(ia,ib,sign) in enumerate([(0,0,0),(1,1,0),(2,2,0),(0,2,1),(2,0,-1)]):
        a,b=port[0][ia],port[1][ib];u=np.flatnonzero(np.isfinite(a));v=np.flatnonzero(np.isfinite(b))
        if not len(u) or not len(v):
            print("RIM_PORT_UNAVAILABLE",case,len(u),len(v),flush=True);continue
        press=sign*z[:,0]/3;e=el*(1+press[i]+press[j])
        G=coo_matrix((np.r_[e,e,a[u],b[v]],(np.r_[i,j,np.full(len(u),nn),v],np.r_[j,i,u,np.full(len(v),nn+1)])),shape=(nn+2,)*2).tocsr()
        ds,prev=dijkstra(G,indices=nn,return_predecessors=True)
        if not np.isfinite(ds[-1]):continue
        path=[];cur=int(prev[-1])
        while cur!=nn:path.append(cur);cur=int(prev[cur])
        path=np.asarray(path[::-1])
        yield case,path


def run():
    OUT.mkdir(exist_ok=True);cfg=json.loads(Path("input.json").read_text())
    rmic=cfg["working_radius_microns"];Dmic=cfg["diameter_budget_microns"];r=rmic/1e6;dmax=(Dmic-2*rmic)/1e6
    close.subsimplices,close.circles=picked_functions("shared.py",("subsimplices","circles"))
    dual,=picked_functions("shared.py",("dual_envelope",))
    compress,=picked_functions("fill.py",("compress",))
    disks=physical()
    X,N,lab=regular_samples(disks,(4,3),(8,8));hard=X-r*N
    z=permissible(rmic,Dmic,40000)
    np.savez_compressed(OUT/"all-working-budget-centers.npz",fill=z,R=r,D=Dmic/1e6)
    allrows=[];best=-10.;chosen=None
    def evaluate(F,name,required,path,phase):
        nonlocal best,chosen
        F=np.unique(F,axis=0);sites=np.r_[hard,F];D=diam(sites)+2*r
        if D>Dmic/1e6+2e-7:return None,None
        rec,data=dual(sites,r,450168,retain=False)
        topo=rec["finite_topology"]
        score=rec["global_gradient_radius"]-D/10-.5*(abs(topo["regular_boundary_components"]-1)+topo["b1"])
        row=dict(phase=phase,name=name,samples=len(sites),fill=len(F),D=D,radius=rec["global_gradient_radius"],
                 topology=topo,score=score,worst=rec["top_cells"][:2])
        allrows.append(row)
        if score>best:
            best=score;chosen=(F.copy(),required.copy(),path.copy(),rec)
            print("EDGE_RIBBON_WINNER",row,flush=True)
            np.savez_compressed(OUT/"best-current-center-field.npz",fill=F,hard=hard,route=path,required=required,R=r)
        return rec,score
    # Baselines distinguish the back of each actual donor from the attachment zone.
    for part in (0,1):
        idx=lab[:,0]==part
        rec,_=dual(hard[idx],r,450168)
        print("UNATTACHED_SINGLE_DISK_BACK",part,rec["global_gradient_radius"],rec["top_cells"][:1],flush=True)
    near_h,jj=cKDTree(hard).query(z);inside=((z-hard[jj])*N[jj]).sum(1)<=0
    for case,path_ids in route_paths(z,disks,r,.04):
        route=z[path_ids];tree=cKDTree(route);near=tree.query(z)[0]
        if distance.pdist(route).max()>dmax:continue
        for width,back in [(0.,0.),(.09,0.),(.18,0.),(.30,0.),(.12,.13),(.20,.26),(.30,.35)]:
            mask=(near<width)|((near_h<back)&inside)
            free=compress(z[mask],.065)
            if len(free):
                free=choose(route,free,-near[cKDTree(z).query(free)[1]],dmax-.00005)
                if free is None:continue
            else:free=route
            evaluate(free,[case,width,back],route,route,"edge")
    if chosen is None:raise ArithmeticError("none of the directed rim ribbons fit this diameter")
    for step in range(8):
        orig,req,path,rec=chosen;start=best
        cloud=np.r_[hard,orig];nf=len(hard)
        core=cKDTree(req)
        # Add sites directly across limiting gaps, or retract unrequired free ends that approach the opposite sheet.
        last=set();active=[]
        for row in rec["top_cells"]:
            ids=tuple(row["ids"]);g=cloud[list(ids)];key=tuple(np.rint(g.mean(0)/.05))
            if key not in last:last.add(key);active.append((ids,g))
        additions=[]
        for ids,g in active[:4]:
            m=g.mean(0);dd,id0=cKDTree(z).query(m,k=min(140,len(z)));new=z[id0]
            if dd[0]<.31:additions.extend(new[dd<min(.32,dd[0]+.12)])
            for i in ids:
                if i<nf:continue
                c=cloud[i]
                if core.query(c)[0]<.065:continue
                for rad in (.10,.21,.32):
                    keep=(np.linalg.norm(orig-c,axis=1)>rad)|(core.query(orig)[0]<1e-8)
                    evaluate(orig[keep],["retract",step,int(i),rad],req,path,"repair")
        if len(additions):
            free=np.r_[orig,compress(np.array(additions),.04)]
            pick=choose(req,free,-cKDTree(path).query(free)[0],dmax-.00005)
            if pick is not None:evaluate(pick,["add",step],req,path,"repair")
        if best<=start+1e-7:break
    F,req,path,rec=chosen
    for n,(rs,us) in enumerate([((2,2),(4,4)),((2,2),(2,2))]):
        X,N,lab=regular_samples(disks,rs,us);sites=np.r_[X-r*N,F]
        rec,data=dual(sites,r,630017+n,retain=True);D=diam(sites)+2*r
        print("REFINED_TRUE_RIBBON",n,len(sites),rec["global_gradient_radius"],D,rec["finite_topology"],flush=True)
        np.savez_compressed(OUT/f"whole-disk-ribbon-{n}.npz",A=data["A"],unperturbed=sites,R=r,T=data["T"],
                    hardX=X,hardN=N,material_labels=lab,fill=F,route=path,
                    diameter=D,global_gradient_radius=rec["global_gradient_radius"])
    (OUT/"upper-lower-edge-ribbon-and-active-cell-records.json").write_text(json.dumps(allrows,indent=2))

if __name__=="__main__":run()
