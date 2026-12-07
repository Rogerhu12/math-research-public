"""Calibrate the unsubtracted sphere-coordinate identity on one fixed initial crown.

No terminal geometry is solved. Two existing complete physical quadratures
are read as-is and finer complete quadratures are added. The material basis,
smoothing radius, initial metric, collar and physical origin are fixed.
"""
from pathlib import Path
import hashlib,json,sys,time,gc
import numpy as np
from scipy import sparse as sp
from scipy.spatial import cKDTree
import r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts as geom
import r940_integrate_both_full_initial_rolling_crown_layouts_and_verify_the_fixed_relative_smoothing_jets_and_open_cylindrical_collar as initial_driver

def mul(a,b):
    g=a*b[:,0,None]+b*a[:,0,None];g[:,0]=a[:,0]*b[:,0]
    g[:,3]+=2*a[:,1]*b[:,1];g[:,4]+=a[:,1]*b[:,2]+a[:,2]*b[:,1];g[:,5]+=2*a[:,2]*b[:,2]
    return g
def compose(v,value,first,second):
    z=first[:,None]*v;z[:,0]=value
    z[:,3:]+=second[:,None]*v[:,[1,1,2]]*v[:,[1,2,2]]
    return z
def sqrt_jet(v):
    q=np.sqrt(v[:,0]);return compose(v,q,.5/q,-.25/q**3)
def inverse(v):
    q=1/v[:,0];return compose(v,q,-q*q,2*q**3)
def coordinates(J):
    X=J.copy();X[:,0]-=geom.O
    x,y,z=X.transpose(2,0,1)
    radius=sqrt_jet(mul(x,x)+mul(y,y)+mul(z,z));den=inverse(radius+y)
    return radius,np.stack((mul(x,den),mul(z,den)),axis=2)
def mask_jet(J,lo=.30,hi=.64):
    y=J[:,:,1];t=np.clip((y[:,0]-lo)/(hi-lo),0,1)
    first=30*t*t*(1-t)**2/(hi-lo);second=60*t*(1-t)*(1-2*t)/(hi-lo)**2
    return compose(y,t**3*(10-15*t+6*t*t),first,second)
def physical_ops(J,mask,centers,scales):
    tree=cKDTree(J[:,0]);rows=[];cols=[]
    for col,(c,s) in enumerate(zip(centers,scales)):
        ids=tree.query_ball_point(c,s);rows.extend(ids);cols.extend([col]*len(ids))
    i=np.asarray(rows,int);j=np.asarray(cols,int);w=J[i,0]-centers[j];scale=scales[j]
    q=np.maximum(1-np.sum(w*w,axis=1)/scale**2,0)
    dw=-10*q[:,None]**4*w/scale[:,None]**2
    H=80*q[:,None,None]**3*w[:,:,None]*w[:,None,:]/scale[:,None,None]**4
    H-=10*q[:,None,None]**4*np.eye(3)[None]/scale[:,None,None]**2
    T=J[i,1:3];first=np.einsum("nij,nj->ni",T,dw);second=T@H@T.swapaxes(1,2)
    second=second[:,[0,0,1],[0,1,1]]+np.einsum("nij,nj->ni",J[i,3:],dw)
    e=mul(mask[i],np.column_stack((q**5,first,second)))
    return [sp.coo_matrix((e[:,k],(i,j)),shape=(len(J),len(centers))).tocsr() for k in range(6)]
def choose_centers(P,spacing,limit):
    distance=np.full(len(P),np.inf);indices=[]
    k=int(np.argmax(P[:,1]))
    while len(indices)<limit:
        indices.append(k);distance=np.minimum(distance,np.linalg.norm(P-P[k],axis=1))
        k=int(np.argmax(distance))
        if distance[k]<spacing:break
    return P[indices].copy(),dict(count=len(indices),remaining_cover=float(max(distance)),stopped_at_limit=len(indices)==limit)
def read_layout(folder,index):
    blocks=[np.load(folder/("complete-initial-crown-layout-"+str(index)+"-"+p+".npz")) for p in ("wall","canal","roof")]
    return dict(J=np.concatenate([z["physical_W"].transpose(1,0,2) for z in blocks]),
                N=np.concatenate([z["N"] for z in blocks]),weights=np.concatenate([z["weight"] for z in blocks]),
                labels=np.concatenate([np.full(len(z["weight"]),i) for i,z in enumerate(blocks)]))
def read_new(M,rule,out,index):
    n,degree,order=rule;blocks=[]
    for label,(patch,(q,v,w)) in enumerate(M.layout(n,degree)):
        z=M.chart(patch,q,v,order=order,pull_area=w)
        blocks.append(dict(J=z["physical_W"].transpose(1,0,2),N=z["N"],weights=z["weight"],labels=np.full(len(q),label)))
        np.savez_compressed(out/("new-fixed-initial-layout-"+str(index)+"-"+patch+".npz"),q=q,v=v,parameter_weight=w,**z)
    return {k:np.concatenate([a[k] for a in blocks]) for k in blocks[0]}
