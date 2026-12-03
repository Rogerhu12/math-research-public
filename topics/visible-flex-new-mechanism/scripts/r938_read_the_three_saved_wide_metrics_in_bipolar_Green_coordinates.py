"""New bipolar Green readings of three already saved whole wide-waist positions.

Only a scalar linear elliptic problem on each existing triangulated metric is
solved. No embedding, material shooting, old position quadrature or fit is
repeated. All outputs are finite-element readings, not continuum certificates.
"""
import argparse
import hashlib
import heapq
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

def meta(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())

def save_json(destination,obj):
    temp=destination.with_suffix(".tmp")
    temp.write_text(json.dumps(obj,allow_nan=False)+"\n")
    temp.replace(destination)

def save_npz(destination,/,**fields):
    temp=destination.with_suffix(".tmp.npz")
    np.savez_compressed(temp,**fields);temp.replace(destination)
    return meta(destination)

def norm(v):return np.sqrt(np.sum(v*v,axis=-1))

def mesh_faces(nr,n):
    r,j=np.meshgrid(np.arange(nr-1),np.arange(n),indexing="ij")
    a=(r*n+j).ravel();b=(r*n+(j+1)%n).ravel()
    c=((r+1)*n+j).ravel();d=((r+1)*n+(j+1)%n).ravel()
    flag=((r+j).ravel()%2)==0
    f0=np.where(flag[:,None],np.stack([a,b,d],axis=1),np.stack([a,b,c],axis=1))
    f1=np.where(flag[:,None],np.stack([a,d,c],axis=1),np.stack([b,d,c],axis=1))
    p=nr*n
    fan=np.stack([(nr-1)*n+np.arange(n),(nr-1)*n+(np.arange(n)+1)%n,np.full(n,p)],axis=1)
    return np.concatenate([f0,f1,fan])

def matrix(points,faces):
    tri=points[faces];normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    twice=norm(normal)
    if not np.isfinite(twice).all() or np.min(twice)<=0:
        raise ArithmeticError("A triangle of this saved layout is degenerate")
    unit=normal/twice[:,None];area=twice/2
    opposite=np.stack([tri[:,2]-tri[:,1],tri[:,0]-tri[:,2],tri[:,1]-tri[:,0]],axis=1)
    gradient=np.cross(unit[:,None,:],opposite)/twice[:,None,None]
    local=area[:,None,None]*np.einsum("fai,fbi->fab",gradient,gradient)
    rows=np.repeat(faces,3,axis=1).ravel()
    cols=np.tile(faces,(1,3)).ravel()
    K=coo_matrix((local.ravel(),(rows,cols)),shape=(len(points),len(points))).tocsr()
    return K,gradient,area

def scalar(qmin,qmax):
    if not 0<qmin<=qmax or not np.isfinite([qmin,qmax]).all():
        raise ArithmeticError("Unresolved positive gradient on a reported discrete level")
    ratio=float(qmax/qmin)
    return dict(Q_min=float(qmin),Q_max=float(qmax),log_oscillation=float(np.log(ratio)),
                initial_metric_quarter_error=ratio-1,
                best_any_common_metric_error=(ratio-1)/(ratio+1))

def face_level_sweep(values,Q,cut,bands):
    lo=values.min(axis=1);hi=values.max(axis=1)
    eligible=(hi>lo)&(hi>cut)&(lo<0)&np.isfinite(Q)&(Q>0)
    ids=np.flatnonzero(eligible)
    starts=ids[np.argsort(lo[ids])];ends=ids[np.argsort(hi[ids])]
    bounds=np.unique(np.r_[cut,0.,lo[ids][lo[ids]>cut],hi[ids][hi[ids]>cut]])
    bounds=bounds[(bounds>=cut)&(bounds<=0)]
    active=np.zeros(len(Q),bool);low=[];high=[];a=b=0
    records={name:None for name,edge in bands}
    for left,right in zip(bounds[:-1],bounds[1:]):
        if not right>left:continue
        mid=(left+right)/2
        while a<len(starts) and lo[starts[a]]<=mid:
            k=int(starts[a]);active[k]=True
            heapq.heappush(low,(float(Q[k]),k));heapq.heappush(high,(-float(Q[k]),k));a+=1
        while b<len(ends) and hi[ends[b]]<=mid:active[int(ends[b])]=False;b+=1
        while low and not active[low[0][1]]:heapq.heappop(low)
        while high and not active[high[0][1]]:heapq.heappop(high)
        if not low or not high:continue
        measured=scalar(low[0][0],-high[0][0])
        for name,edge in bands:
            if right<=edge:continue
            old=records[name]
            if old is None or measured["log_oscillation"]>old["log_oscillation"]:
                records[name]=dict(**measured,H=float((max(left,edge)+right)/2),
                                   H_cell=[float(left),float(right)],
                                   min_face=low[0][1],max_face=high[0][1])
    return records

