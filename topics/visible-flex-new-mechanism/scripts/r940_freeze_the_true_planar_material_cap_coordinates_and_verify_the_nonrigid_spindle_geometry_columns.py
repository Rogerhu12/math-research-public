"""Freeze material cap coordinates on the true original plane and price the released cap."""
import ast,importlib.util,json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);data=Path(sys.argv[3])
for node in ast.parse(Path(cfg["jets"]).read_text()).body:
    if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in {"J","jj","smooth"}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg["jets"],"exec"))
ss=importlib.util.spec_from_file_location("actual_cap",cfg["kernel"]);mod=importlib.util.module_from_spec(ss);ss.loader.exec_module(mod)
old=np.load(next(data.rglob("complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz")))
new=np.load(next(data.rglob("complete-height-matched-closed-racetrack-hard-saddles-and-positive-spindle-caps.npz")))
W=new["world_six_global_rows"];nr,n=W.shape[:2];mid=(nr-1)//2
oldW=old["world_six_global_rows"];idx=new["fractional_original_row"];ix=np.rint(idx).astype(int)
R=float(new["spindle_R"]);h0=float(new["spindle_a"])/R;H=float(new["original_flat_reference_plane_height"]);t0=float(new["actual_cap_raise"])
r0,r1=.64,1.38
def material(x,z):
    r2=x*x+z*z;den=1+r2/(4*R*R)
    lat=(z/(R*den)).asin()
    t=x/(R*(1-r2/(4*R*R)));tv=t.v[...,0]
    theta=t.chain(np.arctan(tv),1/(1+tv*tv),-2*tv/(1+tv*tv)**2)
    w=J(np.ones_like(tv)).v
    more=r2.v[...,0]>r0*r0
    if more.any():
        rr=J.arr(r2.v[more]).sqrt()
        w[more]=(1-smooth((rr-r0)/(r1-r0))).v
    return lat.v,theta.v,w
raw=oldW[ix,:,0];rad=np.linalg.norm(raw[:,:,[0,2]],axis=-1)
active=(np.abs(np.abs(raw[:,:,1])-H)<1.e-9)&(rad<=r1+1.e-10)
rr,cc=np.nonzero(active)
assert np.max(abs(ix[rr]-idx[rr]))<1.e-11
ids=np.r_[rr*n+cc,nr*n,nr*n+1]
plane=np.concatenate([oldW[ix[rr],cc],old["pole_six"]])
true=np.concatenate([W[rr,cc],new["pole_six"]])
Nall=np.concatenate([new["world_normal"][rr,cc],np.array([[0.,-1,0.],[0.,1,0.]])])
x,z=J.arr(plane[:,:,0]),J.arr(plane[:,:,2]);lat,theta,w=material(x,z)
sign=np.sign(plane[:,0,1])
cache=dict(spindle_station_ids=ids,all_station_count=nr*n+2,material_latitude_six=lat,material_longitude_six=theta,
        true_rho_cutoff_six=w,physical_y_reflection_sign=sign,spindle_R=R,reference_aspect=h0,reference_height_shift=t0,
        true_polar_material_radius=np.hypot(plane[:,0,0],plane[:,0,2]),true_inner_radius=r0,true_outer_radius=r1,
        whole_global_ring_shape=[nr,n],original_planar_reference_artifact=16067485333,joined_physical_artifact=16079922324)
np.savez_compressed(out/"original-planar-spindle-cap-coordinates-and-true-cutoff-two-jets.npz",**cache)
obj=mod.ReleasedSpindleCaps(cache)
def rebuild(a,t):
    f,der=obj._field(a,np.arange(len(ids)));out=plane.copy()
    for k in range(3):
        d=f[:,:,k].copy()
        if k!=1:d-=plane[:,:,k]
        else:d[:,0]+=sign*t
        out[:,:,k]+=mod._product(w,d)
    return out
exact0=rebuild(h0,t0)
d0,hc,tc=obj.evaluate(h0,0,stations=ids)
base_error=np.linalg.norm(exact0-true,axis=-1).max(axis=0)
hard=cache["true_polar_material_radius"]<=r0+1.e-12
baseg=true[hard,1:3]@true[hard,1:3].swapaxes(1,2)
inv=np.linalg.inv(np.linalg.cholesky(baseg))
def geometry(W,N0):
    a,b=W[:,1],W[:,2];nn=np.cross(b,a);nn/=np.linalg.norm(nn,axis=1)[:,None]
    nn*=np.sign(np.einsum("ni,ni->n",nn,N0))[:,None]
    L=np.linalg.inv(np.linalg.cholesky(W[:,1:3]@W[:,1:3].swapaxes(1,2)))
    B=np.einsum("nki,ni->nk",W[:,3:],nn)[:,[0,1,1,2]].reshape(-1,2,2)
    kk=np.linalg.eigvalsh(L@B@L.swapaxes(1,2));X=W[:,0];c=X-.944*nn
    p=np.zeros_like(c);p[:,1]=np.clip(c[:,1],-3.16,3.16)
    return np.array([abs(kk).max(),np.linalg.norm(X,axis=1).max()*2,np.linalg.norm(c,axis=1).max()*2+1.888,-np.einsum("ni,ni->n",c-p,nn).min()])
