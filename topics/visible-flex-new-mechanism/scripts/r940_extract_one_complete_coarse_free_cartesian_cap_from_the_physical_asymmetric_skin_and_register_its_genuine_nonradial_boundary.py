"""Contour the actual asymmetric body, cut its free disk, and retain every genuine boundary jet."""
import io
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree

from r940_change_both_true_tangent_radii_of_the_lengthened_twisted_cap_and_check_the_new_global_skin_and_material_paths import UnequalPhysicalSkin
from r940_change_the_true_initial_cap_in_the_seven_forbidden_world_corridors_and_measure_the_new_metric_costs import archive

def normalized(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-50)

def edges(F):
    return np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),axis=1)

def topology(V,F):
    ee,count=np.unique(edges(F),axis=0,return_counts=True)
    G=coo_matrix((np.ones(len(ee)),(ee[:,0],ee[:,1])),shape=(len(V),len(V))).tocsr()
    orient=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]])
    ix=np.searchsorted(ee[:,0]*len(V)+ee[:,1],np.min(orient,axis=1)*len(V)+np.max(orient,axis=1))
    net=np.bincount(ix,weights=np.where(orient[:,1]>orient[:,0],1,-1),minlength=len(ee))
    return dict(v=len(V),e=len(ee),f=len(F),euler=len(V)-len(ee)+len(F),opposed_edge_defects=int(np.count_nonzero((count==2)&(net!=0))),
                boundary=int(np.count_nonzero(count==1)),overfull=int(np.count_nonzero(count>2)),
                components=int(connected_components(G,directed=False,return_labels=False))),ee[count==1],G+G.T

