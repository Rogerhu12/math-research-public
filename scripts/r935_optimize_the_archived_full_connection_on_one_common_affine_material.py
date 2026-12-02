"""Continue archived full-connection fields on one affinely designed material.

The input NPZ contains the four time coefficients of a real Hopf run.
A constant A transforms every compatible angular one-form to A omega/det A.
For K=A^-1 A^-T the actual curvature is A/det A times
d omega + K (omega_s cross omega_phi). The material is A X at every t.
The five shape controls have tr(K)=3. All extra curvature fields have the
form -f n cross C dX, C a constant ambient symmetric matrix. They therefore
preserve torsion identically. Neither Hopf moments nor spectra are refit.
"""
import argparse
import hashlib
import json
import traceback
from pathlib import Path
from time import monotonic_ns
from types import SimpleNamespace

import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr

import r935_solve_both_polar_Hopf_moments_in_the_actual_ring_isothermal_chart as hp
from r935_longdouble_refined_meridian_and_rotation_fields import _json_numbers


def mag(v):
    return np.linalg.norm(v,axis=-1)


def mul(M,v):
    return np.einsum("ij,...j->...i",M,v,optimize=False)


def matrix_basis():
    b=np.zeros((6,3,3))
    for i in range(3):
        b[i,i,i]=1.
    for k,(i,j) in enumerate(((0,1),(1,2),(2,0)),3):
        b[k,i,j]=b[k,j,i]=1/np.sqrt(2.)
    return b,np.stack(((b[0]-b[1])/np.sqrt(2.),(b[0]+b[1]-2*b[2])/np.sqrt(6.),*b[3:]))


AMB,SHAPE=matrix_basis()


def affine(y):
    K=np.eye(3)+np.einsum("i,ijk->jk",y,SHAPE)
    lam,O=np.linalg.eigh(K)
    if np.min(lam)<=0.:
        raise ArithmeticError("candidate common metric has indefinite inverse stretch")
    A=(O*lam**-.5)@O.T
    return K,A,A/np.linalg.det(A),lam


def time_sum(t,a):
    return np.einsum("tk,k...->t...",t,a,optimize=True)


def angular_bases(d):
    X,Y,n=d["T"],d["V"],d["N"]
    E,F,G=d["E"],d["F"],d["G"]
    det=E*G-F**2
    q=d["q0"]*d["W"]
    mid=(2*det*d["H"]-(G-E)*q.real-2*F*q.imag)/(E+G)
    a,b,c=mid+q.real,-q.imag,mid-q.real
    def dn(v,w):
        return -((G*v-F*w)[:,:,None]*X+(E*w-F*v)[:,:,None]*Y)/det[:,:,None]
    ns,np_=dn(a,b),dn(b,c)
    z=lambda C,v:mul(C,v)
    U=np.stack([-np.cross(n,z(C,X)) for C in AMB],axis=-2)
    V=np.stack([-np.cross(n,z(C,Y)) for C in AMB],axis=-2)
    D=np.stack([-np.cross(ns,z(C,Y))+np.cross(np_,z(C,X)) for C in AMB],axis=-2)
    return U,V,D


