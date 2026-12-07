"""Propagate a physical periodic negative-curvature rim into one fixed nonradial Fermi metric."""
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


def derivative(a,du,axis=-1):
    total=np.zeros_like(a)
    for shift,co in ((1,4/5),(2,-1/5),(3,4/105),(4,-1/280)):
        total+=co*(np.roll(a,-shift,axis=axis)-np.roll(a,shift,axis=axis))
    return total/du


def spectral(a,order,axis):
    n=a.shape[axis];mode=np.fft.fftfreq(n,1/n)
    if order%2==1:mode[n//2]=0
    shape=[1]*a.ndim;shape[axis]=n
    return np.fft.ifft(np.fft.fft(a,axis=axis)*(1j*mode.reshape(shape))**order,axis=axis).real


def gate_poly(t):
    z=np.clip(t,0,1)
    return (z**4)*(35-84*z+70*z*z-20*z**3)


def timer(cfg):
    z=cfg["max_length"]
    return np.linspace(0,z,cfg["radial_saves"])


def run(z,cfg,nang,nphase,output=None):
    length=cfg["max_length"];h=cfg["core_half_width"];edge=cfg["interior_half_width"];stop=cfg["guard_half_width"]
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
    native=solve_ivp(radial,[0,length],p0,dense_output=True,method="DOP853",rtol=1e-13,atol=1e-14)
    if not native.success:raise ArithmeticError(native.message)
    ring=z["six"][-1];norm=z["N"][-1]
    spatial=np.stack([ring[:,0,:],ring[:,1,:],ring[:,2,:]/Pstart,norm],axis=-2)
    spatial=resample(spatial,nang,axis=0)
    frames=np.stack([np.roll(spatial,-round(t/du),axis=0) for t in tau],axis=0)
    assert np.max(abs(tau/du-np.round(tau/du)))<1e-8
    # state dimension: common P, P_s, P_u, P_us; true physical delta(m,k); full frame.
    metric=np.broadcast_to(np.asarray([Pstart,pstart,0.,0.])[:,None],(4,nang)).copy()
    sh=np.zeros((2,nphase,nang))
    tau_half=tau[-1]/2
    Kbase_abs=abs(root_info(p0)[4])
    blocks=cfg["radial_saves"]-1
    step_count=blocks*int(np.ceil(length/(cfg["cfl"]*du*blocks)))
    ds=length/step_count
    output_steps=np.unique(np.round(np.linspace(0,step_count,cfg["radial_saves"])).astype(int))
    source_max=0.;guard_max=0.;guard_min=math.inf;range_K=[];max_speed=0.
    error_history=[];fields=[];material=[];span_history=[]
    def coeff(s,met,shape):
        P,ps,b,w,K0=root_info(native.sol(s))
        Pnew,psnew,Pu,Pus=met
        k0=(b/w*unit).real;m0=(b*unit).imag;n0=-(b*w*unit).real
        m0u=2*(b*unit).real;n0u=2*(b*w*unit).imag
        center=-np.angle(b/w)/2-tau_half
        local=(u-center+np.pi/4)%(np.pi/2)-np.pi/4
        xi=local/h
        win=np.maximum(0,1-xi*xi)
        amp=-Kbase_abs*cfg["curvature_gain"]*(1-np.exp(-s/cfg["activation_length"]))
        deltaK=amp*win**cfg["bump_power"]
        Ku=amp*(-2*cfg["bump_power"]/h)*xi*win**(cfg["bump_power"]-1)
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
        np.savez_compressed(output/"common-nonradial-Fermi-metric.npz",g_fields=G,tau=tau,u=u,
                            distance=ds*output_steps,K_ranges=range_K,seed=z["kappa"])
        for it,t in enumerate(tau):
            np.savez_compressed(output/(f"all-real-nonradial-shoulder-{it:02d}.npz"),W=W[it],u=u,tau=t,
                                distance=ds*output_steps,P=G[:,0],Pu=G[:,2],Ps=G[:,1])
    info=dict(n=nang,phases=nphase,steps=step_count,saved=error_history,metric_ranges=span_history,
              K_range=range_K,guard_peak=guard_max,min_abs_k_guard=guard_min,
              max_char_speed_active=max_speed,maximum_changed_meridian_curvature=source_max)
    return W,G,info


def physical_gates(z,W,du,r):
    # The registered new material field is compared at its actual phases.
    # Old donor image is the same set in the uncompensated frame.
    whole=z["six"][::8,:,0];normal=z["N"][::8]
    info=[];lower=None;upper=None
    for it,F in enumerate(W):
        shift=round(it/(len(W)-1)*whole.shape[1]/8)
        x0=np.roll(whole,-shift,axis=1)[:,::8];n0=np.roll(normal,-shift,axis=1)[:,::8]
        step=max(1,F.shape[1]//64)
        w=F[1::2,::step];x=w[:,:,0];X=np.concatenate((x0.reshape(-1,3),x.reshape(-1,3)))
        tx=w[:,:,1];uy=w[:,:,2]
        nn=np.cross(tx,uy);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
        N=np.concatenate((n0.reshape(-1,3),nn.reshape(-1,3)))
        i,j=np.triu_indices(len(X),1);d=X[i]-X[j];v=N[i]-N[j];ss=N[i]+N[j]
        ds=np.einsum("ij,ij->i",d,d);ns=np.einsum("ij,ij->i",v,v);sn=np.einsum("ij,ij->i",d,ss);dn=np.einsum("ij,ij->i",d,v)
        if lower is None:lower=ds.copy();upper=ds.copy()
        else:np.minimum(lower,ds,out=lower);np.maximum(upper,ds,out=upper)
        ok=ds>1e-15
        pairr=ds[ok]/np.maximum(1e-100,abs(sn[ok])+np.sqrt(sn[ok]**2+ds[ok]*ns[ok]))
        inner=[]
        for eta in (-1,1):
            inner.append(float(np.sqrt(np.max(ds-2*eta*r*dn+r*r*ns))+2*r))
        t=np.stack([tx,uy],axis=2);A=t@t.swapaxes(-1,-2)
        B=np.empty_like(A)
        for k,l,jj in ((0,0,3),(0,1,4),(1,0,4),(1,1,5)):B[:,:,k,l]=np.sum(nn*w[:,:,jj],axis=-1)
        Li=np.linalg.inv(np.linalg.cholesky(A));kapp=np.linalg.eigvalsh(Li@B@Li.swapaxes(-1,-2))
        info.append(dict(phase_id=it,finite_signed_radius=float(pairr.min()),finite_inner_diameter=inner,
                         collar_principal=[float(kapp.min()),float(kapp.max())]))
    lo=np.sqrt(lower);hi=np.sqrt(upper);required=2*r*np.sin(np.minimum(hi*np.sqrt((1-1e-6)/(1+1e-6)),np.pi*r)/(2*r))
    nonlocal_pair=hi>r/5
    orbit=dict(total_pairs=len(lo),min_slack_nonlocal=float(np.min((lo-required)[nonlocal_pair])),positive_deficit=float(np.max(np.maximum(0,required-lo))),far_pair_min=float(np.min(lo[hi>np.pi*r])))
    return info,orbit


if __name__=="__main__":
    start=time.perf_counter();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3])
    blob=Path("input-donor.zip").read_bytes()
    assert len(blob)==cfg["input_size"] and hashlib.sha256(blob).hexdigest()==cfg["input_sha"]
    with zipfile.ZipFile(io.BytesIO(blob)) as zfile:
        name,=[n for n in zfile.namelist() if Path(n).name==cfg["member"]];z=np.load(io.BytesIO(zfile.read(name)))
    A,Ga,coarse=run(z,cfg,*cfg["coarse"])
    B,Gb,fine=run(z,cfg,*cfg["fine"],out)
    # Coarse returns its physical fields on 128 common angles.
    b=B[::(cfg["fine"][1]-1)//(cfg["coarse"][1]-1),: ,::cfg["fine"][0]//128]
    common=float(np.max(abs(A-b)))
    gate,actual_orbit=physical_gates(z,B,2*np.pi/cfg["fine"][0],cfg["r"])
    report=dict(coarse=coarse,fine=fine,two_mesh_full_trace=common,physical=gate,actual_orbit=actual_orbit,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(report,indent=2))
    for key,rec in (("coarse",coarse),("fine",fine)):
        print("NONRADIAL_TRUE_COMMON",key,json.dumps(dict(last=rec["saved"][-1],guard=rec["guard_peak"],
              min_abs_k=rec["min_abs_k_guard"],saves=rec["metric_ranges"][-1],K=rec["K_range"][-1])),flush=True)
    print("NONRADIAL_REAL_GATES",common,json.dumps(gate),json.dumps(actual_orbit),report["seconds"],flush=True)