def contour(skin,h,shift):
    lower=h*(np.floor((skin.A.min(axis=0)-skin.R-2*h)/h)+shift)
    upper=skin.A.max(axis=0)+skin.R+2*h
    axes=[lower[j]+h*np.arange(1+int(np.ceil((upper[j]-lower[j])/h))) for j in range(3)]
    nodes=np.stack(np.meshgrid(*axes,indexing="ij"),axis=-1);shape=nodes.shape[:3]
    grid=nodes.reshape(-1,3);ids=np.arange(len(grid),dtype=np.int64).reshape(shape)
    scal=np.concatenate([skin.oracle(a)[:,0] for a in np.array_split(grid,1+len(grid)//50000)])
    if np.min(np.abs(scal))<1e-13:raise ArithmeticError("grid node on an ambiguous zero")
    start=ids[:-1,:-1,:-1].ravel();stride=np.array([shape[1]*shape[2],shape[2],1]);M=len(grid)
    fkeys=[]
    for perm in itertools.permutations(range(3)):
        inc=np.r_[0,np.cumsum(stride[list(perm)])]
        t=start[:,None]+inc;signed=scal[t]<0
        pattern=signed@np.array([1,2,4,8])
        for mask in range(1,15):
            sub=t[pattern==mask]
            if not len(sub):continue
            p=[j for j in range(4) if mask&(1<<j)];q=[j for j in range(4) if not mask&(1<<j)]
            def ek(i,j):
                a,b=sub[:,i],sub[:,j];return np.minimum(a,b)*M+np.maximum(a,b)
            if len(p)==2:
                z=[ek(p[0],q[0]),ek(p[0],q[1]),ek(p[1],q[1]),ek(p[1],q[0])]
                fkeys.extend([np.stack([z[0],z[1],z[2]],axis=1),np.stack([z[0],z[2],z[3]],axis=1)])
            else:
                if len(q)==1:p,q=q,p
                fkeys.append(np.stack([ek(p[0],j) for j in q],axis=1))
    keys,ix=np.unique(np.vstack(fkeys).ravel(),return_inverse=True);F=ix.reshape(-1,3)
    a,b=np.divmod(keys,M);t=scal[a]/(scal[a]-scal[b])
    raw=grid[a]+t[:,None]*(grid[b]-grid[a])
    root,val,bound,hist=skin.project(raw)
    N=normalized(val[:,1:4])
    cr=np.cross(raw[F[:,1]]-raw[F[:,0]],raw[F[:,2]]-raw[F[:,0]])
    flip=np.einsum("ij,ij->i",cr,N[F].mean(axis=1))<0
    F[flip]=F[flip][:,[0,2,1]]
    cr=np.cross(root[F[:,1]]-root[F[:,0]],root[F[:,2]]-root[F[:,0]])
    bad=int(np.count_nonzero(np.einsum("ij,ij->i",cr,N[F].mean(axis=1))<=0))
    report,_,_=topology(raw,F)
    report.update(shape=list(shape),spacing=h,grid_points=M,shift=list(shift),projection=hist,
                  projected_local_reversals=bad,max_truth_distance=float(np.max(bound)))
    return raw,root,N,F,report

class RealRim:
    def __init__(self,W):
        self.W=W;self.n=len(W);self.delta=2*np.pi/self.n
        grid=np.arange(self.n+1)*self.delta
        end=np.concatenate([W,W[:1]])
        self.curve=BPoly.from_derivatives(grid,[[a[0],a[2],a[5]] for a in end])
        self.tan=BPoly.from_derivatives(grid,[[a[1],a[4]] for a in end])
        self.tree=cKDTree(W[:,0])
    def closest(self,V):
        _,ind=self.tree.query(V);u=ind*self.delta
        for _ in range(4):
            v=u%(2*np.pi);x=self.curve(v);t=self.curve(v,nu=1);a=self.curve(v,nu=2);d=x-V
            den=(t*t+d*a).sum(axis=1)
            u-=np.clip((t*d).sum(axis=1)/np.maximum(den,1e-10),-self.delta,self.delta)
        return u%(2*np.pi)
    def geometry(self,u):
        v=u%(2*np.pi);x=self.curve(v);tu=normalized(self.curve(v,nu=1));ts=self.tan(v)
        conormal=normalized(ts-tu*np.sum(tu*ts,axis=1,keepdims=True));return x,conormal,normalized(np.cross(ts,tu))

def boundary_loop(E):
    hood={}
    for a,b in E:
        hood.setdefault(int(a),[]).append(int(b));hood.setdefault(int(b),[]).append(int(a))
    if any(len(x)!=2 for x in hood.values()):raise ArithmeticError("free boundary is not a regular cycle")
    first=next(iter(hood));res=[first];old=-1;now=first
    while True:
        after=next(i for i in hood[now] if i!=old)
        if after==first:break
        if after in res:raise ArithmeticError("non-simple boundary")
        res.append(after);old,now=now,after
    if len(res)!=len(hood):raise ArithmeticError(f"several boundary loops {len(res)}/{len(hood)}")
    return np.asarray(res)

def cut_cap(V,N,F,hardX,hardN,rim):
    u=rim.closest(V);x,co,rn=rim.geometry(u);d=V-x
    dh,ih=cKDTree(hardX).query(V)
    near=(np.linalg.norm(d,axis=1)<.29)&(np.sum(rn*N,axis=1)>.4)
    donor=(dh<.12)&(np.sum(N*hardN[ih],axis=1)>.55)
    level=np.where(near,np.einsum("ij,ij->i",d,co),np.where(donor,-.29,.29))
    if np.min(np.abs(level))<1e-13:raise ArithmeticError("ambiguous rim cut vertex")
    pos=level>0;Elen=len(V);all_edge=np.unique(edges(F),axis=0)
    cross=all_edge[pos[all_edge[:,0]]!=pos[all_edge[:,1]]]
    a,b=cross.T;frac=level[a]/(level[a]-level[b]);xx=V[a]+frac[:,None]*(V[b]-V[a])
    keys=cross[:,0]*Elen+cross[:,1]
    def cross_vertex(i,j):
        k=min(i,j)*Elen+max(i,j);z=int(np.searchsorted(keys,k))
        if z>=len(keys) or keys[z]!=k:raise ArithmeticError("missing crossing")
        return Elen+z
    new_faces=F[np.all(pos[F],axis=1)].tolist()
    for face in F[np.any(pos[F],axis=1)&~np.all(pos[F],axis=1)]:
        poly=[]
        for i,j in zip(face,np.roll(face,-1)):
            if pos[i]:poly.append(int(i))
            if pos[i]!=pos[j]:poly.append(cross_vertex(i,j))
        for k in range(1,len(poly)-1):new_faces.append([poly[0],poly[k],poly[k+1]])
    used,inv=np.unique(np.asarray(new_faces).ravel(),return_inverse=True)
    FF=inv.reshape(-1,3);VV=np.vstack([V,xx])[used]
    NN=np.vstack([N,normalized((1-frac[:,None])*N[a]+frac[:,None]*N[b])])[used]
    top,E,adj=topology(VV,FF)
    if (top["euler"],top["components"],top["overfull"])!=(1,1,0):raise ArithmeticError(f"free patch topology {top}")
    loop=boundary_loop(E);uu=rim.closest(VV[loop]);du=np.angle(np.exp(1j*(np.roll(uu,-1)-uu)))
    if np.sum(du)<0:loop=loop[::-1];uu=uu[::-1];du=np.angle(np.exp(1j*(np.roll(uu,-1)-uu)))
    if abs(du.sum()-2*np.pi)>1e-6:raise ArithmeticError("material edge winding")
    inc=np.maximum(du,1e-7);inc*=2*np.pi/inc.sum();ureg=(uu[0]+np.r_[0,np.cumsum(inc[:-1])])%(2*np.pi)
    rigid,_,nreg=rim.geometry(ureg);moved=np.linalg.norm(VV[loop]-rigid,axis=1)
    VV[loop]=rigid;NN[loop]=nreg
    uv=np.zeros((len(VV),2));uv[loop]=np.stack([np.cos(ureg),np.sin(ureg)],axis=-1)
    fixed=np.zeros(len(VV),dtype=bool);fixed[loop]=True;inside=np.where(~fixed)[0]
    L=diags(np.asarray(adj.sum(axis=1)).ravel())-adj
    uv[inside]=spsolve(L[inside][:,inside].tocsc(),adj[inside][:,loop]@uv[loop])
    a0=uv[FF[:,1]]-uv[FF[:,0]];b0=uv[FF[:,2]]-uv[FF[:,0]]
    area=a0[:,0]*b0[:,1]-a0[:,1]*b0[:,0];sg=1 if np.median(area)>0 else -1
    cr=np.cross(VV[FF[:,1]]-VV[FF[:,0]],VV[FF[:,2]]-VV[FF[:,0]])
    top.update(winding=float(du.sum()/(2*np.pi)),raw_backward_angle=float(np.min(du)),
               max_boundary_displacement=float(moved.max()),uv_orientation=sg,min_signed_uv_area=float(np.min(sg*area)),
               nonpositive_uv_faces=int(np.count_nonzero(sg*area<=0)),world_orientation_failures=int(np.count_nonzero((cr*NN[FF].mean(axis=1)).sum(axis=1)<=0)))
    return dict(V=VV,normal=NN,faces=FF,uv=uv,boundary=loop,material_u=ureg),top

def main(c,out):
    tick=time.perf_counter()
    archive_cap=archive("input-asymmetric.zip",c["cap"]);field=archive_cap(c["name"])
    A,X,N=field["centers"],field["hardX"],field["hardN"];Ri=float(field["R_inside"]);Ro=float(field["R_outside"])
    skin=UnequalPhysicalSkin(A,Ri,Ro)
    shoulder=archive("input-shoulder.zip",c["shoulder"])
    times=[];fields=[];positions=[]
    for i in range(9):
        data=shoulder(f"all-real-nonradial-shoulder-{i:02d}.npz")
        fields.append(data["W"][[1,2]])
        times.append(np.pi*i/32)
    fields=np.stack(fields);rim=RealRim(fields[0,0]);u=np.arange(rim.n)*rim.delta
    np.savez_compressed(out/"genuine-nine-time-hard-boundary-six-jets-and-exterior-buffer.npz",W=fields,material_u=u,
              radial_arclength=np.array([.015,.030]),time=times,hardX=X,hardN=N)
    reports=[]
    for j,(hh,shift) in enumerate(c["grids"]):
        raw,V,Nmesh,F,r=contour(skin,hh,np.asarray(shift))
        dist,nearest=cKDTree(X).query(V)
        np.savez_compressed(out/f"entire-coarse-physical-skin-{j}.npz",V=V,raw_xyz=raw,normal=Nmesh,faces=F,nearest_true_hard_id=nearest,nearest_true_hard_distance=dist)
        try:
            cap,s=cut_cap(V,Nmesh,F,X,N,rim)
            r["cap"]=s;np.savez_compressed(out/f"whole-free-cap-cartesian-and-registered-disk-{j}.npz",**cap)
        except ArithmeticError as exc:r["cut_error"]=str(exc)
        reports.append(r);print("WHOLE_COARSE_REGISTERED_CAP",j,json.dumps(r),flush=True)
        if "cap" in r and r["cap"]["nonpositive_uv_faces"]==0 and r["cap"]["world_orientation_failures"]==0:break
    result=dict(reports=reports,seconds=time.perf_counter()-tick,
                scope="Topology and stationary Cartesian positions on the actual implicit finite body. Nine hard two-jets come from the true shoulder; piecewise affine interior fit is a seed for the common-metric problem.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
