"""Continue the saved full physical boundary using curvature control registered at all phases."""
import hashlib
import io
import json
import math
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import resample
from scipy.spatial.distance import cdist

from r940_test_two_ended_curvature_pursuit_for_every_lower_disk_point_against_the_actual_positive_exit_upper_disk import receiver_dual
from r940_propagate_every_physical_frame_on_four_simultaneous_noncharacteristic_material_sectors_of_the_actual_twisted_donor import derivative, gate_poly, spectral, physical_gates

def run_tail(z,cfg,nang,nphase,tail,curve_coef,output=None):
    start=cfg["start_length"];length=cfg["max_length"];h=cfg["core_half_width"];edge=cfg["interior_half_width"];stop=cfg["guard_half_width"]
    du=2*np.pi/nang;u=du*np.arange(nang);tau=np.linspace(0,np.pi/4,nphase)
    unit=np.exp(2j*(u[None,:]+tau[:,None]))
    Pstart=float(z["P"][-1]);bstart=z["b"][-1];pstart=float(z["P_s"][-1])
    kappa=complex(*z["kappa"]);p0=np.array([Pstart,pstart,bstart.real,bstart.imag])
    def root_info(y):
        P,ps,br,bi=y;b=br+1j*bi;w=1/np.sqrt(1-kappa*P*P)
        return P,ps,b,w,-abs(b)**2*(w.real/abs(w))**2
    def radial(s,y):
        P,ps,b,w,K=root_info(y);bs=2*b*(w-ps)/P
        return [ps,-P*K,bs.real,bs.imag]
    native=solve_ivp(radial,[0,start+length],p0,dense_output=True,method="DOP853",rtol=1e-13,atol=1e-14)
    if not native.success:raise ArithmeticError(native.message)
    ring=z["six"][-1];norm=z["N"][-1]
    spatial=np.stack([ring[:,0,:],ring[:,1,:],ring[:,2,:]/Pstart,norm],axis=-2)
    spatial=resample(spatial,nang,axis=0)
    frames=np.stack([np.roll(spatial,-round(t/du),axis=0) for t in tau],axis=0)
    assert np.max(abs(tau/du-np.round(tau/du)))<1e-8
    # state dimension: common P, P_s, P_u, P_us; true physical delta(m,k); full frame.
    metric=np.broadcast_to(np.asarray([Pstart,pstart,0.,0.])[:,None],(4,nang)).copy()
    sh=np.zeros((2,nphase,nang))
    Ui=np.arange(nang)*tail["metric"].shape[-1]//nang
    Ti=np.arange(nphase)*(tail["W"].shape[0]-1)//(nphase-1)
    metric=tail["metric"][:,Ui].copy()
    ww=tail["W"][Ti][:,Ui]
    X=ww[:,:,0];T=ww[:,:,1];E=ww[:,:,2]/metric[0][None,:,None];N=np.cross(T,E);N/=np.linalg.norm(N,axis=2,keepdims=True)
    frames=np.stack([X,T,E,N],axis=2)
    PN,pn,bn,wn,_=root_info(native.sol(start))
    m1=np.sum(ww[:,:,4]*N,axis=-1)/metric[0];k1=np.sum(ww[:,:,5]*N,axis=-1)/metric[0]**2
    sh=np.stack([m1-(bn*unit).imag,k1-(bn/wn*unit).real])
    tau_half=tau[-1]/2
    Kbase_abs=abs(root_info(p0)[4])
    blocks=cfg["radial_saves"]-1
    step_count=blocks*int(np.ceil(length/(cfg["cfl"]*du*blocks)))
    ds=length/step_count
    output_steps=np.unique(np.round(np.linspace(0,step_count,cfg["radial_saves"])).astype(int))
    source_max=0.;guard_max=0.;guard_min=math.inf;range_K=[];max_speed=0.
    error_history=[];fields=[];material=[];span_history=[]
    def coeff(s,met,shape):
        P,ps,b,w,K0=root_info(native.sol(start+s))
        Pnew,psnew,Pu,Pus=met
        k0=(b/w*unit).real;m0=(b*unit).imag;n0=-(b*w*unit).real
        m0u=2*(b*unit).real;n0u=2*(b*w*unit).imag
        center=-np.angle(b/w)/2-tau_half
        local=(u-center+np.pi/4)%(np.pi/2)-np.pi/4
        xi=local/h
        win=np.maximum(0,1-xi*xi)
        amp=-Kbase_abs*cfg["curvature_gain"]*(1-np.exp(-s/cfg["activation_length"]))
        amp=-Kbase_abs*cfg["curvature_gain"]*(1-np.exp(-(start+s)/cfg["activation_length"]))
        deltaK=amp*win**cfg["bump_power"]
        Ku=amp*(-2*cfg["bump_power"]/h)*xi*win**(cfg["bump_power"]-1)
        sect=np.floor((u-center+np.pi/4)/(np.pi/2)).astype(int)%4
        curve=curve_coef[sect]; ss=float(gate_poly(s/cfg["ramp_length"]))
        logmult=ss*curve*win**cfg["steering_power"]
        du_logmult=ss*curve*(-2*cfg["steering_power"]/h)*xi*win**(cfg["steering_power"]-1)
        oldK=K0+deltaK; exp=np.exp(logmult)
        Ku=exp*(Ku+oldK*du_logmult)
        deltaK=oldK*exp-K0
        # All phases are safe on the physical angular support. The smooth
        # extension below only regularizes the exterior of its propagation cone.
        mask=gate_poly((stop-abs(local))/(stop-edge))
        active=mask>0.
        dm,dk=shape
        k=k0+dk;m=m0+dm
        dn=np.zeros_like(dm)
        den=k[:,active]
        if np.min(abs(den))<cfg["minimum_live_k"]:raise ArithmeticError(("new angular Cauchy denominator",s,float(np.min(abs(den)))))
        dn[:,active]=(deltaK[active]+2*m0[:,active]*dm[:,active]+dm[:,active]**2-n0[:,active]*dk[:,active])/den
        dn*=mask
        return (P,ps,K0,Pnew,psnew,Pu,Pus,deltaK,Ku,k0,m0,n0,m0u,n0u,k,m,n0+dn,dn,mask,local)
    def rhs(s,met,shape,fr):
        P,ps,K0,G,v,Gu,vu,dK,Ku,k0,m0,n0,mu,nu,k,m,n,dn,mask,local=coeff(s,met,shape)
        K=K0+dK
        dmet=np.stack([v,-K*G,vu,-K*Gu-Ku*G])
        dm,dk=shape
        dms=(derivative(dn,du)+(1-G/P)*nu)/G-2*(v/G*dm+(v/G-ps/P)*m0)
        dks=(derivative(dm,du)+(1-G/P)*mu)/G+(v/G)*(dn-dk)+(v/G-ps/P)*(n0-k0)
        dsh=np.stack([mask*dms,mask*dks])
        X,T,E,N=fr.transpose(2,0,1,3)
        dfr=np.stack([T,n[:,:,None]*N,m[:,:,None]*N,-n[:,:,None]*T-m[:,:,None]*E],axis=2)
        return dmet,dsh,dfr
    def stateadd(base,d,hh):
        return tuple(x+hh*dd for x,dd in zip(base,d))
    state=(metric,sh,frames)
    for j in range(step_count+1):
        s=ds*j
        if j in output_steps:
            met,shape,fr=state
            P,ps,K0,G,v,Gu,vu,dK,Ku,k0,m0,n0,mu,nu,k,m,n,dn,mask,local=coeff(s,met,shape)
            X,T,E,N=fr.transpose(2,0,1,3)
            gg=G[None,:,None]
            W=np.stack([X,T,gg*E,n[:,:,None]*N,v[None,:,None]*E+gg*m[:,:,None]*N,
                        Gu[None,:,None]*E-gg*v[None,:,None]*T+gg*gg*k[:,:,None]*N],axis=2)
            xu=spectral(X,1,1);xuu=spectral(X,2,1);tu=spectral(T,1,1)
            A=np.stack([np.sum(T*T,axis=-1)-1,np.sum(T*xu,axis=-1)/G,np.sum(xu*xu,axis=-1)/G**2-1],axis=-1)
            tr=(A[:,:,0]+A[:,:,2])/2
            gap=np.hypot((A[:,:,0]-A[:,:,2])/2,A[:,:,1])
            gate=abs(local)>=edge
            rim=(abs(local)<stop)&(abs(local)>=edge)
            shock=float(np.max(abs(shape[:,:,gate]))) if np.any(gate) else 0.
            guard_max=max(shock,guard_max);guard_min=min(guard_min,float(np.min(abs(k[:,mask>0]))))
            pos=abs(local)<=edge
            speed=float(np.max((abs(m[:,pos])+np.sqrt(-K0-dK[pos]))/(abs(k[:,pos])*G[pos])))
            max_speed=max(max_speed,speed)
            source_max=max(source_max,float(np.max(abs(dn))))
            eye=np.eye(3)
            ortho=float(np.max(abs(np.einsum("...ik,...jk->...ij",fr[:,:,1:,:],fr[:,:,1:,:])-eye)))
            errors=dict(s=s,metric=float(np.max(abs(tr)+gap)),position_u=float(np.max(abs(xu-W[:,:,2]))),
                        position_uu=float(np.max(abs(xuu-W[:,:,5]))),T_u=float(np.max(abs(tu-W[:,:,4]))),
                        curvature_equation=float(np.max(abs(n*k-m*m-(K0+dK)))),mask_zone=shock,
                        frame=ortho,max_delta_n=float(np.max(abs(dn))),max_char_speed_active=speed)
            error_history.append(errors);range_K.append([float(np.min(K0+dK)),float(np.max(K0+dK))])
            span_history.append([s,float(np.max(abs(Gu))),float(np.ptp(G)),float(np.max(abs(shape)))])
            fields.append(W.copy() if output else W[:,::max(1,nang//128)].copy())
            material.append(met.copy())
        if j==step_count:break
        a=rhs(s,*state);bb=rhs(s+ds/2,*stateadd(state,a,ds/2))
        cc=rhs(s+ds/2,*stateadd(state,bb,ds/2));d=rhs(s+ds,*stateadd(state,cc,ds))
        state=tuple(x+ds*(p+2*q+2*y+z0)/6 for x,p,q,y,z0 in zip(state,a,bb,cc,d))
    W=np.stack(fields,axis=1);G=np.stack(material)
    if output:
        np.savez_compressed(output/"second-common-nonradial-Fermi-metric.npz",g_fields=G,tau=tau,u=u,
                            distance=start+ds*output_steps,K_ranges=range_K,seed=z["kappa"])
        for it,t in enumerate(tau):
            np.savez_compressed(output/(f"steered-physical-shoulder-{it:02d}.npz"),W=W[it],u=u,tau=t,
                                distance=start+ds*output_steps,P=G[:,0],Pu=G[:,2],Ps=G[:,1])
    info=dict(n=nang,phases=nphase,steps=step_count,saved=error_history,metric_ranges=span_history,
              K_range=range_K,guard_peak=guard_max,min_abs_k_guard=guard_min,
              max_char_speed_active=max_speed,maximum_changed_meridian_curvature=source_max)
    return W,G,info


def member(archive,name):
    filename,=[x for x in archive.namelist() if Path(x).name==name]
    return np.load(io.BytesIO(archive.read(filename)),allow_pickle=False)


def archive(path,size,sha):
    b=Path(path).read_bytes()
    assert len(b)==size and hashlib.sha256(b).hexdigest()==sha
    return zipfile.ZipFile(io.BytesIO(b))


def native(s,z):
    k=complex(*z["kappa"]);p=z["P"][-1];v=z["P_s"][-1];b=z["b"][-1]
    def rhs(s,y):
        p,v,br,bi=y;b=br+1j*bi;w=(1-k*p*p)**(-.5)
        der=2*b*(w-v)/p
        return (v,p*abs(b)**2*(w.real/abs(w))**2,der.real,der.imag)
    y=solve_ivp(rhs,[0,s],[p,v,b.real,b.imag],rtol=2e-13,atol=1e-14).y[:,-1]
    return y[2]+1j*y[3],(1-k*y[0]**2)**(-.5)


def controls(z,tail,cfg):
    W=tail["W"];met=tail["metric"];G=met[0];r=cfg["r"];eta=cfg["eta"]
    u=tail["u"];t=tail["tau"];C=np.array(cfg["center"]);axis=np.array(cfg["axis"]);axis/=np.linalg.norm(axis)
    A=np.cross(axis,np.eye(3)[np.argmin(abs(axis))]);A/=np.linalg.norm(A);B=np.cross(axis,A)
    angle=u[None,:]+t[:,None]
    goal=C+cfg["a"]*(np.cos(angle)[:,:,None]*A+np.sin(angle)[:,:,None]*B)
    X=W[:,:,0];T=W[:,:,1];E=W[:,:,2]/G[None,:,None];N=np.cross(T,E);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    n=np.sum(N*W[:,:,3],axis=-1);m=np.sum(N*W[:,:,4],axis=-1)/G
    k=np.sum(N*W[:,:,5],axis=-1)/G**2
    goal_d=goal-X
    n_target=2*np.sum(N*goal_d,axis=-1)/np.sum(goal_d**2,axis=-1)
    allA=tail["initial_inside"]
    inside=X[0]-eta*r*N[0];d=cdist(inside,allA)
    idx=np.argmax(d,axis=1);dist=d[np.arange(len(u)),idx]
    e=(inside-allA[idx])/dist[:,None];want=(8*r-dist)/(2*cfg["lookahead"])
    eT=np.sum(e*T[0],axis=-1);eE=np.sum(e*E[0],axis=-1)
    advance=eT*(1+eta*r*n[0])+eta*r*m[0]*eE
    pressure=np.exp((dist-dist.max())/cfg["active_length"])
    bb,w=native(cfg["start_length"],z);center=-np.angle(bb/w)/2-np.pi/8
    local=(u-center+np.pi/4)%(np.pi/2)-np.pi/4;sect=np.floor((u-center+np.pi/4)/(np.pi/2)).astype(int)%4
    win=np.maximum(0,1-(local/cfg["core_half_width"])**2)**cfg["steering_power"]
    K=n*k-m*m;tt=K*win[None,:]/np.where(abs(k)>.01,k,1)
    coeff=[];groups=[]
    for j in range(4):
        sel=(sect==j)&(win>1e-5)
        v=tt[:,sel];diff=(n_target-n)[:,sel]
        num=np.sum(v*diff);den=np.sum(v*v)
        dd=eta*r*eT[sel]*v[0];pp=cfg["pressure_weight"]*pressure[sel]
        num+=np.sum(pp*dd*(want[sel]-advance[sel]))
        den+=np.sum(pp*dd*dd)
        h=float(np.clip(num/max(1e-14,den),-cfg["max_log_decrease"],cfg["max_log_increase"]))
        coeff.append(h)
        groups.append(dict(sector=j,coefficient=h,active=float(np.max(pressure[sel])),count=int(sel.sum())))
    im=int(np.argmax(dist))
    return np.array(coeff),dict(sectors=groups,critical_theta=float(u[im]),initial_center_distance=float(dist[im]),
                                  critical_window=float(win[im]),critical_advance=float(advance[im]),
                                  critical_control_linear=float(tt[0,im]),material_goal_max=float(np.max(abs(n_target))))


def price_receiver(z,old,W,cfg):
    r,a,eta=cfg["r"],cfg["a"],cfg["eta"];C=np.asarray(cfg["center"]);w=np.asarray(cfg["axis"]);w=w/np.linalg.norm(w)
    A=np.cross(w,np.eye(3)[np.argmin(abs(w))]);A/=np.linalg.norm(A)
    B=np.stack([A,np.cross(w,A),w],axis=1)
    threshold=[];diam=[];ms=[];mx=[];far=[]
    angles=np.arange(48)*2*np.pi/48;ct=np.cos(angles);st=np.sin(angles)
    disk=np.stack((ct,st),axis=1)
    for it in range(len(W)):
        tau=(np.pi/4)*it/(len(W)-1)
        donor=np.roll(z["six"][::8],-round(tau*z["six"].shape[1]/(2*np.pi)),axis=1)[:,::4]
        oldw=old[it,::3,::old.shape[2]//64];neww=W[it,::2,::W.shape[2]//64]
        f=np.concatenate([donor,oldw,neww],axis=0)
        X=f[:,:,0].reshape(-1,3);n=np.cross(f[:,:,1],f[:,:,2])
        # The donor pole is singular only in the polar angular trace.
        n[0]=np.roll(z["N"][0],-round(tau*z["N"].shape[1]/(2*np.pi)),axis=0)[::4]
        n=n.reshape(-1,3);n/=np.linalg.norm(n,axis=1,keepdims=True)
        q=(X-C)@B;nm=n@B
        du,_,_,_=receiver_dual(q,nm,r,a,0.,iterations=31)
        threshold.append(float(du.min()-4*r))
        b=q-eta*r*nm
        diam.append(float(np.max(np.hypot(np.linalg.norm(b[:,:2],axis=1)+a,b[:,2]-eta*r))+2*r))
        far.append(float(np.min(np.hypot(np.maximum(0,np.linalg.norm(q[:,:2],axis=1)-a),q[:,2]))))
        dd=[]
        for ar in (0.,a):
            eu=np.array([[np.cos(tau),np.sin(tau)],[-np.sin(tau),np.cos(tau)]])
            rec=ar*disk@eu
            dd.append(np.sqrt(np.sum((q[:,None,:2]-rec[None,:,:])**2,axis=2)+q[:,None,2]**2))
        if it==0:ms=[d.copy() for d in dd];mx=[d.copy() for d in dd]
        else:
            for ii in range(2):np.minimum(ms[ii],dd[ii],out=ms[ii]);np.maximum(mx[ii],dd[ii],out=mx[ii])
    ratio=np.sqrt((1-1e-6)/(1+1e-6))
    return dict(four_center_min=min(threshold),initial_inward_diameter=diam[0],allphase_min_cross_chord=min(far),
                pointwise_time_pair_BLW=min(float(np.min(l-2*r*np.sin(np.minimum(ratio*h,np.pi*r)/(2*r)))) for l,h in zip(ms,mx)))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);start=time.perf_counter()
    with archive("input-donor.zip",cfg["input_size"],cfg["input_sha"]) as orig:
        z=member(orig,cfg["member"])
    with archive("input-first-collar.zip",cfg["first_size"],cfg["first_sha"]) as first:
        gm=member(first,"common-nonradial-Fermi-metric.npz")
        poses=[member(first,f"all-real-nonradial-shoulder-{j:02d}.npz")["W"] for j in range(len(gm["tau"]))]
        assert np.max(abs(gm["distance"][-1]-cfg["start_length"]))<1e-14
        old=np.stack(poses)
        tail=dict(W=old[:,-1],metric=gm["g_fields"][-1],u=gm["u"],tau=gm["tau"])
    xold=old[0,::2,::8];nold=np.cross(xold[:,:,1],xold[:,:,2]);nold/=np.linalg.norm(nold,axis=-1,keepdims=True)
    xa=z["six"][::6,::4,0]-cfg["eta"]*cfg["r"]*z["N"][::6,::4]
    tail["initial_inside"]=np.vstack((xa.reshape(-1,3),(xold[:,:,0]-cfg["eta"]*cfg["r"]*nold).reshape(-1,3)))
    steering,control_record=controls(z,tail,cfg)
    np.savez_compressed(out/"true-rim-steering.npz",control=steering,center=cfg["center"],axis=cfg["axis"])
    # Base shoulder used 13 stations; new step prices each retained prefix so a
    # failed long endpoint cannot hide a shorter admissible common continuation.
    W,G,info=run_tail(z,cfg,cfg["fine"][0],cfg["fine"][1],tail,steering,out)
    prefix=[]
    for j in range(2,W.shape[1],2):
        earlier=old[:,::3,::old.shape[2]//128];late=W[:,1:j+1,::W.shape[2]//128]
        union=np.concatenate([earlier,late],axis=1)
        union=np.concatenate([union,union[:,-1:]],axis=1)
        gate,orbit=physical_gates(z,union,2*np.pi/128,cfg["r"])
        prefix.append(dict(s=cfg["start_length"]+cfg["max_length"]*j/(W.shape[1]-1),
            initial_D=gate[0]["finite_inner_diameter"],min_R=min(x["finite_signed_radius"] for x in gate),
            absolute_curvature=max(max(abs(v) for v in x["collar_principal"]) for x in gate),orbit=orbit))
    polar=price_receiver(z,old,W,cfg)
    res=dict(control=control_record,receiver=polar,physical=prefix,diagnostics=info,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(res,indent=2))
    print("TWISTED_REAL_SECOND_CONTROL",json.dumps(control_record),flush=True)
    print("TWISTED_SECOND_COMPLETE",json.dumps(prefix),json.dumps(info["saved"][-1]),json.dumps(polar),res["seconds"],flush=True)
