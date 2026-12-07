"""Price actual material steering at both diameter feet using oblique Cauchy data."""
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
from scipy.spatial.distance import pdist

from r940_propagate_every_physical_frame_on_four_simultaneous_noncharacteristic_material_sectors_of_the_actual_twisted_donor import derivative, spectral, gate_poly, physical_gates


def profile(z):
    kappa = complex(*z["kappa"])
    def radial(y):
        P, ps, br, bi = y
        b = br + 1j * bi
        w = 1 / np.sqrt(1 - kappa*P**2)
        K = -abs(b)**2*(w.real/abs(w))**2
        return P, ps, b, w, K
    def rhs(s, y):
        P,ps,b,w,K=radial(y)
        bp=2*b*(w-ps)/P
        return [ps,-P*K,bp.real,bp.imag]
    P,ps,b=z["P"][-1],z["P_s"][-1],z["b"][-1]
    sol=solve_ivp(rhs,[0,.6],[P,ps,b.real,b.imag],dense_output=True,method="DOP853",rtol=2e-13,atol=2e-14,max_step=.04)
    if not sol.success:raise ArithmeticError(sol.message)
    return lambda s: radial(sol.sol(s))


def cut(u,center,slope,height):
    d=u-center
    z=np.sin(2*d)/2
    zv=np.cos(2*d);zvv=-2*np.sin(2*d)
    scale=height/abs(slope);a=.80*scale;w=.40*scale
    t=np.clip((abs(z)-a)/w,0.,1.)
    blend=10*t**3-15*t**4+6*t**5
    slope1=1.-blend
    slope2=-np.sign(z)*30*t*t*(1-t)**2/w
    integral=t-2.5*t**4+3*t**5-t**6
    B=np.where(abs(z)<a,z,np.sign(z)*(a+w*integral))
    return height+.001+slope*B,slope*slope1*zv,slope*(slope2*zv*zv+slope1*zvv)


def exact_phase_abs(coefficient,center_arg):
    a=np.angle(coefficient)+center_arg
    # u -> u+pi/4 extends the argument through exactly pi/2.
    crosses=np.ceil((a-np.pi/2)/np.pi)<=np.floor(a/np.pi)
    return np.where(crosses,0.,np.abs(coefficient)*np.minimum(abs(np.cos(a)),abs(np.sin(a))))


def select_cut(rad,cfg):
    center=cfg["center"]
    d=np.linspace(-.215,.215,345);u=center+d
    records=[];best=(0.,0.,0.,0.)
    for h in (.035,.065,.095,.135,.18,.23):
        for q in np.r_[np.arange(-32.,-12.,1.),np.arange(-12.,-.49,.15),np.arange(.5,12.01,.15),np.arange(13.,33.,1.)]:
            S,Su,_=cut(u,center,q,h)
            kmin=np.full(len(u),np.inf);speed=np.zeros(len(u))
            for v in (0.,.01,.025,.04):
                P,ps,b,w,K=rad(S+v)
                B=b*(-Su*w-1j*P)
                C=b*(-Su*Su*w-2j*Su*P+P*P/w)
                cm=exact_phase_abs(C,2*u)
                kmin=np.minimum(kmin,cm/(Su**2+P**2))
                speed=np.maximum(speed,(abs(B)+P*np.sqrt(-K))/np.maximum(cm,1e-14))
            for half in (.0125,.020,.030,.040,.050,.060,.080,.100,.125,.145,.175,.20):
                ix=abs(d)<=half
                safe=kmin[ix].min()
                best=max(best,(safe,q,h,half))
                if safe<.004: continue
                spd=speed[ix].max()
                # Prefer time for finite propagation before the buffer is reached.
                score=half/(spd+.12)*min(1.,safe/.055)
                records.append((score,q,h,half,safe,spd))
    print("OBLIQUE_SEARCH_ENVELOPE",best,"accepted",len(records),flush=True)
    if not records:raise ArithmeticError("no noncharacteristic slope covering both true feet")
    return max(records)


def activation(v,width):
    t=np.clip(v/width,0.,1.)
    g=(10*t**3-15*t**4+6*t**5)
    g1=width*(2.5*t**4-3*t**5+t**6)
    g2=width**2*(.5*t**5-.5*t**6+t**7/7)
    dt=max(0.,v-width)
    if dt:g2+=g1*dt+dt*dt/2;g1+=dt
    return g2,g1,g


def start_frame(z,rad,u,tau,S):
    n=len(u); phases=len(tau)
    ring=z["six"][-1]
    native=resample(np.stack([ring[:,0],ring[:,1],ring[:,2]/z["P"][-1],z["N"][-1]],axis=1),n,axis=0)
    frame=np.stack([np.roll(native,-round(t/(2*np.pi/n)),axis=0) for t in tau])
    wave=np.exp(2j*(u[None,:]+tau[:,None]))
    def rhs(t,y):
        fr=y.reshape(phases,n,4,3)
        P,ps,b,w,K=rad(S*t)
        n0=-(b*w*wave).real;m0=(b*wave).imag
        X,T,E,N=fr.transpose(2,0,1,3)
        df=np.stack([T,n0[:,:,None]*N,m0[:,:,None]*N,-n0[:,:,None]*T-m0[:,:,None]*E],axis=2)
        return (df*S[None,:,None,None]).ravel()
    sol=solve_ivp(rhs,[0.,1.],frame.ravel(),method="DOP853",rtol=3e-13,atol=1e-14,max_step=.2)
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.y[:,-1].reshape(phases,n,4,3)