class Scalars:
    def __init__(self,x,p,modes,centres,widths):
        self.angular=[(0,0)]+[(m,ph) for m in modes if m for ph in (0,1)]
        self.P=np.stack([np.cos(m*p) if ph==0 else np.sin(m*p) for m,ph in self.angular],axis=-1)
        self.Pp=np.stack([-m*np.sin(m*p) if ph==0 else m*np.cos(m*p) for m,ph in self.angular],axis=-1)
        radial=[]
        rate=[]
        for c,w in zip(centres,widths,strict=True):
            z=(x-c)/w
            live=abs(z)<1.
            h=np.zeros_like(z)
            hp_=np.zeros_like(z)
            den=1-z[live]**2
            h[live]=np.exp(1.-1./den)
            hp_[live]=h[live]*(-2*z[live]/(w*den**2))
            radial.append(h)
            rate.append(hp_)
        self.b=np.stack(radial,axis=1)
        self.db=np.stack(rate,axis=1)
        self.s=1./np.cosh(x)
        self.glob=np.stack((np.ones_like(x),np.tanh(x)),axis=1)
        self.dglob=np.stack((np.zeros_like(x),self.s**2),axis=1)
        self.shape=(len(centres),len(self.angular),6)
        self.count=int(np.prod(self.shape))+12

    def pack(self,r,p,C):
        return np.einsum("xi,ijc,pj->xpc",r,C,p,optimize=True)

    def reverse(self,r,p,E):
        return np.einsum("xi,xpc,pj->ijc",r,E,p,optimize=True)

    def apply(self,v):
        C=v[:-12].reshape(self.shape)
        g=v[-12:].reshape(2,6)
        f=self.pack(self.b,self.P,C)+(self.glob@g)[:,None,:]
        fx=self.pack(self.db,self.P,C)+(self.dglob@g)[:,None,:]
        fp=self.pack(self.b,self.Pp,C)
        fac=self.s[:,None,None]
        return f,fx/fac,fp/fac

    def adj(self,a,b,c):
        b=b/self.s[:,None,None]
        c=c/self.s[:,None,None]
        local=self.reverse(self.b,self.P,a)+self.reverse(self.db,self.P,b)+self.reverse(self.b,self.Pp,c)
        globe=self.glob.T@np.sum(a,axis=1)+self.dglob.T@np.sum(b,axis=1)
        return np.r_[local.ravel(),globe.ravel()]


class Space:
    def __init__(self,source,ix,ip,opt):
        x=source["x"][ix]
        p=source["p"][ip]
        self.x,self.p=x,p
        self.weights=1./np.cosh(x)**2
        mix=float(opt.get("belt_weight",.26))
        belt=np.exp(-np.maximum(abs(x)-5.8,0.)**2)
        self.weights=(1-mix)*self.weights/np.sum(self.weights)+mix*belt/np.sum(belt)
        self.weights=self.weights[:,None]/len(p)
        self.primary_weight=(1./np.cosh(x)**2/np.sum(1./np.cosh(x)**2)/len(p))[:,None]
        self.U,self.V,self.D=(a[ix][:,ip] for a in source["bases"])
        self.raw=tuple(a[:,ix][:,:,ip] for a in source["raw"])
        self.norm1=np.sum(self.primary_weight[:,:,None]*(self.raw[0][0]**2+self.raw[1][0]**2))
        centers=opt.get("centers",[-4.4,-3.,-1.65,0.,1.65,3.,4.4])
        widths=opt.get("widths",[2.,1.6,1.85,2.25,1.85,1.6,2.])
        even=opt.get("even_modes",[0,2,4,6,8,10,12,16,24,26,28])
        odd=opt.get("odd_modes",[1,3,5,7,9,11,13,15,19,23,25])
        self.blocks=[Scalars(x,p,v,centers,widths) for v in (even,odd,even)]
        self.cuts=np.cumsum([0]+[s.count for s in self.blocks])

    def field(self,block,v):
        f,fs,fp=block.apply(v)
        comb=lambda b,c:np.einsum("xpj,xpjk->xpk",b,c,optimize=False)
        return comb(f,self.U),comb(f,self.V),comb(f,self.D)+comb(fs,self.V)-comb(fp,self.U)

    def adj(self,block,a,b,d):
        dot=lambda b,c:np.einsum("xpk,xpjk->xpj",b,c,optimize=False)
        return block.adj(dot(a,self.U)+dot(b,self.V)+dot(d,self.D),dot(d,self.V),-dot(d,self.U))

    def varied(self,c):
        fields=[self.field(b,c[lo:hi]) for b,lo,hi in zip(self.blocks,self.cuts[:-1],self.cuts[1:],strict=True)]
        return tuple(np.stack([v[j] for v in fields]) for j in range(3))

    def total(self,c,ratio):
        scaled=[v*ratio**np.arange(1,5)[:,None,None,None] for v in self.raw]
        corr=self.varied(c)
        for a,b in zip(scaled,corr,strict=True):
            a[1:]+=b
        return tuple(scaled),corr

    def moments(self,U,V):
        W=self.primary_weight[:,:,None]/self.norm1
        return np.sum(W*(U*self.raw[0][0]+V*self.raw[1][0]),axis=(1,2,3))

    def moments_adj(self,a):
        W=self.primary_weight[:,:,None]/self.norm1
        v=a[:,None,None,None]*W
        return v*self.raw[0][0],v*self.raw[1][0]


