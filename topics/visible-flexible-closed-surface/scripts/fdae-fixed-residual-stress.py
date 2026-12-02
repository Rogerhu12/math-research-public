"""Signed residual-stress/quartic physical position search on the fixed R435 metric."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded, eigh
from scipy.sparse import csr_matrix


REF = "53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d"
PARENT = "2117465492947440a44832401980f6aac3fb2ea481d4039fb8cec9e3f60c9101"
GRIDS = [(256,89,0.), (256,92,.5), (268,95,.217),
         (256,103,0.), (256,106,.5), (268,109,.217),
         (521,129,.7291), (601,143,.3511), (757,157,.417)]


def emit(event, **values):
    print(json.dumps(dict(event=event, **values), allow_nan=False, default=float), flush=True)


def dot(a,b):
    return np.einsum("...i,...i->...", a,b)


def pull(coeff, radial, angular):
    # Coefficients are radius x native channel, one D3-admissible scalar per channel.
    return np.einsum("rk,ukd->rud", radial@coeff, angular, optimize=True)


def frame(c, grid, rec):
    _,_,rb,base,E,G = rec
    a,b=grid.harm[:2]
    v=(base[...,1,:]+pull(c,rb[1],a))/np.sqrt(E)[:,:,None]
    u=(base[...,2,:]+pull(c,rb[0],b))/np.sqrt(G)[:,:,None]
    return v,u


def strains(v,u):
    return dot(v,v)-1, dot(v,u), dot(u,u)-1


def magnitude(e,f,g):
    return .5*(abs(e+g)+np.hypot(e-g,2*f))


def angular_trapezoid(grid):
    w=np.ones(len(grid.u)); w[[0,-1]]=.5
    if not np.allclose(np.diff(grid.u),np.pi/(3*(len(grid.u)-1)),rtol=1e-12,atol=1e-15):
        raise ValueError("training requires an unshifted uniform angular grid")
    return w


def training_contacts(A, grid, c, opts):
    sites=[]; peak=0.
    for rec in grid.records:
        j,t=rec[:2]; _,_,_,_,E,G=rec
        v,u=frame(c,grid,rec); e,f,g=strains(v,u)
        peak=max(peak,float(magnitude(e,f,g).max()))
        compress=.5*(np.hypot(e-g,2*f)-e-g)
        q=A.qpos(grid.s,j,t)
        for i in range(len(t)):
            # Keep angular bins separated even if different radial rows share a peak.
            for k in range(0,len(grid.u),12):
                l=k+compress[i,k:k+12].argmax()
                theta=.5*np.arctan2(2*f[i,l],e[i,l]-g[i,l])+np.pi/2
                # q_v is the unperturbed meridian speed divided by full active length.
                # Derive from qpos at two interior offsets, separately across every chart.
                sites.append((float(compress[i,l]),j,float(t[i]),float(q[i]),
                              float(grid.u[l]),float(theta),float(E[i,0]),float(G[i,0])))
    picked=[]
    for value,j,t,q,u,theta,E,G in sorted(sites,reverse=True):
        if value<=0: break
        if not (.001<q<.999): continue
        if any(abs(q-d["q"])<opts.radial_width*.65 and abs(u-d["u"])<opts.angular_width*.65 for d in picked):continue
        lo=max(0.,t-1e-5); hi=min(1.,t+1e-5)
        qv=float(np.diff(A.qpos(grid.s,j,np.array([lo,hi])))[0]/(hi-lo))
        picked.append(dict(compression=value,chart=j,t=t,q=q,u=u,theta=theta,E=E,G=G,qv=qv))
        if len(picked)==opts.sites:break
    return picked,peak


def bands(mat):
    n=len(mat); ab=np.zeros((6,n))
    for k in range(6): ab[k,:n-k]=np.diag(mat,-k)
    return ab


def inverse_from_bands(b, rhs, damping):
    scaled=b.copy(); scaled[0]+=damping*np.maximum(scaled[0],1e-26)
    fac=cholesky_banded(scaled,lower=True,check_finite=False)
    return cho_solve_banded((fac,True),rhs,check_finite=False)


def native_directions(A,grid,c,sites,peak,opt):
    nr,nm=c.shape; a,b=grid.harm[:2]; aw=angular_trapezoid(grid)
    am=np.einsum("ukd,uld,u->kl",a,a,aw,optimize=True)
    bm=np.einsum("ukd,uld,u->kl",b,b,aw,optimize=True)
    for matrix in (am,bm):
        if np.max(abs(matrix-np.diag(np.diag(matrix))))>1e-10*np.max(abs(matrix)):
            raise ArithmeticError("angular channel orthogonality failed")
    packets=[]
    for site in sites:
        sg,cg=np.sin(site["theta"]),np.cos(site["theta"])
        kr=cg*np.sqrt(site["E"])/site["qv"]; ku=sg*np.sqrt(site["G"])
        for rate in opt.rates:
            omega=rate/max(abs(kr)/(np.pi*opt.spans),abs(ku)/opt.degree,1e-12)
            for phase in (0.,np.pi/2):
                packets.append((site,kr*omega,ku*omega,phase))
    n=len(packets)
    moment=np.zeros((nr,nm,n)); force=np.zeros_like(c)
    mass_r=np.zeros((nr,nr)); dv_r=mass_r.copy(); du_r=mass_r.copy()
    for rec in grid.records:
        j,t,rb,_,E,G=rec
        r0,r1=csr_matrix(rb[0]),csr_matrix(rb[1]); q=A.qpos(grid.s,j,t)
        mass_r+=(r0.T@r0).toarray()
        dv_r+=(r1.T@r1.multiply(1/E)).toarray()
        du_r+=(r0.T@r0.multiply(1/G)).toarray()
        v,u=frame(c,grid,rec); e,f,g=strains(v,u)
        normal=np.cross(v,u); normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
        exposure=.025+.975*(magnitude(e,f,g)/peak)**opt.power
        if n:
            values=[]
            for site,kr,ku,phase in packets:
                rq=q[:,None]-site["q"]; uq=grid.u[None,:]-site["u"]
                env=np.exp(-.5*((rq/opt.radial_width)**2+(uq/opt.angular_width)**2))
                values.append(env*np.cos(kr*rq+ku*uq+phase))
            hdot=np.einsum("rud,ukd,u->rku",normal,a,aw,optimize=True)
            radial=hdot@np.stack(values,axis=-1)
            moment+=(r0.T@radial.reshape(len(q),-1)).reshape(nr,nm,n)
        # Exact local Stiefel target Q=H(HᵀH)^-1/2; unweighted global Poisson
        # projects the residual-amplified frame increment onto native derivatives.
        a11=1+e; a22=1+g; detroot=np.sqrt(a11*a22-f*f)
        p=a11+detroot; r=a22+detroot; fact=np.sqrt(a11+a22+2*detroot)/(p*r-f*f)
        dv=v*(fact*r-1)[...,None]-u*(fact*f)[...,None]
        du=u*(fact*p-1)[...,None]-v*(fact*f)[...,None]
        # Centered formulas avoid cancellation in Q-H for close-to-isometric frames.
        for deriv,ang,norm,target in [(r1,a,E,dv),(r0,b,G,du)]:
            vals=np.einsum("rud,ukd,u->rk",target*(exposure/np.sqrt(norm))[...,None],ang,aw,optimize=True)
            force+=deriv.T@vals
    mass=bands(mass_r); kv,ku=bands(dv_r),bands(du_r)
    pool=np.zeros((nr,nm,n+1))
    for k in range(nm):
        if n:pool[:,k,:n]=inverse_from_bands(mass,moment[:,k,:]/am[k,k],opt.damping)
        pool[:,k,n]=inverse_from_bands(kv*am[k,k]+ku*bm[k,k],force[:,k],opt.damping)
    # Bring physical amplitudes to comparable scales before forming small dense matrices.
    norm=np.sqrt(np.einsum("ijk,ijk->k",pool,pool))
    if min(norm)<=1e-30:raise ArithmeticError("empty projected position perturbation")
    pool/=norm
    return pool


def derivatives(pool,grid,rec):
    _,_,rb,_,E,G=rec
    nr,nm,n=pool.shape
    out=[]
    for rad,ang,norm in [(rb[1],grid.harm[0],E),(rb[0],grid.harm[1],G)]:
        rc=(csr_matrix(rad)@pool.reshape(nr,-1)).reshape(len(rad),nm,n)
        deriv=np.einsum("rks,ukd->ruds",rc,ang,optimize=True)/np.sqrt(norm)[...,None,None]
        out.append(deriv)
    return out


def assemble(grid,c,pool,peak,opt):
    n=pool.shape[-1]; gn=np.zeros((n,n)); stress=gn.copy(); unit=gn.copy(); grad=np.zeros(n)
    aw=angular_trapezoid(grid)
    for rec in grid.records:
        v,u=frame(c,grid,rec); e,f,g=strains(v,u)
        w=aw[None,:]*(.025+.975*(magnitude(e,f,g)/peak)**opt.power)
        dv,du=derivatives(pool,grid,rec)
        mul=lambda x,z:np.einsum("rud,ruds->rus",x,z,optimize=True)
        l11=2*mul(v,dv); l12=mul(v,du)+mul(u,dv); l22=2*mul(u,du)
        def pair(x,y,w):
            return x.reshape(-1,n).T@(w[(...,)+(None,)*(x.ndim-w.ndim)]*y).reshape(-1,n)
        for x,wt,y in [(l11,.5,l11),(l12,1.,l12),(l22,.5,l22)]:
            gn+=wt*pair(x,y,w)
        for x,h,y in [(dv,e,dv),(dv,f,du),(du,f,dv),(du,g,du)]:
            stress+=pair(x,y,w*h)
        unit+=pair(dv,dv,w)+pair(du,du,w)
        grad+=np.einsum("ru,rus->s",w,.5*e[...,None]*l11+f[...,None]*l12+.5*g[...,None]*l22)
    return grad,(gn+gn.T)/2,(stress+stress.T)/2,(unit+unit.T)/2


def polynomial(grid,c,z,peak,opt):
    aw=angular_trapezoid(grid); coef=np.zeros(5); direct=0.
    for rec in grid.records:
        v,u=frame(c,grid,rec); e,f,g=strains(v,u)
        w=aw[None,:]*(.025+.975*(magnitude(e,f,g)/peak)**opt.power)
        dv,du=derivatives(z[:,:,None],grid,rec)
        dv=dv[...,0];du=du[...,0]
        coeffs=[(e,2*dot(v,dv),dot(dv,dv)),(np.sqrt(2)*f,np.sqrt(2)*(dot(v,du)+dot(u,dv)),np.sqrt(2)*dot(dv,du)),(g,2*dot(u,du),dot(du,du))]
        for a,b,d in coeffs:
            for k,row in enumerate((a*a,2*a*b,b*b+2*a*d,2*b*d,d*d)):
                coef[k]+=np.sum(w*row)/4
        h=.017
        ee,ff,gg=strains(v+h*dv,u+h*du)
        direct+=np.sum(w*(ee**2+2*ff**2+gg**2))/4
    diff=abs(np.polynomial.polynomial.polyval(.017,coef)-direct)/max(1e-18,abs(direct))
    if diff>2e-7:raise ArithmeticError(("quartic vs actual nonlinear Gram",diff))
    return coef,float(diff)


def scales(coef, fractions):
    p=np.trim_zeros(np.array([4*coef[4],3*coef[3],2*coef[2],coef[1]]),"f")
    roots=[float(x.real) for x in np.roots(p) if abs(x.imag)<1e-8*(1+abs(x.real)) and abs(x.real)>1e-18]
    good=sorted((a for a in roots if np.polynomial.polynomial.polyval(a,coef)<coef[0]),key=lambda a:np.polynomial.polynomial.polyval(a,coef))
    return [(a*f,a,f) for a in good for f in fractions]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for nm in ("scripts","parent","reference","out"):p.add_argument("--"+nm,type=Path,required=True)
    p.add_argument("--spans",type=int,default=256);p.add_argument("--degree",type=int,default=85)
    p.add_argument("--fit-radial",type=int,default=335);p.add_argument("--fit-angles",type=int,default=88)
    p.add_argument("--sites",type=int,default=3);p.add_argument("--eigenvectors",type=int,default=2)
    p.add_argument("--rates",type=float,nargs="+",default=[.35,.72])
    p.add_argument("--radial-width",type=float,default=.031);p.add_argument("--angular-width",type=float,default=.13)
    p.add_argument("--power",type=float,default=5);p.add_argument("--damping",type=float,default=1e-8)
    p.add_argument("--fractions",type=float,nargs="+",default=[1,.3,.06])
    p.add_argument("--steps",type=int,default=1);p.add_argument("--curvature",type=float,default=2.700)
    p.add_argument("--support",type=float,default=.370);p.add_argument("--offset",type=float,default=1.8)
    p.add_argument("--rho",type=float,default=.40);p.add_argument("--diameter",type=float,default=3.70)
    p.add_argument("--material",type=float,default=.1852);p.add_argument("--allow-parent",default=PARENT)
    opt=p.parse_args()
    if opt.sites<1 or opt.fit_angles<opt.degree/3+2 or opt.fit_radial<opt.spans:raise ValueError("training grid/sites")
    import sys
    sys.path.insert(0,str(opt.scripts))
    A=__import__("3f95_strong_waist_r410_span_exchange")
    F=A.W.Waist(opt.parent,opt.reference)
    if F.field_id!=opt.allow_parent or F.metric_id!=REF:raise ValueError(("input identity",F.field_id,F.metric_id))
    s=A.N.Eq.space(A.N.A,F.m,opt.spans,np.arange(1,opt.degree+1),3); phy=A.N.Physical(s)
    raw=A.N.Eq.load(opt.parent,s);c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ArithmeticError("parent D3 transfer")
    opt.out.mkdir(parents=True,exist_ok=True)
    def save(path,y):
        tmp=path.with_suffix(".tmp.npz")
        np.savez(tmp,c=phy.pack(y),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
        os.replace(tmp,path)
    def identity(y):return hashlib.sha256(phy.pack(y).tobytes()).hexdigest()
    fit=A.Grid(F,s,phy,opt.fit_radial,opt.fit_angles,0.)
    grids=[A.Grid(F,s,phy,*spec) for spec in GRIDS]
    report=[grid.score(c)[0] for grid in grids]; incumbent=max(r["peak"] for r in report)
    emit("start",parent=F.field_id,metric=F.metric_id,unknowns=c.size,grids=GRIDS,rows=report,
         maximum=incumbent,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()})
    for step in range(1,opt.steps+1):
        sites,peak=training_contacts(A,fit,c,opt)
        pool=native_directions(A,fit,c,sites,peak,opt)
        grad,gn,stress,unit=assemble(fit,c,pool,peak,opt); H=gn+stress
        d,Z=eigh(unit); good=d>max(d)*1e-12
        if not np.any(good):raise ArithmeticError("zero derivative span")
        Z=Z[:,good]/np.sqrt(d[good])
        lam,V=eigh(Z.T@H@Z); basis=Z@V
        directions=[("eigen-"+str(i),basis[:,i]) for i in range(min(opt.eigenvectors,len(lam)))]
        e0=np.zeros(len(grad));e0[-1]=1
        directions.append(("stiefel-poisson",e0))
        # A trust-regularized small Newton step in the true native physical span.
        rr=max(1e-8,-lam[0]+1e-6)
        newton=-(basis@((basis.T@grad)/(lam+rr)))
        if np.linalg.norm(newton)>0:directions.append(("combined-newton",newton))
        emit("hessian",step=step,contacts=sites,retained=int(sum(good)),eigenvalues=lam.tolist(),
             gn_first=float(basis[:,0]@gn@basis[:,0]),stress_first=float(basis[:,0]@stress@basis[:,0]))
        best=None
        for name,v in directions:
            v=v/np.sqrt(v@unit@v)
            z=np.einsum("rkn,n->rk",pool,v,optimize=True)
            co,err=polynomial(fit,c,z,peak,opt)
            mismatch=abs(2*co[2]-v@H@v)/max(1e-12,v@gn@v+abs(v@stress@v))
            if mismatch>2e-7:raise ArithmeticError(("Hessian vs quartic",mismatch))
            trials=scales(co,opt.fractions)
            emit("quartic",direction=name,coefficients=co.tolist(),hessian_check=mismatch,
                 direct_check=err,scales=[t[0] for t in trials])
            for a,root,frac in trials:
                y=c+a*z
                # Every attempted position receives every old-grid observation, including rejection.
                rows=[g.score(y)[0] for g in grids]; mmax=max(r["peak"] for r in rows)
                geom=all(r["K"]<opt.curvature and r["rho"]>opt.rho and r["D"]<opt.diameter and
                         r["support"]>opt.support and r["offset"]<opt.offset for r in rows)
                material=None
                if geom and mmax<incumbent and (best is None or mmax<best[0]):
                    path=opt.out/"trial.npz";save(path,y);material=A.Witness.compute(path)["decimal_lower_down"]
                    if material>opt.material:best=(mmax,y,rows,material,name,a)
                emit("trial",direction=name,scale=a,root=root,fraction=frac,maximum=mmax,rows=rows,
                     geometry_gates=geom,material=material)
        if best is None:
            emit("stop",step=step,reason="no accepted physical position",maximum=incumbent);break
        incumbent,c,report,material,method,a=best
        path=opt.out/("step-"+str(step)+".npz");save(path,c);save(opt.out/"field.npz",c)
        emit("accepted",step=step,method=method,scale=a,maximum=incumbent,material=material,
             rows=report,field=identity(c),archive=hashlib.sha256(path.read_bytes()).hexdigest())
    emit("terminal",field=identity(c),maximum=incumbent)


if __name__=="__main__":main()
