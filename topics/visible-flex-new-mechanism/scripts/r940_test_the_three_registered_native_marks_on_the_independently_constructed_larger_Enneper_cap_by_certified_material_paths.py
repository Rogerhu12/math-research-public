"""Test two registered path budgets on the independently completed q=1.10 initial sphere."""
import ast, json, math, subprocess, time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree, ConvexHull
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from prepare_fine import makefine
ctx.prec=160
Q=6553600
def main():
    start=time.perf_counter(); out=Path("out");out.mkdir(exist_ok=True)
    old=ast.parse(Path("graph.py").read_text())
    api=[n for n in old.body if isinstance(n,ast.FunctionDef) and n.name in ("hi","root","point","center")]
    if len(api)!=4:raise ArithmeticError("unexpected original arithmetic interface")
    exec(compile(ast.Module(api,[]),"true-chord-functions","exec"),globals())
    source=np.load(next(Path("physical").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    world=np.load(next(Path("world").rglob("whole-physical-world-and-short-route-refinements.npz")))
    oldq=arb(43)/40; newq=arb(11)/10
    if len(source["A"])!=40019 or int(source["exact_barrier_stop"])!=32154:raise ArithmeticError("another geometry was supplied")
    with open("input-sites.txt","w") as f:
        f.write(f"{len(source['A'])} {len(source['hx'])} {Q} {Q//2} {int(source['e'])} {int(source['v'])} {int(source['eta'])} {int(source['threshold'])}\n")
        np.savetxt(f,source["A"],fmt="%d");np.savetxt(f,source["hx"],fmt="%d")
    makefine(Fraction(11,10),int(source["eta"]),352,1024)
    # The first two upper labels keep the old physical material radius. A separate
    # comparison places their angular labels on the actual outer circle of this cap.
    labels=[];H0=[];H1=[]
    for qq in [oldq,newq]:
        for p,angle in [(qq,arb.pi()/2),(qq,99*arb.pi()/64),(61*qq/100,23*arb.pi()/16)]:
            labels.append((p,angle));H0.append(center(point(p,angle,arb(0))[0]));H1.append(center(point(p,angle,arb(3)/5)[0]))
    H0=np.array(H0);H1=np.array(H1)
    Y=world["Y"]; N=world["oracle"][:,1:4].copy(); N/=np.linalg.norm(N,axis=1)[:,None]
    n=len(Y);P=np.vstack([Y,H0/Q]);ij=cKDTree(P).query_pairs(.24,output_type="ndarray");a,b=ij.T
    c=np.linalg.norm(P[a]-P[b],axis=1);c=.8896*np.arcsin(c/.8896)
    mat=coo_matrix((c,(a,b)),shape=(len(P),len(P))).tocsr();mat=mat+mat.T
    ds,pre=dijkstra(mat,indices=n+np.array([0,1,3,4]),return_predecessors=True)
    old_x=np.array([.5438154602050781,-.7114549255371094,-1.6650233459472656])
    def floating_margin(i):
        A,B,C=H1[i:i+3]/Q;u,v=ds[[0,1] if i==0 else [2,3],:n];T=np.linalg.norm((A+3*B)/4-C);var=(u*u+3*v*v)/4-3*np.dot(A-B,A-B)/16
        lower=np.minimum(np.linalg.norm(Y-H0[i+2]/Q,axis=1),1.4)
        return T+np.sqrt(np.maximum(var,0))- .88*np.sin(np.minimum(lower/.88,math.pi/2))
    cand=set(np.argsort(np.linalg.norm(Y-old_x,axis=1))[:100].tolist())
    for i in [0,3]:
        margin=floating_margin(i);z=np.flatnonzero(Y[:,2]<-1.215)
        cand.update(z[np.argsort(margin[z])[:230]].tolist())
    candidates=np.array(sorted(cand));used=set(cand)
    anchor={}
    for j in range(4):
        for i0 in candidates:
            i=int(i0);path=[i]
            while pre[j,i]>=0:
                i=int(pre[j,i]);path.append(i)
            if i!=n+[0,1,3,4][j]:raise ArithmeticError("disconnected initial physical proposal")
            used.update(k for k in path if k<n);anchor[(j,int(i0))]=path
    # Position controls for the fixed-reference diameter, independent of the path bank.
    hull=ConvexHull(Y).vertices;best=-1
    for j in range(0,len(hull),64):
        v=Y[hull[j:j+64],None]-Y[hull][None];v=np.sum(v*v,axis=2);ix=np.unravel_index(np.argmax(v),v.shape)
        if v[ix]>best:diam=(int(hull[j+ix[0]]),int(hull[ix[1]]));best=v[ix]
    used.update(diam);idx=np.array(sorted(used),dtype=int)
    with open("world-directions.txt","w") as f:
        f.write(f"{len(idx)}\n");np.savetxt(f,np.rint(Q*np.c_[Y[idx],N[idx]]).astype(np.int64),fmt="%d")
    Path("old-cubes.txt").write_text("0 8\n")
    subprocess.run(["./actual-fields","input-sites.txt","fine-reflected-hard.txt",str(int(source["exact_barrier_stop"])),
        "world-directions.txt","world-brackets.txt","old-cubes.txt","ignore.bin"],check=True)
    br=np.loadtxt("world-brackets.txt",dtype=np.int64,ndmin=2);valid=br[:,8]>0
    if len(br)!=len(idx):raise ArithmeticError("incomplete true zero table")
    # The signed root brackets and the exact native mark enclosures are the only
    # positions used from now on. The floating mesh merely proposed a set of chains.
    X={int(o):line[:3] for o,line in zip(idx[valid],br[valid])};err={int(o):int(max(line[6],line[7]))+2 for o,line in zip(idx[valid],br[valid])}
    for j,h in enumerate(H0):X[n+j]=h;err[n+j]=2
    def sub(i,j):return sum((int(X[i][k])-int(X[j][k]))**2 for k in range(3))
    dl=math.isqrt(sub(*diam))-sum(err[i] for i in diam)-4
    R=dl//10-4
    if not Q*38//100 < R < Q//2:raise ArithmeticError("true diameter/radius inconsistency")
    r0=arb(4448)/10000
    def norm_arc(i,j):
        d=math.isqrt(sub(i,j))+1+err[i]+err[j];x=arb(d)/(2*Q*r0)
        if not x<1:raise ArithmeticError("path outside chord window")
        return hi(2*Q*r0*x.asin())
    cache={};bestrows=[];records=[];upper={};missing=0
    for key,path in anchor.items():
        if not all(i in X for i in path):missing+=1;continue
        dist=0
        for i,j in zip(path,path[1:]):
            e=(min(i,j),max(i,j))
            if e not in cache:cache[e]=norm_arc(i,j)
            dist+=cache[e]
        upper[key]=dist
    def ceildiv(a,b):return (a+b-1)//b
    for j,i in enumerate(candidates):
        i=int(i)
        if i not in X:continue
        if int(X[i][2])+err[i]>=-math.ceil(1.21*Q)-1:continue
        for group,offset in [(0,0),(1,3)]:
            if (2*group,i) not in upper or (2*group+1,i) not in upper:continue
            u,v=upper[(2*group,i)],upper[(2*group+1,i)]
            low=math.isqrt(sub(i,n+offset+2))-err[i]-2
            arc=arb(low)*999998/(2*R*1000000)
            lo=2*R if arc>arb.pi()/2 else math.floor(float((2*R*arc.sin()).lower()))-1
            if arc<=arb.pi()/2 and not arb(lo)<2*R*arc.sin():raise ArithmeticError("lower Schur rounding")
            A,B,C=[[int(k) for k in a] for a in H1[offset:offset+3]]
            d2=sum((a-b)**2 for a,b in zip(A,B));u1=ceildiv(u*1000002,1000000)+4;v1=ceildiv(v*1000002,1000000)+4;l=lo-4
            # Several simple rational barycenters are each a rigorous 3-ball outer certificate.
            cert=None;bestval=-1e30
            for m in range(1,128):
                h=128;J=(h-m)*h*u1*u1+m*h*v1*v1-m*(h-m)*d2
                T=sum(((h-m)*a+m*b-h*c)**2 for a,b,c in zip(A,B,C));D=h*h*l*l-J-T
                margin=(l-(math.sqrt(max(0,J))+math.sqrt(T))/h)/Q
                if margin>bestval:bestval=margin;bestm=m
                if J<0 or (D>0 and D*D>4*T*J):cert=m
            row=dict(source=i,group=group,upper=[u/Q,v/Q],bare_lower=low/Q,
                 radius=R/Q,strict=cert is not None,working_mix=bestm,clearance=bestval,
                 coordinate=(X[i]/Q).tolist(),position_error=err[i]/Q)
            records.append(row)
    for g in [0,1]:
        yr=[r for r in records if r["group"]==g]
        if yr:
            r=max(yr,key=lambda x:x["clearance"]);bestrows.append(r)
            path0=anchor[2*g,r["source"]];path1=anchor[2*g+1,r["source"]]
            np.savez_compressed(out/f"two-certified-source-chains-group-{g}.npz",Q=Q,source_ids=idx,
                 all_brackets=br,hard0=H0,hard1=H1,path_to_A=path0,path_to_B=path1,diameter_ids=diam,
                 native_start=n,world_ids_in_true_order=idx)
    report=dict(q=1.10,old_native_radius=1.075,phase=.60,raw_vertex_count=n,
        directed_vertices=len(idx),unregistered=int((~valid).sum()),bad_route_count=missing,
        target_count=len(candidates),evaluated=len(records),diameter_lower=dl/Q,terminal_certified_radius=R/Q,
        true_initial_path_radius=.4448,strict_counts=[sum(r["strict"] for r in records if r["group"]==g) for g in [0,1]],
        best=bestrows,seconds=time.perf_counter()-start)
    (out/"new-initial-geometry-three-material-budget.json").write_text(json.dumps(report,indent=2))
    (out/"all-genuine-initial-candidate-points.json").write_text(json.dumps(records,separators=(",",":")))
    print("TRUE_Q110_OTHER_INITIAL_GEOMETRY_THREE_POINT_BUDGET",json.dumps(report),flush=True)
if __name__=="__main__":main()
