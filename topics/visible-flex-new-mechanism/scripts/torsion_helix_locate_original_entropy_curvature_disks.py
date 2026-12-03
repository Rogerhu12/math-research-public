"""Locate physical Gaussian-curvature disks using only previously returned original entropy spectra and faces."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree


PINS = {
    "ends": "5e65a748eb07d815cfe602233470df22725961b60276098946f1fdb0e6d155ef",
    "state": "2fd4fca0772e58702eddcfaf54dba179b31464f4b777580657fe08b8482b9f35",
    "spectra": "4ae2f81e70fd4b3171c1c86087dd721339f4b9b3deefaacb1f75e4c7bfa63f34",
    "whole": "e514d0c105da94806255222a6e2054c4c20833aca7ede37df4b4ee5d6016e71b",
    "mesh": "f9dc6dde32bfa5d0bfa8a327f995c15c843ef33a39769d4b44e09a1f3e166d16",
}
POST = "bce21ea0fd7b89f54f9f0828f31b55470f7498d4d63c3a7ddfaecccb040eb266"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def connected(graph, start=None):
    if not graph:
        return False
    first = next(iter(graph)) if start is None else start
    seen = {first}
    todo = [first]
    while todo:
        j = todo.pop()
        for k in graph[j]:
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return len(seen) == len(graph)


def disk_boundary(faces):
    """Perform the complete abstract disk test and return the one oriented boundary."""
    oriented = np.vstack((faces[:, [0,1]], faces[:, [1,2]], faces[:, [2,0]]))
    edges, inv, counts = np.unique(np.sort(oriented, axis=1),axis=0,return_inverse=True,return_counts=True)
    verts = np.unique(faces)
    if np.max(counts)>2 or len(verts)-len(edges)+len(faces)!=1:
        return None
    sign = np.where(oriented[:,0]<oriented[:,1],1,-1)
    if np.any(np.bincount(inv,weights=sign,minlength=len(edges))[counts==2]!=0):
        return None
    rim = oriented[counts[inv]==1]
    nxt = {int(j):int(k) for j,k in rim}
    if len(nxt)!=len(rim) or set(nxt)!=set(nxt.values()) or len(nxt)<3:
        return None
    loop = [min(nxt)]
    while nxt[loop[-1]]!=loop[0]:
        loop.append(nxt[loop[-1]])
        if len(loop)>len(nxt):
            return None
    if len(loop)!=len(rim):
        return None
    links = {int(j):{} for j in verts}
    for a,b,c in faces.tolist():
        for v,p,q in ((a,b,c),(b,c,a),(c,a,b)):
            g=links[v]
            if q in g.get(p,()):
                return None
            g.setdefault(p,set()).add(q)
            g.setdefault(q,set()).add(p)
    graph = {j:set(link) for j,link in links.items()}
    if not connected(graph):
        return None
    for j,link in links.items():
        degree = [len(v) for v in link.values()]
        if max(degree)>2 or degree.count(1)!=(2 if j in nxt else 0) or not connected(link):
            return None
    return np.array(loop,int)


def planar_loop(p,n,k0,ring):
    normal=n[k0]/np.linalg.norm(n[k0])
    axis=np.eye(3)[np.argmin(abs(normal))]
    e=np.cross(axis,normal);e/=np.linalg.norm(e)
    f=np.cross(normal,e);f/=np.linalg.norm(f)
    frame=np.column_stack((e,f,normal))
    uv=np.linalg.solve(frame,(p[ring]-p[k0]).T).T[:,:2].copy()
    uv1=np.roll(uv,-1,axis=0)
    cross=uv[:,0]*uv1[:,1]-uv[:,1]*uv1[:,0]
    if np.all(cross<0):
        ring=ring[::-1].copy();uv=uv[::-1].copy();uv1=np.roll(uv,-1,axis=0)
        cross=uv[:,0]*uv1[:,1]-uv[:,1]*uv1[:,0]
    if np.any(cross<=1e-15):
        return None
    winding=int(np.sum((uv[:,1]<=0)&(uv1[:,1]>0)&(cross>0))
                -np.sum((uv1[:,1]<=0)&(uv[:,1]>0)&(cross<0)))
    if winding!=1:
        return None
    radius=float(np.max(np.linalg.norm(uv,axis=1)))
    min_radius=float(np.min(cross/np.linalg.norm(uv1-uv,axis=1)))
    return ring,uv,frame,radius,min_radius


def components_at(theta,score,graph,f,incident):
    keep=np.flatnonzero(score>theta)
    if not len(keep):
        return
    nc,labels=connected_components(graph[keep][:,keep],directed=False)
    order=np.argsort(labels,kind="stable")
    groups=np.split(keep[order],np.cumsum(np.bincount(labels,minlength=nc))[:-1])
    for group in groups:
        if not 1<=len(group)<=1400:
            continue
        peak=int(group[np.argmax(score[group])])
        if score[peak]-theta<.03:
            continue
        ids=np.unique(np.concatenate([incident[int(j)] for j in group]))
        if len(ids)<=2400:
            yield peak,ids


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in (*PINS,"output"):
        ap.add_argument("--"+key,type=Path,required=True)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);t0=time.perf_counter_ns()
    rep=dict(status="entered",source_sha256=digest(__file__),original_harmonic_solves=0,
        original_entropy_vertex_projections=0,new_entropy_derivative_queries=0,source_pins=PINS)
    def save():
        rep["science_ns"]=time.perf_counter_ns()-t0
        tmp=out/"return.tmp";tmp.write_text(json.dumps(rep,indent=2,allow_nan=False));tmp.replace(out/"return.json")
    save()
    try:
        for key,value in PINS.items():
            if digest(getattr(a,key))!=value:raise ValueError("Different physical parent: "+key)
        es=json.loads(a.ends.read_bytes());ws=json.loads(a.whole.read_bytes())
        if (es["whole_original_exterior_and_first_map"]["paired_spectra"]["sha256"]!=PINS["spectra"]
                or es["saved_physical_endpoints"]["sha256"]!=PINS["state"]
                or ws["whole_mesh"]["sha256"]!=PINS["mesh"]):
            raise ValueError("Incorrect returned spectra/material-mesh relationships")
        with np.load(a.spectra,allow_pickle=False) as z:
            if str(z["source_parent"])!=POST:raise ValueError("Unaddressed original physical curvature")
            eig=z["original_principal"];ids=z["node"]
        with np.load(a.state,allow_pickle=False) as z:
            if str(z["parent_sha256"])!=POST:raise ValueError("Different true core")
            gamma=z["gamma"];ss=z["s"]
        with np.load(a.mesh,allow_pickle=False) as z:
            region=z["face_region"];f=z["f"][region==0];p=z["p"][:len(eig)];n=z["normal"][:len(eig)]
        if (len(eig)!=19969 or not np.array_equal(ids,np.arange(len(eig)))
                or not np.array_equal(np.unique(f),ids) or eig.shape!=(len(p),2) or not np.isfinite(eig).all()
                or len(f)!=ws["physical_mesh"]["unchanged_exterior_faces"]):
            raise ValueError("The original mesh indices do not coincide with the spectrum bank")
        K=np.prod(eig,axis=1)
        all_edges=np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]))
        edges,mult=np.unique(np.sort(all_edges,axis=1),axis=0,return_counts=True)
        if np.min(mult)!=1 or np.max(mult)!=2:raise ValueError("Incorrect original indexed exterior")
        rim=np.zeros(len(p),bool);rim[edges[mult==1].ravel()]=True
        ej=np.vstack((edges,edges[:,::-1]))
        graph=coo_matrix((np.ones(len(ej),bool),(ej[:,0],ej[:,1])),shape=(len(p),len(p))).tocsr()
        ii=np.argsort(f.ravel(),kind="stable")
        incident=np.split(ii//3,np.cumsum(np.bincount(f.ravel(),minlength=len(p)))[:-1])
        increments=np.diff(ss)
        if len(ss)!=192 or np.ptp(increments)>1e-10*float(np.mean(increments)):
            raise ValueError("The archived genuine center stations are not the uniform true circle")
        nearest=cKDTree(gamma).query(p)[0]-float(np.max(increments))/2
        rep["original_points"]=len(p);rep["original_faces"]=len(f)
        rep["sampled_gaussian_range"]=[float(np.min(K)),float(np.max(K))]
        seen=set();candidates=[];tested=0;topological=0;planes=0
        for sg in (-1,1):
            score=sg*K
            cuts=np.unique(np.r_[np.quantile(score,np.linspace(.04,.995,42)),np.arange(-18,20,1.)])
            for cut in cuts:
                if not np.min(score)<cut<np.max(score):continue
                for center,patch in components_at(cut,score,graph,f,incident):
                    # The whole patch and its halo must lie in the retained annular discretization.
                    if np.any(rim[f[patch]]) or nearest[center]<.15:continue
                    tag=(sg,center,len(patch),int(patch[0]),int(patch[-1]),hash(patch.tobytes()))
                    if tag in seen:continue
                    seen.add(tag);tested+=1
                    nodes=np.unique(f[patch])
                    if np.max(np.linalg.norm(p[nodes]-p[center],axis=1))>.18:continue
                    ring=disk_boundary(f[patch])
                    if ring is None or center in ring:continue
                    topological+=1
                    shaped=planar_loop(p,n,center,ring)
                    if shaped is None:continue
                    ring,uv,frame,radius,inner=shaped
                    if radius>.15 or inner<.004:continue
                    planes+=1
                    # Transfer to a true graph is a subsequent directed calculation.
                    # This approximate screen reserves vertical room for that calculation.
                    depth=max(.003,1.6*radius*radius/.40)
                    clearance=float(nearest[center]-np.hypot(radius,depth)-np.hypot(.11,.045))
                    if clearance<=.002:continue
                    margin=float(score[center]-np.max(score[ring]))
                    if margin<=.03:continue
                    key=margin/(1+len(ring)/80)*min(1.,inner/.013)*min(1.,clearance/.045)
                    candidates.append((key,dict(sign=sg,center=center,center_gaussian=float(K[center]),
                        signed_vertex_gap=margin,max_signed_rim_vertex=float(np.max(score[ring])),
                        original_faces=len(patch),ring_size=len(ring),tangent_polygon_radius=radius,
                        polygon_inradius_about_anchor=inner,proposed_vertical_half_depth=depth,
                        estimated_distance_outside_true_graft_tube=clearance,
                        minimum_rim_normal_dot=float(np.min(n[ring]@frame[:,2]))),ring,uv,frame,patch))
        rep.update(different_closed_stars_tested=tested,complete_abstract_disks=topological,
                   positive_once_winding_planes=planes,retained_proposals=len(candidates))
        saved=[]
        for _,row,ring,uv,frame,patch in sorted(candidates,key=lambda it:-it[0]):
            cid=row["center"]
            if any(np.linalg.norm(p[cid]-p[old["center"]])<.038 for old in saved):continue
            path=out/("original_curvature_disk_%02d.npz"%len(saved))
            np.savez_compressed(path,center_node=np.array(cid),physical_center=p[cid],chart_frame=frame,
                boundary_nodes=ring,boundary_uv=uv,boundary_original_points=p[ring],
                boundary_original_gaussian=K[ring],face_ids=patch,sign=np.array(row["sign"]),
                original_k=np.array(K[cid]),spectra_sha=np.array(PINS["spectra"]),mesh_sha=np.array(PINS["mesh"]))
            row["state"]=dict(name=path.name,bytes=path.stat().st_size,sha256=digest(path))
            saved.append(row)
            if len(saved)>=10:break
        rep.update(status="complete original finite disk search",candidates=saved,
            scope="All Gaussian values in this return are finite archived-node readings. The boundary between nodes and exact entropy graph still require a directed proof. A positive stored disk does not yet exclude any Killing action.")
        save();print("ORIGINAL_GAUSSIAN_DISKS_RETURN "+json.dumps(rep,separators=(",",":")),flush=True)
    except Exception as e:
        rep["status"]="partial";rep["error"]=repr(e);save();raise


if __name__=="__main__":
    main()
