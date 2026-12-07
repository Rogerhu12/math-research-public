"""Fit the actual complete twisted closing cap in a regular Cartesian material disk.

The initial Tutte chart is calibrated by one time-independent physical collar
transition. Every genuine hard time is pulled back by that same transition.
No original Wells skin, mesh path search, donor ODE or old complete-family solve
is repeated. Numerical fits and sampled geometric gates are reported separately.
"""
from pathlib import Path
import json
import sys
import time
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.interpolate import make_interp_spline
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.optimize import minimize
from free_disk import FourierHermiteDisk,ClampedDiskPoints,ClampedDiskGrid,window
import moving_geometry as geometry

HP=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
             [0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],
             [0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],float)


def save(path,data):
    path.write_text(json.dumps(data,indent=2)+"\n")


def named(root,filename):
    found=list(Path(root).rglob(filename))
    if len(found)!=1:raise ValueError((filename,len(found)))
    return found[0]


def wrap(u):
    return (np.asarray(u)+np.pi)%(2*np.pi)-np.pi


def fourier(u,modes,derivative=0):
    u=np.asarray(u,float)
    result=[np.ones_like(u) if derivative==0 else np.zeros_like(u)]
    for m in range(1,int(modes)+1):
        result.extend([m**derivative*np.cos(m*u+derivative*np.pi/2),
                       m**derivative*np.sin(m*u+derivative*np.pi/2)])
    return np.column_stack(result)


class GenuineBuffer:
    def __init__(self,W,u,s):
        self.u=np.asarray(u);self.s=np.asarray(s);self.delta=float(s[1]-s[0])
        h=self.delta
        traces=np.stack([W[0,:,0],h*W[0,:,1],h*h*W[0,:,3],
                         W[1,:,0],h*W[1,:,1],h*h*W[1,:,3]],axis=1)
        coeff=np.einsum("ujc,jk->ukc",traces,HP)
        self.spline=make_interp_spline(np.r_[u,u[0]+2*np.pi],
                         np.concatenate([coeff,coeff[:1]],axis=0),k=5,bc_type="periodic",axis=0)

    def eval(self,s,u):
        s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float))
        shape=s.shape;s=s.ravel();u=u.ravel()
        v=(s-self.s[0])/self.delta;angle=(u-self.u[0])%(2*np.pi)+self.u[0]
        c=self.spline(angle);cu=self.spline(angle,nu=1);cuu=self.spline(angle,nu=2)
        p=np.column_stack([v**k for k in range(6)])
        p1=np.column_stack([np.zeros_like(v)]+[k*v**(k-1)/self.delta for k in range(1,6)])
        p2=np.column_stack([np.zeros_like(v),np.zeros_like(v)]+
                           [k*(k-1)*v**(k-2)/(self.delta*self.delta) for k in range(2,6)])
        dot=lambda a,b:np.einsum("nk,nkc->nc",a,b)
        out=np.stack([dot(p,c),dot(p1,c),dot(p,cu),dot(p2,c),dot(p1,cu),dot(p,cuu)],axis=1)
        return out.reshape(shape+(6,3))


def canonical_chart(uv,boundary,material_u):
    uv=np.asarray(uv,float).copy();bd=np.asarray(boundary)
    if bd.dtype==bool:bd=np.flatnonzero(bd)
    bd=bd.astype(int).ravel();u=np.asarray(material_u,float).ravel()
    if len(u)==len(uv):u=u[bd]
    if len(u)!=len(bd):raise ValueError(("The true rim labels do not match",len(u),len(bd)))
    theta=np.arctan2(uv[bd,1],uv[bd,0])
    choices=[]
    for sign in (1,-1):
        off=np.angle(np.mean(np.exp(1j*(sign*theta-u))))
        error=float(np.max(abs(wrap(sign*theta-off-u))))
        choices.append((error,sign,off))
    error,sign,off=min(choices)
    if error>2e-8:raise ArithmeticError(("The retained UV circle has nontrivial unregistered labels",choices))
    uv[:,1]*=sign
    c=np.cos(off);s=np.sin(off)
    uv=uv@np.array([[c,-s],[s,c]])
    radii=np.linalg.norm(uv[bd],axis=1)
    if np.max(abs(radii-1))>2e-8:raise ArithmeticError("The actual retained boundary is not the unit material circle")
    return uv,bd,dict(label_error=error,orientation_adjustment=sign,angle_offset=float(off))


