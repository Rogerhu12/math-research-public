"""Fitted normal waves with a tangent corrector along a compressive asymptotic characteristic."""
import importlib.util
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix

def load_base():
    loc=Path(__file__).resolve().parent
    for name in ("residual_stress.py","fdae-residual-stress.py","fdae-fixed-residual-stress.py"):
        if (loc/name).is_file():
            spec=importlib.util.spec_from_file_location("r435_residual_kernel",loc/name)
            base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
            return base
    raise FileNotFoundError("put the registered residual_stress.py beside this file")

base=load_base()
raw_modes=base.native_directions

def jets(grid,c,rec):
    j,t,rb,field,E,G=rec
    v,u=base.frame(c,grid,rec)
    n=np.cross(v,u); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    rr=field[...,3,:]+base.pull(c,rb[2],grid.harm[0])
    ra=field[...,4,:]+base.pull(c,rb[1],grid.harm[1])
    aa=field[...,5,:]+base.pull(c,rb[0],grid.harm[2])
    B=(base.dot(n,rr)/E,base.dot(n,ra)/np.sqrt(E*G),base.dot(n,aa)/G)
    return v,u,n,B


def qspeed(A,s,j,t):
    lo=np.maximum(0.,t-2e-6);hi=np.minimum(1.,t+2e-6)
    return (A.qpos(s,j,hi)-A.qpos(s,j,lo))/(hi-lo)


def asymptotic_sites(A,grid,c,opt):
    sites=[];peak=0.
    for rec in grid.records:
        j,t,_,_,E,G=rec
        q=A.qpos(grid.s,j,t); qv=qspeed(A,grid.s,j,t)
        v,u,n,(b11,b12,b22)=jets(grid,c,rec)
        e,f,g=base.strains(v,u);peak=max(peak,float(base.magnitude(e,f,g).max()))
        mid=(b11+b22)/2; dif=(b22-b11)/2; amp=np.hypot(dif,b12)
        saddle=abs(mid)<amp
        angle=np.arccos(np.clip(-mid/np.maximum(amp,1e-40),-1,1))
        shift=np.arctan2(-b12,dif)
        for sign in (-1,1):
            theta=(shift+sign*angle)/2
            co,si=np.cos(theta),np.sin(theta)
            compress=-(e*co*co+2*f*si*co+g*si*si)
            om=np.minimum(np.pi*opt.spans*qv[:,None]/np.maximum(abs(co)*np.sqrt(E),1e-15),
                          opt.degree/np.maximum(abs(si)*np.sqrt(G),1e-15))
            # For equal compression, favor the ray with more resolved phase advance across its envelope.
            rank=np.where(saddle,compress*om/(om+40),-np.inf)
            for i in range(len(t)):
                for k in range(0,len(grid.u),10):
                    l=k+rank[i,k:k+10].argmax()
                    if rank[i,l]>0 and .003<q[i]<.997:
                        sites.append((float(rank[i,l]),dict(compression=float(compress[i,l]),chart=j,t=float(t[i]),
                              q=float(q[i]),u=float(grid.u[l]),theta=float(theta[i,l]),E=float(E[i,0]),G=float(G[i,0]),
                              qv=float(qv[i]),maximum_native_frequency=float(om[i,l]),
                              Btransverse=float(b11[i,l]*si[i,l]**2-2*b12[i,l]*si[i,l]*co[i,l]+b22[i,l]*co[i,l]**2))))
    picked=[]
    for _,site in sorted(sites,key=lambda z:-z[0]):
        if any(abs(site["q"]-d["q"])<opt.radial_width*.90 and abs(site["u"]-d["u"])<opt.angular_width*.85 for d in picked):continue
        picked.append(site)
        if len(picked)>=opt.sites:break
    return picked,peak


def relaxed(A,grid,c,sites,peak,opt):
    # Retain the original normal/Stiefel positions exactly, then project tangent correctors.
    original=raw_modes(A,grid,c,sites,peak,opt)
    nr,nm=c.shape; aw=base.angular_trapezoid(grid);ang=grid.harm[0]
    angular_mass=np.einsum("ukd,ukd,u->k",ang,ang,aw)
    mass=np.zeros((nr,nr)); pack=[]
    for s in sites:
        cc,ss=np.cos(s["theta"]),np.sin(s["theta"])
        k0=cc*np.sqrt(s["E"])/s["qv"]; k1=ss*np.sqrt(s["G"])
        for rate in opt.rates:
            om=rate*s["maximum_native_frequency"]
            for phase in (0.,np.pi/2):pack.append((s,om*k0,om*k1,phase))
    nmodes=len(pack);rhs=np.zeros((nr,nm,nmodes))
    for rec in grid.records:
        j,t,rb,_,E,G=rec
        q=A.qpos(grid.s,j,t);qv=qspeed(A,grid.s,j,t)
        r0=csr_matrix(rb[0]);mass+=(r0.T@r0).toarray()
        v,u,n,(b11,b12,b22)=jets(grid,c,rec)
        g11,g12,g22=base.dot(v,v),base.dot(v,u),base.dot(u,u)
        det=g11*g22-g12**2
        # The local material covector and dual tangent coordinates vary through the envelope.
        mproj=[np.einsum("rud,ukd,u->rku",item,ang,aw,optimize=True) for item in (n,v,u)]
        vals=[[],[],[]]
        for site,kr,ku,phase in pack:
            rq=q[:,None]-site["q"]; uq=grid.u[None,:]-site["u"]
            env=np.exp(-.5*((rq/opt.radial_width)**2+(uq/opt.angular_width)**2))
            rot=kr*rq+ku*uq+phase
            xi=kr*qv[:,None]/np.sqrt(E);eta=ku/np.sqrt(G); nn=xi*xi+eta*eta
            b1=b11*xi+b12*eta;b2=b12*xi+b22*eta
            radial=(b1*xi+b2*eta)/(nn*nn)
            a1=2*b1/nn-xi*radial;a2=2*b2/nn-eta*radial
            tangent=env*np.sin(rot)
            vals[0].append(env*np.cos(rot))
            vals[1].append(tangent*(g22*a1-g12*a2)/det)
            vals[2].append(tangent*(g11*a2-g12*a1)/det)
        proj=sum(h@np.stack(y,axis=-1) for h,y in zip(mproj,vals,strict=True))
        rhs+=(r0.T@proj.reshape(len(t),-1)).reshape(nr,nm,nmodes)
    B=base.bands(mass)
    for k in range(nm):rhs[:,k]=base.inverse_from_bands(B,rhs[:,k]/angular_mass[k],opt.damping)
    norm=np.sqrt(np.einsum("ijk,ijk->k",rhs,rhs))
    if np.any(norm<1e-24):raise ArithmeticError("zero relaxed projected physical position")
    # Both unrelaxed and relaxed columns permit a freely chosen tangent amplitude.
    return np.concatenate([original[:,:,:-1],rhs/norm,original[:,:,-1:]],axis=-1)

if __name__=="__main__":
    base.training_contacts=asymptotic_sites
    base.native_directions=relaxed
    base.main()
