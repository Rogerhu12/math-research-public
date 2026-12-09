"""Glue the full saved Darboux frame to a single regular curved pole and solve the actual position endpoints."""
from pathlib import Path
import json,time
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.spatial.transform import Rotation
from r940_solve_for_one_signed_parallel_world_direction_without_dividing_by_its_vertical_normal_on_the_actual_closed_meridian_disk import Prior,cart,prepare,edge,core
from r940_put_the_wider_certified_negative_curvature_surface_into_the_complete_returned_world_and_reprice_all_real_material_tangents import Added
OUT="closed-curved-pole-single-position-disk-from-the-returned-darboux-frames"

def source(clk,K,C):
    file,=Path("cartesian-pose").rglob("*.npz")
    with np.load(file) as f:
        t=f["t"];frame=f["frame"];z=f["state"];cent=f["world"][0].mean(axis=0)
    prior=Prior(clk,K,C);tfull=np.linspace(0,1,16001);wg=prior.warp(tfull)*np.exp(cart.radials(tfull**2,11)[:,0]@z[-11:]);ell=cumulative_simpson(wg,x=tfull,initial=0)
    ar=PchipInterpolator(tfull,ell)(t);u=np.arange(frame.shape[1])*2*np.pi/frame.shape[1]
    ca,sa=np.cos(u),np.sin(u);R=np.zeros((len(u),3,3));R[:,0,0]=ca;R[:,0,1]=sa;R[:,1,0]=-sa;R[:,1,1]=ca;R[:,2,2]=1
    A=frame[0]@R;U,sv,Bt=np.linalg.svd(A.mean(axis=0));O=U@Bt;Q=O@A.swapaxes(1,2)
    if np.any(np.linalg.det(Q)<0):raise ArithmeticError("inconsistent frame orientation")
    rot=Rotation.from_matrix(Q).as_rotvec()
    if core.norm(rot).max()>np.pi-.08:raise ArithmeticError("no common smooth principal logarithm")
    base=CubicSpline(ar,frame[:,:,:,0],axis=0);e0=O[:,0]*ca[:,None]+O[:,1]*sa[:,None];n0=O[:,2]
    slope=np.einsum("nij,nj->ni",Q,base(0,1))@n0
    hat=np.fft.rfft(slope)/len(slope)
    k0=np.array([hat[0].real,2*hat[2].real,-2*hat[2].imag])
    defect=float(np.max(abs(slope-k0[0]-k0[1]*np.cos(2*u)-k0[2]*np.sin(2*u))))
    return ar,frame[:,:,:,0],rot,O,k0,cent,dict(raw_length=float(ar[-1]),angle_spread=float(core.norm(rot).max()),removed_pole_curvature_remainder=defect,pole_shape_modes=k0.tolist(),initial_pole=cent.tolist())

def build(data,hard,setting,n,m):
    ar,frames,rot,O,k0,cent,stats=data;length,pheight,width,mix=setting
    s,w=core.panels(length,n);u=np.arange(m)*2*np.pi/m;inside=length-s;ga,ss,e=hard
    # Monotone arclength reparametrization with both endpoint slopes equal to one.
    native=s+(ar[-1]-length)*core.smooth(s/length)
    if np.any(np.diff(native)<=0):raise ArithmeticError("nonmonotone radial parameter")
    B=core.unit(CubicSpline(ar,core.resample(frames,m,axis=1),axis=0)(native))
    theta=core.resample(rot,m,axis=0);ch=1-core.smooth((s-.12)/(length*.68))
    rotmat=Rotation.from_rotvec((ch[:,None,None]*theta[None]).reshape(-1,3)).as_matrix().reshape(len(s),m,3,3)
    B=np.einsum("smij,smj->smi",rotmat,B)
    e0=O[:,0]*np.cos(u[:,None])+O[:,1]*np.sin(u[:,None]);ku=k0[0]+k0[1]*np.cos(2*u)+k0[2]*np.sin(2*u)
    # A genuine second-order Cartesian pole, including its two principal curvatures.
    kn=s[:,None]*ku;P0=np.cos(kn)[:,:,None]*e0[None]+np.sin(kn)[:,:,None]*O[:,2]
    a=core.smooth((s-.06)/width);T=core.unit((1-a[:,None,None])*P0+a[:,None,None]*B)
    # Taylor extension of the true open collar is used only by the soft blending window.
    hs=CubicSpline(ss,core.resample(e,m,axis=1),axis=0);j=1/48
    take=inside<j+mix;v=inside[take];x=np.clip(v,0,j);ext=hs(x)+np.maximum(v-j,0)[:,None,None]*hs(j,1)[None]
    b=core.smooth((v-1/64)/mix)
    T[take]=core.unit((1-b[:,None,None])*core.unit(ext)+b[:,None,None]*T[take])
    beta=core.smooth((s-.06)/width)*core.smooth((inside-1/64)/mix)
    return s,w,T,beta,core.resample(ga,m,axis=0),np.array([0.,pheight,0.])

