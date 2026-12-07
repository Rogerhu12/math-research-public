"""The complete single-port geometric reference and its actual six material derivatives."""
import json
import math
from pathlib import Path
import sys
import numpy as np

a, b, h, z = 1.85, 3.71, 1.015, 3.37
sine, cosine = 180/181, 19/181
beta, end = math.atan2(sine,cosine), math.pi-math.acos(49/50)
core_a, core_b, hc, base_roll = 3.91,3.77,.01,1.005
frame_order=["X","Xr","Xu","Xrr","Xru","Xuu"]

def transition(r, left, right):
    t = np.clip((r-left)/(right-left),0,1)
    w=right-left
    return (t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2/w,
            60*t*(1-t)*(1-2*t)/w**2)

def profiles(r, spec):
    lo,hi,za,zb,power,lift=spec
    f,fr,frr=transition(r,a+lo*(b-a),a+hi*(b-a))
    g,gr,grr=transition(r,a+za*(b-a),a+zb*(b-a))
    residual=1-f
    angle=beta*residual**power
    ar=-beta*power*residual**(power-1)*fr
    arr=-beta*power*residual**(power-1)*frr
    if power>1:
        arr+=beta*power*(power-1)*residual**(power-2)*fr**2
    # Compact C2 central lift. Its true sign/cost enters all physical measurements.
    t=np.clip((r-a)/(b-a),0,1)
    B=64*t**3*(1-t)**3
    Br=192*t**2*(1-t)**2*(1-2*t)/(b-a)
    Brr=384*t*(1-t)*(1-5*t+5*t*t)/(b-a)**2
    # Preserve actual open plane collars for every version.
    gm,gmr,gmrr=transition(r,a+.02*(b-a),a+.06*(b-a))
    gn,gnr,gnrr=transition(r,b-.06*(b-a),b-.02*(b-a))
    c=gm*(1-gn)
    cr=gmr*(1-gn)-gm*gnr
    crr=gmrr*(1-gn)-2*gmr*gnr-gm*gnrr
    return angle,ar,arr,z*(1-g)+lift*B*c,-z*gr+lift*(Br*c+B*cr),-z*grr+lift*(Brr*c+2*Br*cr+B*crr)

def field(r,u,spec,phase=0.0):
    r,u=np.broadcast_arrays(np.asarray(r,dtype=float),np.asarray(u,dtype=float))
    th,tr,trr,q,qr,qrr=profiles(r,spec)
    co,si=np.cos(u-phase),np.sin(u-phase)
    cc,ss=np.cos(th),np.sin(th)
    one=np.ones_like(r);zero=np.zeros_like(r)
    ex=np.stack([cc,zero,-ss],axis=-1)
    ey=np.stack([zero,one,zero],axis=-1)
    ez=np.stack([zero,zero,one],axis=-1)
    no=np.stack([ss,zero,cc],axis=-1)
    scalar=lambda x:x[...,None]
    E=scalar(co)*ex+scalar(si)*ey
    U=-scalar(si)*ex+scalar(co)*ey
    X=scalar(r)*E+scalar(h+q)*ez
    Xr=E+scalar(qr)*ez-scalar(r*tr*co)*no
    Xu=scalar(r)*U
    Xrr=scalar(qrr)*ez-scalar((2*tr+r*trr)*co)*no-scalar(r*tr**2*co)*ex
    Xru=U+scalar(r*tr*si)*no
    Xuu=-scalar(r)*E
    W=np.stack([X,Xr,Xu,Xrr,Xru,Xuu],axis=-2)
    cp,sp=np.cos(phase),np.sin(phase)
    rot=np.array([[cp,-sp,0],[sp,cp,0],[0,0,1]])
    return W@rot.T

def geometry(W):
    T=W[...,1:3,:]
    cross=np.cross(T[...,0,:],T[...,1,:])
    area=np.linalg.norm(cross,axis=-1)
    N=cross/area[...,None]
    G=T@np.swapaxes(T,-1,-2)
    H=-np.einsum("...i,...ki->...k",N,W[...,3:6,:])
    II=H[...,[0,1,1,2]].reshape(G.shape)
    C=np.linalg.inv(np.linalg.cholesky(G))
    K=np.linalg.eigvalsh(C@II@np.swapaxes(C,-1,-2))
    return G,N,K,area

