"""A chiral, centrally symmetric terminal waist on the complete inverse polar cap."""
import json
import os
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
from scipy.special import exprel

PI=np.pi
RHO=.28
CAP_DIAMETER=2.8
G_COEFF=np.array([-.4,.1,.25,.1])
K_HIGH,K_LOW=2.8,.25
LENGTH=(1-K_LOW)*PI/(2*(K_HIGH-K_LOW))
TRANS=.04


def exact_waist(u):
    u=np.asarray(u)
    turn=np.floor(u/PI)
    phase=u-turn*PI
    x=np.minimum(phase,PI-phase)
    v=(x-LENGTH+TRANS/2)/TRANS
    t=np.clip(v,0.,1.)
    prim=t**4*(2.5-3*t+t*t)+np.maximum(v-1,0)
    angle=K_HIGH*x-(K_HIGH-K_LOW)*TRANS*prim
    angle=PI*turn+np.where(phase<=PI/2,angle,PI-angle)
    curvature=K_HIGH-(K_HIGH-K_LOW)*t**3*(10-15*t+6*t*t)
    e=np.clip((phase-.05)/.30,0.,1.)
    angle+=.025*256*(e*(1-e))**4
    curvature+=(.025/.30)*1024*(e*(1-e))**3*(1-2*e)
    return np.stack((-np.sin(angle),np.cos(angle)),axis=-1),curvature


def primitive_phase(u):
    corners=np.r_[0.,.05,.35,LENGTH-TRANS/2,LENGTH+TRANS/2,PI/2,
                  PI-LENGTH-TRANS/2,PI-LENGTH+TRANS/2,PI]
    pts,w=np.polynomial.legendre.leggauss(20)
    def integral(end):
        total=np.zeros(2)
        for a,b in zip(corners[:-1],corners[1:]):
            if end<=a:break
            b=min(b,end)
            total+=(b-a)/2*(w@exact_waist((a+b)/2+(b-a)/2*pts)[0])
        return total
    half=integral(PI)
    return np.array([(-1)**int(np.floor(x/PI))*(integral(x%PI)-half/2) for x in u])


def components(s):
    k=PI*np.arange(1,5)
    g=np.sin(s[...,None]*k)@G_COEFF
    gp=np.cos(s[...,None]*k)@(k*G_COEFF)
    fac=1+.75*s
    near=s<.5
    v=np.where(near,s,1-s)
    co=np.where(near[...,None],G_COEFF,G_COEFF*np.array([1,-1,1,-1]))
    gs=np.sum(co*k*np.sinc(v[...,None]*k/PI),axis=-1)/np.where(near,1-s,s)
    ps=fac*gs*exprel(-g)
    js=ps*(-1+3*np.exp(g)*((1-s)/fac)**2)
    return g,gp,js,fac


def reference(t):
    y=np.cos(t); sin=np.sin(t)
    s=sin**2*(1+y*y); r=sin*np.sqrt(1+y*y)
    r1=2*y**3/np.sqrt(1+y*y)
    r2=-2*sin*y**2*(3+2*y*y)/(1+y*y)**1.5
    s1=2*r*r1;s2=2*(r1*r1+r*r2)
    def rhsJ(x,z):return [components(np.array(x))[2]]
    js=solve_ivp(rhsJ,[0,1],[0.],method="DOP853",rtol=1e-12,atol=1e-14,dense_output=True).sol
    def mass(x):
        g,gp,jp,fac=components(np.asarray(x))
        return 2.5*np.exp(g+js(x)[0])/fac**8
    def rhsZ(v,z):return [2*mass(1-v**4)]
    hs=solve_ivp(rhsZ,[0,1],[.025],method="DOP853",rtol=1e-12,atol=1e-14,dense_output=True).sol
    h=hs(y)[0]
    m=mass(s)
    _,gp,jp,fac=components(s)
    h1=-2*m*sin
    h2=-2*m*(y+sin*(gp+jp-6/fac)*s1)
    return r,r1,r2,s,s1,s2,h,h1,h2


def times(a,b):
    """Product of two position/first/second derivatives along the meridian."""
    x,x1,x2=a;y,y1,y2=b
    return x*y,x1*y+x*y1,x2*y+2*x1*y1+x*y2


def power(a,n):
    x,x1,x2=a
    if n==0:return np.ones_like(x),0*x,0*x
    if n==1:return a
    return x**n,n*x**(n-1)*x1,n*(n-1)*x**(n-2)*x1*x1+n*x**(n-1)*x2


