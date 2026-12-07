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
def actual_norms(diff,co):
    result=np.empty(len(co),np.int64)
    for z,((a,b,c),(_,x,y,w,e)) in enumerate(zip(diff,co)):
        a,b,c,x,y,w,e=map(int,(a,b,c,x,y,w,e));gg=a*a+b*b+c*c;nn=x*x+y*y+w*w
        if nn>e*e:
            dot=abs(a*x+b*y+c*w);u=max(0,nn*gg-dot*dot)
            cs=math.isqrt(u);cs+=cs*cs<u
            normal=max(0,(dot*math.isqrt(nn-e*e)-cs*e)//nn)
            gg-=normal*normal
        sz=math.isqrt(gg);result[z]=sz+(sz*sz<gg)
    return result
def level_prices(pot,tet,cones,h,pay,sp,E):
    v=pot[tet];grad=actual_norms(np.diff(v,axis=1),cones);glob=int(grad.max());mi=int(pot.min())-1
    count=400;wid=(int(pot.max())-mi+count+1)//count;ends=(v.min(axis=1)-mi)//wid;tail=(v.max(axis=1)-mi)//wid
    assert tail.max()<count
    bound=np.zeros(count,np.int64)
    for i in range(int((tail-ends).max())+1):
        k=ends+i;mark=k<=tail;np.maximum.at(bound,k[mark],grad[mark])
    scale=2**42;slo=[scale//int(a) for a in np.maximum(bound,max(1,(glob+3)//4))];cum=[0]
    for a in slo:cum.append(cum[-1]+a*wid*h)
    def value(raw):
        k=max(0,min(count-1,(raw-mi*h)//(wid*h)))
        return cum[k]+(raw-(mi+k*wid)*h)*slo[k]
    pl=np.array([value(int(a)-sp*int(e))//scale for a,e in zip(pay,E)],np.int64)
    ph=np.array([-((-value(int(a)+sp*int(e)))//scale) for a,e in zip(pay,E)],np.int64)
    return glob,pl,ph,bound
def main(cfg,out):
    import_verified_functions();tick=time.perf_counter()
    co=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    d=int(co["depth"]);h=16*Q//(1<<d);w=h/Q;cube0=co["cube_indices"];cone0=co["cone"].reshape(-1,6,5)
    inp={}
    for tm in ("3-5","31-50"):
        b=np.load(next(Path("combo").rglob("complete-residual-at-4096-"+tm+".npz")))
        p0=np.load(next(Path("sections").rglob("shared-section-Enneper-rim-"+tm+".npz")))
        s0={(int(a),int(b)):int(c) for a,b,c in zip(p0["i"],p0["j"],p0["lower"])}
        i,j=b["i"],b["j"];lo=np.maximum(b["cap_lower"],[s0.get((int(a),int(b)),0) for a,b in zip(i,j)])
        tar=b["target"];ok=lo<tar;inp[tm]=dict(i=i[ok],j=j[ok],lo=lo[ok],tar=tar[ok])
    labels=np.unique(np.concatenate([np.r_[v["i"],v["j"]] for v in inp.values()]));num=4096
    search=np.zeros(num,np.int64);search[labels]=np.arange(len(labels))
    for v in inp.values():v["a"]=search[v["i"]];v["b"]=search[v["j"]]
    X=[];E=[];keep_cube=np.any(cone0[:,:,0]!=0,axis=1);cells={tuple(c):i for i,c in enumerate(cube0)}
    for i in labels:
        x,e=integer_point(88,arb(128)*(2*int(i)+1)/num,False);X.append(x);E.append(e);shift=x+8*Q
        for cell in itertools.product(*[range((int(a)-e)//h,(int(a)+e)//h+1) for a in shift]):keep_cube[cells[cell]]=True
    cubes=cube0[keep_cube];cone=cone0[keep_cube].reshape(-1,5);X=np.array(X);E=np.array(E)
    xyz,tet,codes=make_shell(cubes,d);n=len(xyz);active=cone[:,0]!=0
    gn=np.linalg.norm(cone[:,1:4].astype(float),axis=1);nv=cone[:,1:4]/np.maximum(gn,1)[:,None];nv[gn==0]=[1,0,0]
    s=np.minimum(1.,cone[:,4]/np.maximum(gn,1));c=np.sqrt(np.maximum(0.,1-s*s))
    print("TRUE_REMAINING_BILATERAL_ENNEPER_LOADS",[(tm,len(v["i"])) for tm,v in inp.items()],n,flush=True)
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
    apply=lambda f:(f[lst]-f[fst]).reshape(-1,3)
    trans=lambda v:np.bincount(lst,weights=v.ravel(),minlength=n)-np.bincount(fst,weights=v.ravel(),minlength=n)
    warm=[];trace=[];history=[]
    for fname in sorted(Path("combo").rglob("certified-two-mesh-combination-*.npz")):
        z=np.load(fname);v=z["nodes"]
        if not warm:
            cv=(v[:,0]*stride+v[:,1])*stride+v[:,2];index=np.searchsorted(cv,codes)
            if not np.array_equal(v[index],xyz):raise ArithmeticError("wrong true material atlas")
        f=z["integer_potential"][index].astype(float)*w/int(z["edge_norm_ceil"])
        warm.append(f);trace.append(np.sum(f[rim]*weight,axis=1)/h)
    if not warm:raise ArithmeticError("no geometric warm fields")
    for batch in range(cfg["source_limit"]):
        tm="3-5" if np.any(inp["3-5"]["tar"]>inp["3-5"]["lo"]) else "31-50"
        row=inp[tm];gap=row["tar"]-row["lo"];un=gap>0
        if not un.any():break
        I,J=row["a"][un],row["b"][un];gg=gap[un]
        score=gg.astype(float)/Q
        def dx(x,a):return np.minimum((x-a)%num,(a-x)%num)
        for p0,q0 in history:
            close=np.minimum(np.maximum(dx(labels[I],p0),dx(labels[J],q0)),np.maximum(dx(labels[I],q0),dx(labels[J],p0)))
            score-=.003*np.maximum(0.,1-close/25)
        jj=int(np.argmax(score));p,q=int(I[jj]),int(J[jj])
        history.append((int(labels[p]),int(labels[q])))
        if batch%2:p,q=q,p;I,J=J,I
        weights=np.zeros(len(labels));weights[p]=-.82;weights[q]=.82
        cluster=(dx(labels[I],labels[p])<=30)&(dx(labels[J],labels[q])<=30)
        masses=gg[cluster].astype(float);masses/=(masses.sum())
        weights+=.18*(np.bincount(J[cluster],weights=masses,minlength=len(labels))-np.bincount(I[cluster],weights=masses,minlength=len(labels)))
        if abs(weights.sum())>1e-12:raise ArithmeticError("unbalanced physical load")
        loads=np.bincount(rim.ravel(),weights=(weight*weights[:,None]/h).ravel(),minlength=n)
        score=np.array([v@weights for v in trace]);wi=int(np.argmax(abs(score)))
        f=warm[wi].copy()*np.sign(score[wi]);f-=f[~keep][0];logs=[]
        z=apply(f);dual=np.zeros_like(z)
        for it in range(1,max(cfg["save_at"])+1):
            rhs=trans(z-dual)+loads;f[keep]=lu.solve(rhs[keep]);f[~keep]=0.
            vp=1.7*apply(f)-.7*z+dual;z=ball_project(vp,nv,s,c,w,active);dual=vp-z
            if it not in cfg["save_at"]:continue
            pot=np.rint(10**7*f).astype(np.int64);df=apply(pot)
            if abs(pot).max()>1500000000 or abs(df).max()>1000000000:raise ArithmeticError("integer range")
            sp=isup(int(np.sum(df*df,axis=1).max()));pay=np.sum(pot[rim]*weight,axis=1)
            norm,pl,ph,levels=level_prices(pot,tet[active],cone[active],h,pay,sp,E)
            if norm<=0:continue
            for ref in inp.values():
                a,b=ref["a"],ref["b"];initial=ref["lo"];raw=(abs(pay[a]-pay[b])-sp*(E[a]+E[b]))//norm
                ref["lo"]=np.maximum(initial,np.maximum(raw,np.maximum(pl[a]-ph[b],pl[b]-ph[a])))
            counts={t:int(np.sum(row["lo"]<row["tar"])) for t,row in inp.items()}
            fn=f"last-oblique-bilateral-field-{batch}-{it}.npz"
            np.savez_compressed(out/fn,nodes=xyz,integer_potential=pot,edge_norm_ceil=norm,global_spatial_norm_ceil=sp,
              level_bounds=levels,physical_rim_labels=labels,level_lo=pl,level_hi=ph,hard_source_target=[labels[p],labels[q]],h=h,Q=Q)
            for name,rec in inp.items():
                ix=rec["lo"]<rec["tar"]
                np.savez_compressed(out/f"complete-residual-at-4096-{name}.npz",i=rec["i"][ix],j=rec["j"][ix],target=rec["tar"][ix],cap_lower=rec["lo"][ix],Q=Q,n=num)
            print("TRUE_HARMONIC_BOUNDARY_LOAD_AT_THE_LAST_OBLIQUE_ENNEPER_CELLS",tm,labels[p],labels[q],it,json.dumps(counts),time.perf_counter()-tick,flush=True)
            if not counts[tm]:break
        warm.append(f.copy());trace.append((f[rim]*weight).sum(axis=1)/h)
    (out/"sources-and-true-material-labels.json").write_text(json.dumps(history))
if __name__=="__main__":
    out=Path("out");out.mkdir(exist_ok=True);main(json.loads(Path("input.json").read_text()),out)
