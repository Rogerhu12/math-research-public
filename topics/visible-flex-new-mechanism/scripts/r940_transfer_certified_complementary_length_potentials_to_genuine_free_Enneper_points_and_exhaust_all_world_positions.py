"""Check genuine free material points against hard shell and tangent-ball exclusions in all of world space."""
import itertools,json,math,subprocess,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
ctx.prec=128
Q=6553600
def root(s,up=False):
    z=np.floor(np.sqrt(s)).astype(np.int64);z-=z*z>s;z+=(z+1)*(z+1)<=s
    if np.any(z*z>s) or np.any((z+1)*(z+1)<=s):raise ArithmeticError("square root")
    return z+(z*z<s) if up else z
def trace(X,e,z,h,box):
    stride=513;cell=(X+8*Q)//h;rem=(X+8*Q)%h;ind=np.argsort(-rem,axis=1,kind="stable");vertex=cell.copy();v=[]
    nodes=z["nodes"];codes=(nodes[:,0]*stride+nodes[:,1])*stride+nodes[:,2]
    ok=np.ones(len(X),bool)
    for j in range(4):
        tag=(vertex[:,0]*stride+vertex[:,1])*stride+vertex[:,2];ii=np.searchsorted(codes,tag)
        ii=np.minimum(ii,len(codes)-1);ok&=codes[ii]==tag;v.append(ii)
        if j<3:vertex[np.arange(len(X)),ind[:,j]]+=1
    ur=np.take_along_axis(rem,ind,axis=1);weight=-np.diff(np.column_stack([np.full(len(X),h),ur,np.zeros(len(X),np.int64)]),axis=1)
    for j in range(len(X)):
        a=X[j]+8*Q
        if not all(c in box for c in itertools.product(*[range((int(t)-int(e[j]))//h,(int(t)+int(e[j]))//h+1) for t in a])):ok[j]=False
    return np.column_stack(v),weight,ok
def bill(z,pay,e,h):
    pot=z["integer_potential"];sp=int(z["global_spatial_norm_ceil"]);bound=z["level_bounds"];M=int(z["edge_norm_ceil"])
    mi=int(pot.min())-1;cnt=len(bound);wid=(int(pot.max())-mi+cnt+1)//cnt;s=2**42
    slopes=[s//int(a) for a in np.maximum(bound,max(1,(M+3)//4))];cum=[0]
    for a in slopes:cum.append(cum[-1]+a*wid*h)
    def val(x):
        k=max(0,min(cnt-1,(x-mi*h)//(wid*h)));return cum[k]+(x-(mi+k*wid)*h)*slopes[k]
    left=np.array([val(int(v)-sp*int(err))//s for v,err in zip(pay,e)])
    right=np.array([-((-val(int(v)+sp*int(err)))//s) for v,err in zip(pay,e)])
    return left,right
def main():
    cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True);tick=time.perf_counter()
    d=np.load(next(Path("bank").rglob("all-directed-closed-Enneper-world-to-hard-distance-brackets.npz")))
    bank=np.load(next(Path("previous").rglob("actual-world-simultaneous-hard-Enneper-ball-positions.npz")))
    S=np.load(next(Path("centers").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    co=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    X=d["world_centers"][:int(d["closed_world_count"])];ee=d["world_error"][:len(X)];H=d["world_hard"];info=d["hard_registration"];times=d["phase_micro"]
    ix=int(np.flatnonzero(times==600000)[0]);prior=int(np.flatnonzero(bank["phase_micro"]==600000)[0]);rim=np.flatnonzero(info[:,0]==100);R=(int(d["diameter_lower"])-100)//10
    dt=cKDTree(S["hx"]/Q).query(X/Q,k=1)[1];delta=X-S["hx"][dt]
    # The exact site nearest metric for this classification is checked by the C++ kernel,
    # below for the selected points only. Here the tree chooses promising indexes.
    free=np.flatnonzero(root(np.sum(delta*delta,axis=1))-ee>Q//20+20);mr=bank["margin"][prior,:,4]
    order=free[np.argsort(mr[free])];seen=set();ids=[]
    for i in order:
        cell=tuple((X[i]//(Q//12)).tolist())
        if cell not in seen:
            seen.add(cell);ids.append(i)
        if len(ids)>=cfg["representatives"]:break
    ids=np.array(ids);cert=np.array([int(root(np.sum((S["hx"]-X[i])**2,axis=1)).min())-int(ee[i]) for i in ids])
    if not np.all(cert>Q//20+20):raise ArithmeticError("direct hard surface distance control")
    P=d["world_hard"][0,rim];h=16*Q//512;box=set(map(tuple,co["cube_indices"]))
    XX=np.vstack([X[ids],P]);E=np.r_[ee[ids],np.full(len(P),2,np.int64)];legs=root(np.sum((X[ids,None]-P[None])**2,axis=2))-ee[ids,None]-2
    for j,file in enumerate(sorted(Path("combo").rglob("certified-two-mesh-combination-*.npz"))):
        z=np.load(file)
        if not j:v,w,ok=trace(XX,E,z,h,box);first=z["nodes"].copy()
        elif not np.array_equal(first,z["nodes"]):raise ArithmeticError("incompatible independently certified volume material")
        pay=(z["integer_potential"][v]*w).sum(axis=1);pl,pr=bill(z,pay,E,h)
        gap=np.maximum(pl[:len(ids),None]-pr[None,len(ids):],pl[None,len(ids):]-pr[:len(ids),None])
        np.maximum(legs,np.where(ok[:len(ids),None]&ok[None,len(ids):],gap,0),out=legs)
    # Signed query enclosures in the selected original raw domains transfer to the fixed
    # normal graph with metric distortion <10*2^-100. Reserve lattice units at both ends.
    hardlower=np.zeros((len(rim),H.shape[1]),np.int64)
    for tm,ht in zip(times,H):
        if tm<=600000:hardlower=np.maximum(hardlower,root(np.sum((ht[rim,None]-ht[None])**2,axis=2))-4)
    q=arb(43)/40;arcloss=math.ceil(float((2*arb.pi()*q*(1+q*q)*Q/len(rim)).upper()))+2
    if not arb(arcloss)>2*arb.pi()*q*(1+q*q)*Q/len(rim):raise ArithmeticError("rim angular loss")
    up=d["source_distance_upper"][ids].astype(np.int64);lo=np.maximum(0,root(np.sum((X[ids,None]-H[0,None])**2,axis=2))-ee[ids,None]-2)
    fc=np.full_like(lo,100*Q)
    for m,p in enumerate(rim):
        np.maximum(lo,hardlower[m]-up[:,p,None],out=lo)
        np.minimum(fc,legs[:,m,None]+hardlower[m],out=fc)
    lo=np.maximum(lo,fc-arcloss)-2;lo=np.maximum(0,lo)
    if np.any(lo>up):raise ArithmeticError("a genuine initial registered zero has inverted distance bounds")
    U=up+(up*1000002+10**12-1)//10**12+2
    nk=int(max(lo.ravel())//128)+1;price=[];xi=(arb(999999)/1000001).sqrt()
    for label in range(nk):
        a=xi*(128*label)/(2*R);v=2*R*(arb(1) if a>arb.pi()/2 else a.sin())
        r=max(0,math.floor(float(v.lower()))-2)
        if r and not v>=r:raise ArithmeticError("rolling chord")
        price.append(r)
    low=np.array(price)[lo//128];t=arb(3)/5;C=[]
    for k in range(33):
        p=q*k/32
        for j in range(256 if k else 1):
            a=2*arb.pi()*j/256;z=a+t;h1=p*z.cos()-p**3*(3*z).cos()/3;h2=p*z.sin()+p**3*(3*z).sin()/3
            pos=[t.cos()*h1+t.sin()*h2,-t.sin()*h1+t.cos()*h2,p*p*(2*z).cos()]
            n=[-2*p*(z+t).cos()/(1+p*p),2*p*(z+t).sin()/(1+p*p),(1-p*p)/(1+p*p)]
            for sign in [-1,1]:
                exact=[Q*w+sign*R*y for w,y in zip(pos,n)];iv=[round(float(w)) for w in exact]
                if not sum((w-i)**2 for w,i in zip(exact,iv))<4:raise ArithmeticError("true moving normal center")
                C.append(iv)
    C=np.array(C,np.int64);Y=bank["Y"][prior,ids,1,:].astype(np.int64)
    with open("registered-outer-boxes.bin","wb") as f:
        for A in [np.array([H.shape[1],len(C),R,len(ids),cfg["nodes_per_point"]]),H[ix],C]:np.ascontiguousarray(A,dtype=np.int64).tofile(f)
        for j,i in enumerate(ids):np.r_[i,U[j],low[j],Y[j]].astype(np.int64).tofile(f)
    np.savez_compressed(out/"exact-data-of-the-registered-Enneper-exterior-box-search.npz",material_id=ids,H=H[ix],Ncenter=C,U=U,L=low,initial_lower=lo,initial_upper=up,R=R,Q=Q,
        true_world=X[ids],position_error=ee[ids],hard_exclusion=cert,complementary_rim_lower=legs)
    print("ENNEPER_EXHAUSTED_WORLD_INPUTS",len(ids),len(C),flush=True)
    subprocess.run(["./box-windows"],check=True)
    tab=np.atleast_2d(np.loadtxt(out/"three-dimensional-exact-positions-and-outcomes.txt",dtype=np.int64))
    if not np.array_equal(tab[:,0],ids):raise ArithmeticError("missing material search")
    stats=dict(registered=len(ids),strictly_empty=int(np.sum(tab[:,1]==0)),actual_primal=int(np.sum(tab[:,1]==1)),still_unresolved=int(np.sum(tab[:,1]==2)),
       visited=int(tab[:,2].sum()),empty_ids=tab[tab[:,1]==0,0].tolist(),seconds=time.perf_counter()-tick)
    (out/"registered-Enneper-free-material-feasibility.json").write_text(json.dumps(stats,indent=2));print("EXHAUSTED_REAL_ENNEPER_FREE_POINTS",json.dumps(stats),flush=True)
if __name__=="__main__":main()
