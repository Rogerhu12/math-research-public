"""Carry both entire material sleeves by their true moving boundary frames and compare complete worlds."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_move_both_marked_polar_disks_by_independent_screw_pitches_and_extend_their_exact_spherical_metrics_to_actual_spindle_trials as screw


wide = screw.wide
Jet = screw.Jet


def apply_matrix(matrix, vec):
    return np.einsum("...ij,...j->...i", matrix, vec)


def tangential_frame(P):
    e = P[1]/np.linalg.norm(P[1], axis=-1)[:,None]
    n = np.cross(e, P[2])
    n /= np.linalg.norm(n, axis=-1)[:,None]
    return np.stack((e, np.cross(n,e), n), axis=-1)


def true_cap(donor, fallback, coef, plan, end, t, theta, angles, pole):
    h, R = donor.parameters(t)[end]
    S = donor.cap.S
    side = 2*end-1
    time = t*t*(3-2*t)
    H = (1-time)*h + time*plan[0][end]
    H0 = (1-time)*h + time*fallback[end]
    p = S*plan[1][end]*time
    alpha, beta = screw.offsets.time_vector(t,coef)[end,0]
    az = Jet(side*angles-donor.cap.phase[end], 0.,side)
    th = Jet(np.broadcast_to(theta,angles.shape), -side/S,0.)
    tilts = (Jet(alpha),Jet(beta))
    unit = screw.offsets.tilt((th.sin()*az.cos(), th.sin()*az.sin(), th.cos()), *tilts)
    center = screw.offsets.tilt((Jet(0.),Jet(0.),Jet(1.)), *tilts)
    Y,_ = screw.pitched(S,H,p,unit)
    o,F = screw.pitched(S,H,p,center)
    _,F0 = screw.pitched(S,H0,0.,center)
    Y[0] -= o[0]
    Y = Y @ (R @ F0 @ F.T).T
    Y[0] += pole
    return Y


def fourier_jet(full_grid, angles, bandwidth):
    """Recover the first two u derivatives from smooth closed rim functions."""
    modes = np.arange(-bandwidth,bandwidth+1)
    coeff = np.fft.fft(full_grid,axis=0)[modes]/len(full_grid)
    E = np.exp(1j*np.outer(angles,modes))
    flat = coeff.reshape(len(modes),-1)
    return [((E*(1j*modes)**j)@flat).real.reshape((len(angles),)+full_grid.shape[1:]) for j in range(3)]


def geometry_at_rim(initial, moving):
    frame = tangential_frame(moving) @ np.swapaxes(tangential_frame(initial),-1,-2)
    delta = moving[3]-apply_matrix(frame, initial[3])
    return frame,delta


def sqrt_jet(v):
    root=np.sqrt(v.a[0])
    return v.chain(root,.5/root,-.25/root**3)


def analytic_donor_fields(donor,fallback,coef,plan,end,t,theta,az,pole):
    """Evaluate actual position, unsaturated unit material frame, and meridian acceleration jets."""
    h,R=donor.parameters(t)[end]
    S=donor.cap.S
    side=2*end-1
    time=t*t*(3-2*t)
    H=(1-time)*h+time*plan[0][end]
    H0=(1-time)*h+time*fallback[end]
    p=S*plan[1][end]*time
    alpha,beta=screw.offsets.time_vector(t,coef)[end,0]
    ab=(Jet(alpha),Jet(beta))
    cb,sb=az.cos(),az.sin()
    ct,st=theta.cos(),theta.sin()
    one=Jet(np.ones_like(az.a[0]))
    zero=one*0.
    vec=screw.offsets.tilt((st*cb,st*sb,ct*one),*ab)
    vt=screw.offsets.tilt((ct*cb,ct*sb,(-1.)*st*one),*ab)
    vb=screw.offsets.tilt(((-1.)*st*sb,st*cb,zero),*ab)
    X,y,z=vec
    eta=X.asin()
    v=(y/z).atan()
    cs=eta.cos()
    A=S*cs
    root=sqrt_jet(A*A-p*p)
    rad=H*root
    rp=-(S*S*H)*X*cs/root
    j=sqrt_jet(S*S-rp*rp)
    Zp=rad*j/(H*A)
    bp=-(p*H)*Zp/(rad*rad)
    x=eta.a[0]
    v0=screw.derivatives(x,S,H,p)
    q=x[...,None]*(1+screw.nodes)/2
    integrands=screw.derivatives(q,S,H,p)
    Z=eta.chain(x*np.sum(integrands[4]*screw.weights,axis=-1)/2,v0[4],v0[5])
    b=eta.chain(x*np.sum(integrands[6]*screw.weights,axis=-1)/2,v0[6],v0[7])
    phase=v/H+b
    e0=(one,zero,zero)
    er=(zero,phase.sin(),phase.cos())
    ev=(zero,phase.cos(),(-1.)*phase.sin())
    U=[(Zp*e0[i]+rp*er[i]+rad*bp*ev[i])/S for i in range(3)]
    V=[(p*e0[i]+rad/H*ev[i])/A for i in range(3)]
    N=[j/S*er[i]+p*rp/(S*A)*ev[i]-rad*rp/(H*S*A)*e0[i] for i in range(3)]
    def basis_coeff(vec):
        return vec[0]/cs,(z*vec[1]-y*vec[2])/(cs*cs)
    xt,vtan=basis_coeff(vt)
    xb,vbeta=basis_coeff(vb)
    ac=-side*xt
    bc=(-side/S)*A*vtan
    au=(side*xb)/st
    bu=(side*A*vbeta)/(S*st)
    Es=[ac*U[i]+bc*V[i] for i in range(3)]
    Eu=[au*U[i]+bu*V[i] for i in range(3)]
    b22=(-1.)*rad*j/(H*H*S*A*A)
    b12=(p*one)/(H*A*A)
    b11=(1/(S*S)+b12*b12)/b22
    bn=ac*ac*b11+2*ac*bc*b12+bc*bc*b22
    Hss=[bn*v for v in N]
    center=screw.offsets.tilt((Jet(0.),Jet(0.),Jet(1.)),*ab)
    center_position,F=screw.pitched(S,H,p,center)
    _,F0=screw.pitched(S,H0,0.,center)
    O=R@F0@F.T
    def world(a):
        return np.stack([v.a for v in a],axis=-1)@O.T
    position=world([Z+p*v,rad*phase.sin(),rad*phase.cos()-H*np.sqrt(S*S-p*p)])
    position[0]+=pole-center_position[0]@O.T
    # Both material frames have the same orientation. Their product still has determinant +1.
    return position,np.stack([world(Es),world(Eu),world(N)],axis=-1),world(Hss)


def analytic_frame_at_rim(donor,fallback,coef,plan,end,t,theta,angles):
    side=2*end-1
    th=Jet(np.full_like(angles,theta))
    az=Jet(side*angles-donor.cap.phase[end],side,0.)
    _,frame,radial_acc=analytic_donor_fields(donor,fallback,coef,plan,end,t,th,az,np.zeros(3))
    return frame[[0,1,3]], radial_acc[[0,1,3]]


def product_difference(initial,moving):
    A,X=initial
    B,Y=moving
    def tr(arr):
        return np.swapaxes(arr,-1,-2)
    L=np.stack((B[0]@tr(A[0]),B[1]@tr(A[0])+B[0]@tr(A[1]),
                B[2]@tr(A[0])+2*B[1]@tr(A[1])+B[0]@tr(A[2])))
    D=np.stack((Y[0]-apply_matrix(L[0],X[0]),
                Y[1]-apply_matrix(L[1],X[0])-apply_matrix(L[0],X[1]),
                Y[2]-apply_matrix(L[2],X[0])-2*apply_matrix(L[1],X[1])-apply_matrix(L[0],X[2])))
    return L,D


def radial_coefficients(x, width, keep, scale):
    """Six-jet scalar weights, with signed x=s-b and widths in physical material arclength."""
    sign = -1. if np.min(x)<0 else 1.
    if np.any(sign*x<0):
        raise ValueError("a taper crossed its own hard rim")
    q = Jet(x,1.,0.)
    gate = wide.smooth_cut(q*sign, keep,width).a
    # The quadratic jet at the rim is retained, with bounded amplitude further out.
    f = (.5*q*q/(1+q*q/(scale*scale))).a
    return gate, f


def prepare_rims(z, donor, coef, plan, fallback, cfg):
    angles, whole_inverse = np.unique(z["u"], return_inverse=True)
    sample = 2*np.pi*np.arange(cfg["frame_angles"])/cfg["frame_angles"]
    bands = cfg["frame_bandwidth"]
    hard_error = np.zeros(6)
    seam_error = np.zeros(6)
    spectral_error = 0.
    frames = []
    for end in (0,1):
        side=2*end-1
        cut=donor.verified
        b=side*(donor.cap.pole-donor.cap.S*cut)
        xall=z["s"]-b
        inside=np.flatnonzero((side*xall>0)&(abs(xall)<donor.cap.S*cut))
        if not len(inside):
            raise ValueError("missing true hard disk")
        hard_ids=inside[::max(1,len(inside)//180)]
        hard_angles=z["u"][hard_ids]
        hard_theta=(donor.cap.pole-side*z["s"][hard_ids])/donor.cap.S
        grid0=true_cap(donor,fallback,coef,plan,end,0.,cut,sample,z["poles"][0,end])
        B0=true_cap(donor,fallback,coef,plan,end,0.,cut,angles,z["poles"][0,end])
        initial_native=analytic_frame_at_rim(donor,fallback,coef,plan,end,0.,cut,angles)
        records=[]
        for it,t in enumerate(z["times"]):
            pole=z["poles"][it,end]
            check=true_cap(donor,fallback,coef,plan,end,t,hard_theta,hard_angles,pole)
            hard_error=np.maximum(hard_error,abs(check-z["jets"][it][:,hard_ids]).max(axis=(1,2)))
            if t==0:
                records.append(None)
                continue
            moving=true_cap(donor,fallback,coef,plan,end,t,cut,sample,pole)
            Bt=true_cap(donor,fallback,coef,plan,end,t,cut,angles,pole)
            Lgrid,Dgrid=geometry_at_rim(grid0,moving)
            Lcheck,Dcheck=geometry_at_rim(B0,Bt)
            current_native=analytic_frame_at_rim(donor,fallback,coef,plan,end,t,cut,angles)
            LF,DF=product_difference(initial_native,current_native)
            if it in (1,len(z["times"])-1):
                spectral=fourier_jet(Lgrid,angles,bands)+fourier_jet(Dgrid,angles,bands)
                spectral_error=max(spectral_error,max(float(abs(v-w).max()) for v,w in zip(list(LF)+list(DF),spectral)))
            test=np.zeros(6)
            test[1]=abs(apply_matrix(LF[0],B0[1])-Bt[1]).max()
            test[2]=abs(apply_matrix(LF[0],B0[2])-Bt[2]).max()
            test[3]=abs(apply_matrix(LF[0],B0[3])+DF[0]-Bt[3]).max()
            test[4]=abs(apply_matrix(LF[0],B0[4])+apply_matrix(LF[1],B0[1])-Bt[4]).max()
            test[5]=max(abs(LF[0]-Lcheck).max(),abs(DF[0]-Dcheck).max())
            seam_error=np.maximum(seam_error,test)
            records.append((Bt,np.stack(LF),np.stack(DF)))
        frames.append((xall,B0,records))
    return ((whole_inverse,frames),dict(hard=hard_error.tolist(),seam=seam_error.tolist(),
                analytic_against_independent_Fourier=spectral_error))


def finite_correction(z, prepared, params):
    correction=np.zeros_like(z["jets"])
    inverse,frames=prepared
    largest=[0.,0.]
    for end,(xall,B0,records) in enumerate(frames):
        side=2*end-1
        width,keep,scale=params[end]
        ids=np.flatnonzero((side*xall<=0)&(abs(xall)<width))
        if not len(ids):
            raise ValueError("missing adjacent sleeve")
        gate,f=radial_coefficients(xall[ids],width,keep,scale)
        inv=inverse[ids]
        old=z["jets"][0][:,ids]
        dX=old[0]-B0[0,inv]
        Xu=old[2]-B0[2,inv]
        Xuu=old[5]-B0[5,inv]
        for it,record in enumerate(records):
            if record is None:
                continue
            Bt,LF,DF=record
            L,Lu,Luu=LF[:,inv]
            D,Du,Duu=DF[:,inv]
            bot=Bt[:,inv]
            Y=np.empty_like(old)
            Y[0]=bot[0]+apply_matrix(L,dX)+f[0,:,None]*D
            Y[1]=apply_matrix(L,old[1])+f[1,:,None]*D
            Y[2]=bot[2]+apply_matrix(Lu,dX)+apply_matrix(L,Xu)+f[0,:,None]*Du
            Y[3]=apply_matrix(L,old[3])+f[3,:,None]*D
            Y[4]=apply_matrix(Lu,old[1])+apply_matrix(L,old[4])+f[1,:,None]*Du
            Y[5]=(bot[5]+apply_matrix(Luu,dX)+2*apply_matrix(Lu,Xu)
                  +apply_matrix(L,Xuu)+f[0,:,None]*Duu)
            diff=screw.caps.polar.multiply(gate,Y-z["jets"][it][:,ids])
            correction[it][:,ids]+=diff
            largest[end]=max(largest[end],float(np.linalg.norm(diff[0],axis=1).max()))
    return correction,largest


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load("before/offset-world-1/new-spindle-0.npz") as f:
        coef=f["coef"].copy()
    worlds=[screw.space.des.arrays(cfg["moving_frame_template"].format(i=i)) for i in range(5)]
    for z in worlds:
        z["whiten"]=screw.space.des.whiten(z["jets"][0])
    baseline=[wide.geometry(z,cfg) for z in worlds]
    def score(rows):
        E=max(v["e"] for v in rows)
        K=max(v["k"] for v in rows)
        ball=max(v["ball"] for v in rows)
        return E+cfg["lift_kweight"]*K+cfg["lift_bweight"]*ball
    def save():
        (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    report=dict(parent=47554745960,initial=baseline,trials=[])
    save()
    best=score(baseline)
    winner=None
    prepared=[]
    report["rim_checks"]=[]
    for iz,z in enumerate(worlds):
        rim,check=prepare_rims(z,donor,coef,cfg["screw_plans"][3],cfg["h_targets"][0],cfg)
        prepared.append(rim)
        report["rim_checks"].append(check)
        save()
        print("SPINDLE_RIM_FRAME",iz,json.dumps(check),flush=True)
        inverse,frames=rim
        for end,(xall,B0,records) in enumerate(frames):
            positive=[line for line in records if line is not None]
            np.savez_compressed(out/f"real-rim-fields-{iz}-{end}.npz",initial=B0,
                angles=np.unique(z["u"]),times=z["times"][z["times"]!=0],
                moving=np.stack([line[0] for line in positive]),
                rotations=np.stack([line[1] for line in positive]),
                acceleration_difference=np.stack([line[2] for line in positive]))
        if max(check["hard"]+check["seam"])>2.e-7 or check["analytic_against_independent_Fourier"]>5.e-7:
            raise ArithmeticError("the hard position, full rim frame or angular derivatives failed recovery")
    for j,params in enumerate(cfg["collar_widths"]):
        corrections=[]
        item=dict(params=params,position_change=[],scores=[])
        report["trials"].append(item)
        for iz,z in enumerate(worlds):
            delta,largest=finite_correction(z,prepared[iz],params)
            item["position_change"].append(largest)
            save()
            corrections.append(delta)
        for scale in cfg["collar_scales"]:
            trial=[]
            for z,delta in zip(worlds,corrections):
                amp=np.where(z["s"]<0,scale[0],scale[1])
                trial.append({**z,"jets":z["jets"]+delta*amp[None,None,:,None]})
            vals=[wide.geometry(z,cfg) for z in trial]
            item["scores"].append(dict(scale=scale,geometry=vals))
            save()
            peaks={name:max(v[name] for v in vals) for name in ("e","k","ball")}
            print("SPINDLE_RIM_TRIAL",j,json.dumps(scale),json.dumps(peaks),flush=True)
            if (peaks["e"]<=max(v["e"] for v in baseline)+4.e-5 and
                peaks["ball"]<=max(v["ball"] for v in baseline)+2.e-5 and score(vals)<best-1.e-7):
                best=score(vals)
                winner=dict(plan=j,scale=scale,geometry=vals)
                report["accepted"]=winner
                save()
                for i,z in enumerate(trial):
                    np.savez_compressed(out/f"transported-rim-spindle-{i}.npz",
                        **{key:z[key] for key in ("s","u","times","jets","G","poles","pole_normals")})
        del corrections
    report["accepted"]=winner
    save()
    print("SPINDLE_RIM_FINAL",json.dumps(winner),flush=True)


if __name__ == "__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