def propagate(z,rad,cfg,plan,nang,nphase,amplitude,out=None):
    _,slope,height,guard,_,speed=plan
    u=np.arange(nang)*(2*np.pi/nang);du=2*np.pi/nang
    center=cfg["center"];S,Su,Suu=cut(u,center,slope,height)
    tau=np.linspace(0,np.pi/4,nphase);unit=np.exp(2j*(u[None,:]+tau[:,None]))
    d=(u-center+np.pi/2)%np.pi-np.pi/2
    edge=.80*guard;core=.42*guard
    window=np.maximum(0,1-(d/core)**2)
    value=window**7
    wu=-14*d/core**2*window**6
    mask=gate_poly((guard-abs(d))/(guard-edge));live=mask>0
    length=min(.04,.36*guard/(speed+.12))
    frame=start_frame(z,rad,u,tau,S);var=np.zeros((2,nphase,nang))
    def params(v):
        P,ps,b,w,K0=rad(S+v)
        old_n=-(b*w*unit).real;old_m=(b*unit).imag;old_k=(b/w*unit).real
        A0=old_n;B0=Su*A0+P*old_m
        C0=Su**2*A0+2*Su*P*old_m+P**2*old_k
        F,Fv,Fvv=activation(v,min(.012,length/4))
        J=P+amplitude*F*value
        Jv=ps+amplitude*Fv*value
        Jold_u=amplitude*(F*wu-Fv*Su*value)
        K=(K0*P-amplitude*Fvv*value)/J
        if np.max(K)>=0:raise ArithmeticError(("new curvature crosses zero",v,float(K.max())))
        # Contravariant Christoffels in v=s-S(u), u. Gamma_vv=0 identically.
        h=Jv/J; h0=ps/P
        cu=2*Su*h+Jold_u/J
        cv=Suu-J*Jv-Su*cu
        cu0=2*Su*h0;cv0=Suu-P*ps-Su*cu0
        return P,ps,K0,J,Jv,Jold_u,K,A0,B0,C0,h,h0,cu,cv,cu0,cv0
    def shaped(p,var):
        P,ps,K0,J,Jv,Ju,K,A0,B0,C0,h,h0,cu,cv,cu0,cv0=p
        dB,dC=var
        C=C0+dC
        if np.min(abs(C[:,live])/(Su[live]**2+J[live]**2))<.0015:
            raise ArithmeticError("slanted normal curvature loses its common sign")
        dA=np.zeros_like(dB)
        dA[:,live]=((K*J**2-K0*P**2)[live]+2*B0[:,live]*dB[:,live]+dB[:,live]**2
                    -A0[:,live]*dC[:,live])/C[:,live]
        dA*=mask
        return dA,A0+dA,B0+dB,C
    def rhs(p,var,fr):
        P,ps,K0,J,Jv,Ju,K,A0,B0,C0,h,h0,cu,cv,cu0,cv0=p
        dA,A,B,C=shaped(p,var)
        dB,dC=var
        # Codazzi in the oblique material chart, after subtracting the old exact solution.
        r1=Su*(h*dA+(h-h0)*A0)-h*dB-(h-h0)*B0
        r2=-Su*(h*dB+(h-h0)*B0)+h*dC+(h-h0)*C0-cv*dA-(cv-cv0)*A0-cu*dB-(cu-cu0)*B0
        dv=np.stack([(derivative(dA,du)+r1)*mask,(derivative(dB,du)+r2)*mask])
        X,T,E,N=fr.transpose(2,0,1,3)
        n=A;m=(B-Su*A)/J
        dfr=np.stack([T,n[:,:,None]*N,m[:,:,None]*N,-n[:,:,None]*T-m[:,:,None]*E],axis=2)
        return dv,dfr
    steps=6*int(np.ceil(length*(max(speed,1.)+3.)/(du*.30*6)))
    ds=length/steps
    rows=[];Ws=[];Mets=[];jj=int(round(center/du))%nang
    for i in range(steps+1):
        v=i*ds;p=params(v)
        if not i%(steps//6):
            P,ps,K0,J,Jv,Ju,K,A0,B0,C0,h,h0,cu,cv,cu0,cv0=p
            dA,A,B,C=shaped(p,var)
            X,T,E,N=frame.transpose(2,0,1,3)
            n=A;m=(B-Su*A)/J;k=(C-2*Su*B+Su**2*A)/J**2
            j=J[None,:,None];e=E*j
            W=np.stack([X,T,e,n[:,:,None]*N,Jv[None,:,None]*E+j*m[:,:,None]*N,
                        Ju[None,:,None]*E-j*Jv[None,:,None]*T+j*j*k[:,:,None]*N],axis=2)
            Xu=spectral(X,1,1)-T*Su[None,:,None]
            Xuu=spectral(X,2,1)-(W[:,:,3]*Su[None,:,None]**2+2*W[:,:,4]*Su[None,:,None]+T*Suu[None,:,None])
            Tu=spectral(T,1,1)-W[:,:,3]*Su[None,:,None]
            A11=np.sum(T*T,axis=2)-1
            A12=np.sum(T*Xu,axis=2)/J
            A22=np.sum(Xu*Xu,axis=2)/J**2-1
            error=np.max(abs((A11+A22)/2)+np.hypot((A11-A22)/2,A12))
            tube=[]
            for eta in (1,-1):
                station=X[0]-eta*cfg["r"]*N[0]
                tube.append([float(np.max(pdist(station[::max(1,nang//512)])))+2*cfg["r"],
                            float(np.linalg.norm(station[jj]-station[(jj+nang//2)%nang]))+2*cfg["r"]])
            ev=np.linalg.eigvalsh(np.stack([np.stack([n,m],axis=-1),np.stack([m,k],axis=-1)],axis=-2))
            guard_diff=float(np.max(abs(var[:,:,abs(d)>=edge])))
            rec=dict(v=v,metric=float(error),X_u=float(np.max(abs(Xu-e))),X_uu=float(np.max(abs(Xuu-W[:,:,5]))),
                     T_u=float(np.max(abs(Tu-W[:,:,4]))),D=tube,curvature=[float(ev.min()),float(ev.max())],
                     common_abs_k=float(np.min(abs(C[:,live])/(Su[live]**2+J[live]**2))),
                     guard_delta=guard_diff,delta_n=float(np.max(abs(dA))),critical_delta_n=float(dA[0,jj]),
                     contact_world=X[0,[jj,(jj+nang//2)%nang]].tolist(),critical_warp=float(J[jj]-P[jj]))
            rows.append(rec)
            Ws.append(W.copy() if out else W[:,::nang//128].copy())
            Mets.append(np.stack([J,Jv,Ju,K]))
        if i==steps:break
        p2=params(v+ds/2);p3=params(v+ds)
        a,aa=rhs(p,var,frame)
        b,bb=rhs(p2,var+ds*a/2,frame+ds*aa/2)
        c,cc=rhs(p2,var+ds*b/2,frame+ds*bb/2)
        e,ee=rhs(p3,var+ds*c,frame+ds*cc)
        var+=ds*(a+2*b+2*c+e)/6;frame+=ds*(aa+2*bb+2*cc+ee)/6
    W=np.stack(Ws,axis=1);mets=np.stack(Mets)
    if out:
        np.savez_compressed(out/"common-slanted-material-and-warp.npz",u=u,tau=tau,S=S,Su=Su,Suu=Suu,v=np.linspace(0,length,7),fields=mets)
        for j,t in enumerate(tau):
            np.savez_compressed(out/f"actual-slanted-shoulder-{j:02d}.npz",W=W[j],u=u,tau=t,S=S,v=np.linspace(0,length,7))
    return W,dict(amplitude=amplitude,steps=steps,length=length,rows=rows)


def main(cfg,out):
    start=time.perf_counter()
    arch=Path("input-donor.zip").read_bytes()
    if len(arch)!=cfg["input_size"] or hashlib.sha256(arch).hexdigest()!=cfg["input_sha"]:raise ValueError("registered donor hash")
    with zipfile.ZipFile(io.BytesIO(arch)) as f:
        name,=[x for x in f.namelist() if Path(x).name==cfg["member"]];z=np.load(io.BytesIO(f.read(name)))
    rad=profile(z);plan=select_cut(rad,cfg)
    print("OBLIQUE_CUT_PLAN",json.dumps(list(plan)),flush=True)
    records=[];coarse_W=[]
    for amplitude in (0.,-.018,.050):
        W,info=propagate(z,rad,cfg,plan,*cfg["coarse"],amplitude)
        records.append(info);coarse_W.append(W)
        print("OBLIQUE_TRIAL",json.dumps(info["rows"][-1]),flush=True)
    # Compare the actual contact, keeping the two-sided branch that advances less.
    j=min([1,2],key=lambda i:min(v[1] for v in records[i]["rows"][-1]["D"]))
    W,fine=propagate(z,rad,cfg,plan,*cfg["fine"],records[j]["amplitude"],out)
    two_mesh=float(np.max(abs(W[::2,:,::cfg["fine"][0]//128]-coarse_W[j])))
    gates,orbit=physical_gates(z,W,2*np.pi/cfg["fine"][0],cfg["r"])
    result=dict(plan=list(plan),coarse=records,selected=j,fine=fine,two_mesh_max_six=two_mesh,finite_gates=gates,orbit=orbit,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("OBLIQUE_REAL_RETURN",json.dumps(fine["rows"][-1]),result["seconds"],json.dumps(dict(two_mesh=two_mesh,gates=gates,orbit=orbit)),flush=True)


if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
