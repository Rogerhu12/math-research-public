"""Localize a retained whole-crown weak residual, then refine only its unresolved wall coordinate.

The fixed metric, epsilon, physical basis and all retained lower-wall, canal and roof
values are unchanged. No old full layout or terminal geometry is recomputed.
"""
from pathlib import Path
import gc,hashlib,json,sys,time
import numpy as np
from scipy.spatial import cKDTree
import r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts as geom
import r940_check_the_unsubtracted_weak_sphere_identity_on_fixed_physical_crown_spaces_and_successively_complete_initial_quadratures as weak

def getdata(z):
    return dict(J=z["physical_W"].transpose(1,0,2),N=z["N"],weights=z["weight"])
def cat(parts):
    return {key:np.concatenate([p[key] for p in parts]) for key in parts[0]}
def subset(z,i):
    return {key:val[i] for key,val in z.items()}
def analyze(data,centers,scales):
    J,N,w=data["J"],data["N"],data["weights"]
    radius,xi=weak.coordinates(J)
    u=radius[:,1:3];direction=(J[:,0]-geom.O)/radius[:,0,None]
    a=np.sum(N*direction,axis=1)
    C=a[:,None,None]*np.eye(2)[None]+u[:,:,None]*u[:,None,:]/a[:,None,None]
    D=xi[:,1:3]
    flux=np.einsum("nij,nja->nia",C,D)
    cofactor=np.stack((np.column_stack((-D[:,1,1],D[:,1,0])),
                       np.column_stack((D[:,0,1],-D[:,0,0]))),axis=1)
    ops=weak.physical_ops(J,weak.mask_jet(J),centers,scales)
    load=sum(ops[i+1].T@(w[:,None]*flux[:,i]) for i in range(2))
    energy=np.einsum("n,nia,nia->a",w,D,flux)
    diag=sum(np.asarray(ops[i+1].multiply(ops[j+1]).T@(w*C[:,i,j])).ravel() for i in range(2) for j in range(2))
    info=dict(points=len(J),area=float(sum(w)),coordinate_energies=energy.tolist(),
              piola_point_error=float(np.max(abs(flux-cofactor))),
              raw_weak_maximum=np.max(abs(load),axis=0).tolist(),
              initial_frame_error=float(np.max(abs(J[:,1:3]@J[:,1:3].transpose(0,2,1)-np.eye(2)))))
    return info,load,diag
def line(M,l,wl,which,centers,scales,order):
    F=M.frame(l);C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=F
    if which=="wall":
        raw=C+b[:,None]*geom.ey
        tangent=T+(a*m)[:,None]*geom.ey
        z=M.chart("wall",l,b,order=order)
    else:
        raw=geom.C0+(geom.S+geom.r)/geom.S*(P-geom.C0)
        tangent=((geom.S+geom.r)/geom.S*a)[:,None]*(T+m[:,None]*geom.ey)
        z=M.chart("canal",l,np.ones_like(l),order=order)
    radial=raw-geom.O;rho=np.linalg.norm(radial,axis=1);u=radial/rho[:,None]
    du=(tangent-u*np.sum(u*tangent,axis=1)[:,None])/rho[:,None]
    spherical=np.einsum("nax,nx->na",z["spherical_frame"],du)
    actual=np.einsum("nax,na->nx",z["W"][1:3].transpose(1,0,2),spherical)
    X=z["W"][0]-geom.O;rr=np.linalg.norm(X,axis=1);dr=np.sum(X*actual,axis=1)/rr
    den=rr+X[:,1]
    xid=(actual[:,[0,2]]*den[:,None]-X[:,[0,2]]*(dr+actual[:,1])[:,None])/den[:,None]**2
    d=z["W"][0][:,None,:]-centers[None,:,:]
    value=np.maximum(1-np.sum(d*d,axis=2)/scales[None,:]**2,0)**5
    mask=np.clip((z["W"][0][:,1]-.30)/.34,0,1)
    value*= (mask**3*(10-15*mask+6*mask*mask))[:,None]
    return value.T@(wl[:,None]*np.column_stack((-xid[:,1],xid[:,0])))
def new_upper_wall(M,l,wl,step,degree,order,out,index):
    q=[];v=[];w=[];nodes,weights=geom.rule(degree);b=M.frame(l)[5]
    for a,wa,h in zip(l,wl,b):
        edges=np.r_[.42,np.linspace(.64,h,max(1,int(np.ceil((h-.64)/step)))+1)]
        for lo,hi in zip(edges[:-1],edges[1:]):
            q.extend(np.full(degree,a));v.extend(lo+(hi-lo)*nodes);w.extend(wa*(hi-lo)*weights)
    q=np.array(q);v=np.array(v);w=np.array(w)
    z=M.chart("wall",q,v,order=order,pull_area=w)
    np.savez_compressed(out/("only-new-upper-wall-"+str(index)+".npz"),q=q,v=v,parameter_weight=w,**z)
    return getdata(z)
