"""All-angle hard half-turn pairs on a closed rounded toroidal sector.

The graph gives actual paths on the unmollified offset.  Only the selected
path is subsequently enclosed by ball arithmetic and transferred to the
smooth level.  A graph distance is never used as a distance lower bound.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra


def params(T, pi):
    dec = (lambda v: T(v)) if T is arb else float
    sine = dec(".444")
    b = dec("1.006")
    c = b / sine
    radius = dec(".950")
    offset = dec(".4725")
    angle = sine.asin() if T is arb else np.arcsin(sine)
    return pi, dec("1.003"), c, c + b, radius, offset, angle


def trig(name, value, exact=False):
    return getattr(value, name)() if exact else getattr(np, name)(value)


def segment(pr, ta, tb, pa, pb, sector, splits, exact):
    """Upper Darboux rectangle sum for length; p in [0,1] within one patch."""
    pi, _, _, B, R, rho, alpha = pr
    dt, dp = (tb-ta)/splits, (pb-pa)/splits
    total = 0
    for k in range(splits):
        t, p = ta + (k+.5)*dt, pa + (k+.5)*dp
        if sector in (0, 2):
            m = R + (rho if sector == 0 else -rho)
            st = trig("sin", t, exact) + abs(dt)/2
            aw = arb.min(st, arb(1)) if exact else np.minimum(st, 1)
            n = 2*alpha*(B + m*aw)
        else:
            beta = pi*(p if sector == 1 else 1-p)
            co = trig("cos", beta, exact) + pi*abs(dp)/2
            m = R + rho*(arb.min(co, arb(1)) if exact else np.minimum(co, 1))
            n = pi*rho
        value = (m*dt)**2 + (n*dp)**2
        total += value.sqrt() if exact else np.sqrt(value)
    return total


def boundaries(pr, mark, p, outer, exact=False):
    pi, a, c, B, _, _, alpha = pr
    phi = alpha*(2*p-1) * (1 if outer else -1)
    x = c + a*trig("cos", mark, exact) - B*trig("cos", phi, exact)
    y = a*trig("sin", mark, exact) - B*trig("sin", phi, exact)
    d2 = x*x + y*y
    return d2.sqrt() if exact else np.sqrt(d2)


def build(n, m, splits):
    pr = params(float, np.pi)
    P = 4*m
    rows, cols, weights = [], [], []
    for sector in range(4):
        for di in range(3):
            for dj in range(-8, 9):
                if di == 0 and dj <= 0 or math.gcd(di, abs(dj)) != 1:
                    continue
                i, j = np.meshgrid(np.arange(n+1-di),
                                   np.arange(max(0,-dj), min(m,m-dj)+1),
                                   indexing="ij")
                x = i*P + (sector*m+j)%P
                y = (i+di)*P + (sector*m+j+dj)%P
                w = segment(pr, np.pi*i/n, np.pi*(i+di)/n, j/m,
                            (j+dj)/m, sector, splits, False)
                rows.append(x.ravel())
                cols.append(y.ravel())
                weights.append(w.ravel())
    rows, cols, weights = map(np.concatenate, (rows, cols, weights))
    # Adjacent patches meet at a shared edge. Keep its best real path.
    index = np.lexsort((weights, cols, rows))
    rows, cols, weights = rows[index], cols[index], weights[index]
    keep = np.r_[True, (rows[1:] != rows[:-1]) | (cols[1:] != cols[:-1])]
    rows, cols, weights = rows[keep], cols[keep], weights[keep]
    count = (n+1)*P
    graph = coo_matrix((weights,(rows, cols)),shape=(count,count)).tocsr()
    return graph.minimum(graph.T) + graph.maximum(graph.T)


def path_upper(n,m,ids,j0,j1,i0,i1,angles):
    ctx.prec=160
    pi=arb.pi()
    pr=params(arb,pi)
    total=boundaries(pr,2*pi*i0/angles,arb(j0)/m,True,True)
    total+=boundaries(pr,2*pi*i1/angles,arb(j1)/m,False,True)
    for a,b in zip(ids[:-1],ids[1:]):
        i,p=divmod(a,4*m)
        k,q=divmod(b,4*m)
        candidates=[]
        for sector in range(4):
            l=(p-sector*m)%(4*m)
            h=(q-sector*m)%(4*m)
            if l<=m and h<=m:
                candidates.append(segment(pr,pi*i/n,pi*k/n,arb(l)/m,arb(h)/m,
                                          sector,16,True))
        if not candidates:
            raise ValueError("A physical edge skipped its patch boundary")
        total+=min(candidates,key=float)
    # Includes every translating source of the compact smooth level.
    up=arb("1.000002")*total
    _,a,c,B,R,rho,_=pr
    def opposite_radius(i):
        return (c*c+a*a-2*c*a*(2*pi*i/angles).cos()).sqrt()
    lower=2*B-opposite_radius(i0)-opposite_radius(i1)+arb(".477499")*pi
    defect=(lower**2-up**2)/(lower**2+up**2)
    return dict(raw_length=total.str(24),smooth_upper=up.str(24),
                calibrated_lower=lower.str(24),necessary_error=defect.str(24),
                positive=bool(lower>up),excludes_ppm=bool(defect>arb(".000001")))


def compare(n,m,angles,out):
    pr=params(float,np.pi);_,a,c,B,R,rho,_=pr
    G=build(n,m,4);P=4*m
    top=np.arange(m+1)
    bot=n*P+2*m+np.arange(m+1)
    all_d,prev=dijkstra(G,directed=False,indices=top,return_predecessors=True)
    cross=all_d[:,bot]
    phase=2*np.pi*np.arange(angles)/angles
    p=np.arange(m+1)/m
    head=boundaries(pr,phase[:,None],p,True)
    tail=boundaries(pr,phase[:,None],p,False)
    tobot=(head[:,:,None]+cross[None,:,:]).min(axis=1)
    near=(tobot[:,None,:]+tail[None,:,:]).min(axis=2)*1.000002
    radii=np.sqrt(c*c+a*a-2*c*a*np.cos(phase))
    far=2*B-radii[:,None]-radii[None,:]+np.pi*.477499
    gap=(far**2-near**2)/(far**2+near**2)
    a0,a1=map(int,np.unravel_index(gap.argmax(),gap.shape))
    full=head[a0,:,None]+cross+tail[a1,None,:]
    j0,j1=map(int,np.unravel_index(full.argmin(),full.shape))
    at=int(bot[j1]);ids=[at]
    while at!=j0:
        at=int(prev[j0,at])
        if at<0 or len(ids)>G.shape[0]:
            raise ValueError("No path to a polar mark")
        ids.append(at)
    ids.reverse()
    cert=path_upper(n,m,ids,j0,j1,a0,a1,angles)
    dst=out/f"sector-{n}-{m}.npz"
    np.savez_compressed(dst,phase=phase,near=near,far=far,gap=gap,
                        source_node=j0,target_node=bot[j1],path=np.array(ids))
    return dict(n=n,m=m,angles=angles,physical_vertices=G.shape[0],
                directed_edges=G.nnz,pairs=angles**2,phase_indices=[a0,a1],
                zero_pair=[float(near[0,0]),float(far[0,0])],
                saved_path_edges=len(ids)-1,certified=cert)


if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(Path(sys.argv[2]).read_text())
    result=[]
    for grid in cfg["grids"]:
        rec=compare(*grid,out)
        print("SECTOR_PHYSICAL",json.dumps(rec,sort_keys=True),flush=True)
        result.append(rec)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