def calibrate_collar(V,uv,W,u,s,modes):
    buffer=GenuineBuffer(W,u,s)
    radius=np.linalg.norm(uv,axis=1);theta=np.arctan2(uv[:,1],uv[:,0])%(2*np.pi)
    ids=np.flatnonzero((radius>.86)&(radius<1-2e-7))
    X=V[ids];angle=theta[ids].copy();rr=radius[ids]-1
    B0=buffer.eval(np.full(len(ids),s[0]),angle)
    sigma=s[0]+np.sum((X-B0[:,0])*B0[:,1],axis=1)/np.sum(B0[:,1]**2,axis=1)
    sigma=np.clip(sigma,s[0],s[1])
    for iteration in range(9):
        Z=buffer.eval(sigma,angle);delta=Z[:,0]-X
        A=Z[:,1];B=Z[:,2]
        E=np.sum(A*A,axis=1);F=np.sum(A*B,axis=1);G=np.sum(B*B,axis=1)
        ds=np.sum(A*delta,axis=1);du=np.sum(B*delta,axis=1)
        det=E*G-F*F
        if np.any(det<=1e-14):raise ArithmeticError("The real hard buffer lost its material rank")
        step_s=(G*ds-F*du)/det;step_u=(E*du-F*ds)/det
        sigma-=np.clip(step_s,-.010,.010);angle-=np.clip(step_u,-.04,.04)
        sigma=np.clip(sigma,s[0]-.002,s[1]+.002)
    distance=np.linalg.norm(buffer.eval(sigma,angle)[:,0]-X,axis=1)
    good=(distance<.001)&(sigma>s[0]+.0002)&(sigma<s[1]-.0002)
    kept=int(np.sum(good))
    if kept<4*(2*modes+1):
        # A documented coordinate choice is still a valid fixed atlas. It need
        # not reproduce a nonsmooth piecewise-linear mesh chart exactly.
        possible=(distance<.004)&(sigma>s[0]+.0001)&(sigma<=s[1]+.0001)
        speed=-(sigma[possible]-s[0])/rr[possible]
        speed=speed[np.isfinite(speed)&(speed>0)]
        length=float(np.median(speed)) if len(speed) else 4.
        ac=np.zeros(2*modes+1);ac[0]=np.log(max(.10,length))
        zero=np.zeros_like(ac)
        chart=dict(log_minus_a=ac,b=zero.copy(),c=zero.copy(),d=zero.copy(),modes=modes)
        record=dict(valid_buffer_vertices=kept,fallback=True,constant_radial_speed=float(np.exp(ac[0])),
                    reason="Too few actual buffer vertices for a stable second-order Tutte calibration")
    else:
        th=theta[ids][good];dr=rr[good]
        Phi=fourier(th,modes)
        design=np.column_stack([dr[:,None]*Phi,.5*dr[:,None]**2*Phi])
        scale=np.maximum(np.linalg.norm(design,axis=0),1e-14)
        normalized=design/scale
        freq=np.r_[0.,np.repeat(np.arange(1,modes+1),2)]
        penalty=np.r_[1+.1*freq*freq,10*(1+.1*freq*freq)]
        reg=.003*np.diag(penalty)
        rhs=np.column_stack([sigma[good]-s[0],wrap(angle[good]-th)])
        coeff=np.linalg.lstsq(np.vstack([normalized,reg]),
                     np.vstack([rhs,np.zeros((len(penalty),2))]),rcond=1e-12)[0]/scale[:,None]
        k=2*modes+1;dense=fourier(u,modes)
        araw=dense@coeff[:k,0]
        positive=-araw[araw<0]
        median=float(np.median(positive)) if len(positive) else 4.
        clipped=np.clip(-araw,max(.03,.1*median),max(.10,10*median))
        ac=np.linalg.lstsq(dense,np.log(clipped),rcond=1e-12)[0]
        chart=dict(log_minus_a=ac,b=coeff[:k,1],c=coeff[k:,0],d=coeff[k:,1],modes=modes)
        pred=design@coeff
        record=dict(valid_buffer_vertices=kept,fallback=False,
             maximum_world_buffer_projection_error=float(np.max(distance[good])),
             coordinate_fit_rms=np.sqrt(np.mean((pred-rhs)**2,axis=0)).tolist(),
             raw_negative_radial_fraction=float(np.mean(araw<0)),
             smoothed_radial_speed_range=[float(np.exp(dense@ac).min()),float(np.exp(dense@ac).max())],
             maximum_second_radial_chart_coefficient=float(np.max(abs(dense@coeff[k:,0]))),
             maximum_second_angular_chart_coefficient=float(np.max(abs(dense@coeff[k:,1]))))
    # Compare every original physical trace, including those derived by the ODE
    # frame. The fitting function is a positional interpolation, not a silent
    # replacement of those retained derivatives.
    checks=[]
    for j,ss in enumerate(s):
        got=buffer.eval(np.full(len(u),ss),u)
        checks.append(np.max(abs(got-W[j]),axis=(0,2)).tolist())
    record["original_buffer_six_compatibility"]=checks
    record["scope"]="One fixed material atlas, calibrated only from the actual initial collar and reused at all actual times."
    return chart,record