whole=np.concatenate([W.reshape(-1,6,3),new["pole_six"]]);normals=np.r_[new["world_normal"].reshape(-1,3),Nall[-2:]]
free=np.ones(len(whole),bool);free[ids]=False;fixed_geometry=geometry(whole[free],normals[free])
# The two axes are actual material straight radii in the original horizontal plane.
rho=np.unique(np.r_[np.linspace(0,r0,257),np.linspace(r0,r1,1537)]);v=J(rho,1.);zero=J(np.zeros(len(rho)))
ax=[]
for X,Z in [(v,zero),(zero,v)]:
    l,p,b=material(X,Z)
    ac=dict(cache,spindle_station_ids=np.arange(len(rho)),all_station_count=len(rho),material_latitude_six=l,material_longitude_six=p,
            true_rho_cutoff_six=b,physical_y_reflection_sign=np.ones(len(rho)))
    ax.append((X,Z,mod.ReleasedSpindleCaps(ac),b))
def axis_lengths(h,t):
    result=[]
    for X,Z,o,b in ax:
        f,_=o._field(h,np.arange(len(rho)))
        x=X.v+mod._product(b,f[:,:,0]-X.v);z=Z.v+mod._product(b,f[:,:,2]-Z.v)
        y=f[:,:,1].copy();y[:,0]+=t;y=mod._product(b,y)
        result.append(simpson(np.sqrt(x[:,1]**2+y[:,1]**2+z[:,1]**2),x=rho))
    return np.array(result)
oldlen=axis_lengths(h0,t0)
audits=[];test=np.linspace(0,len(ids)-1,373).astype(int);ii=ids[test];rng=np.random.default_rng(9303)
for h in cfg["aspects"]:
    def balance(t):
        dd=axis_lengths(h,t0+t)-oldlen
        return dd[0]-dd[1]
    grid=np.linspace(-.3,.3,25);bl=np.array([balance(t) for t in grid]);roots=[]
    for j in range(len(grid)-1):
        if abs(bl[j])<1e-12:roots.append(grid[j])
        if bl[j]*bl[j+1]<0:roots.append(brentq(balance,grid[j],grid[j+1],xtol=6e-15))
    dh=min(roots,key=abs) if roots else 0.
    F,Kh,Kt=obj.evaluate(h,dh,stations=ids);actual=true+F
    chk=actual[hard,1:3]@actual[hard,1:3].swapaxes(1,2)
    gram=np.max(abs(np.linalg.eigvalsh(inv@chk@inv.swapaxes(1,2))-1))
    direct=np.linalg.norm(actual-rebuild(h,t0+dh),axis=-1).max(axis=0)
    step=.00015;da=.32;dt=-.061
    def fd(a):return obj.evaluate(h+a*da,dh+a*dt,stations=ii)[0]
    num=(fd(-2*step)-8*fd(-step)+8*fd(step)-fd(2*step))/(12*step)
    fd_error=np.linalg.norm(num-da*Kh[test]-dt*Kt[test],axis=-1).max(axis=0)
    prices=np.maximum(fixed_geometry,geometry(actual,Nall))
    rec=dict(aspect=h,height_delta=float(dh),equal_mirror_root=bool(roots),measured_mirror_difference=float(balance(dh)),hard_gram_error=float(gram),
             direct_rebuild_six_errors=direct.tolist(),mixed_parameter_FD_errors=fd_error.tolist(),whole_curvature=prices[0],whole_point_D=prices[1],
             whole_inner_ball_D=prices[2],whole_capsule_support=-prices[3])
    print("actual cap columns",json.dumps(rec),flush=True);audits.append(rec)
report=dict(active=len(ids),total=len(whole),native_reference_height=t0,old_physical_six_errors=base_error.tolist(),
            exact_base_zero=float(np.max(abs(d0))),parameter_domain=(0,float(obj.maximum_regular_aspect)),aspects=audits)
(out/"released-hard-spindle-parameter-audit.json").write_text(json.dumps(report,indent=2)+"\n")
assert max(base_error)<1e-8 and all(max(row["mixed_parameter_FD_errors"])<5e-7 and row["hard_gram_error"]<2e-10 for row in audits)
