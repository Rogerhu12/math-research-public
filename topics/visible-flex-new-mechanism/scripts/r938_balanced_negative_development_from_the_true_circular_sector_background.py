"""Refine the same negative Cauchy material from its exact smooth waist.

Each labelled circle has a known local circular-sector solution evaluated
with the TRUE angular curvature k(u). Subtract it before differentiating the
nonlinear flux, the frame and the position. Only the residual is represented
on a finite angular grid. No geometry from the earlier coarse prefix is
used as an initial condition, nor is that coarse computation repeated.
"""
import argparse
from collections import deque
from fractions import Fraction
import hashlib
import io
import json
from math import factorial
from pathlib import Path
import time
import traceback
import zipfile

import numpy as np
from numpy.polynomial.legendre import leggauss
import r938_complete_negative_cauchy_piece_of_the_returned_shared_axis_material as old


def norm(a):
    return np.linalg.norm(a,axis=-1)


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


def metadata(file):
    return dict(name=file.name,bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())


def sixth(a,order):
    if order==1:
        return (np.roll(a,-3,axis=0)-9*np.roll(a,-2,axis=0)+45*np.roll(a,-1,axis=0)
                -45*np.roll(a,1,axis=0)+9*np.roll(a,2,axis=0)-np.roll(a,3,axis=0))/(60*(2*np.pi/len(a)))
    return (2*(np.roll(a,3,axis=0)+np.roll(a,-3,axis=0))-27*(np.roll(a,2,axis=0)+np.roll(a,-2,axis=0))
            +270*(np.roll(a,1,axis=0)+np.roll(a,-1,axis=0))-490*a)/(180*(2*np.pi/len(a))**2)


def flux_left(f):
    """Finite-difference WENO-Z flux from the left at each i+1/2."""
    b2,b1,p1,p2=(np.roll(f,k,axis=0) for k in (2,1,-1,-2))
    b0=(13/12)*(b2-2*b1+f)**2+.25*(b2-4*b1+3*f)**2
    bm=(13/12)*(b1-2*f+p1)**2+.25*(b1-p1)**2
    bn=(13/12)*(f-2*p1+p2)**2+.25*(3*f-4*p1+p2)**2
    tau=abs(b0-bn)
    eps=1e-26+1e-12*np.max(abs(f),axis=0)**2
    w0=.1*(1+(tau/(eps+b0))**2);w1=.6*(1+(tau/(eps+bm))**2);w2=.3*(1+(tau/(eps+bn))**2)
    return (w0*(2*b2-7*b1+11*f)+w1*(-b1+5*f+2*p1)+w2*(2*f+5*p1-p2))/(6*(w0+w1+w2))