def surface_grid(nrad,nang,offset,cfg,t=None,u=None):
    if t is None:
        t=(np.arange(nrad)+.5+offset*.19)*PI/(2*nrad)
    if u is None:
        u=(np.arange(nang)+offset*.37)*2*PI/nang
    r,r1,r2,s,s1,s2,h,h1,h2=reference(t)
    phase=primitive_phase(u)
    T,curv=exact_waist(u)
    phase2=curv[:,None]*np.stack((-T[:,1],T[:,0]),axis=1)
    circle=np.stack((np.cos(u),np.sin(u)),axis=1)
    circT=np.stack((-np.sin(u),np.cos(u)),axis=1)
    speed=np.hypot(r1,h1)
    rad=(r,r1,r2)
    sj=(s,s1,s2)
    one=(1-s,-s1,-s2)
    B=power(sj,3)
    # The waist controls have infinite angular spectrum. r*s^3 is C2 at the pole.
    terms=[(rad,(circle,circT,-circle)),(times(rad,B),(phase-circle,T-circT,phase2+circle))]
    horizontal=[]
    for d,du in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        horizontal.append(sum(v[d][:,None,None]*a[du][None,:,:] for v,a in terms))
    psi=cfg["section_twist"]*np.sin(PI*s)**2
    ps1=cfg["section_twist"]*PI*np.sin(2*PI*s)*s1
    ps2=cfg["section_twist"]*(2*PI**2*np.cos(2*PI*s)*s1*s1+PI*np.sin(2*PI*s)*s2)
    def rot(a):
        c=np.cos(psi)[:,None];v=np.sin(psi)[:,None]
        return np.stack((c*a[:,:,0]-v*a[:,:,1],v*a[:,:,0]+c*a[:,:,1]),axis=2)
    def J(a):return np.stack((-a[:,:,1],a[:,:,0]),axis=2)
    X,Xt,Xu,Xtt,Xtu,Xuu=horizontal
    pp=ps1[:,None,None]
    horizontal=[rot(X),rot(Xt+pp*J(X)),rot(Xu),
                rot(Xtt+2*pp*J(Xt)+ps2[:,None,None]*J(X)-pp*pp*X),
                rot(Xtu+pp*J(Xu)),rot(Xuu)]
    b,b1,b2=power(one,3)
    z0=h-(h[0]*0+cfg["polar_drop"])*b
    z1=h1-cfg["polar_drop"]*b1
    z2=h2-cfg["polar_drop"]*b2
    scalar=[z0,z1,z0*0,z2,z0*0,z0*0]
    F=np.stack([np.concatenate((a,np.broadcast_to(z[:,None,None],(nrad,nang,1))),axis=2).reshape(-1,3)
                for z,a in zip(scalar,horizontal)])
    nb=cfg["basis_functions"]
    knots=np.r_[np.zeros(4),np.arange(1,nb-3)/(nb-3),np.ones(4)]
    spl=BSpline(knots,np.eye(nb),3)
    B0,Bs,Bss=spl(s),spl(s,1),spl(s,2)
    spl_j=(B0,Bs*s1[:,None],Bss*s1[:,None]**2+Bs*s2[:,None])
    pos={};field=[]
    for j in range(cfg["max_frequency"]+1):
        # The entire waist position and both material jets are held at the exact cylinder.
        radj=times(power(rad,j),one)
        rr=times(tuple(q[:,None] for q in radj),spl_j)
        for trig in (["cos"] if j==0 else ["cos","sin"]):
            angle=np.cos(j*u) if trig=="cos" else np.sin(j*u)
            da=-j*np.sin(j*u) if trig=="cos" else j*np.cos(j*u)
            angular=[angle,da,-j*j*angle]
            shape=np.stack([(rr[d][:,None,:]*angular[du][None,:,None]).reshape(nrad*nang,nb)
                            for d,du in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
            for axis in ([2] if j%2==0 else [0,1]):
                field.append((axis,shape))
    nvar=sum(q.shape[2] for _,q in field)
    matrices=np.zeros((6,nrad*nang,3,nvar))
    off=0
    for axis,q in field:
        matrices[:,:,axis,off:off+nb]=q
        off+=nb
    norm=np.repeat(np.stack((np.ones_like(r),speed,r,speed**2,speed*r,r*r)),nang,axis=1)
    return F/norm[:,:,None],matrices/norm[:,:,None,None],t,u


def evaluate(grid,z,with_jac):
    seed,columns,_,_=grid
    D=seed+np.einsum("inkp,p->ink",columns,z,optimize=True)
    X,U,V,U2,UV,V2=D
    norm=np.cross(U,V);jac=np.linalg.norm(norm,axis=1)
    N=norm/np.maximum(1e-9,jac[:,None])
    dots=lambda a,b:np.einsum("ij,ij->i",a,b)
    Uu=dots(U,U);Vv=dots(V,V);Uv=dots(U,V)
    term=[Uu-1,np.sqrt(2)*Uv,Vv-1]
    G=np.stack((Uu,Uv,Uv,Vv),axis=1).reshape(-1,2,2)
    shape=np.stack((dots(N,U2),dots(N,UV),dots(N,UV),dots(N,V2)),axis=1).reshape(-1,2,2)
    support=dots(N,X)-RHO
    radius=np.linalg.norm(X,axis=1)
    vals=np.linalg.eigvalsh(G)
    J=[]
    if with_jac:
        dx,du,dv,duu,duv,dvv=columns
        mul=lambda a,B:np.einsum("ik,ikp->ip",a,B)
        gu=2*mul(U,du);gv=2*mul(V,dv);gc=mul(U,dv)+mul(V,du)
        J=[gu,np.sqrt(2)*gc,gv]
        det=np.maximum(1e-12,jac*jac)
        dualU=(Vv[:,None]*U-Uv[:,None]*V)/det[:,None]
        dualV=(Uu[:,None]*V-Uv[:,None]*U)/det[:,None]
        nU=mul(N,du);nV=mul(N,dv)
        def shape_diff(T,dd):
            return mul(N,dd)-dots(T,dualU)[:,None]*nU-dots(T,dualV)[:,None]*nV
        bu=shape_diff(U2,duu);bc=shape_diff(UV,duv);bv=shape_diff(V2,dvv)
        dsup=shape_diff(X,dx)
    # A signed generalized-eigenvalue test remains well defined across both principal directions.
    focal=[]
    for sign in (-1,1):
        eig,vec=np.linalg.eigh(G+sign*RHO*shape)
        slack=eig[:,0]-.018
        keep=slack<0
        focal.append(float(eig[:,0].min()))
        gweight=3.
        term.append(gweight*np.minimum(0,slack))
        if with_jac:
            a=vec[:,0,0,None];b=vec[:,1,0,None]
            deriv=a*a*(gu+sign*RHO*bu)+2*a*b*(gc+sign*RHO*bc)+b*b*(gv+sign*RHO*bv)
            J.append(deriv*(gweight*keep[:,None]))
    for slack,deriv in [(support-.03,dsup if with_jac else None),
                       (CAP_DIAMETER/2-radius,-mul(X,dx)/np.maximum(1e-9,radius[:,None]) if with_jac else None)]:
        term.append(4*np.minimum(slack,0))
        if with_jac:J.append(4*(slack<0)[:,None]*deriv)
    rvec=np.concatenate(term)
    prices={"point_count":len(X),"gram_max":float(np.max(abs(vals-1))),
            "gram_rms":float(np.sqrt(np.mean((vals-1)**2))),"focal_min_eigenvalues":focal,
            "support_min":float(support.min()),"centered_diameter":float(2*radius.max()),
            "minimum_jac":float(jac.min()),"merit":float(np.mean(rvec*rvec))}
    return rvec,np.vstack(J) if with_jac else None,prices


def main(cfg,out):
    grid=surface_grid(*cfg["working_grid"],0,cfg)
    z=np.zeros(grid[1].shape[-1])
    history=[]
    for step in range(cfg["steps"]):
        f,J,pr=evaluate(grid,z,True)
        lam=.1 if step<3 else .025
        direction=lstsq(np.vstack((J,lam*np.eye(len(z)))),np.r_[-f,np.zeros(len(z))],lapack_driver="gelsy")[0]
        accepted=False
        for g in range(12):
            scale=2.**-g
            trial=z+scale*direction
            _,_,new=evaluate(grid,trial,False)
            if new["merit"]<pr["merit"]*(1-1e-7) and new["minimum_jac"]>.075:
                history.append({"step":step+1,"scale":scale,"old":pr,"new":new})
                z=trial;accepted=True;break
        if not accepted:break
    _,_,final=evaluate(grid,z,False)
    del grid
    check=surface_grid(*cfg["independent_grid"],.81,cfg)
    _,_,ind=evaluate(check,z,False)
    np.savez_compressed(out/"actual-chiral-complete-polar-world.npz",coefficients=z)
    short_u=np.linspace(0,PI,3)
    waist=primitive_phase(short_u)
    a,b=np.linalg.norm(waist[:2],axis=1)
    summary={"accepted_physical_steps":len(history),"parameter_count":len(z),"working":final,"independent":ind,
             "initial":history[0]["old"] if history else final,"waist_long_short":[float(a),float(b)],
             "waist_quarter_half_chord_difference":float(a-b),"history":history}
    (out/"actual-complete-world-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="history"}),flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    main(cfg,out)