def atlas_values(chart,u):
    m=chart["modes"];P=fourier(u,m);D=fourier(u,m,1)
    loga=P@chart["log_minus_a"];a=-np.exp(loga);au=a*(D@chart["log_minus_a"])
    b=P@chart["b"];bu=D@chart["b"]
    c=P@chart["c"];d=P@chart["d"]
    return a,b,c,d,au,bu


def pulled_hard_six(W,u,chart):
    a,b,c,d,au,bu=[x[:,None] for x in atlas_values(chart,u)]
    X,Fs,Fu,Fss,Fsu,Fuu=np.moveaxis(W,1,0)
    Fr=a*Fs+b*Fu
    Frr=a*a*Fss+2*a*b*Fsu+b*b*Fuu+c*Fs+d*Fu
    Fru=au*Fs+a*Fsu+bu*Fu+b*Fuu
    return np.stack([X,-Fr,Fu,Frr,-Fru,Fuu],axis=1)


def position_matrices(points,degree):
    B=ClampedDiskPoints(points,degree)
    bx,by=B.Bx,B.By;h=B.h
    outer=lambda A,C:np.einsum("pi,pj->pij",A,C,optimize=True).reshape(len(points),-1)
    A0=h[:,0,None]*outer(bx[0],by[0])
    Ax=h[:,1,None]*outer(bx[0],by[0])+h[:,0,None]*outer(bx[1],by[0])
    Ay=h[:,2,None]*outer(bx[0],by[0])+h[:,0,None]*outer(bx[0],by[1])
    return B,A0,Ax,Ay


def fit_positions(points,target,normals,base,degree,cfg,previous=None):
    B,A0,Ax,Ay=position_matrices(points,degree)
    n=len(points);k=(degree+1)**2
    f=np.arange(degree+1,dtype=float)
    order=(f[:,None]**2+f[None,:]**2).ravel()
    pre=1/np.sqrt(1+.005*order*order)
    ridge=float(cfg["coefficient_ridge"])*(1+order)
    wp=1/np.sqrt(n);wn=float(cfg["normal_weight"])/np.sqrt(n)
    target0=(target-base[:,0])*wp
    targetx=-np.sum(normals*base[:,1],axis=1)*wn
    targety=-np.sum(normals*base[:,2],axis=1)*wn
    rhs=np.r_[target0.ravel(),targetx,targety,np.zeros(3*k)]
    def matvec(x):
        C=np.asarray(x).reshape(k,3)*pre[:,None]
        return np.r_[(wp*(A0@C)).ravel(),wn*np.sum(normals*(Ax@C),axis=1),
                     wn*np.sum(normals*(Ay@C),axis=1),(ridge[:,None]*C).ravel()]
    def rmatvec(v):
        v=np.asarray(v).ravel()
        L=wp*A0.T@v[:3*n].reshape(n,3)
        L+=wn*Ax.T@(normals*v[3*n:4*n,None])
        L+=wn*Ay.T@(normals*v[4*n:5*n,None])
        L+=ridge[:,None]*v[5*n:].reshape(k,3)
        return (L*pre[:,None]).ravel()
    J=LinearOperator((len(rhs),3*k),matvec=matvec,rmatvec=rmatvec,dtype=np.dtype(float))
    x0=None
    if previous is not None:
        old=np.asarray(previous);p=old.shape[0]-1
        c=np.zeros(B.shape);c[:p+1,:p+1]=old
        x0=(c.reshape(k,3)/pre[:,None]).ravel()
    answer=lsmr(J,rhs,atol=2e-8,btol=2e-8,maxiter=int(cfg["linear_iterations"]),x0=x0)
    C=(answer[0].reshape(k,3)*pre[:,None]).reshape(B.shape)
    actual=base+B.eval(C)
    rec=dict(degree=degree,krylov_iterations=int(answer[2]),stop_code=int(answer[1]),
        reported_residual_norm=float(answer[3]),
        position_rms=float(np.sqrt(np.mean(np.sum((actual[:,0]-target)**2,axis=1)))),
        position_maximum=float(np.max(np.linalg.norm(actual[:,0]-target,axis=1))),
        normal_orthogonality_rms=float(np.sqrt(np.mean(np.r_[np.sum(normals*actual[:,1],axis=1)**2,
                                                    np.sum(normals*actual[:,2],axis=1)**2]))))
    return C,rec


