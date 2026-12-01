#!/usr/bin/env python3
"""Run157 entire-world audit and complete finite artifacts.

This performs the FULL predeclared numerical audit, including every ordered
normal-chord pair in each of its 17 whole-body meshes. It does not turn finite
sampling into an all-point or all-time certificate. JSON keeps that distinction
explicit. A positive sampled reach is an upper test on the true infimum, never
a reported lower bound on reach. No --quick option exists.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import time
import numpy as np
import torch
from r1233_world_geometry import (
    Geometry, STAGES, F0, L_BAND, MOVIE_WINDOW, A_WORLD,
    time_basis, metric_descriptor, sha_json, manifest, tt, anchor_banks,
)
from r1233_joint_solver import load_state, atomic_json, source_identity, environment_identity

AUDIT_LEVELS=(
    {"name":"A1","nu":96,"nv":384,"nt":33,"nw":40},
    {"name":"A2","nu":160,"nv":640,"nt":65,"nw":64},
)
PAIR_BUDGET={"times":17,"cap_meridian_nodes":33,"angular_nodes":192,
             "band_meridian_nodes":17,"row_block":128,"target_radius":0.398}
MESH_TIMES=(0.,.25,.5,.75,1.)

def npv(t):
    return t.detach().cpu().numpy()

def gauss_cheb(n):
    th=math.pi*(np.arange(n)+.5)/n
    u=(1-np.cos(th))/2
    # Barycentric differentiation on these actual u nodes.
    b=(-1.)**np.arange(n)*np.sin(th)
    dif=u[:,None]-u[None,:]
    np.fill_diagonal(dif,1.)
    D=(b[None,:]/b[:,None])/dif
    np.fill_diagonal(D,0.)
    np.fill_diagonal(D,-np.sum(D,axis=1))
    k=np.arange(2,n,2)
    w=(1+2*np.sum(np.cos(th[:,None]*k)/(1-k*k),axis=1))/n
    return u,w,D

def periodic_derivative(a,axis=1):
    n=a.shape[axis]
    freq=np.fft.fftfreq(n,1/n)
    shape=[1]*a.ndim; shape[axis]=n
    return np.fft.ifft(np.fft.fft(a,axis=axis)*(1j*freq).reshape(shape),axis=axis).real

def curvature(Fu,Fv,Fuu,Fuv,Fvv):
    cr=np.cross(Fu,Fv); area=np.linalg.norm(cr,axis=-1)
    normal=cr/area[...,None]
    E=np.sum(Fu*Fu,axis=-1); B=np.sum(Fu*Fv,axis=-1); G=np.sum(Fv*Fv,axis=-1)
    det=E*G-B*B
    e=np.sum(normal*Fuu,axis=-1); b=np.sum(normal*Fuv,axis=-1); g=np.sum(normal*Fvv,axis=-1)
    H=(G*e-2*B*b+E*g)/(2*det)
    K=(e*g-b*b)/det
    op=np.abs(H)+np.sqrt(np.maximum(H*H-K,0.))
    return normal,area,H,K,op,(e,b,g)

def make_geom(state,freeze_record):
    x,meta=load_state(state)
    stage=next(s for s in STAGES if s.name==meta["stage"])
    if meta["frozen_metric_hash"]!=freeze_record["sha256"]:
        raise RuntimeError("Audit state changed frozen metric")
    if meta.get("source_identity")!=source_identity():
        raise RuntimeError("Audit source differs from the scientific run")
    coeff=np.load(Path(state).with_name("anchor_theta_coeff.npy"),allow_pickle=False)
    summary=json.loads(Path(state).with_name("anchor_summary.json").read_text())
    anchor={"coeff":coeff,"ap":summary["ap"]}
    m=np.array([float.fromhex(h) for h in freeze_record["descriptor"]["coeff_hex"]])
    if sha_json(metric_descriptor(m))!=freeze_record["sha256"]:
        raise RuntimeError("Invalid metric hash")
    return Geometry(stage,anchor,m),x,meta

def full_quadrature(geom,x,lev,out):
    nu,nv,nt,nw=lev["nu"],lev["nv"],lev["nt"],lev["nw"]
    u,wu,D=gauss_cheb(nu); v=np.arange(nv)*2*math.pi/nv
    tl=(1-np.cos(math.pi*np.arange(nt)/(nt-1)))/2
    gx,gw=np.polynomial.legendre.leggauss(nw)
    w=(gx+1)*L_BAND/2; ww=gw*L_BAND/2
    rows=[]; allmax=np.zeros(6); meanmax=0.; meanbalance=0.
    with torch.no_grad():
        for it,t in enumerate(tl):
            cap=geom.cap(tt(x),u,v,[float(t)])
            F=npv(cap["F"])[:,:,0,:]
            Fu=npv(cap["Fu"])[:,:,0,:]; Fv=npv(cap["Fv"])[:,:,0,:]
            Fuu=np.einsum("ij,jvc->ivc",D,Fu)
            Fuv=periodic_derivative(Fu,1); Fvv=periodic_derivative(Fv,1)
            normal,area,H,K,op,II=curvature(Fu,Fv,Fuu,Fuv,Fvv)
            bd=cap["band"]
            cc=[npv(z)[:,0,:] for z in bd["C"]]
            rr=[npv(z)[:,0,:] for z in bd["R"]]
            a=w[:,None,None]-L_BAND/2
            BF=cc[0][None,...]+a*rr[0][None,...]
            BU=np.broadcast_to(rr[0][None,...],BF.shape)
            BV=cc[1][None,...]+a*rr[1][None,...]
            BUU=np.zeros_like(BF)
            BUV=np.broadcast_to(rr[1][None,...],BF.shape)
            BVV=cc[2][None,...]+a*rr[2][None,...]
            bn,ba,bh,bk,bop,bII=curvature(BU,BV,BUU,BUV,BVV)
            iq=lambda z:float(np.sum(wu[:,None]*z)*2*math.pi/nv)
            ib=lambda z:float(np.sum(ww[:,None]*z)*2*math.pi/nv)
            A=2*iq(area)+ib(ba)
            V=-(2*iq(np.sum(F*np.cross(Fu,Fv),axis=-1))+
                   ib(np.sum(BF*np.cross(BU,BV),axis=-1)))/3
            W=2*iq(H*H*area)+ib(bh*bh*ba)
            I=2*iq(np.sum(F*F,axis=-1)*area)+ib(np.sum(BF*BF,axis=-1)*ba)
            gcap=[float(torch.max(torch.abs(z))) for z in cap["gram"]]
            gband=[float(torch.max(torch.abs(z))) for z in geom.band_gram(bd,w)]
            allmax=np.maximum(allmax,gcap+gband)
            # In the exact fixed-g limit these are the two polar forced means.
            # We calculate them from the ACTUAL world second derivatives.
            alpha=npv(cap["alpha"]); f=F0*(1-u**4); fu=-4*F0*u**3
            dq=npv(bd["dq"])[:,0]
            ell2=II[0]/alpha[:,None]**2
            mix=II[1]/(alpha[:,None]*f[:,None]*dq[None,:])
            ang=II[2]/(f[:,None]**2*dq[None,:]**2)
            mbar=np.mean(mix*dq[None,:],axis=1)
            lbar=np.mean(ell2*dq[None,:],axis=1)
            cbar=np.mean(ang*dq[None,:],axis=1)
            # Mouth angular form is computed from actual band boundary geometry.
            GN=npv(bd["G"][0])[:,0,:]
            GNv=npv(bd["G"][1])[:,0,:]
            GNvv=npv(bd["G"][2])[:,0,:]
            mouth_energy=float(np.sum(np.sum(np.cross(GNv,GNvv)**2,axis=-1)/
                                      np.linalg.norm(GNv,axis=-1)**5)*2*math.pi/nv)
            WX=npv(bd["Fw"])[:,0,:]
            nn=np.cross(WX,GNv); nn/=np.linalg.norm(nn,axis=-1)[:,None]
            cm=np.sum(nn*GNvv,axis=-1)/(F0*F0*dq*dq)
            cmbar=float(np.mean(cm*dq))
            bal=F0*cmbar+float(np.sum(wu*fu*lbar))
            maxmean=float(np.max(np.abs(f*f*mbar)))
            meanmax=max(meanmax,maxmean); meanbalance=max(meanbalance,abs(bal))
            row={
                "t":float(t),"cap_gram_max":gcap,"band_gram_max":gband,
                "area_quadrature":A,"signed_volume_quadrature":V,
                "willmore_quadrature":W,"central_second_moment_quadrature":I,
                "actual_mouth_bending_energy_quadrature":mouth_energy,
                "cap_operator_curvature_sample_max":float(np.max(op)),
                "band_operator_curvature_sample_max":float(np.max(bop)),
                "min_area_density":float(min(np.min(area),np.min(ba))),
                "max_cap_radius_sample":float(np.max(np.linalg.norm(F,axis=-1))),
                "forced_f_squared_mean_M_max":maxmean,
                "forced_mean_C_mouth_balance":bal,
                "pole_eta":float(cap["eta"][0]),
                "pole_height":float(cap["pole_z"][0]),
                "numerical_only":True,
            }
            rows.append(row)
            print(json.dumps({"event":"whole_world_quadrature","level":lev["name"],
                              "time_index":it,"time_count":nt,"t":float(t),
                              "gram_max":float(max(gcap+gband))}),flush=True)
    result={"level":lev,"stage":geom.stage.name,"all_time_samples":rows,
            "componentwise_max_over_full_grid":allmax.tolist(),
            "forced_mean_M_max":meanmax,"forced_mean_C_balance_max":meanbalance,
            "all_angle_certificate":False,"all_time_certificate":False,
            "curvature_bounds_are_samples":True}
    atomic_json(out,result)
    return result

def whole_mesh(geom,x,t):
    n=PAIR_BUDGET["cap_meridian_nodes"]; nv=PAIR_BUDGET["angular_nodes"]
    nw=PAIR_BUDGET["band_meridian_nodes"]
    u=(1-np.cos(math.pi*np.arange(n)/(n-1)))/2
    ui=u[1:-1]; v=np.arange(nv)*2*math.pi/nv
    w=np.linspace(0,L_BAND,nw)
    with torch.no_grad():
        cap=geom.cap(tt(x),ui,v,[float(t)])
        CF=npv(cap["F"])[:,:,0,:]
        CU=npv(cap["Fu"])[:,:,0,:]; CV=npv(cap["Fv"])[:,:,0,:]
        cn=-np.cross(CU,CV); cn/=np.linalg.norm(cn,axis=-1)[...,None]
        bd=cap["band"]
        C=npv(bd["C"][0])[:,0,:]; Cp=npv(bd["C"][1])[:,0,:]
        R=npv(bd["R"][0])[:,0,:]; Rp=npv(bd["R"][1])[:,0,:]
        BF=C[None,...]+(w[:,None,None]-L_BAND/2)*R[None,...]
        BV=Cp[None,...]+(w[:,None,None]-L_BAND/2)*Rp[None,...]
        bn=-np.cross(R[None,...],BV); bn/=np.linalg.norm(bn,axis=-1)[...,None]
        pole=float(cap["pole_z"][0])
    lower=CF@A_WORLD.T; ln=cn@A_WORLD.T
    vertices=np.concatenate((BF.reshape(-1,3),CF.reshape(-1,3),lower.reshape(-1,3),
                              np.array([[0,0,pole],[0,0,-pole]])),axis=0)
    normals=np.concatenate((bn.reshape(-1,3),cn.reshape(-1,3),ln.reshape(-1,3),
                             np.array([[0,0,1.],[0,0,-1.]])),axis=0)
    faces=[]; band_end=nw*nv; cap_count=(n-2)*nv
    def ann(a,b,reverse):
        for j in range(nv):
            jj=(j+1)%nv
            if reverse:
                faces.extend(((a[j],b[jj],b[j]),(a[j],a[jj],b[jj])))
            else:
                faces.extend(((a[j],b[j],b[jj]),(a[j],b[jj],a[jj])))
    for j in range(nw-1):
        ann(np.arange(j*nv,(j+1)*nv),np.arange((j+1)*nv,(j+2)*nv),True)
    last=np.arange((nw-1)*nv,nw*nv)
    for j in range(n-2):
        cur=np.arange(band_end+j*nv,band_end+(j+1)*nv)
        ann(last,cur,True); last=cur
    top=len(vertices)-2
    for j in range(nv):
        faces.append((last[j],last[(j+1)%nv],top))
    last=(np.arange(nv)+nv//4)%nv
    start=band_end+cap_count
    for j in range(n-2):
        cur=np.arange(start+j*nv,start+(j+1)*nv)
        ann(last,cur,False); last=cur
    bot=len(vertices)-1
    for j in range(nv):
        faces.append((last[j],bot,last[(j+1)%nv]))
    faces=np.asarray(faces,dtype=np.int64)
    return vertices,normals,faces

def pair_audit(geom,x,out):
    rows=[]; nt=PAIR_BUDGET["times"]; block=PAIR_BUDGET["row_block"]
    target=PAIR_BUDGET["target_radius"]
    for ti,t in enumerate(np.linspace(0,1,nt)):
        F,N,faces=whole_mesh(geom,x,float(t))
        n=len(F); f2=np.sum(F*F,axis=1)
        best=float("inf"); bestij=None; maxd2=0.; maxij=None
        minmargin=float("inf"); evaluated=0; near_collision=None
        for begin in range(0,n,block):
            end=min(n,begin+block)
            dot=F[begin:end]@F.T
            d2=np.maximum(f2[begin:end,None]+f2[None,:]-2*dot,0.)
            normaldot=N[begin:end]@F.T-np.sum(N[begin:end]*F[begin:end],axis=1)[:,None]
            denom=2*np.abs(normaldot)
            with np.errstate(divide="ignore",invalid="ignore"):
                quo=np.where(denom>0,d2/denom,np.inf)
            margin=d2-target*denom
            ids=np.arange(begin,end); local=np.arange(end-begin)
            quo[local,ids]=np.inf
            margin[local,ids]=np.inf
            check=d2.copy(); check[local,ids]=np.inf
            if np.min(check)<1e-20:
                ij=np.unravel_index(np.argmin(check),check.shape)
                near_collision=[begin+int(ij[0]),int(ij[1]),float(check[ij])]
            pos=np.unravel_index(np.argmin(quo),quo.shape)
            val=float(quo[pos])
            if val<best: best=val; bestij=[begin+int(pos[0]),int(pos[1])]
            pos=np.unravel_index(np.argmax(d2),d2.shape)
            val=float(d2[pos])
            if val>maxd2: maxd2=val; maxij=[begin+int(pos[0]),int(pos[1])]
            minmargin=min(minmargin,float(np.min(margin)))
            evaluated+=(end-begin)*(n-1)
        if evaluated!=n*(n-1):
            raise RuntimeError("The full ordered-pair budget was not executed")
        rows.append({
            "t":float(t),"vertices":n,"faces":len(faces),
            "ordered_pairs_evaluated":evaluated,
            "diameter_sample_max":math.sqrt(maxd2),"diameter_pair":maxij,
            "minimum_sample_normal_quotient":best,"normal_quotient_pair":bestij,
            "target_radius":target,"minimum_sample_signed_margin":minmargin,
            "near_collision_candidate":near_collision,
            "reach_lower_bound":None,"continuous_certificate":False})
        print(json.dumps({"event":"all_ordered_normal_pairs_complete","time":float(t),
                          "pairs":evaluated,"sample_quotient":best,
                          "diameter_sample":math.sqrt(maxd2)}),flush=True)
    result={"budget":PAIR_BUDGET,"times":rows,
            "all_ordered_pairs_in_declared_meshes":True,
            "all_points_of_surface":False,"all_times":False,
            "reason":"A sampled infimum does not give a reach lower bound."}
    atomic_json(out,result)
    return result

def material_witness(geom,x):
    v=np.array([0.,math.pi,math.pi/2,3*math.pi/2])
    with torch.no_grad():
        b=geom.band(geom.fields(tt(x)),v,[0.,1.])
        f=npv(b["C"][0])-L_BAND*npv(b["R"][0])/2
        d0=np.linalg.norm(f[0,0]-f[1,0])
        d1=np.linalg.norm(f[2,1]-f[3,1])
        q0=npv(b["q1"])-L_BAND*npv(b["p"][0])/F0
    return {"labels":{"first_pair":[[0.,0.],[0.,math.pi]],
                      "final_material_shift":math.pi/2},
            "initial_actual_chord":float(d0),"final_actual_chord":float(d1),
            "half_chord_difference":float(abs(d0-d1)/2),
            "actual_q0_at_axes":q0.tolist(),
            "argument":"Triangle inequality: every ambient Euclidean alignment moves at least one endpoint by half the chord-length change.",
            "roundoff_enclosure":False}

def inverse_clock(geom,d,w,qtarget,t):
    """Actual fixed-material inverse, all 64 declared safeguarded Newton steps."""
    q=np.mod(np.asarray(qtarget,float),2*math.pi)
    v=q.copy(); lo=np.zeros_like(v); hi=np.full_like(v,2*math.pi)
    tb=time_basis([float(t)],geom.stage.nt)[0,1:]
    pc=np.asarray(d["p"])@tb
    kc=np.asarray(d["k"])@tb
    mp=2*geom.pind; mk=2*geom.kind
    coeff=MOVIE_WINDOW*geom.anchor["ap"]*float(t)
    last=None
    for iteration in range(64):
        p0,k0=anchor_banks(v)
        p=p0[0]+np.sin(v[:,None]*mp)@pc-coeff*np.sin(2*v)
        pd=p0[1]+(np.cos(v[:,None]*mp)*mp)@pc-2*coeff*np.cos(2*v)
        k=k0[0]+np.sin(v[:,None]*mk)@kc
        kd=k0[1]+(np.cos(v[:,None]*mk)*mk)@kc
        error=v+k+(w-L_BAND/2)*p/F0-q
        derivative=1+kd+(w-L_BAND/2)*pd/F0
        if np.min(derivative)<=.05: raise RuntimeError("Material clock is not an accepted diffeomorphism")
        done=np.abs(error)<=3e-15
        lo=np.where((error<0)&~done,v,lo)
        hi=np.where((error>0)&~done,v,hi)
        proposal=v-error/derivative
        proposal=np.where((proposal>lo)&(proposal<hi),proposal,(lo+hi)/2)
        v=np.where(done,v,proposal); last=error
    if np.max(np.abs(last))>2e-12:
        raise RuntimeError("The complete material-clock inversion did not converge")
    return v,float(np.max(np.abs(last)))

def material_mesh(geom,x,t):
    """One common material triangulation, evaluated at q+pi*T/2 in the movie."""
    n=PAIR_BUDGET["cap_meridian_nodes"]; nv=PAIR_BUDGET["angular_nodes"]
    nw=PAIR_BUDGET["band_meridian_nodes"]
    u=(1-np.cos(math.pi*np.arange(n)/(n-1)))/2
    ui=u[1:-1]; q=np.arange(nv)*2*math.pi/nv
    actualq=q+math.pi*float(t)/2
    w=np.linspace(0,L_BAND,nw)
    d0=geom.layout.split(np.asarray(x)); dt=geom.fields(tt(x))
    band=[]; bn=[]; errors=[]
    with torch.no_grad():
        for ww in w:
            v,err=inverse_clock(geom,d0,float(ww),actualq,t); errors.append(err)
            bd=geom.band(dt,v,[float(t)])
            C=npv(bd["C"][0])[:,0,:]; Cp=npv(bd["C"][1])[:,0,:]
            R=npv(bd["R"][0])[:,0,:]; Rp=npv(bd["R"][1])[:,0,:]
            F=C+(ww-L_BAND/2)*R
            Fv=Cp+(ww-L_BAND/2)*Rp
            nn=-np.cross(R,Fv); nn/=np.linalg.norm(nn,axis=-1)[:,None]
            band.append(F); bn.append(nn)
        vu,err=inverse_clock(geom,d0,L_BAND,actualq,t); errors.append(err)
        vl,err=inverse_clock(geom,d0,L_BAND,actualq-math.pi/2,t); errors.append(err)
        cu=geom.cap(tt(x),ui,vu,[float(t)])
        cl=geom.cap(tt(x),ui,vl,[float(t)])
        U=npv(cu["F"])[:,:,0,:]; LF=npv(cl["F"])[:,:,0,:]@A_WORLD.T
        UN=-np.cross(npv(cu["Fu"])[:,:,0,:],npv(cu["Fv"])[:,:,0,:])
        UN/=np.linalg.norm(UN,axis=-1)[...,None]
        LN=-np.cross(npv(cl["Fu"])[:,:,0,:],npv(cl["Fv"])[:,:,0,:])
        LN/=np.linalg.norm(LN,axis=-1)[...,None]; LN=LN@A_WORLD.T
        pole=float(cu["pole_z"][0])
    BF=np.stack(band); BN=np.stack(bn)
    F=np.concatenate((BF.reshape(-1,3),U.reshape(-1,3),LF.reshape(-1,3),
                      np.array([[0,0,pole],[0,0,-pole]])))
    N=np.concatenate((BN.reshape(-1,3),UN.reshape(-1,3),LN.reshape(-1,3),
                      np.array([[0,0,1.],[0,0,-1.]])))
    labels=[]
    for ww in w: labels.extend([[0,float(ww),float(qq)] for qq in q])
    for uu in ui: labels.extend([[1,float(uu),float(qq)] for qq in q])
    for uu in ui: labels.extend([[-1,float(uu),float(qq)] for qq in q])
    labels.extend([[2,1,0],[-2,1,0]])
    faces=[]
    def ann(a,b,reverse):
        for j in range(nv):
            jj=(j+1)%nv
            if reverse: faces.extend(((a[j],b[jj],b[j]),(a[j],a[jj],b[jj])))
            else: faces.extend(((a[j],b[j],b[jj]),(a[j],b[jj],a[jj])))
    for j in range(nw-1):
        ann(np.arange(j*nv,(j+1)*nv),np.arange((j+1)*nv,(j+2)*nv),True)
    off=nw*nv; last=np.arange((nw-1)*nv,nw*nv)
    for j in range(n-2):
        cur=np.arange(off+j*nv,off+(j+1)*nv); ann(last,cur,True); last=cur
    top=len(F)-2
    for j in range(nv): faces.append((last[j],last[(j+1)%nv],top))
    off+=len(ui)*nv; last=np.arange(nv)
    for j in range(n-2):
        cur=np.arange(off+j*nv,off+(j+1)*nv); ann(last,cur,False); last=cur
    bot=len(F)-1
    for j in range(nv): faces.append((last[j],bot,last[(j+1)%nv]))
    return F,N,np.asarray(faces,np.int64),np.asarray(labels,float),max(errors)

def write_obj(path,F,faces):
    with Path(path).open("w") as out:
        out.write("# Run157 complete closed candidate mesh; material domain is in metadata.\n")
        for p in F: out.write("v %.17g %.17g %.17g\n"%tuple(p))
        for tri in faces: out.write("f %d %d %d\n"%tuple(tri+1))

def artifacts(geom,x,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    records=[]
    for i,t in enumerate(MESH_TIMES):
        F,N,faces,labels,clock_error=material_mesh(geom,x,t)
        np.savez_compressed(out/f"whole-t{i}.npz",vertices=F,normals=N,faces=faces,
                            material_labels=labels,t=np.array(t),
                            material_shift=np.array(math.pi*t/2))
        write_obj(out/f"whole-t{i}.obj",F,faces)
        phase=np.angle(np.sum(np.exp(1j*labels[faces,2]),axis=1))%(2*math.pi)
        colors=plt.get_cmap("twilight")(phase/(2*math.pi))
        fig=plt.figure(figsize=(10,5),dpi=160)
        for j,az in enumerate((35.,125.)):
            ax=fig.add_subplot(1,2,j+1,projection="3d")
            poly=Poly3DCollection(F[faces],linewidths=0,
                                 facecolors=colors,alpha=1.)
            ax.add_collection3d(poly)
            ax.set_xlim(-2.05,2.05); ax.set_ylim(-2.05,2.05); ax.set_zlim(-2.05,2.05)
            ax.set_box_aspect((1,1,1)); ax.view_init(22,az)
            ax.set_title(f"T={t:.2f}, material shift={t:.2f} pi/2")
        fig.suptitle("Run157 actual closed world candidate; metric/reach gates are in audit.json")
        fig.tight_layout(); fig.savefig(out/f"whole-t{i}.png"); plt.close(fig)
        records.append({"t":t,"vertices":len(F),"faces":len(faces),
                        "npz":f"whole-t{i}.npz","obj":f"whole-t{i}.obj",
                        "png":f"whole-t{i}.png","material_clock_max_error":clock_error})
    atomic_json(out/"mesh_manifest.json",{
        "frames":records,
        "analytic_surface":"r1233_world_geometry.Geometry.cap and .band with the saved coefficient state",
        "finite_mesh":"The triangle mesh is an artifact, not the definition of the C2 immersion.",
        "normal_orientation":"outward; lower chart is the reflected upper chart",
        "material_movie":"T -> actual world F_T(s,q+pi*T/2); every vertex uses an actual inverse clock",
        "material_labels":"Columns: chart (0 band, +1 upper, -1 lower, +/-2 poles), w or cap u, unshifted material q",
        "color":"Fixed material q, constant across the five frames"})
    return records

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--frozen",required=True); p.add_argument("--refinements",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    frozen=json.loads((Path(a.frozen)/"frozen_metric.json").read_text())
    if frozen["manifest_hash"]!=sha_json(manifest()): raise RuntimeError("Changed manifest")
    ref=Path(a.refinements)
    done=json.loads((ref/"refinement_complete.json").read_text())
    if done["frozen_metric_hash"]!=frozen["sha256"]: raise RuntimeError("Changed metric")
    records=[]
    for stage in STAGES[3:]:
        geom,x,meta=make_geom(ref/stage.name/"complete.npz",frozen)
        rec=full_quadrature(geom,x,AUDIT_LEVELS[0],out/f"{stage.name}-A1.json")
        records.append(rec)
    finalgeom,finalx,finalmeta=make_geom(ref/"F3"/"complete.npz",frozen)
    dense=full_quadrature(finalgeom,finalx,AUDIT_LEVELS[1],out/"F3-A2.json")
    pairs=pair_audit(finalgeom,finalx,out/"normal_pairs.json")
    witness=material_witness(finalgeom,finalx)
    atomic_json(out/"material_witness.json",witness)
    mesh=artifacts(finalgeom,finalx,out)
    old=records[-1]["all_time_samples"]; new=dense["all_time_samples"]
    invariants={}
    for name in ("signed_volume_quadrature","willmore_quadrature",
                 "central_second_moment_quadrature","actual_mouth_bending_energy_quadrature"):
        delta=new[-1][name]-new[0][name]
        disagreement=max(abs(new[0][name]-old[0][name]),
                         abs(new[-1][name]-old[-1][name]))
        invariants[name]={"endpoint_difference":delta,
                          "two_resolution_endpoint_disagreement":disagreement,
                          "nonzero_separation_observed":abs(delta)>20*disagreement+1e-11,
                          "validated_interval_separation":False,
                          "mouth_energy_requires_intrinsic_rim_identification":name=="actual_mouth_bending_energy_quadrature"}
    errs=[max(z["componentwise_max_over_full_grid"]) for z in records]
    dmax=max(r["diameter_sample_max"] for r in pairs["times"])
    qmin=min(r["minimum_sample_normal_quotient"] for r in pairs["times"])
    audit={
        "run":157,"metric_sha256":frozen["sha256"],"manifest_hash":sha_json(manifest()),
        "source_identity":source_identity(),"environment":environment_identity(),
        "full_budget":{"designs":12,"design_stages":["D1","D2","D3"],
                       "frozen_stages":["F1","F2","F3"],"audits":list(AUDIT_LEVELS),
                       "normal_pairs":PAIR_BUDGET},
        "actual_closed_C2_world_map_when_guards_inactive":True,
        "clock_and_frame_guards_inactive_at_stage_holdout":(
            finalmeta["quality"]["min_q0_prime"]>.05 and
            finalmeta["quality"]["min_q1_prime"]>.05 and
            finalmeta["quality"]["max_abs_theta_prime"]<.98),
        "closure_reason":"Hard actual mouth two-jets, two regular Cartesian poles, and the exact A quarter relation.",
        "same_frozen_metric_in_all_refinements":True,
        "common_grid_refinement_errors":errs,
        "strict_common_grid_decrease":all(errs[j]<errs[j-1] for j in range(1,3)),
        "dense_gram_component_max":dense["componentwise_max_over_full_grid"],
        "normal_chord_mesh_infimum":qmin,"whole_mesh_diameter_max":dmax,
        "material_half_chord_witness":witness["half_chord_difference"],
        "image_invariants":invariants,"mesh_frames":mesh,
        "machine_floor_established":False,
        "continuous_gram_certificate":False,
        "continuous_all_time_certificate":False,
        "global_reach_lower_bound":None,
        "delta_E_proved":False,
        "status":"NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE",
        "unpaid_acceptance_gates":[
            "A validated all-angle/all-time bound for the three Gram components.",
            "A proved same-input refinement or machine-floor conclusion, not just decreasing sampled errors.",
            "A continuous whole-body diameter bound and global normal-chord/reach lower bound at every time.",
            "A validated nonzero whole-image invariant or other true noncongruence proof.",
            "The material witness divided by a true whole-body diameter bound.",
        ],
    }
    atomic_json(out/"audit.json",audit)
    files=[]
    for fp in sorted(out.iterdir()):
        if fp.is_file():
            files.append({"name":fp.name,"bytes":fp.stat().st_size,
                          "sha256":hashlib.sha256(fp.read_bytes()).hexdigest()})
    atomic_json(out/"artifact_identity.json",files)
    print(json.dumps({"event":"full_audit_complete","status":audit["status"],
                      "dense_gram_max":max(audit["dense_gram_component_max"]),
                      "metric_hash":frozen["sha256"]}),flush=True)

if __name__=="__main__":
    main()