def shape_clip(y,lo,hi):
    K=np.eye(3)+np.einsum("k,kij->ij",y,SHAPE)
    e,O=np.linalg.eigh(K)
    a,b=np.min(e)-hi,np.max(e)-lo
    for _ in range(60):
        m=(a+b)/2
        if np.sum(np.clip(e-m,lo,hi))>3.:
            a=m
        else:
            b=m
    K=(O*np.clip(e-(a+b)/2,lo,hi))@O.T
    return np.einsum("kij,ij->k",SHAPE,K-np.eye(3))


class Equations:
    def __init__(self,S,c,y,ratio,design,opt):
        self.S,self.y,self.design=S,y,design
        self.K=affine(y)[0]
        self.ts=np.stack([hp.time_functions(t) for t in opt.get("times",[.135,.27,.405,.54,.675,.80,.905,1.])])
        total,corr=S.total(c,ratio)
        self.U,self.V,self.D=(time_sum(self.ts,a) for a in total)
        self.cross=np.cross(self.U,self.V)
        self.w=np.sqrt(S.weights/len(self.ts))[None,:,:,None]
        self.pin=float(opt.get("pin_weight",.15))
        self.pins=S.moments(corr[0],corr[1])
        self.R=self.residual()
        self.nc=len(c)
        self.size=self.nc+(5 if design else 0)

    def residual(self):
        v=self.D+mul(self.K,self.cross)
        return np.r_[(self.w*v).ravel(),self.pin*self.pins]

    def forward(self,v):
        a,b,d=self.S.varied(v[:self.nc])
        ds=time_sum(self.ts[:,1:],d)
        u=time_sum(self.ts[:,1:],a)
        w=time_sum(self.ts[:,1:],b)
        ds+=mul(self.K,np.cross(u,self.V)+np.cross(self.U,w))
        if self.design:
            ds+=mul(np.einsum("k,kij->ij",v[-5:],SHAPE),self.cross)
        return np.r_[(ds*self.w).ravel(),self.pin*self.S.moments(a,b)]

    def reverse(self,v):
        z=v[:-3].reshape(self.D.shape)*self.w
        kz=mul(self.K,z)
        tr=self.ts[:,1:].T
        a=time_sum(tr,np.cross(self.V,kz))
        b=time_sum(tr,np.cross(kz,self.U))
        d=time_sum(tr,z)
        g,h=self.S.moments_adj(self.pin*v[-3:])
        a+=g
        b+=h
        out=np.concatenate([self.S.adj(block,u,w,der) for block,u,w,der in zip(self.S.blocks,a,b,d,strict=True)])
        if self.design:
            zc=z.reshape(-1,3).T@self.cross.reshape(-1,3)
            out=np.r_[out,np.einsum("kij,ij->k",SHAPE,zc)]
        return out

    def shape_rows(self):
        return np.stack([(mul(M,self.cross)*self.w).ravel() for M in SHAPE],axis=1)