def recovered_level(values,qvalues,level):
    aa=np.array([0,1,2]);bb=np.array([1,2,0])
    h0=values[:,aa];h1=values[:,bb];q0=qvalues[:,aa];q1=qvalues[:,bb]
    delta=h1-h0
    mask=(np.minimum(h0,h1)<=level)&(np.maximum(h0,h1)>=level)&(delta!=0)
    if not np.any(mask):return None
    ratio=(level-h0[mask])/delta[mask]
    qq=q0[mask]+ratio*(q1[mask]-q0[mask])
    return dict(H=float(level),**scalar(float(qq.min()),float(qq.max())))

def solve_one(path,out,index,expected):
    if meta(path)!=expected:raise ValueError("Different saved physical position")
    with np.load(path,allow_pickle=False) as raw:
        t=raw["t"].copy();u=raw["u"].copy();X=raw["X"].copy()
        Xt=raw["Xt"].copy();Xu=raw["Xu"].copy();pole=raw["pole"].copy()
    n=len(u)
    if n%4 or not np.all(np.diff(t)>0) or t[0]!=0:
        raise ValueError("Wrong registered hemisphere coordinates")
    if not np.max(abs(u-2*np.pi*np.arange(n)/n))<2e-13:
        raise ValueError("Nonuniform saved angular grid")
    if not np.max(abs(X[0,:,2]-.01))<2e-8:
        raise ValueError("The actual half-belt starts at a different height")
    # The horizontal physical mirror is the MIDDLE of the belt, not its
    # upper seam. Include its exact half-cylinder before fixing H=0.
    bt=np.array([-.01,-.0075,-.005,-.0025])
    belt=np.repeat(X[:1],len(bt),axis=0);belt[:,:,2]+=bt[:,None]
    beltT=np.zeros_like(belt);beltT[:,:,2]=1
    beltU=np.repeat(Xu[:1],len(bt),axis=0)
    X=np.concatenate([belt,X]);Xt=np.concatenate([beltT,Xt]);Xu=np.concatenate([beltU,Xu])
    t=np.r_[bt,t];nr=len(t)
    points=np.concatenate([X.reshape(-1,3),pole[None,:]])
    faces=mesh_faces(nr,n);K,basis,area=matrix(points,faces)
    free=np.arange(n,len(points));rhs=np.zeros(len(free));rhs[-1]=-2*np.pi
    H=np.zeros(len(points));H[free]=spsolve(K[free][:,free],rhs)
    reaction=K@H
    if not np.isfinite(H).all():raise ArithmeticError("Nonfinite Green solution")
    residual=float(np.max(abs(reaction[free]-rhs)))
    flux=float(reaction[:n].sum())
    grad=np.einsum("fa,fai->fi",H[faces],basis)
    Qface=np.sum(grad*grad,axis=1)
    acc=np.zeros_like(points);mass=np.zeros(len(points))
    for j in range(3):
        np.add.at(acc,faces[:,j],area[:,None]*grad)
        np.add.at(mass,faces[:,j],area)
    avg=acc/mass[:,None]
    N=np.cross(Xt,Xu);N=N/norm(N)[:,:,None]
    normals=np.concatenate([N.reshape(-1,3),np.array([[0.,0.,1.]])])
    avg-=np.sum(avg*normals,axis=1)[:,None]*normals
    Qnode=np.sum(avg*avg,axis=1)
    rings=H[:-1].reshape(nr,n)
    symmetry=max(float(np.max(abs(rings-rings[:,(-np.arange(n))%n]))),
                 float(np.max(abs(rings-np.roll(rings,n//2,axis=1)))))
    monotone=float(np.max(np.diff(rings,axis=0)))
    # Exclude the pole fan and two innermost annular rows from every claimed
    # inspection band. The actual omitted smooth polar disk remains separate.
    interior_row=nr-3
    cut=float(np.max(rings[interior_row]))
    allowed=np.all(faces<=(interior_row+1)*n-1,axis=1)
    af=faces[allowed];values=H[af]
    bands=[("full_resolved_band",cut)]
    for width in (.25,.5,1.,2.,3.,4.):
        if -width>=cut:bands.append(("H_from_minus_"+str(width),-width))
    sweep=face_level_sweep(values,Qface[allowed],cut,bands)
    levels=np.linspace(cut+1e-9,-1e-9,257)
    levels=np.unique(np.r_[levels,[d["H"] for d in sweep.values() if d is not None]])
    recovered=[recovered_level(values,Qnode[af],float(h)) for h in levels]
    recovered=[x for x in recovered if x is not None]
    recovered_bands={}
    for name,edge in bands:
        subset=[x for x in recovered if x["H"]>=edge]
        recovered_bands[name]=max(subset,key=lambda x:x["log_oscillation"]) if subset else None
    field=save_npz(out/f"whole-metric-green-{index}.npz",t=t,u=u,H=rings,pole_H=np.array(H[-1]),
        nodal_Q=Qnode[:-1].reshape(nr,n),face_Q=Qface,face_area=area,band_cut=np.array(cut),
        reconstructed_level_H=np.array([x["H"] for x in recovered]),
        reconstructed_level_oscillation=np.array([x["log_oscillation"] for x in recovered]))
    return dict(input=expected,vertices=len(points),triangles=len(faces),new_scalar_Green_solves=1,
        boundary="physical middle equator H=0; pole point load -2pi",
        pole_H=float(H[-1]),maximum_absolute_free_residual=residual,equatorial_total_flux=flux,
        flux_error=float(abs(flux-2*np.pi)),maximum_mirror_departure=symmetry,
        maximum_forward_radial_H_difference=monotone,discrete_radial_levels_monotone=bool(monotone<=1e-12),
        maximum_Green_value=float(H.max()),physical_hemisphere_rows=nr,
        omitted_polar_rows=2,full_resolved_H_interval=[cut,0.],
        minimum_triangle_twice_area=float(2*area.min()),
        piecewise_flat_FE_level_sweep=sweep,
        projected_area_gradient_readings_at_sampled_levels=recovered_bands,
        fields=field,actual_smooth_metric_uniformization_certified=False,
        actual_continuous_angular_oscillation_certified=False,
        full_polar_metric_certified=False,global_embedding_or_reach_certified=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("config","input","out"):p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter_ns()
    doc=dict(status="entered",old_physical_PDE_steps=0,old_position_reads=0,old_fits=0,
             new_scalar_Green_systems=0,readings=[])
    def save():
        doc["contained_ns"]=time.perf_counter_ns()-started
        save_json(out/"summary.json",doc)
    save()
    try:
        if meta(a.input/"summary.json")!=cfg["parent"]["summary"]:
            raise ValueError("Different original three-map receipt")
        old=json.loads((a.input/"summary.json").read_bytes())
        if old["status"]!="completed all three restored full-map and phase layouts":
            raise ValueError("The parent did not complete the registered maps")
        for i,f in enumerate(cfg["parent"]["files"]):
            if old["held"][i]["data"]!=f:raise ValueError("The physical held map identity differs")
            reading=solve_one(a.input/f["name"],out,i,f);doc["readings"].append(reading)
            doc["new_scalar_Green_systems"]+=1;save()
            print("TRUE_WHOLE_METRIC_GREEN",i,json.dumps(reading,allow_nan=False),flush=True)
        doc["status"]="three already saved whole metrics measured in their new bipolar Green coordinates";save()
    except Exception as e:
        doc.update(status="partial",error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=="__main__":main()
