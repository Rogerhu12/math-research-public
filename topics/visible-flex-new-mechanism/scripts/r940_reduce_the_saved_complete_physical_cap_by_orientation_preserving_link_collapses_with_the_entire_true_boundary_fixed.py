"""Coarsen the same registered disk. Every retained XYZ, normal, UV and boundary site is unchanged."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

def incidence(F,n):
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]])
    ee,inverse,count=np.unique(np.sort(E,axis=1),axis=0,return_inverse=True,return_counts=True)
    ori=np.bincount(inverse,weights=np.where(E[:,1]>E[:,0],1.,-1.),minlength=len(ee))
    adj=coo_matrix((np.ones(len(ee),int),(ee[:,0],ee[:,1])),shape=(n,n)).tocsr();adj=(adj+adj.T).tocsr()
    ff=coo_matrix((np.ones(F.size,int),(F.ravel(),np.repeat(np.arange(len(F)),3))),shape=(n,len(F))).tocsr()
    return ee,count,ori,adj,ff

def valid_shape(V,N,uv,fn,orientation):
    a=fn[:,0];b=fn[:,1];c=fn[:,2]
    du=uv[b]-uv[a];dv=uv[c]-uv[a];sa=(du[:,0]*dv[:,1]-du[:,1]*dv[:,0])*orientation
    cross=np.cross(V[b]-V[a],V[c]-V[a]);area=np.linalg.norm(cross,axis=1)
    ns=N[a]+N[b]+N[c];signed=np.einsum("ij,ij->i",cross,ns)
    e1=np.linalg.norm(V[a]-V[b],axis=1);e2=np.linalg.norm(V[b]-V[c],axis=1);e3=np.linalg.norm(V[c]-V[a],axis=1)
    return sa,area,signed/np.maximum(1e-50,area*np.linalg.norm(ns,axis=1)),np.maximum(np.maximum(e1,e2),e3)

def main(cfg,out):
    begin=time.perf_counter()
    b=Path("input-whole-cap.zip").read_bytes()
    if len(b)!=cfg["archive"][0] or hashlib.sha256(b).hexdigest()!=cfg["archive"][1]:raise ArithmeticError("whole source")
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        n=next(k for k in z.namelist() if k.endswith("whole-free-cap-cartesian-and-registered-disk-0.npz"))
        with np.load(io.BytesIO(z.read(n))) as ar:
            V,N,F,uv,bd,uu=[ar[k].copy() for k in ("V","normal","faces","uv","boundary","material_u")]
    original=np.arange(len(V));target=cfg["target"];hist=[];bref=V[bd].copy()
    for it in range(90):
        n=len(V);ee,ct,ort,adj,ff=incidence(F,n)
        if np.any(ct>2) or np.any(ort[ct==2]):raise ArithmeticError("invalid source topology")
        if n<=target:break
        skin=np.zeros(n,bool);skin[bd]=True
        eligible=(ct==2)&~(skin[ee[:,0]]&skin[ee[:,1]])
        candidates=ee[eligible];cost=np.sum((V[candidates[:,0]]-V[candidates[:,1]])**2,axis=1)
        order=np.argsort(cost);mapped=np.arange(n);blocked=np.zeros(n,bool);proposals=0;good=0
        def neighbors(i):
            return adj.indices[adj.indptr[i]:adj.indptr[i+1]]
        for ei in order:
            a,b=candidates[ei]
            if blocked[a] or blocked[b]:continue
            if skin[b]:a,b=b,a
            if skin[b]:continue
            na,nb=neighbors(a),neighbors(b)
            if not skin[a] and len(na)<len(nb):a,b=b,a;na,nb=nb,na
            if np.count_nonzero(np.isin(na,nb))!=2:continue
            rows=ff.indices[ff.indptr[b]:ff.indptr[b+1]]
            old=F[rows];ring=old[~np.any(old==a,axis=1)]
            if len(ring)<2:continue
            new=np.where(ring==b,a,ring)
            vals=valid_shape(V,N,uv,new,-1)
            proposals+=1
            if np.min(vals[0])<=2e-13 or np.min(vals[2])<.42 or np.max(vals[3])>cfg["max_edge"]:continue
            mapped[b]=a;blocked[na]=True;blocked[nb]=True;blocked[a]=True;blocked[b]=True;good+=1
            if n-good<=target:break
        report=dict(step=it,n=n,proposals=proposals,accepted=good);hist.append(report)
        if good==0:break
        f=mapped[F];keep=(f[:,0]!=f[:,1])&(f[:,0]!=f[:,2])&(f[:,1]!=f[:,2]);f=f[keep]
        ids,rev=np.unique(f.ravel(),return_inverse=True);F=rev.reshape(-1,3);bd=np.searchsorted(ids,bd)
        V,N,uv,original=V[ids],N[ids],uv[ids],original[ids]
    if not np.array_equal(V[bd],bref):raise ArithmeticError("registered true boundary changed")
    ee,ct,ort,ad,ff=incidence(F,len(V))
    sa,area,cs,edge=valid_shape(V,N,uv,F,-1)
    top=dict(vertices=len(V),edges=len(ee),faces=len(F),euler=len(V)-len(ee)+len(F),boundary=int((ct==1).sum()),
             overfull=int((ct>2).sum()),reversed_edges=int(np.count_nonzero(ort[ct==2])),
             components=int(connected_components(ad,directed=False,return_labels=False)),min_signed_double_uv_area=float(sa.min()),
             min_physical_normal_cosine=float(cs.min()),largest_edge=float(edge.max()),polyhedral_area=float(area.sum()/2))
    if (top["euler"],top["components"],top["boundary"],top["overfull"],top["reversed_edges"])!=(1,1,len(bd),0,0) or min(sa.min(),cs.min())<=0:raise ArithmeticError(str(top))
    aw=np.bincount(F.ravel(),weights=np.repeat(area/6,3),minlength=len(V))
    np.savez_compressed(out/"complete-light-physical-cap-and-exactly-retained-real-rim.npz",
                        V=V,normal=N,faces=F,uv=uv,boundary=bd,material_u=uu,original_id=original,area_weight=aw,face_area=area/2)
    result=dict(topology=top,steps=hist,seconds=time.perf_counter()-begin,scope="Same true finite level and retained boundary by index, no new world evaluations. Weights concern the triangles.")
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("ACTUAL_LIGHT_WHOLE_CAP",json.dumps(top),result["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