def evaluate(data,hard,setting,n,m,clk,K,full=False):
    X=build(data,hard,setting,n,m);s=X[0];aa,T,W,root=core.close(*X)
    if root["lowest_jacobian"]<1e-6 or root["smallest_denominator"]<.01 or root["final_residual"]>1e-7:raise ArithmeticError(str(root))
    A,C2,N,geom=core.score(s,T,W);rads=core.free_radius(s,A,C2,clk,K)
    value=rads[-1].get("full_log_max")
    if value is None:
        # Even when the cap misses the Schur windows by more than 100%, use every Gram.
        c=np.sqrt(np.maximum(1e-20,(C2.max(axis=1)+C2.min(axis=1))/2));c[0]=1.
        p=A[1:]/c[1:,None];q=C2[1:]/c[1:,None]**2
        ev=np.linalg.eigvalsh(np.stack((np.stack((np.ones_like(p),p),axis=-1),np.stack((p,q),axis=-1)),axis=-2))
        value=float(np.abs(np.log(np.maximum(ev,1e-99))).max())
    return dict(setting=list(setting),root=root,geometry=geom,warp_feasible=rads[-1].get("upper") is not None,log_spectrum=value,rank=float(value+2*np.log(max(1,geom["focal"]))+8*np.log(max(1,geom["diameter_centered"]/10.1)))),(s,aa,T,W,N,rads)

def main():
    start=time.perf_counter();w,x,B,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();data=source(clk,K,C);hard=core.collar(C,clk,K)
    file,=Path("installed-wider").rglob("*.npz")
    with np.load(file) as z:sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S)
    base=data[-1]["raw_length"];rows=[];fail=[]
    for L in np.unique([base,.5*(base+6.222895),6.222895]):
        for h in np.unique([data[5][1],2.5,3.,3.6,4.2,4.8]):
            for width,mix in ((.65,.43),(1.3,.85)):
                setting=(float(L),float(h),width,mix)
                try:row,_=evaluate(data,hard,setting,62,100,clk,K);rows.append(row)
                except (ArithmeticError,np.linalg.LinAlgError) as e:fail.append(dict(setting=setting,error=str(e)))
    if not rows:raise ArithmeticError(fail[:4])
    sel=min(rows,key=lambda x:x["rank"]);fine,(s,aa,T,W,N,rads)=evaluate(data,hard,sel["setting"],155,232,clk,K,True);fine["sampled_closed_balls"]=core.ball_price(s,W,N,sh,clk)
    output=dict(seed=48394294971,source=data[-1],coarse=len(rows),failures=fail,selected=sel,independent=fine,seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",ell=s,world=W,meridian=T,normal=N,root=aa,setting=sel["setting"],pole_frame=data[3],pole_curvature=data[4],warp=rads[-1].get("coefficients",[]))
    Path(OUT+".json").write_text(json.dumps(dict(**output,all_coarse=rows),separators=(",",":"),allow_nan=False))
    print("SINGLE CURVED POLE WORLD FROM THE COMPLETE RETURNED FRAME",json.dumps(output,separators=(",",":"),allow_nan=False),flush=True)
if __name__=="__main__":main()