class CircleBackground:
    def __init__(self,n,order,prof):
        self.prof=prof
        self.u=2*np.pi*np.arange(n)/n;self.du=2*np.pi/n
        self.X0,self.e0,ee,self.k,self.closure=old.waist_jet(self.u,order)
        self.N0=ee/self.k[:,None];self.z=np.zeros_like(ee);self.z[:,2]=1.
        local=(self.u+np.pi/2)%np.pi-np.pi/2
        s=(abs(local)-old.HALF)/old.EPS;ok=abs(s)<1
        nodes,weights=leggauss(order);mass=weights@np.exp(-1/(1-nodes**2))
        arg=s[ok];den=1-arg**2;eta=np.exp(-1/den)/mass
        self.d=np.zeros(n);self.dd=np.zeros(n);jump=old.HIGH-old.B
        self.d[ok]=-np.sign(local[ok])*jump*eta/old.EPS
        self.dd[ok]=jump*2*arg*eta/(old.EPS**2*den**2)
        self.A=-self.N0/self.k[:,None]
        self.Au=self.e0+(self.d/self.k**2)[:,None]*self.N0
        self.Auu=(self.k+self.dd/self.k**2-2*self.d**2/self.k**3)[:,None]*self.N0-(self.d/self.k)[:,None]*self.e0
        self.it_nodes,self.it_weights=leggauss(max(28,order//2))
        self.initial={}
        for key,val,first,second in (
            ("waist_position",self.X0,self.e0,ee),
            ("angular_tangent",self.e0,ee,self.d[:,None]*self.N0-self.k[:,None]**2*self.e0),
            ("curvature",self.k,self.d,self.dd),
            ("inverse_curvature",1/self.k,-self.d/self.k**2,2*self.d**2/self.k**3-self.dd/self.k**2)):
            self.initial[key]=dict(spectral=[float(np.max(abs(old.old.derivative(val)-first))),float(np.max(abs(old.second_angular(val)-second)))],
                local_sixth=[float(np.max(abs(sixth(val,1)-first))),float(np.max(abs(sixth(val,2)-second)))])
        self.initial["normal_spectral_derivative"]=float(np.max(abs(old.old.derivative(self.N0)+self.k[:,None]*self.e0)))

    def fields(self,U,prof):
        p,v,pp=prof;Ls=np.sqrt(self.k**2-v**2);L=Ls+U[:,0]
        if not np.isfinite(U).all() or np.min(L)<=0:raise old.SmallerStep(f"Lost finite positive L, min={np.min(L)}")
        m=U[:,1]/p**2;ns=-pp/Ls;dn=(p*m*m+pp*U[:,0]/Ls)/L;n=ns+dn
        sin=v/self.k;cos=Ls/self.k
        ts=cos[:,None]*self.z-sin[:,None]*self.N0
        nn=cos[:,None]*self.N0+sin[:,None]*self.z
        return L,m,n,Ls,ns,dn,self.e0+U[:,2:5],ts+U[:,5:8],nn+U[:,8:11],ts,nn

    def flow(self,U,prof,h,cfl):
        p,v,pp=prof
        L,m,n,Ls,ns,dn,e,T,N,_,_=self.fields(U,prof)
        alpha=float(np.max((abs(m)+np.sqrt(max(0.,pp/p)))/L))
        if not np.isfinite(alpha) or h*alpha>cfl*self.du:
            raise old.SmallerStep(f"Observed local characteristic speed {alpha}, CFL {h*alpha/self.du}")
        f=np.column_stack((-m,-p*dn));up=U[:,:2]
        left=flux_left(.5*(f+alpha*up));right=flux_left((.5*(f-alpha*up))[::-1])[::-1]
        numerical=left+np.roll(right,-1,axis=0)
        rhs=np.empty_like(U)
        rhs[:,:2]=-(numerical-np.roll(numerical,1,axis=0))/self.du
        rhs[:,0]+=v*dn
        rhs[:,1]+=p*pp*self.k*self.d/Ls**3
        rhs[:,2:5]=m[:,None]*N
        rhs[:,5:8]=dn[:,None]*N+ns[:,None]*U[:,8:11]
        rhs[:,8:11]=-m[:,None]*e-dn[:,None]*T-ns[:,None]*U[:,5:8]
        rhs[:,11:14]=U[:,5:8]
        return rhs,alpha

    def position(self,t,pr):
        p,v,pp=pr;k=self.k
        # Integral and its first two derivatives with respect to the physical
        # waist curvature, split at all true material shoulders.
        vertical=np.zeros((3,len(k)))
        breaks=[0.,*[float(x*self.prof.T) for x in self.prof.edges[1:-1] if x*self.prof.T<t],t]
        for a,b in zip(breaks[:-1],breaks[1:],strict=True):
            if b==a:continue
            fl=b-a
            vv=self.prof.velocity(((a+b)/2+fl*self.it_nodes/2)/self.prof.T)[0][:,None]
            c=np.sqrt(1-(vv/k)**2);ck=vv**2/(k**3*c)
            ckk=-3*vv**2/(k**4*c)-vv**4/(k**6*c**3)
            vertical+=np.stack([fl/2*(self.it_weights@f) for f in (c,ck,ckk)])
        Z=(p-1)*self.A+vertical[0,:,None]*self.z
        xu=self.e0+(p-1)*self.Au+(vertical[1]*self.d)[:,None]*self.z
        xuu=k[:,None]*self.N0+(p-1)*self.Auu+(vertical[2]*self.d**2+vertical[1]*self.dd)[:,None]*self.z
        coth=np.sqrt(1-(v/k)**2)
        xtu=v*self.Au+(v**2*self.d/(k**3*coth))[:,None]*self.z
        return Z,xu,xuu,xtu


def physical(bg,t,U,hist,dt):
    pr=bg.prof.at(t);p,v,pp=pr
    L,m,n,Ls,ns,dn,e,T,N,ts,nn=bg.fields(U,pr)
    Z0,xub,xuub,xtub=bg.position(t,pr)
    z=U[:,11:14];Z=Z0+z;sh=np.stack((L/p,m,n),axis=1)
    report=dict(t=float(t),minimum_L=float(np.min(L)),minimum_circular_L=float(np.min(Ls)),
        diameter_lower=float(2*np.max(norm(bg.X0+Z))),largest_prescribed_principal=float(np.max(
        abs(L/p+n)/2+np.hypot((L/p-n)/2,m))),largest_projected_flat_principal=float(np.max(L/p+p*m*m/L)),
        frame_orthogonality=float(np.max(abs(np.stack((e,T,N),axis=1)@np.stack((e,T,N),axis=2)-np.eye(3)))),
        relative_upper_fourier_quarter_of_residual_L_M=[float(np.linalg.norm(r[3*len(r)//4:])/max(1e-300,np.linalg.norm(r)))
                                for r in np.fft.rfft(U[:,:2],axis=0).T],independent_position=[])
    for key,d1,d2 in (("spectral",old.old.derivative,old.second_angular),("sixth_local",lambda f:sixth(f,1),lambda f:sixth(f,2))):
        xu=xub+d1(z);xuu=xuub+d2(z)
        report[key+"_Xu_minus_pe"]=float(np.max(norm(xu-p*e)))
        if hist is None:
            report[key+"_initial_second_compatibility"]=float(np.max(norm(xuu+p*v*T-p*L[:,None]*N)))
            continue
        for stride in (1,2):
            Y=[hist[-1-i*stride]-z for i in range(5)];h=dt*stride
            zt=(-48*Y[1]+36*Y[2]-16*Y[3]+3*Y[4])/(12*h)
            ztt=(-104*Y[1]+114*Y[2]-56*Y[3]+11*Y[4])/(12*h*h)
            xt=ts+zt;xtt=ns[:,None]*nn+ztt;xtu=xtub+d1(zt)
            e1,f1,g1=dot(xt,xt),dot(xt,xu)/p,dot(xu,xu)/p**2
            normal=np.cross(xt,xu/p);area=norm(normal)
            ix=np.flatnonzero(area>1e-10)
            if not len(ix):raise ArithmeticError("The physical XYZ has no regular angular label")
            normal=normal[ix]/area[ix,None]
            a=dot(normal,xtt[ix]);b=dot(normal,xtu[ix])/p;c=dot(normal,xuu[ix])/p**2
            H=(e1[ix]*c-2*f1[ix]*b+g1[ix]*a)/(2*area[ix]**2);K=(a*c-b*b)/area[ix]**2
            peak=abs(H)+np.sqrt(np.maximum(0.,H*H-K));j=int(np.argmax(peak));iu=int(ix[j])
            report["independent_position"].append(dict(angular_derivative=key,stride=stride,principal_peak=float(peak[j]),
                physical_label=iu,angle=float(bg.u[iu]),true_X=(bg.X0[iu]+Z[iu]).tolist(),relative_area_min=float(area.min()),
                actual_relative_Gram=[float(np.max(abs(q))) for q in (e1-1,f1,g1-1)],
                true_Xt_minus_transported_T=float(np.max(norm(xt-T))),true_normal_minus_transported_N=float(np.max(norm(normal-N[ix])))))
    return dict(t=t,p=np.array(pr),displacement=Z,e=e,T=T,N=N,shape=sh,
                position_residual_from_circular_bg=z.copy()),report

def run_level(cfg,lev,source,out,doc,save):
    settings=cfg["levels"][lev];n=settings["angular"];panels=settings["radial_panels"];order=settings["waist_order"]
    p=cfg["parent"];row=source["levels"][p["source_level"]];meta=p["files"][0]
    if row["checkpoint"]!=meta:raise ValueError("Wrong physical geometry controls")
    frozen=doc["controls"];prof=old.NegativeMaterial(frozen,order=order);bg=CircleBackground(n,order,prof)
    U=np.zeros((n,14));cfl=cfg["cfl"]
    if n not in (1536,3072) or panels!=72 or not .25<cfl<.6:raise ValueError("Unexpected fixed-material refinement")
    # Both independent grids include all returned coarse physical t stations.
    cuts={Fraction(i,panels) for i in range(panels+1)}|{Fraction(9,200),Fraction(9,100),Fraction(91,100)}
    ts=prof.T*np.array(sorted(cuts),float)
    prefix=out/f"balanced-negative-{lev}-prefix.zip";doc["prefix"]=prefix.name
    rec=[];alphas=[];stage_calls=0;steps=0;rejected=[]
    doc.update(initial_angular_compatibility=bg.initial,initial_waist_closure=bg.closure,all_rings=[],rejections=rejected)
    def snapshot(it,t,U,hist,h):
        circ,diag=physical(bg,float(t),U,hist,h)
        diag.update(it=it,steps=steps,all_stage_calls=stage_calls,largest_accepted_speed=max(alphas,default=0.))
        doc["all_rings"].append(diag);rec.append(circ)
        data={**circ,"evolution_residual":U.copy()}
        if it==0:data.update(u=bg.u,true_waist=bg.X0,true_waist_u=bg.e0,true_waist_uu=bg.k[:,None]*bg.N0,controls=frozen)
        buf=io.BytesIO();np.savez_compressed(buf,**data)
        with zipfile.ZipFile(prefix,"w" if it==0 else "a",compression=zipfile.ZIP_STORED) as z:
            z.writestr(f"ring-{it:04d}.npz",buf.getvalue())
        doc.update(completed_rings=len(rec),last_retained_t=float(t),accepted_steps=steps,total_stage_calls=stage_calls)
        save()
        sel=[g for g in diag["independent_position"] if g["stride"]==1]
        print("BALANCED_RING",it,json.dumps(dict(t=float(t),D=diag["diameter_lower"],prescribed=diag["largest_prescribed_principal"],
            flatten=diag["largest_projected_flat_principal"],minL=diag["minimum_L"],true=sel,
            steps=steps,calls=stage_calls),allow_nan=False),flush=True)
    snapshot(0,0.,U,None,0.)
    for it,(lo,hi) in enumerate(zip(ts[:-1],ts[1:],strict=True),1):
        t=lo;panel_steps=0
        while t<hi:
            pr=prof.at(t);L,m,*_=bg.fields(U,pr)
            speed=float(np.max((abs(m)+np.sqrt(max(0.,pr[2]/pr[0])))/L))
            blocks=max(1,int(np.ceil((hi-t)*max(1.,speed)/(.82*8*cfl*bg.du))))
            length=(hi-t)/blocks
            for retry in range(9):
                h=length/8;V=U.copy();hist=deque([V[:,11:14].copy()],maxlen=9)
                if h<cfg["minimum_step_fraction"]*prof.T or steps+8>cfg["maximum_steps"]:
                    raise ArithmeticError(f"Lost resolved timestep at {t}, h={h}, previous speed={speed}, steps={steps}")
                vmax=0.
                try:
                    for ik in range(8):
                        tj=t+ik*h
                        a,b,c=prof.at(tj),prof.at(tj+h/2),prof.at(tj+h)
                        stage_calls+=1;k1,q1=bg.flow(V,a,h,cfl)
                        stage_calls+=1;k2,q2=bg.flow(V+.5*h*k1,b,h,cfl)
                        stage_calls+=1;k3,q3=bg.flow(V+.5*h*k2,b,h,cfl)
                        stage_calls+=1;k4,q4=bg.flow(V+h*k3,c,h,cfl)
                        V+=h*(k1+2*k2+2*k3+k4)/6
                        vmax=max(vmax,q1,q2,q3,q4);hist.append(V[:,11:14].copy())
                    bg.fields(V,prof.at(t+length))
                    break
                except old.SmallerStep as exc:
                    rejected.append(dict(t=float(t),stage_t=float(tj),attempt=retry,step=h,reason=str(exc),total_stage_calls=stage_calls))
                    doc["total_stage_calls"]=stage_calls;save();length/=2
            else:raise ArithmeticError(f"Local balanced stage failed at {t}, cannot obtain a resolved step")
            U=V;alphas.append(vmax);steps+=8;panel_steps+=8
            t=hi if blocks==1 and retry==0 else t+length
        snapshot(it,hi,U,hist,h)
    arrays={k:np.asarray([r[k] for r in rec]) for k in rec[0]}
    arrays["displacement_from_true_waist"]=arrays.pop("displacement")
    arrays["X"]=bg.X0[None]+arrays["displacement_from_true_waist"]
    arrays.update(u=bg.u,true_waist=bg.X0,true_waist_u=bg.e0,true_waist_uu=bg.k[:,None]*bg.N0,controls=frozen)
    rad=arrays["p"][-1];sh=arrays["shape"][-1];ix=[0,n//4]
    L=rad[0]*sh[ix,0];mu=old.old.derivative(sh[:,1])[ix]
    g=np.sqrt(1-rad[1]**2)/L;gt=-g*mu/L
    mu2=sixth(sh[:,1],1)[ix]
    arrays["negative_outlet_axis_gain"]=np.stack((g,gt,-2*rad[1]/rad[0]*gt))
    doc["outlet"]=dict(axis_radius=arrays["X"][-1,ix,[0,1]].tolist(),axis_z=arrays["X"][-1,ix,2].tolist(),
        axis_angle=np.arctan2(arrays["T"][-1,ix,[0,1]],arrays["T"][-1,ix,2]).tolist(),
        gain_t_tt=arrays["negative_outlet_axis_gain"].tolist(),independent_m_u_difference=(mu2-mu).tolist())
    dest=out/f"balanced-negative-{lev}.npz";tmp=out/f"balanced-negative-{lev}.tmp.npz"
    np.savez_compressed(tmp,**arrays);tmp.replace(dest);doc["checkpoint"]=metadata(dest)
    doc["prefix"]=None;doc["status"]="returned complete independent refinement on the same fixed negative geometry";save();prefix.unlink()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("parent","config","out"):ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--level",type=int,choices=range(2),required=True)
    opt=ap.parse_args();cfg=json.loads(opt.config.read_bytes());out=opt.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status="entered",level=opt.level,source_sha256=metadata(Path(__file__))["sha256"],
        actual_whole_surface=False,continuous_error_certified=False,old_768_PDE_repetitions=0)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start;tmp=out/"summary.tmp"
        tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        parent=cfg["parent"];meta=parent["files"][0];sp=opt.parent/"summary.json";npfile=opt.parent/meta["name"]
        if metadata(sp)["sha256"]!=parent["summary_sha256"] or metadata(npfile)!=meta:raise ValueError("Unrelated clock archive")
        src=json.loads(sp.read_bytes());row=src["levels"][parent["source_level"]]
        with np.load(npfile,allow_pickle=False) as z:
            controls=z["controls"].copy();frozen=old.NegativeMaterial(controls,cfg["levels"][opt.level]["waist_order"])
            check=frozen.fixed_input_error(z)
        pars=src["material_parameters"]
        if (pars["waist_R"],pars["waist_b"],pars["waist_smoothing"],pars["waist_halfheight"])!=(old.R,old.B,old.EPS,.01):
            raise ValueError("The selected genuine nontruncated waist differs")
        if not np.array_equal(controls,np.asarray(row["controls"])):raise ValueError("Different selected design coefficients")
        doc.update(controls=controls.tolist(),fixed_material_inlet_error=check,target_t=float(controls[0]),
            settings=cfg["levels"][opt.level],coarse_failed_run=cfg["coarse_failure"]["run"],
            coarse_physical_diagnosis=cfg["diagnostic"]["run"]);save()
        run_level(cfg,opt.level,src,out,doc,save)
    except Exception as exc:
        doc.update(status="partial balanced refinement",error=repr(exc),traceback=traceback.format_exc())
        name=doc.get("prefix")
        if name and (out/name).exists():doc["recoverable_prefix"]=metadata(out/name)
        save();raise

if __name__=="__main__":
    main()