def improve(S,c,y,ratio,design,opt):
    report=[]
    bounds=opt.get("K_eigen_bounds",[.65,1.4])
    if design:
        q=Equations(S,c,y,ratio,True,opt)
        D=q.shape_rows()
        step,_,rank,sv=np.linalg.lstsq(D,-q.R[:-3],rcond=1.e-12)
        yy=shape_clip(y+step,*bounds)
        qq=Equations(S,c,yy,ratio,True,opt)
        report.append(dict(stage="affine_only",actual_rank=int(rank),singular=sv.tolist(),before=float(np.linalg.norm(q.R)),
                   after=float(np.linalg.norm(qq.R)),common_shape=yy.tolist()))
        if np.linalg.norm(qq.R)<np.linalg.norm(q.R):
            y=yy
    for it in range(int(opt.get("iterations",3))):
        q=Equations(S,c,y,ratio,design,opt)
        size=q.size
        jac=LinearOperator((len(q.R),size),matvec=q.forward,rmatvec=q.reverse,dtype=float)
        rec=dict(stage="joint" if design else "frozen_metric",iteration=it,before=float(np.linalg.norm(q.R)),pin=q.pins.tolist())
        if it==0:
            rng=np.random.default_rng(812935)
            u=rng.normal(size=size)
            v=rng.normal(size=len(q.R))
            lhs=float(v@q.forward(u))
            rhs=float(u@q.reverse(v))
            rec["adjoint_pair"]=[lhs,rhs]
            rec["adjoint_relative"]=abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs))
            if rec["adjoint_relative"]>2.e-10:
                raise ArithmeticError("full connection Jacobian transpose failed")
        sol=lsmr(jac,-q.R,damp=float(opt.get("damp",1.5e-5)),
                 atol=2.e-6,btol=2.e-6,maxiter=int(opt.get("lsmr",64)))
        step=sol[0]
        rec.update(lsmr_stop=int(sol[1]),lsmr_iterations=int(sol[2]),linear_residual=float(sol[3]))
        accepted=False
        for f in (1.,.5,.25,.125,.0625,.03125):
            cc=c+f*step[:len(c)]
            yy=shape_clip(y+f*step[-5:],*bounds) if design else y
            trial=Equations(S,cc,yy,ratio,design,opt)
            loss=np.linalg.norm(trial.R)
            if loss<(1.-1.e-7)*rec["before"]:
                c,y=cc,yy
                rec.update(after=float(loss),step=f,pin_after=trial.pins.tolist())
                accepted=True
                break
        report.append(rec)
        if not accepted:
            break
    return c,y,report