def evaluate(data,centers,scales):
    J,N,w=data["J"],data["N"],data["weights"]
    if np.min(w)<=0:raise ArithmeticError("Nonpositive whole-cap weight")
    radius,xi=coordinates(J);u=radius[:,1:3]
    direction=(J[:,0]-geom.O)/radius[:,0,None];a=np.sum(N*direction,axis=1)
    if min(a)<=0:raise ArithmeticError("Lost the fixed positive radial reference")
    identity=float(np.max(abs(1-np.sum(u*u,axis=1)-a*a)))
    mask=mask_jet(J);ops=physical_ops(J,mask,centers,scales);D=ops[1:3]
    C=a[:,None,None]*np.eye(2)[None]+u[:,:,None]*u[:,None,:]/a[:,None,None]
    flux=np.einsum("nij,nja->nia",C,xi[:,1:3])
    load=sum(D[i].T@(w[:,None]*flux[:,i]) for i in range(2))
    K=sum(D[i].T@D[j].multiply((w*C[:,i,j])[:,None]) for i in range(2) for j in range(2)).tocsr()
    energy=np.einsum("n,nia,nia->a",w,xi[:,1:3],flux)
    diag=np.maximum(K.diagonal(),1.e-30)
    relative=abs(load)/np.sqrt(diag[:,None]*energy[None,:])
    frame=float(np.max(abs(J[:,1:3]@J[:,1:3].transpose(0,2,1)-np.eye(2))))
    near=cKDTree(centers).query(J[J[:,0,1]>.31,0])[0]
    parts=[float(w[data["labels"]==i].sum()) for i in range(3)]
    info=dict(points=len(J),area=float(sum(w)),part_areas=parts,initial_orthonormal_error=frame,
        radial_identity_error=identity,min_radial_normal=float(min(a)),min_support=float(min(a*radius[:,0])),
        fixed_basis_functions=len(centers),basis_evaluation_entries=int(ops[0].nnz),
        largest_new_point_cover=float(max(near)),coordinate_energies=energy.tolist(),
        raw_weak_maximum=np.max(abs(load),axis=0).tolist(),
        raw_weak_normalized_maximum=np.max(relative,axis=0).tolist(),
        raw_weak_normalized_rms=np.sqrt(np.mean(relative**2,axis=0)).tolist(),
        minimum_basis_energy=float(min(diag)),raw_initial_subtraction_used=False)
    if frame>2.e-13 or identity>2.e-12:raise ArithmeticError(("Actual initial frame/radius chain",info))
    return info,K,load,radius,xi,mask
def main(cfg,registered,out):
    start=time.perf_counter();out.mkdir(exist_ok=True)
    fine=read_layout(registered,1)
    candidates=fine["J"][fine["J"][:,0,1]>.31,0]
    centers,cover=choose_centers(candidates,float(cfg["center_spacing"]),int(cfg["maximum_centers"]))
    scales=np.full(len(centers),float(cfg["physical_support"]))
    np.savez_compressed(out/"fixed-initial-physical-basis.npz",centers=centers,scales=scales)
    records=[];reference_area=None;profile=[]
    for stage in range(2+len(cfg["new_rules"])):
        if stage<2:
            data=read_layout(registered,stage);origin="retained actual full layout "+str(stage)
        else:
            spec=cfg["new_rules"][stage-2];M=geom.Initial(int(spec["profile_resolution"]))
            data=read_new(M,spec["rule"],out,stage)
            reference_area=initial_driver.true_area(M).tolist()
            profile.append(dict(stage=stage,position_velocity_acceleration=M.profile_derivative_check.tolist(),speed_error=M.speed_error))
            origin="new whole wall, canal and roof rule "+str(spec["rule"])
        info,K,load,radius,xi,mask=evaluate(data,centers,scales)
        info.update(stage=stage,origin=origin);records.append(info)
        sp.save_npz(out/("initial-weak-matrix-"+str(stage)+".npz"),K)
        np.savez_compressed(out/("initial-weak-rhs-and-full-material-fields-"+str(stage)+".npz"),
            raw_rhs=load,initial_six=data["J"],N=data["N"],weights=data["weights"],labels=data["labels"],
            radius=radius,sphere_coordinates=xi,hard_mask=mask)
        print("CROWN_RAW_WEAK_RULE",json.dumps(info),flush=True)
        (out/"progress.json").write_text(json.dumps(dict(steps=records,centers=cover,profile=profile),indent=2)+"\n")
        del data,K,load,radius,xi,mask;gc.collect()
    summary=dict(steps=records,centers=cover,profile=profile,independent_raw_area_parts=reference_area,
        fixed_initial_metric=True,fixed_epsilon=geom.eps,fixed_physical_basis=True,
        initial_subtraction_used=False,old_layouts_recomputed=0,new_terminal_geometry_solves=0,
        source_initial_artifact=16021846633,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Whole initial weak integration calibration only. No isometric terminal completion is asserted, and the excluded old terminal is never solved.")
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("CROWN_RAW_WEAK_FINAL",json.dumps(summary),flush=True)
if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