def evaluate_geometry(C,lift,hardX,hardN,degree,grid,radius,limit,weights):
    axis=np.linspace(-1,1,int(grid))
    B=ClampedDiskGrid(axis,axis,degree);W=lift.eval(B.points)+B.eval(C)
    value,L,rec,hp,hn=geometry.objective(W[:,None,:,:],np.ones((len(W),1)),hardX,hardN,weights,
            radius=radius,diameter_limit=limit,outward_sign=-1,focal_growth="quadratic")
    return value,L[:,0],rec,B,W


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    light=np.load(named(root,cfg["mesh_member"]))
    data=np.load(named(root,cfg["hard_member"]))
    V=np.asarray(light["V"]);normal=np.asarray(light["normal"])
    uv,bd,registered=canonical_chart(light["uv"],light["boundary"],light["material_u"])
    hard=np.asarray(data["W"]);u=np.asarray(data["material_u"])
    s=np.asarray(data["radial_arclength"]);times=np.asarray(data["time"])
    hardX=np.asarray(data["hardX"]);hardN=np.asarray(data["hardN"])
    if hard.shape!=(9,2,1024,6,3) or hardX.shape!=hardN.shape:
        raise ValueError(("The actual retained hard fields differ",hard.shape,hardX.shape,hardN.shape))
    if max(np.max(abs(np.linalg.norm(normal,axis=1)-1)),np.max(abs(np.linalg.norm(hardN,axis=1)-1)))>1e-6:
        raise ArithmeticError("Actual normals are not unit vectors")
    chart,chart_record=calibrate_collar(V,uv,hard[0],u,s,int(cfg["chart_modes"]))
    target=np.stack([pulled_hard_six(row[0],u,chart) for row in hard])
    lifts=[FourierHermiteDisk(row,1.,maximum_mode=cfg["hard_modes"]) for row in target]
    errors=[L.boundary_error() for L in lifts]
    save(out/"actual-fixed-atlas-and-hard-six-compatibility.json",
         dict(registered=registered,chart=chart_record,all_actual_time_boundary_errors=errors,
              times=times.tolist(),source_s=s.tolist()))
    print("ACTUAL_FREE_CAP_FIXED_MATERIAL_ATLAS",json.dumps(dict(registered=registered,chart=chart_record,
              maximum_all_time_hard_six_error=max(e["maximum"] for e in errors))),flush=True)
    np.savez_compressed(out/"one-fixed-material-atlas-and-nine-actual-hard-two-jets.npz",
        **chart,material_u=u,time=times,radial_arclength=s,original_W=hard,
        cap_chart_hard_six=target,hardX=hardX,hardN=hardN)

    axis=np.linspace(-.985,.985,int(cfg["sample_axis"]))
    xx,yy=np.meshgrid(axis,axis,indexing="ij");mask=xx*xx+yy*yy<.985**2
    query=np.column_stack([xx[mask],yy[mask]])
    ids=np.unique(cKDTree(uv).query(query,k=1)[1])
    ids=ids[np.linalg.norm(uv[ids],axis=1)<.995]
    if len(ids)>int(cfg["maximum_samples"]):
        rng=np.random.default_rng(715421)
        ids=np.sort(rng.choice(ids,int(cfg["maximum_samples"]),replace=False))
    points=uv[ids];wanted=V[ids];norm=normal[ids]
    base=lifts[0].eval(points)
    C=None;history=[]
    for stage in cfg["stages"]:
        degree=int(stage["degree"])
        C,fit=fit_positions(points,wanted,norm,base,degree,cfg,C)
        held_grid=int(stage["held_grid"]);work_grid=int(stage["work_grid"])
        measured=evaluate_geometry(C,lifts[0],hardX,hardN,degree,held_grid,
               cfg["radius"],cfg["diameter_limit"],cfg["geometry_weights"])
        prefit=measured[2]
        if int(stage["geometry_iterations"])>0:
            work=evaluate_geometry(C,lifts[0],hardX,hardN,degree,work_grid,
                    cfg["radius"],cfg["diameter_limit"],cfg["geometry_weights"])
            B=work[3];base_work=lifts[0].eval(B.points)
            # This is a regularization to the fitted actual seed, not a metric
            # constraint and not an assumption that its old g must be retained.
            reference=base_work+B.eval(C)
            pre=B.coefficient_scale(float(cfg["physical_precondition_length"]))
            initial=C.copy()
            def fun(x):
                coeff=initial+x.reshape(B.shape)*pre
                W=base_work+B.eval(coeff)
                value,L,rec,hp,hn=geometry.objective(W[:,None,:,:],np.ones((len(W),1)),
                     hardX,hardN,cfg["geometry_weights"],radius=cfg["radius"],
                     diameter_limit=cfg["diameter_limit"],outward_sign=-1,focal_growth="quadratic")
                loads=L[:,0]
                diff=W[:,0]-reference[:,0]
                weight=float(cfg["seed_position_weight"])/len(W)
                value+=.5*weight*np.sum(diff*diff);loads[:,0]+=weight*diff
                return float(value),(B.transpose(loads)*pre).ravel()
            answer=minimize(fun,np.zeros(B.size),jac=True,method="L-BFGS-B",
                 options=dict(maxiter=int(stage["geometry_iterations"]),maxcor=20,maxls=30,ftol=1e-13,gtol=1e-8))
            C=initial+answer.x.reshape(B.shape)*pre
            fit["new_geometry_iterations"]=int(answer.nit);fit["new_geometry_evaluations"]=int(answer.nfev)
            fit["geometry_message"]=str(answer.message)
            measured=evaluate_geometry(C,lifts[0],hardX,hardN,degree,held_grid,
                    cfg["radius"],cfg["diameter_limit"],cfg["geometry_weights"])
        record=dict(fit=fit,before_geometry=prefit,independent_geometry=measured[2],
                    held_points=len(measured[3].points),
                    entire_cap_closed_with_hard_donor=True,
                    geometric_validity_claimed=False,shared_metric_family_claimed=False)
        history.append(record)
        np.savez_compressed(out/f"actual-free-cap-degree-{degree}.npz",coeff=C,degree=degree,
            points=measured[3].points,six=measured[4],hardX=hardX,hardN=hardN,
            source_uv=uv,source_V=V,source_faces=light["faces"],source_boundary=bd,
            **chart,original_hard_W=hard,cap_chart_hard_six=target,material_u=u,time=times,
            radial_arclength=s)
        save(out/f"actual-free-cap-degree-{degree}.json",record)
        print("ACTUAL_WHOLE_FREE_CAP_FIT_AND_GEOMETRY",json.dumps(record),flush=True)
        save(out/"progress.json",dict(stages=history,seconds=time.perf_counter()-began))
    summary=dict(seconds=time.perf_counter()-began,original_mesh_vertices=len(V),
       original_boundary_vertices=len(bd),fit_vertices=len(ids),actual_fixed_atlas=chart_record,
       maximum_all_time_hard_six_error=max(e["maximum"] for e in errors),stages=history,
       original_Wells_skins_recomputed=0,original_mesh_paths_recomputed=0,
       old_moving_disk_family_solve_repeated=0,hard_geometry_changed=False,
       one_atlas_used_at_all_times=True,whole_closed_isometric_family_claimed=False)
    save(out/"summary.json",summary)
    print("ACTUAL_WHOLE_FREE_CARTESIAN_CAP_FIT_FINAL",json.dumps(summary),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
