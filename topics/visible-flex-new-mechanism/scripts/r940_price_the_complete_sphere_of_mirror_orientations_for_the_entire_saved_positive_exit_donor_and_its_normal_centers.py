"""Price every orientation of the planar equator for a reflected copy of a true donor."""
import hashlib
import io
import itertools
import json
import math
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist


def hull_vertices(a):
    return ConvexHull(a).vertices


def direction(coordinates):
    azimuth, height = coordinates
    c = math.cos(height)
    return np.array([c*math.cos(azimuth), c*math.sin(azimuth), math.sin(height)])


def normalized(vectors):
    return vectors / np.linalg.norm(vectors, axis=-1, keepdims=True)


def span(positive, negative, n):
    return np.max(positive @ n) - np.min(negative @ n)


def search(positive, negative, r):
    a = positive[hull_vertices(positive)]
    b = negative[hull_vertices(negative)]
    pairs = []
    for azimuth in np.linspace(-math.pi, math.pi, 24, endpoint=False):
        for h in np.linspace(-math.pi/2, math.pi/2, 13):
            result = minimize(lambda u: span(a,b,direction(u)), [azimuth,h], method="Nelder-Mead",
                              options={"maxiter":180,"xatol":3e-9,"fatol":4e-10})
            n = direction(result.x)
            if not any(np.dot(n,t[1])>.999998 for t in pairs):
                pairs.append((span(a,b,n),n))
    return sorted(pairs,key=lambda t:t[0])[:16]


def orient_cover(positive, negative, threshold, limit):
    # For n inside one spherical triangle, it suffices that one actual
    # witness D exceeds threshold on the three normalized generators.
    # Normalization of a convex combination decreases its denominator.
    base=np.eye(3)
    todo=[(base*np.array(signs)[:,None],0) for signs in itertools.product((-1,1),repeat=3)]
    good=[]; left=[]; minimum=math.inf
    while todo:
        tri,level=todo.pop()
        v=normalized(tri)
        d=normalized(v.sum(0))
        i=int(np.argmax(positive@d)); j=int(np.argmin(negative@d))
        floor=float(np.min(v@(positive[i]-negative[j])))
        if floor>threshold+2e-9:
            good.append((tri,i,j,floor));minimum=min(minimum,floor)
        elif level>=limit:
            left.append(tri)
        else:
            x,y,z=tri;xy=(x+y)/2;yz=(y+z)/2;zx=(z+x)/2
            for corners in ((x,xy,zx),(xy,y,yz),(zx,yz,z),(xy,yz,zx)):
                todo.append((np.array(corners),level+1))
    return good,left,None if not good else minimum


def mirror_plane(n,a,b,r):
    # With normal n pointing from the first half toward the mirror plane
    # every original center is on its near side. Reflected distances then
    # increase with h, so all two-center conditions give one interval.
    ta=a@n;tb=b@n
    ax=a-ta[:,None]*n;bx=b-tb[:,None]*n
    lower=max(ta.max(),tb.max());il=(-1,-1)
    upper=math.inf;iu=(-1,-1)
    pair_failure=False
    for start in range(0,len(a),128):
        sl=slice(start,start+128)
        along=ta[sl,None]+tb[None,:]
        sq=cdist(ax[sl],bx,"sqeuclidean")
        ok=sq<(2*r)**2
        candidate=0.5*(along+np.sqrt(np.maximum(0,(2*r)**2-sq)))
        candidate[~ok]=-np.inf
        ij=np.unravel_index(np.argmax(candidate),candidate.shape)
        if candidate[ij]>lower:
            lower=float(candidate[ij]);il=(start+int(ij[0]),int(ij[1]))
        along=ta[sl,None]+ta[None,:]
        sq=cdist(ax[sl],ax,"sqeuclidean")
        if sq.max()>(8*r)**2:
            pair_failure=True
        candidate=.5*(along+np.sqrt(np.maximum(0,(8*r)**2-sq)))
        ij=np.unravel_index(np.argmin(candidate),candidate.shape)
        if candidate[ij]<upper:
            upper=float(candidate[ij]);iu=(start+int(ij[0]),int(ij[1]))
    return dict(normal=n.tolist(),h_min=lower,h_max=upper,gap=upper-lower,
                active_lower=il,active_upper=iu,horizontal_diameter_failed=bool(pair_failure))


def main(cfg,archive,out):
    start=time.perf_counter()
    data=archive.read_bytes()
    assert len(data)==cfg["input_size"] and hashlib.sha256(data).hexdigest()==cfg["input_sha"]
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        name,=[x for x in z.namelist() if Path(x).name==cfg["member"]]
        member=z.read(name)
    z=np.load(io.BytesIO(member))
    X=z["six"][:,:,0];N=z["normal"]
    assert X.shape==(129,512,3) and X.shape==N.shape
    flat=np.arange(len(X)*X.shape[1]).reshape(X.shape[:2])
    ids=flat[::8,::8].ravel(); sample=flat[::4,::4].ravel()
    X=X.reshape(-1,3); N=N.reshape(-1,3)
    results=[]
    for radius in cfg["radii"]:
        r=radius[0]/radius[1]
        for eta in (-1,1):
            u=X[ids]-eta*r*N[ids];v=X[ids]+eta*r*N[ids];both=np.vstack((u,v))
            first=search(both,u,r)
            good,left,floor=orient_cover(both,u,4*r,cfg["subdivisions"])
            stem=f"r{radius[0]}over{radius[1]}-orientation{eta}"
            np.savez_compressed(out/(stem+"-cover.npz"),ids=ids,triangles=np.array([a[0] for a in good]),
                                positive_index=np.array([a[1] for a in good]),
                                negative_index=np.array([a[2] for a in good]),
                                floors=np.array([a[3] for a in good]),undecided=np.array(left))
            detailed=[]
            for val,n in first:
                if val>4*r+0.04:continue
                a=X[ids]-eta*r*N[ids];b=X[ids]+eta*r*N[ids]
                candidate=mirror_plane(n,a,b,r)
                detailed.append(candidate)
            detailed.sort(key=lambda x:-x["gap"])
            full=[]
            for rec in detailed[:3]:
                n=np.array(rec["normal"])
                a=X[sample]-eta*r*N[sample];b=X[sample]+eta*r*N[sample]
                trial=mirror_plane(n,a,b,r)
                trial["sample_ids_file"]="fine-station-ids.npy"
                full.append(trial)
            report=dict(r=radius,eta=eta,weak_min_float=first[0][0],weak_direction=first[0][1].tolist(),
                        threshold=4*r,covered_triangles=len(good),undecided_triangles=len(left),
                        min_saved_face_margin=None if floor is None else floor-4*r,
                        all_weak_stationary=[(float(v),n.tolist()) for v,n in first],strong=detailed,refined=full)
            results.append(report)
            print("MIRROR_EQUATOR",json.dumps({k:report[k] for k in
                  ("r","eta","weak_min_float","threshold","covered_triangles","undecided_triangles","min_saved_face_margin","refined")}),flush=True)
    np.save(out/"fine-station-ids.npy",sample)
    rec=dict(input_member_sha256=hashlib.sha256(member).hexdigest(),geometry_calls=0,
             geometry_definition=cfg["geometry_definition"],results=results,seconds=time.perf_counter()-start,
             scope="Existing physical floating-point samples. The triangle and center witnesses can be directed using point enclosures.")
    (out/"summary.json").write_text(json.dumps(rec,indent=2))
    print("MIRROR_TOTAL",rec["seconds"],flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    main(cfg,Path("input-donor.zip"),Path(sys.argv[3]))