def geometry_source(old,cfg,ring,rootdoc,prior,archive,opt):
    root=next(r for r in reversed(rootdoc["targets"]) if r["readings"])
    if root["shape"]["fixed_parameters"]!=prior["fixed_parameters"] or root["frozen_affine_material"]!=prior["affine_material"]:
        raise ValueError("archived Hopf family and frozen secant are distinct materials")
    if rootdoc["eps"]!=ring["eps"] or rootdoc["ray"]!=ring["ray"] or rootdoc["center_columns"]!=ring["center_columns"]:
        raise ValueError("input ring and continuous secant disagree")
    rawsha=hashlib.sha256(archive.read_bytes()).hexdigest()
    found=[(v,a) for v in prior["levels"] for a in v["loads"] if a.get("field_checkpoint",{}).get("sha256")==rawsha]
    if len(found)!=1:
        raise ValueError("provided NPZ is not a unique actual Hopf checkpoint in the supplied summary")
    level,record=found[0]
    n,m,R,nx,na=level["grid"]
    with np.load(archive,allow_pickle=False) as f:
        x,p=f["x"],f["phi"]
        rawu,rawv=f["wx"],f["wp"]
    if (rawu.shape!=(4,nx,na,3) or rawv.shape!=rawu.shape or len(x)!=nx or len(p)!=na):
        raise ValueError("saved full-connection fields have incompatible dimensions")
    geo=hp.RingGeometry(old,cfg,ring,root)
    step,far,tol=root["shape"]["quality"]
    profile=hp.Profile(old,geo.cols,geo.eps,geo.N,geo.par,far,step)
    modes={j:hp.FixedPhase(profile,j,k,root["shape"]["modes"][str(j)],tol) for j,k in
           zip((3,13),rootdoc["material_sturm_indices"][:2],strict=True)}
    norm=prior["first_rotation_pin"]
    U=hp.UniformRing(geo,n,m,R)
    U.first(modes,norm)
    d=U.geometry(x,p)
    co=np.cosh(x)[:,None,None]
    reconstructed=hp.fixed_connection(SimpleNamespace(d=d),d["h1"],d["q1"])
    first_raw=[a[0].copy() for a in (rawu,rawv)]
    # The archived Hopf first coefficient came from a discretized global
    # inverse. Use the native meridian eigenmode, including its actual q1.
    # The compatible symmetric form and the native spin gradient are checked
    # separately. All derivatives in the actual curvature use the former.
    load=record["load"]
    rawu[0]=load*reconstructed[0]
    rawv[0]=load*reconstructed[1]
    rr=U.to_r(U.x)
    w=geo.velocity(np.arcsin(np.tanh(rr)),U.phi,modes)/norm
    xx,pp,*_=U.inverse(x[:,None],p[None,:])
    truew=np.stack([U.at(hp.nodal_interpolant(w[:,:,j]),xx,pp) for j in range(3)],axis=-1)
    grad1=(hp.dx(truew,x),hp.dq(truew))
    D=np.stack([hp.dx(b,x)-hp.dq(a) for a,b in zip(rawu,rawv,strict=True)])
    ar=[float(np.max(mag((a-load*b)*co))) for a,b in zip(first_raw,reconstructed,strict=True)]
    wr=[float(np.max(mag((a-b)*co))) for a,b in zip(reconstructed,grad1,strict=True)]
    linear=mag(D[0]*co**2)/load
    U0,V0,D0=angular_bases(d)
    fac=co[:,:,:,None]
    src=dict(x=x,p=p,raw=(rawu*co,rawv*co,D*co**2),bases=(U0*fac,V0*fac,D0*fac**2))
    diag=dict(source_grid=level["grid"],source_load=load,source_field_sha256=rawsha,normalized_first_archive_replacement=ar,
              native_symmetric_vs_spin_gradient_round=wr,native_symmetric_linear_curvature_whole=float(np.max(linear)),
              native_symmetric_linear_curvature_belt=float(np.max(linear[abs(x)<5.8])),
              native_spin_mixed_partial_round=float(np.max(mag((hp.dx(grad1[1],x)-hp.dq(grad1[0]))*co**2))),
              native_spin_first_torsion_round=float(np.max(mag((np.cross(grad1[0],d["V"])-np.cross(grad1[1],d["T"]))*co**2))),
              physical_primary_symmetry=U.report["central_first_symmetry_component_relative"],isothermal_validation=d["reading"])
    return U,d,src,diag


class AffineU:
    def __init__(self,U,A):
        self.base,self.A=U,A
        self.g=SimpleNamespace(diam=U.g.diam*np.linalg.norm(A,2))

    def mapped(self,d):
        X,T,P=(mul(self.A,d[k]) for k in ("Z","T","V"))
        cr=np.cross(T,P)
        E,F,G=hp.gram(T,P)
        return dict(Z=X,T=T,V=P,N=cr/mag(cr)[:,:,None],E=E,F=F,G=G,W=(E+G)/2)

    def geometry(self,x,p):
        return self.mapped(self.base.geometry(x,p))


class RealPosition:
    def __init__(self,U,d,x,p,A,wx,wp):
        self.U,self.x,self.p=AffineU(U,A),x,p
        self.d=self.U.mapped(d)
        self.wx,self.wp=wx,wp

    def fields(self,c,t,load):
        a=hp.time_functions(t)
        wx,wp=(np.einsum("k,k...->...",a,v,optimize=True) for v in (self.wx,self.wp))
        d=self.d
        dot=lambda a,b:np.sum(a*b,axis=-1)
        aa=dot(d["N"],np.cross(wx,d["T"]))
        b1=dot(d["N"],np.cross(wx,d["V"]))
        b2=dot(d["N"],np.cross(wp,d["T"]))
        cc=dot(d["N"],np.cross(wp,d["V"]))
        return (aa+cc)/(2*d["W"]),(aa-cc-1j*(b1+b2))/(2*d["W"])