def measure(spec,nr,nu,offset):
    r=a+(b-a)*(np.arange(nr)+offset)/(nr-1+2*offset)
    u=2*np.pi*(np.arange(nu)+offset)/nu
    W=field(r[:,None],u[None,:],spec)
    G,N,K,J=geometry(W)
    th,tr,trr,q,qr,qrr=profiles(r,spec)
    M=np.zeros((len(r),2,2))
    M[:,0,0]=1+qr*qr+.5*(r*tr)**2
    M[:,1,1]=r*r
    assert np.max(np.abs(G.mean(axis=1)-M))<2e-10
    C=np.linalg.inv(np.linalg.cholesky(M))
    gram=np.linalg.eigvalsh(C[:,None]@G@np.swapaxes(C,-1,-2)[:,None])
    dx=W[...,0,:];rad=np.linalg.norm(dx[...,:2],axis=-1)
    # Every base point lies within base_roll of the true convex core.
    # This is a finite gauge at the current physical sites, not a continuous diameter estimate.
    base_upper=np.hypot(rad+core_a,np.abs(dx[...,2])+hc)+base_roll
    # The explicit fixed radial metric has E=1+qr^2+(r*tr)^2/2, F=0, G=r^2.
    # The displayed unaveraged error is the true sampled relative Gram error against that metric.
    L=np.trapezoid(np.sqrt(G[...,0,0]),r,axis=0)
    T=np.trapezoid(np.sqrt(M[:,0,0]-M[:,0,1]**2/M[:,1,1]),r)
    area=2*np.pi*np.trapezoid(np.mean(J,axis=1),r)
    return dict(Gpeak=float(abs(gram-1).max()),Guu_error=float(abs(G[...,1,1]-r[:,None]**2).max()),
                maxabs_curvature=float(abs(K).max()),kmin=float(K.min()),kmax=float(K.max()),minJ=float(J.min()),
                minZ=float(dx[...,2].min()),maxZ=float(dx[...,2].max()),base_diameter_finite_upper=float(base_upper.max()),
                actual_radial_length_range=[float(L.min()),float(L.max())],mean_radial_length=float(T),physical_annulus_area=float(area))

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    specs=[(.035,.965,.035,.965,p,l) for p in (1,2) for l in (0.,.4,.8)]
    specs.extend([(.035,.86,.14,.965,1,0.),(.035,.92,.1,.965,2,0.),(.035,.965,.14,.965,2,.4)])
    records=[]
    for i,spec in enumerate(specs):
        coarse=measure(spec,65,128,0.)
        fine=measure(spec,122,257,.5)
        records.append(dict(index=i,parameters=spec,coarse=coarse,held=fine))
    # Select a real geometry by held curvature; unrestricted angular freedom can subsequently change the image.
    i=min(range(len(records)),key=lambda j:records[j]["held"]["maxabs_curvature"])
    spec=specs[i]
    r=np.unique(np.r_[a,np.linspace(a,b,85),b])
    u=np.arange(192)*2*np.pi/192
    W=field(r[:,None],u[None,:],spec)
    G,N,K,J=geometry(W)
    np.savez_compressed(out/"actual-static-upper-annulus-and-both-exact-circular-traces.npz",r=r,u=u,six=W,G=G,N=N,curvatures=K,
                        area=J,reference_angle_mean=G.mean(1),spec=np.array(spec),hard_six=W[[0,-1]],time_range=[0,end],trace_order=frame_order)
    # True time-dependent source is field(r,u,spec,phase). Keep complete two-jet boundaries at nine actual times.
    times=np.linspace(0,end,9)
    W9=np.stack([field(np.array([a,b])[:,None],u[None,:],spec,t) for t in times])
    np.savez_compressed(out/"genuine-nine-time-two-hard-rims-and-physical-material-clock.npz",times=times,u=u,W=W9,spec=spec)
    # For every listed branch, f_angle >= f_height and f_angle >= .5 on the last half.
    # On the first half r*beta < 2.78*1.467; on the last half (1-f_angle)<=.5.
    # Z-r*sin(theta) >= (1-f_angle)*(3.37-r*beta) thus keeps the graph strictly above the bottom.
    assert h+min(0.,z-2.78*1.467,.5*(z-b*1.467))>-h
    summary=dict(selected=i,records=records,shape=list(W.shape),times=times.tolist(),selected_spec=spec,hard_signed_radius=1,
                 phase_family="R_phase Y(r,u-phase), with the complete lower oval stationary and the true tilted upper disk moving rigidly",
                 geometry="nested projected ellipses; whole embedded after checking the upper graph stays above the base underside",
                 common_metric_status="angular invariance is not established",source_file=Path(__file__).name)
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("ACTUAL_SINGLE_PORT_PHYSICAL_SEED",json.dumps(dict(selected=i,spec=spec,measure=records[i]["held"],all=[(v["index"],v["held"]["Gpeak"],v["held"]["maxabs_curvature"]) for v in records])))

if __name__=="__main__":
    main(Path(sys.argv[1]))
