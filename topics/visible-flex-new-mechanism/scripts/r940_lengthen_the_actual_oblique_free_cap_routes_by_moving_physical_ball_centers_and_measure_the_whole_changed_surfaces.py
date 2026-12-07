"""Move actual cap material geometry along length-responsive free regions, then reprice the entire change."""
from pathlib import Path
import json
import itertools
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

import close,paths,smaller
from close import picked_functions,diam

def refine(Y,N):
    for _ in range(14):
        v=paths.query(Y);g=v[:,1:4];g2=(g*g).sum(1);step=v[:,0]/np.maximum(g2,.01)
        if abs(v[:,0]).max()<4e-10:break
        Y=Y-(np.clip(step,-.13,.13)[:,None])*g
    v=paths.query(Y)
    if max(abs(v[:,0]).max(),v[:,5].max())>4e-8:raise ArithmeticError("physical reprojection did not reach zero")
    return Y,v


def route(Y,U0,dmax,r):
    n=len(U0)
    pair=cKDTree(Y).query_pairs(min(.238,.94*r),output_type="ndarray");p,j=pair.T
    d=np.linalg.norm(Y[p]-Y[j],axis=1)+4e-8;costs=2*r*np.arcsin(d/(2*r))
    K=coo_matrix((np.r_[costs,costs],(np.r_[p,j],np.r_[j,p])),shape=(len(Y),)*2).tocsr()
    D,pre=dijkstra(K,directed=False,indices=np.arange(n),return_predecessors=True)
    U=D[:,:n];gap=dmax*.999999-U
    inds=np.triu_indices(n,1);i,j=[a[np.argmax(gap[inds])] for a in inds]
    w=[int(j)]
    while w[-1]!=i:
        h=pre[i,w[-1]]
        if h<0:raise ArithmeticError("separate components")
        w.append(int(h))
    return U,gap,float(gap[i,j]),w[::-1],(int(i),int(j))


def main():
    cfg=json.loads(Path("input.json").read_text());key=cfg["case"];out=Path("out");out.mkdir(exist_ok=True)
    data=np.load(next(Path("skin").rglob("complete-two-signs-independent-hard-refinement.npz")))
    store=np.load(next(Path("skin").rglob("actual-signed-physical-obstacle-stations.npz")))
    ref=np.load(next(Path("world").rglob("complete-world-zero-and-321-label-prices-*.npz")))
    load=np.load(next(Path("sensitivity").rglob("oblique-surface-length-correction-*.npz")))
    R=paths.R=float(data["R"]);q=float(data["q"]);rows=store["stations"];depth=float(data["axis_depth"]);bound=float(store["macro_lower"])/.3-2*R-.004
    A0=data["original_centers"];V0=A0[ConvexHull(A0).vertices];Y=ref["Y"];N=load["N"];dd=load["hard_dist"]
    assert np.array_equal(Y,load["Y"])
    xx,nn,_=smaller.hard(q,400,1280);B=cKDTree(xx+R*nn);cover=2.76*(q/800+q*np.pi/1280)+3e-7
    admit=smaller.safe(rows,depth,round(R*1e6),B,cover)
    close.subsimplices,=picked_functions("shared.py",("subsimplices",));close.circles=smaller.circles
    dual,=picked_functions("shared.py",("dual_envelope",));compress,=picked_functions("fill.py",("compress",))
    n=len(ref["U"]);active=load["smoothed_load"];x,y,z=Y.T
    # A smooth broad footprint covers the two connected oblique shortcut corridors,
    # including their flanks and the intervening symmetric planes.
    base=np.exp(-((abs(x)-.91)/.64)**4-((z+q*q+.16)/.62)**4-(y/1.04)**8)
    soft=np.clip((dd-.035)/.24,0,1);soft=soft*soft*(3-2*soft)
    broad=soft*base
    sensitivity=soft*np.clip(active/np.percentile(active[active>0],97.5),0,1)**.45
    rec=[];best=-np.inf;measure=[]
    for j,(kind,amp) in enumerate((("broad",.14),("broad",.25),("broad",.38),("broad",.52),
                                     ("load",.22),("load",.34),("load",.48),("combined",.34))):
        phi={"broad":broad,"load":sensitivity,"combined":np.maximum(.8*broad,sensitivity)}[kind]
        norm=phi>max(.06,.015/amp)
        new=[]
        for t in (.22,.44,.66,.84,1.):
            C=Y[norm]-(R-t*amp*phi[norm])[:,None]*N[norm]
            # Reflect the lower-side prescription into all four source quadrants.
            for sg in ((1,1),(-1,1),(1,-1),(-1,-1)):
                a=C.copy();a[:,:2]*=sg;new.append(a)
        F=admit(compress(np.vstack(new),.044))
        F=np.vstack([a[cdist(a,V0).max(1)<bound] for a in np.array_split(F,max(1,len(F)//250))])
        F=F[cKDTree(A0).query(F)[0]>.017]
        if not len(F):continue
        SITES=np.r_[A0,F];d0=diam(SITES)+2*R
        if d0>bound+2*R+2e-5:
            center=np.array([0.,0.,-q*q]);F=F[np.linalg.norm(F-center,axis=1)<bound/2-.001]
            SITES=np.r_[A0,F]
        rr,arr=dual(SITES,R,984311,retain=True);A=arr["A"];D=diam(A)+2*R
        rad=rr["global_gradient_radius"];top=rr["finite_topology"]
        np.savetxt("sites.txt",A,header=f"{len(A)} {R}",comments="",fmt="%.17g")
        seed=Y+(.5*amp*phi)[:,None]*N;seed[:n]=Y[:n]
        if rad<.05:continue
        W,v=refine(seed,N);U,gap,maximum,w,pair=route(W,ref["U"],ref["terminal_chord"],rad-.00008)
        count=int((gap[np.triu_indices(n,1)]>.008).sum())
        print("CHANGED_OBLIQUE_COMPLETE_GEOMETRY",key,kind,amp,len(F),D,rad,rad-D/10,
              maximum,count,pair,ref["tags"][list(pair)].tolist(),top,flush=True)
        test=dict(kind=kind,amplitude=amp,extra=len(F),diameter=D,radius=rad,worst_path_deficit=maximum,
                  violating_more_than=.008,count=count,topology=top,pair=list(pair),geometry_margin=rad-D/10)
        rec.append(test)
        measure.append((maximum,rad,D))
        score=-maximum-2*max(0,D/10-rad)-5*max(0,.3*D-float(store["macro_lower"]))
        if score>best:
            best=score
            np.savez_compressed(out/("best-whole-changed-oblique-"+key+".npz"),A=A,original_centers=SITES,hardX=data["hardX"],hardN=data["hardN"],
               labels=data["labels"],R=R,q=q,D=D,global_gradient_radius=rad,Y=W,oracle=v,U=U,terminal_chord=ref["terminal_chord"],
               phase=ref["phase"],tags=ref["tags"],F=ref["F"],witness=w,changed_center_sites=F,axis_depth=depth)
        (out/"ordered-physical-oblique-candidates.json").write_text(json.dumps(rec,indent=2))
    print("ALL_NEW_OBLIQUE_CAP_OUTCOMES",key,measure,flush=True)

if __name__=="__main__":main()