def measure(S,c,y,ratio,U,d,opt):
    total,_=S.total(c,ratio)
    u,v,der=total
    K,A,B,lam=affine(y)
    co=np.cosh(S.x)[:,None,None]
    wx,wp=mul(B,u)/co,mul(B,v)/co
    independent=np.stack([hp.dx(b,S.x)-hp.dq(a) for a,b in zip(wx,wp,strict=True)])*co**2
    discrepancy=mag(independent-mul(B,der))
    fam=RealPosition(U,d,S.x,S.p,A,wx,wp)
    ex,ep=fam.d["T"],fam.d["V"]
    torsion=mag((np.cross(wx,ep)-np.cross(wp,ex))*co**2)
    phase=np.stack([hp.time_functions(4*j/9) for j in range(9)])
    F=mul(B,time_sum(phase,der)+mul(K,np.cross(time_sum(phase,u),time_sum(phase,v))))
    four=np.fft.rfft(F,axis=0)/9
    k=np.arange(1,5)
    axis=fam.d["N"]
    fn=np.sum(four*axis,axis=-1)
    ft=four-fn[:,:,:,None]*axis
    peak=np.zeros(mag(axis).shape)
    pn,pt=peak.copy(),peak.copy()
    rms=np.sqrt(S.weights)
    trms=[]
    for t in np.linspace(0.,1.,97):
        phase=np.exp(1j*k*np.pi*t/2)
        z=four[0].real+2*np.einsum("j,j...->...",phase,four[1:],optimize=True).real
        n=np.sum(z*axis,axis=-1)
        pt=np.maximum(pt,mag(z-n[:,:,None]*axis))
        pn=np.maximum(pn,abs(n))
        peak=np.maximum(peak,mag(z))
        trms.append(float(np.linalg.norm(rms*mag(z))))
    def rem(f):
        return 2*(np.pi/2)**2*np.einsum("k,k...->...",k**2,f[1:])/(8*96**2)
    env=peak+rem(mag(four))
    hit=np.unravel_index(np.argmax(env),env.shape)
    doc=dict(material_K=K.tolist(),initial_affine_A=A.tolist(),inverse_stretch_eigenvalues=lam.tolist(),
        true_initial_diameter_upper=float(fam.U.g.diam),true_reference_affine_reach_factor_lower=float(np.min(np.linalg.svd(A,compute_uv=False))**2/np.linalg.norm(A,2)),
        full_time_nodal_curvature_envelope=float(np.max(env)),time_rms_largest=float(max(trms)),
        normal_envelope=float(np.max(pn+rem(abs(fn)))),tangential_envelope=float(np.max(pt+rem(mag(ft)))),
        lattice_peak=float(np.max(peak)),core=float(np.max(env[abs(S.x)<2.])),
        ring=float(np.max(env[(abs(S.x)>=2.)&(abs(S.x)<=5.8)])),tips=float(np.max(env[abs(S.x)>5.8])),
        worst_s_phi=[float(S.x[hit[0]]),float(S.p[hit[1]])],archived_fourier_omegas=True,
        torsion_coefficients_max=np.max(torsion,axis=(1,2)).tolist(),
        independent_differentiation_max=np.max(discrepancy,axis=(1,2)).tolist(),
        independent_differentiation_belt=np.max(discrepancy[:,abs(S.x)<5.8],axis=(1,2)).tolist(),
        envelope_scope="all t in [0,1] on the archived truncated spatial mesh, floating point")
    return doc,fam,dict(wx=wx,wp=wp,x=S.x,phi=S.p,K=K,A=A,spatial_coefficients=c,common_shape=y)


