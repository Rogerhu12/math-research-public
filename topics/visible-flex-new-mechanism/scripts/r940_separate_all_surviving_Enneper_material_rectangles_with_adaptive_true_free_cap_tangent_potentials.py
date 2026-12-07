"""Adapt the archived certified tangent-potential algorithm to the entire true Enneper closing cap."""
import itertools,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
from prepare_oblique import integer_point,Q
from flint import arb
from fractions import Fraction
import ast
def import_verified_functions():
    tree=ast.parse(Path("tangent.certificate.py").read_text())
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("make_shell","tangent_certificate","ball_project","isup")]
    if len(funcs)!=4:raise ArithmeticError("wrong physical cone verifier")
    global PERMS
    PERMS=list(itertools.permutations(range(3)))
    exec(compile(ast.Module(funcs,[]),"actual-tetra-functions.py","exec"),globals())
def main(cfg,out):
    import_verified_functions()
    tick=time.perf_counter()
    co=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    data=np.load(next(Path("ledger").rglob("all-ordered-rim-rectangles-3-5.npz")))
    d=int(co["depth"]);h=16*Q//(1<<d);w=h/Q;cubes=co["cube_indices"];xyz,tet,codes=make_shell(cubes,d);n=len(xyz)
    cone=co["cone"];active=cone[:,0]!=0
    gn=np.linalg.norm(cone[:,1:4].astype(float),axis=1);nv=cone[:,1:4]/np.maximum(gn,1)[:,None];nv[gn==0]=[1,0,0]
    s=np.minimum(1,cone[:,4]/np.maximum(gn,1));c=np.sqrt(np.maximum(0,1-s*s))
    nang=int(data["angle_cells"]);S=int(data["scale"])
    endpoint=[integer_point(88,arb(128)*(2*i+1)/nang,False) for i in range(nang)]
    X=np.array([a for a,_ in endpoint]);E=np.array([b for _,b in endpoint])
    # Original ledger bounds, including the uniform arclength variation of both rim labels.
    # Every still-pending cell stores its center lower bound minus precisely this loss.
    loss=int(data["one_pair_extension"])
    lower=(data["cap_distance_lower_integer"]+loss)*Q//S
    upper=(data["chord_upper_integer"]*Q+S-1)//S
    offset=(loss*Q+S-1)//S;rhs_bound=upper+offset;non=data["proof_type"]==0
    ii,jj=np.triu_indices(nang,1);ii,jj=ii[non[ii,jj]],jj[non[ii,jj]];m=len(ii)
    def status():return int(np.sum(lower[ii,jj]>=rhs_bound[ii,jj]))
    stride=(1<<d)+1;shift=X+8*Q;i,rem=np.divmod(shift,h);order=np.argsort(-rem,axis=1,kind="stable")
    v=i.copy();rim=[]
    for j in range(4):
        tag=(v[:,0]*stride+v[:,1])*stride+v[:,2];idx=np.searchsorted(codes,tag)
        if np.any(idx>=n) or not np.array_equal(xyz[idx],v):raise ArithmeticError("missing rim interpolation node")
        rim.append(idx)
        if j<3:v[np.arange(len(X)),order[:,j]]+=1
    rim=np.column_stack(rim);ur=np.take_along_axis(rem,order,axis=1)
    weight=-np.diff(np.column_stack([np.full(len(X),h),ur,np.zeros(len(X),np.int64)]),axis=1)
    cubeSet=set(map(tuple,cubes))
    for p,e in zip(shift,E):
        if any(v not in cubeSet for v in itertools.product(*[range((int(z)-int(e))//h,(int(z)+int(e))//h+1) for z in p])):
            raise ArithmeticError("rim enclosures outside extension domain")
    fst,lst=tet[:,:-1].ravel(),tet[:,1:].ravel();make=lambda i,j,val:coo_matrix((val,(i,j)),shape=(n,n)).tocsr()
    adj=make(fst,lst,np.ones(len(fst)));adj=adj+adj.T
    nc,lab=connected_components(adj,directed=False);keep=np.ones(n,bool);keep[np.unique(lab,return_index=True)[1]]=False
    if nc!=1:raise ArithmeticError("unconnected saved volume")
    lu=splu((diags(np.asarray(adj.sum(axis=1)).ravel())-adj)[keep][:,keep].tocsc(),permc_spec="MMD_AT_PLUS_A")
    edgepairs=np.sort(np.vstack([tet[:,[j,k]] for j,k in itertools.combinations(range(4),2)]),axis=1)
    edges,inv=np.unique(edgepairs,return_inverse=True,axis=0);es=np.full(len(edges),8.0)
    np.minimum.at(es,inv.ravel(),np.tile(np.where(active,1.,8.),6))
    j,k=edges.T;gr=make(j,k,w*np.linalg.norm(xyz[j]-xyz[k],axis=1)*es);gr=gr+gr.T
    apply=lambda f:(f[lst]-f[fst]).reshape(-1,3)
    trans=lambda v:np.bincount(lst,weights=v.ravel(),minlength=n)-np.bincount(fst,weights=v.ravel(),minlength=n)
    logs=[];source_history=[];kept=0
    for batch in range(cfg["source_limit"]):
        deficit=rhs_bound-lower;candidate=np.where(non,deficit,-2**42)
        if np.max(candidate)<=0:break
        penalty=np.zeros(len(X))
        for z in source_history:
            delta=np.abs(np.arange(len(X))-z);delta=np.minimum(delta,len(X)-delta)
            penalty+=np.maximum(0.,1.-delta/21.)*Q
        point_score=np.max(candidate,axis=1)-penalty
        p=int(np.argmax(point_score));q=int(np.argmax(candidate[p]))
        source_history.append(p)
        weights=np.maximum(candidate[p]/Q,0.)**1.5
        weights/=weights.sum();weights*=.6;weights[q]+=.4;weights[p]-=1.
        load=np.bincount(rim.ravel(),weights=(weights[:,None]*weight/h).ravel(),minlength=n)
        a=rim[p,weight[p].argmax()];b=rim[q,weight[q].argmax()]
        g0,g1=dijkstra(gr,indices=[a,b],directed=False)
        f=.85*g0-.15*g1;f-=f[0];u=np.zeros((len(tet),3));z=apply(f);before=status();scores=[]
        for it in range(1,cfg["iterations"]+1):
            rhs=trans(z-u)+load;f[keep]=lu.solve(rhs[keep]);f[~keep]=0.
            vplus=1.7*apply(f)-.7*z+u
            z=ball_project(vplus,nv,s,c,w,active);u=vplus-z
            if it not in cfg["save_at"] and it!=cfg["iterations"]:continue
            pot=np.rint(f*10**7).astype(np.int64);df=apply(pot)
            if abs(pot).max()>1500000000 or abs(df).max()>1000000000:raise ArithmeticError("integer slope overflow")
            sp=isup(int(np.max(np.sum(df*df,axis=1))))
            norm=tangent_certificate(df[active],cone[active])
            if norm<=0:continue
            pay=np.sum(pot[rim]*weight,axis=1);est=(np.abs(pay[:,None]-pay[None,:])-sp*(E[:,None]+E[None,:]))//norm
            gain=int(np.sum((est[ii,jj]>=rhs_bound[ii,jj])&(lower[ii,jj]<rhs_bound[ii,jj])))
            np.maximum(lower,est,out=lower)
            np.savez_compressed(out/f"calibration-{batch}-{it}.npz",nodes=xyz,integer_potential=pot,scope="free",h=h,
                 Q=Q,depth=d,edge_norm_ceil=norm,global_spatial_norm_ceil=sp,rim_value_numerators=pay,rim_node_errors=E,
                 source=p,target=q,iterations=it)
            kept+=1;scores.append([it,gain,status(),int(lower[p,q])])
        log=dict(batch=batch,p=p,q=q,nonlocal_cells=m,cleared_before=before,cleared_after=status(),tests=scores,
                 chord_upper=upper[p,q]/Q,distance_lower=lower[p,q]/Q,seconds=time.perf_counter()-tick)
        print("ADAPTIVE_RIM_CALIBRATION",json.dumps(log),flush=True);logs.append(log)
    np.savez_compressed(out/"updated-complete-rim-pair-ledger.npz",free_distance_lower_lattice=lower,terminal_world_upper_lattice=upper,
        certified_continuum_margin=lower-rhs_bound,nonlocal_cell=non,Q=Q,nominal_x=X,position_errors=E)
    rec=dict(stages=logs,kept=kept,total_nonlocal=m,cleared=status(),unresolved=m-status(),seconds=time.perf_counter()-tick)
    (out/"summary.json").write_text(json.dumps(rec,indent=2));print("FINAL_ADAPTIVE_CALIBRATION",json.dumps({k:v for k,v in rec.items() if k!="stages"}),flush=True)
if __name__=="__main__":
    out=Path("out");out.mkdir(exist_ok=True)
    main(json.loads(Path("input.json").read_text()),out)