def mask_normalization(q,v,pw,l):
    j=np.searchsorted(l,q);t=np.clip((v-.30)/.34,0,1)
    d=30*t*t*(1-t)**2/.34
    wl=np.bincount(j[v<.30],weights=pw[v<.30],minlength=len(l))/.30
    val=np.bincount(j,weights=pw*d,minlength=len(l))/wl
    return wl,dict(minimum=float(min(val)),maximum=float(max(val)),maximum_error=float(max(abs(val-1))))
def main(cfg,registered,out):
    started=time.perf_counter();out.mkdir(exist_ok=True)
    base=np.load(registered/"fixed-initial-physical-basis.npz");centers=base["centers"];scales=base["scales"]
    old={p:np.load(registered/("new-fixed-initial-layout-3-"+p+".npz")) for p in ("wall","canal","roof")}
    q,v,pw=[old["wall"][k] for k in ("q","v","parameter_weight")]
    l=np.unique(q);wl,alias=mask_normalization(q,v,pw,l)
    M=geom.Initial(384)
    reference={p:getdata(old[p]) for p in old}
    parts={p:analyze(reference[p],centers,scales) for p in reference}
    edge_wall=line(M,l,wl,"wall",centers,scales,4)
    edge_roof=line(M,l,wl,"roof",centers,scales,4)
    stokes={"wall":edge_wall,"canal":edge_roof-edge_wall,"roof":-edge_roof}
    np.savez_compressed(out/"retained-layout-piola-and-boundary-decomposition.npz",
                       wall_load=parts["wall"][1],canal_load=parts["canal"][1],roof_load=parts["roof"][1],
                       wall_boundary=edge_wall,canal_boundary=edge_roof-edge_wall,roof_boundary=-edge_roof)
    diagnostic=dict(mask_derivative_normalization=alias,
                    part_errors={p:dict(**parts[p][0],stokes_difference=np.max(abs(parts[p][1]-stokes[p]),axis=0).tolist()) for p in parts},
                    wall_boundary_quadrature_points=len(l))
    print("CROWN_VERTICAL_DIAGNOSTIC",json.dumps(diagnostic),flush=True)
    (out/"diagnostic.json").write_text(json.dumps(diagnostic,indent=2)+"\n")
    lower=subset(reference["wall"],v<.42)
    held_load=parts["canal"][1]+parts["roof"][1]
    held_diag=parts["canal"][2]+parts["roof"][2]
    held_energy=np.array(parts["canal"][0]["coordinate_energies"])+np.array(parts["roof"][0]["coordinate_energies"])
    records=[]
    for i,spec in enumerate(cfg["new_vertical_rules"]):
        upper=new_upper_wall(M,l,wl,float(spec["maximum_vertical_step"]),int(spec["degree"]),int(spec["kernel_order"]),out,i)
        wall=cat([lower,upper]);info,load,diag=analyze(wall,centers,scales)
        total=held_load+load
        energies=held_energy+np.array(info["coordinate_energies"])
        rel=abs(total)/np.sqrt((held_diag+diag)[:,None]*energies[None,:])
        rec=dict(stage=i,rule=spec,wall=info,only_new_geometry_points=len(upper["J"]),
                 whole_raw_weak_maximum=np.max(abs(total),axis=0).tolist(),
                 whole_raw_weak_normalized_maximum=np.max(rel,axis=0).tolist(),
                 whole_coordinate_energies=energies.tolist(),
                 wall_stokes_difference=np.max(abs(load-edge_wall),axis=0).tolist())
        records.append(rec)
        np.savez_compressed(out/("fixed-basis-vertical-refinement-"+str(i)+".npz"),wall_load=load,whole_load=total,whole_energy=energies,whole_basis_diagonal=held_diag+diag)
        (out/"progress.json").write_text(json.dumps(dict(diagnostic=diagnostic,steps=records),indent=2)+"\n")
        print("CROWN_VERTICAL_RULE",json.dumps(rec),flush=True)
        del upper,wall;gc.collect()
    summary=dict(diagnostic=diagnostic,steps=records,fixed_epsilon=geom.eps,
                 fixed_initial_metric=True,fixed_basis_count=len(centers),source_artifact=16023007491,
                 retained_lower_wall_points=len(lower["J"]),old_layout_geometry_recomputed=0,
                 retained_canal_and_roof_points=sum(len(reference[p]["J"]) for p in ("canal","roof")),
                 terminal_solves=0,initial_residual_subtraction=False,
                 seconds=time.perf_counter()-started,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 scope="Locate and refine a specific unresolved wall-coordinate integration error; this is not a terminal isometry or a continuum nonexistence test.")
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("CROWN_VERTICAL_FINAL",json.dumps(summary),flush=True)
if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