def main(old,cfg,ring,root,prior,archive,out):
    start=monotonic_ns()
    excluded=0
    doc=dict(identity=cfg["identity"],levels=[])
    opt=cfg["search"].get("affine_full_connection",{})
    def emit(key,row):
        nonlocal excluded
        tm=monotonic_ns()
        print("R935_AFFINE_OMEGA",key,json.dumps(_json_numbers(row),allow_nan=False,separators=(",",":")),flush=True)
        excluded+=monotonic_ns()-tm
    def save():
        nonlocal excluded
        tm=monotonic_ns()
        doc["exclusive_science_ns"]=tm-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(doc),allow_nan=False,separators=(",",":"))+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-tm
        return raw
    try:
        U,d,src,audit=geometry_source(old,cfg,ring,root,prior,archive,opt)
        doc.update(initial=audit,original_static_profile_a=old["profile_a"],frozen_parameters=prior["fixed_parameters"])
        emit("physical_first",audit)
        save()
        x,p=src["x"],src["p"]
        allspace=Space(src,np.arange(len(x)),np.arange(len(p)),opt)
        c=np.zeros(allspace.cuts[-1])
        y=np.zeros(5)
        for k,lev in enumerate(opt.get("levels",[[8,1,1.],[4,1,1.],[4,1,1.5]])):
            xs,ps,ratio=int(lev[0]),int(lev[1]),float(lev[2])
            ix=np.unique(np.r_[np.arange(k%xs,len(x),xs),len(x)//2,0,len(x)-1])
            ip=np.arange(k%ps,len(p),ps)
            S=Space(src,ix,ip,opt)
            if len(ip)<1+2*max(m for b in S.blocks for m,_ in b.angular):
                raise ValueError("training longitude lattice does not resolve the declared regular angular controls")
            if k and ratio!=previous_ratio:
                for j,(a,b) in enumerate(zip(S.cuts[:-1],S.cuts[1:],strict=True),start=2):
                    c[a:b]*=(ratio/previous_ratio)**j
            previous_ratio=ratio
            rr=dict(level=list(lev),true_training_grid=[len(ix),len(ip)],fixed_metric=(k>0),unknown_count=len(c))
            doc["levels"].append(rr)
            rr["before"],_,_=measure(allspace,c,y,ratio,U,d,opt)
            emit("incoming",dict(level=lev,reading=rr["before"]))
            save()
            c,y,rr["solver"]=improve(S,c,y,ratio,k==0,opt)
            if k==0:
                frozen=y.copy()
            elif not np.array_equal(y,frozen):
                raise ArithmeticError("a time-independent frozen common design changed during refinement")
            rr["after"],fam,fields=measure(allspace,c,y,ratio,U,d,opt)
            emit("curvature",dict(level=lev,solver=rr["solver"],reading=rr["after"]))
            tm=monotonic_ns()
            name="affine-omega-state-"+str(k)+".npz"
            np.savez_compressed(out/name,**fields)
            rr["field_checkpoint"]=dict(file=name,bytes=(out/name).stat().st_size,sha256=hashlib.sha256((out/name).read_bytes()).hexdigest())
            excluded+=monotonic_ns()-tm
            save()
            rr["positions"]=[]
            for t in opt.get("position_times",[.5,1.]):
                read=hp.position(fam,None,float(t),1.,int(opt.get("position_degree",38)))
                rr["positions"].append(dict(time=t,actual=read))
                emit("position",dict(level=lev,time=t,reading=read))
            save()
        doc["status"]="evaluated one common material on the archived truncated grid and independent actual position grids"
    except Exception as exc:
        doc.update(status="incomplete",error=repr(exc),traceback=traceback.format_exc())
        emit("error",dict(error=doc["error"],traceback=doc["traceback"]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],summary_sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for k in ("static","config","ring","previous","prior","fields","out"):
        ap.add_argument("--"+k,type=Path,required=True)
    arg=ap.parse_args()
    main(*(json.loads(getattr(arg,k).read_text()) for k in ("static","config","ring","previous","prior")),arg.fields,arg.out)
