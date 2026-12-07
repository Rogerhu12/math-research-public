"""Independently remesh the two .14 physical bodies and relax distant material paths on their actual zeros."""
from pathlib import Path
import json
from fractions import Fraction as F
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

import paths,smaller,correct,allroutes,phase
from close import picked_functions,diam


def recover(key,original,ref,response,ob):
    q=float(original["q"]);R=float(original["R"]);A0=original["original_centers"]
    Y,N,dd=response["Y"],response["N"],response["hard_dist"];x,y,z=Y.T
    phi=np.exp(-((abs(x)-.91)/.64)**4-((z+q*q+.16)/.62)**4-(y/1.04)**8)
    s=np.clip((dd-.035)/.24,0,1);phi*=s*s*(3-2*s)
    chosen=phi>max(.06,.015/.14);raw=[]
    for t in (.22,.44,.66,.84,1.):
        C=Y[chosen]-(R-t*.14*phi[chosen])[:,None]*N[chosen]
        for sg in ((1,1),(-1,1),(1,-1),(-1,-1)):
            a=C.copy();a[:,:2]*=sg;raw.append(a)
    compress,=picked_functions("fill.py",("compress",))
    Xh,Nh,_=smaller.hard(q,400,1280);tree=cKDTree(Xh+R*Nh)
    allow=smaller.safe(ob["stations"],float(original["axis_depth"]),round(R*1e6),tree,2.76*(q/800+q*np.pi/1280)+3e-7)
    base=A0[ConvexHull(A0).vertices];B=float(ob["macro_lower"])/.3-2*R-.004
    extra=allow(compress(np.vstack(raw),.044))
    extra=np.vstack([a[cdist(a,base).max(1)<B] for a in np.array_split(extra,max(1,len(extra)//250))])
    extra=extra[cKDTree(A0).query(extra)[0]>.017]
    sites=np.r_[A0,extra]
    if diam(sites)+2*R>B+2*R+2e-5:raise ValueError("unexpected extra clipping branch")
    A=sites+np.random.default_rng(984311).uniform(-1.,1.,sites.shape)*3e-7
    D=diam(A)+2*R
    tol=.00000001
    target=(2695,4.283755327132603,.47597568990181394) if key=="small1075" else (2391,4.425177868148247,.47014400798504963)
    if len(extra)!=target[0] or abs(D-target[1])>tol:raise ArithmeticError(("wrong recovered body",key,len(extra),D))
    print("RESTORED_EXACT_OBLIQUE_BODY",q,len(A),len(extra),D,target[2],flush=True)
    return A,sites,D,target[2],extra


def legs(P,r):
    d=np.linalg.norm(np.diff(P,axis=1),axis=2)+4e-9
    if d.max()>1.8*r:raise ArithmeticError("long string leg")
    return (2*r*np.arcsin(d/(2*r))).sum(1)


def respace(P,n):
    out=np.empty((len(P),n,3))
    for i,p in enumerate(P):
        ds=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
        if ds[-1]==0:raise ArithmeticError("zero route length")
        u=np.linspace(0,ds[-1],n)
        out[i]=np.stack([np.interp(u,ds,p[:,j]) for j in range(3)],-1)
    return out


def main():
    cfg=json.loads(Path("input.json").read_text());key=cfg["case"];out=Path("out");out.mkdir(exist_ok=True)
    original=np.load(next(Path("skin").rglob("complete-two-signs-independent-hard-refinement.npz")))
    ob=np.load(next(Path("skin").rglob("actual-signed-physical-obstacle-stations.npz")))
    old=np.load(next(Path("world").rglob("complete-world-zero-and-321-label-prices-*.npz")))
    response=np.load(next(Path("sensitivity").rglob("oblique-surface-length-correction-*.npz")))
    q=float(original["q"]);R=paths.R=float(original["R"])
    A,sites,D,radius,extra=recover(key,original,old,response,ob)
    ri=radius-.00008
    np.savetxt("sites.txt",A,header=f"{len(A)} {R}",comments="",fmt="%.17g")
    np.savez_compressed(out/"complete-positive-geometry-sites.npz",A=A,original_centers=sites,R=R,q=q,D=D,
              global_gradient_radius=radius,hardX=original["hardX"],hardN=original["hardN"],labels=original["labels"],
              added=extra,axis_depth=original["axis_depth"])
    # This independent deck introduces 192 rim bearings, and six interior radii.
    tags=np.array([(0.,0.)]+[(p*q,2*np.pi*i/n) for p,n in ((.22,24),(.43,36),(.63,48),(.78,64),(.89,80),(.955,96),(1.,192)) for i in range(n)])
    X0=allroutes.field(tags[:,0],tags[:,1])[0][:,0];n=len(tags)
    Y,F0,v=paths.build_stations(A,X0,.043);F0=F0-n
    err=np.linalg.norm(Y[:n]-X0,axis=1)
    pp=cKDTree(Y).query_pairs(.225,output_type="ndarray");p,j=pp.T
    ds=np.linalg.norm(Y[p]-Y[j],axis=1)+4e-8;w=2*ri*np.arcsin(ds/(2*ri))
    K=coo_matrix((np.r_[w,w],(np.r_[p,j],np.r_[j,p])),shape=(len(Y),)*2).tocsr()
    U=np.empty((n,n));prev=np.empty((n,len(Y)),np.int32)
    for ix in np.array_split(np.arange(n),20):
        a,b=dijkstra(K,directed=False,indices=ix,return_predecessors=True);U[ix]=a[:,:n];prev[ix]=b
    if not np.isfinite(U).all():raise ArithmeticError("a hard station is disconnected in the independent full network")
    z=tags[:,0]*np.exp(1j*tags[:,1]);sel=np.triu_indices(n,1);fac=np.sqrt((1-1e-6)/(1+1e-6))
    snapshots={};pairs=set();rights={}
    for end in (.59,.60,.62,.65,.70):
        d,pa,near=phase.chord_envelopes(z,end);G=d*fac-U
        keep=(d[sel]>max(1.,2*ri+.1))&(abs((tags[sel[0],1]-tags[sel[1],1]+np.pi)%(2*np.pi)-np.pi)>.7)
        ids=np.flatnonzero(keep);order=ids[np.argsort(-G[sel][ids])[:30]]
        pairs.update([(int(sel[0][i]),int(sel[1][i])) for i in order])
        ml,_,_=phase.lower(F(str(q)),F(str(end)))
        snapshots[str(end)]=dict(macro_lower=ml/phase.S,macro_margin=ml/phase.S-.3*D,
            maximum=float(G[sel].max()),remote=float(G[sel][order[0]]),violations=int((G[sel]>.001).sum()))
        rights[end]=d
    # Directly test all original route directions, even when the independently remeshed optimum moves.
    for i,j in response["source_keys"]:
        uv=old["tags"][[i,j]];ids=[np.argmin((tags[:,0]-p)**2+np.angle(np.exp(1j*(tags[:,1]-u)))**2) for p,u in uv]
        if ids[0]!=ids[1]:pairs.add(tuple(sorted(map(int,ids))))
    pairs=sorted(pairs);polys=[]
    for i,j in pairs:
        walk=[j]
        while walk[-1]!=i:
            h=prev[i,walk[-1]]
            if h<0:raise ArithmeticError("missing route")
            walk.append(h)
        polys.append(Y[walk[::-1]])
    P=respace(polys,54);P,vp=correct.refine(P.reshape(-1,3),None);P=P.reshape(-1,54,3);original_legs=legs(P,ri);best=original_legs.copy();B=P.copy()
    for it in range(70):
        W=P.copy();W[:,1:-1]=.5*P[:,1:-1]+.25*(P[:,:-2]+P[:,2:])
        if it%4==0:W=respace(W,54)
        W[:,0]=P[:,0];W[:,-1]=P[:,-1]
        W,vw=correct.refine(W.reshape(-1,3),None);P=W.reshape(B.shape)
        if it%5==4:
            l=legs(P,ri);ok=l<best;B[ok]=P[ok];best[ok]=l[ok]
    I,J=np.array(pairs).T
    for end,dd in rights.items():
        g=fac*dd[I,J]-best;worst=int(g.argmax());records=snapshots[str(end)]
        records.update(relaxed_max=float(g[worst]),relaxed_violation_count=int((g>0).sum()),relaxed_pair=[int(I[worst]),int(J[worst])],
                    relaxed_far=float(dd[I[worst],J[worst]]),relaxed_length=float(best[worst]))
        print("INDEPENDENT_WHOLE_OBLIQUE_CAP_GATE",key,end,records,flush=True)
    (out/"independent-world-path-audit.json").write_text(json.dumps(dict(q=q,radius=radius,D=D,hard_projection_max=float(err.max()),checks=snapshots),indent=2))
    np.savez_compressed(out/"whole-physical-world-and-short-route-refinements.npz",Y=Y,F=F0+n,oracle=v,U=U,tags=tags,hardX=X0,
               relaxed_curves=B,relaxed_pairs=np.c_[I,J],relaxed_cost=best,D=D,q=q,R=R,global_gradient_radius=radius)
    try:allroutes.chart(Y[n:],F0,dict(q=q),key)
    except (ValueError,ArithmeticError) as e:print("FRESH_WHOLE_CHART_FAILURE",str(e),flush=True)
if __name__=="__main__":main()
