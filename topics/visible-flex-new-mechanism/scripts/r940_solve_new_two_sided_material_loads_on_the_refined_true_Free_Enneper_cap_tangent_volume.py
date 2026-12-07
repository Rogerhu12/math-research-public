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
    co=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    data=np.load(next(Path("fine").rglob("all-verified-rim-margins-3-5.npz")))
    d=int(co["depth"]);h=16*Q//(1<<d);w=h/Q;cube0=co["cube_indices"]
    cone0=co["cone"].reshape(-1,6,5);keep_cube=np.any(cone0[:,:,0]!=0,axis=1)
    # Include all fine cubes touched by a rounded true boundary station; coordinates
    # for a linear potential are needed along these tiny straight endpoint segments.
    cells={tuple(c):i for i,c in enumerate(cube0)}
    nang=len(data["rhs"]);X=[];E=[]
    for i in range(nang):
        v,e=integer_point(88,arb(128)*(2*i+1)/nang,False);X.append(v);E.append(e)
        shift=v+8*Q
        for cell in itertools.product(*[range((int(a)-e)//h,(int(a)+e)//h+1) for a in shift]):
            if cell not in cells:raise ArithmeticError("rim endpoint leaves previous full free-cap cover")
            keep_cube[cells[cell]]=True
    X=np.array(X);E=np.array(E);cubes=cube0[keep_cube];cone=cone0[keep_cube].reshape(-1,5)
    xyz,tet,codes=make_shell(cubes,d);n=len(xyz);active=cone[:,0]!=0
    print("REFINED_PHYSICAL_SOLVE_LAYOUT",len(cubes),len(tet),n,int(active.sum()),flush=True)
    gn=np.linalg.norm(cone[:,1:4].astype(float),axis=1);nv=cone[:,1:4]/np.maximum(gn,1)[:,None];nv[gn==0]=[1,0,0]
    s=np.minimum(1,cone[:,4]/np.maximum(gn,1));c=np.sqrt(np.maximum(0,1-s*s))
    lower=data["free_distance_lower_lattice"].copy()
    rhs_bound=data["rhs"];upper=rhs_bound.copy();non=data["pending"].copy()
    half_file=next(Path("half").rglob("half-plane-and-axial-3-5.npz"),None)
    if half_file is not None:non &= np.load(half_file)["proof_type"]==0
    non=non|non.T;ii,jj=np.where(np.triu(non,1));m=len(ii)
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
    if len(np.unique(lab[rim]))!=1:raise ArithmeticError("actual material endpoints not in one connected region")
    lu=splu((diags(np.asarray(adj.sum(axis=1)).ravel())-adj)[keep][:,keep].tocsc(),permc_spec="MMD_AT_PLUS_A")
    edgepairs=np.sort(np.vstack([tet[:,[j,k]] for j,k in itertools.combinations(range(4),2)]),axis=1)
    edges,inv=np.unique(edgepairs,return_inverse=True,axis=0);es=np.full(len(edges),8.0)
    np.minimum.at(es,inv.ravel(),np.tile(np.where(active,1.,8.),6))
    j,k=edges.T;gr=make(j,k,w*np.linalg.norm(xyz[j]-xyz[k],axis=1)*es);gr=gr+gr.T
    apply=lambda f:(f[lst]-f[fst]).reshape(-1,3)
    trans=lambda v:np.bincount(lst,weights=v.ravel(),minlength=n)-np.bincount(fst,weights=v.ravel(),minlength=n)
    logs=[];source_history=[];kept=0
    for batch in range(cfg["source_limit"]):
        deficit=(rhs_bound-lower)[ii,jj]
        miss=deficit>0
        if not np.any(miss):break
        I=ii[miss];J=jj[miss];gap=deficit[miss]
        # Do not repeatedly seed the same pair when a limited smooth family stalls.
        score=gap.astype(float)/Q
        for a,b in source_history:
            wrap=lambda v:np.minimum(abs(v),len(X)-abs(v))
            close=np.minimum(np.maximum(wrap(I-a),wrap(J-b)),np.maximum(wrap(I-b),wrap(J-a)))
            score-=.055*np.maximum(0.,1-close/15.)
        nmark=int(np.argmax(score));p=int(I[nmark]);q=int(J[nmark]);source_history.append((p,q))
        if batch%2:q,p=p,q;I,J=J,I
        if batch%3==0:
            weights=np.zeros(len(X));weights[q]=1.;weights[p]=-1.
        else:
            # Concentrate BOTH signs on the true residual cluster. This avoids
            # an artificial gauge or a source already cleared by a preceding field.
            delta=lambda lab,k: np.minimum((lab-k)%len(X),(k-lab)%len(X))
            chosen=(delta(I,p)<=10)&(delta(J,q)<=10)
            lam=np.maximum(1.,gap[chosen])**.5;lam/=lam.sum()
            weights=np.bincount(J[chosen],weights=lam,minlength=len(X))-np.bincount(I[chosen],weights=lam,minlength=len(X))
            weights*=.65;weights[p]-=.35;weights[q]+=.35
        if abs(weights.sum())>1.e-12 or not np.isfinite(weights).all():raise ArithmeticError("invalid signed boundary loads")
        load=np.bincount(rim.ravel(),weights=(weights[:,None]*weight/h).ravel(),minlength=n)
        a=rim[p,weight[p].argmax()];b=rim[q,weight[q].argmax()]
        g0,g1=dijkstra(gr,indices=[a,b],directed=False)
        clean=np.isfinite(g0)&np.isfinite(g1);f=np.zeros(len(xyz));f[clean]=.85*g0[clean]-.15*g1[clean];f-=f[np.where(clean)[0][0]];u=np.zeros((len(tet),3));z=apply(f);before=status();scores=[]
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
