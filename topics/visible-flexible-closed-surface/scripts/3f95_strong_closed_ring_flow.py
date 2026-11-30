"""Fit true closed-latitude speed, shear and circumferential strain rate on the marked strong bridge."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np


HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ascending",HERE/"3f95_strong_ascending_vertical_positions.py")
A=importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
R,B,C=A.R,A.B,A.C


def source_sha():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def slopes(F,s):
    """Derivative with respect to physical material arc length, using the two actual germs and the 181-point mean."""
    values=[]
    for j in range(0,len(s),8):
        t=s[j:j+8]
        v,u,aa,bb=F.reference.jets(F.ref,t,[(1,0),(0,1),(2,0),(1,1)])
        raw=np.column_stack((B.dot(v,v).mean(axis=1),B.dot(u,u).mean(axis=1)))+2.**-60
        prime=2*np.column_stack((B.dot(v,aa).mean(axis=1),B.dot(u,bb).mean(axis=1)))
        x=.16+F.L*t;r=.675+F.L*(1-t);w=.000055*(r/.5)**-17
        left=np.column_stack((np.ones(len(t)),(1+10*x**4)**2))
        right=np.column_stack((1+w*w,r*r))
        lp=np.column_stack((np.zeros(len(t)),80*x**3*(1+10*x**4)))
        rp=np.column_stack((34*w*w/r,-2*r))
        h=.0001*2/3
        pa,da,_=F.transition((t-.0001/3)/h)
        pb,db,_=F.transition((1-t-.0001/3)/h)
        la,ra=(1-pa)[:,None],(1-pb)[:,None]
        vv=(1-la-ra)*raw+la*left+ra*right
        ds=(1-la-ra)*prime+la*lp+ra*rp+(-da/(F.L*h))[:,None]*(left-raw)+(db/(F.L*h))[:,None]*(right-raw)
        if np.max(abs(F.fixed(F.reference,F.ref,t)-vv))>3e-13:raise ArithmeticError("Mismatch with the complete original arithmetic target")
        values.append((vv,ds))
    return tuple(np.concatenate(q) for q in zip(*values,strict=True))


def native_derivatives(J,hessian,metric,prime):
    """Differentiate (D Phi)^(-T) g (D Phi)^(-1) in both native coordinates."""
    jac=np.stack((J[...,0],J[...,2],J[...,1],J[...,3]),axis=-1).reshape(-1,2,2)
    inv=np.linalg.inv(jac)
    hs,hu,hv=hessian
    j0=np.stack((hs,hu),axis=-1)
    j1=np.stack((hu,hv),axis=-1)
    left=inv.swapaxes(-1,-2)
    H=left@(metric[:,:,None]*inv)
    diff=[]
    for i in range(2):
        dj=j0*inv[:,0,i,None,None]+j1*inv[:,1,i,None,None]
        di=-inv@dj@inv
        off=di.swapaxes(-1,-2)@(metric[:,:,None]*inv)
        diff.append(off+off.swapaxes(-1,-2)+(left@(prime[:,:,None]*inv))*inv[:,0,i,None,None])
    return H,diff[1][:,0,1],diff[0][:,1,1]


def target_derivatives(F,T):
    if F.mark_identical:
        g,p=slopes(F,T.t)
        return np.zeros_like(T.E),np.broadcast_to(p[:,None,1],T.E.shape)
    tt,uu=np.broadcast_arrays(T.t[:,None],T.u[None,:])
    oracle=NS(F=F.clock)
    bits=[[],[]]
    for k in range(0,len(tt),2):
        t=tt[k:k+2].ravel();u=uu[k:k+2].ravel()
        a,b,J,_=A.MARK.Physical.inverse(oracle,t,u)
        x,idx=np.unique(a,return_inverse=True)
        g,p=slopes(F,x)
        hs=A.MARK.Physical.chart_second(oracle,a,b)
        H,Fu,Gs=native_derivatives(J,hs,g[idx],p[idx])
        check=np.stack((T.E[k:k+2],T.cross[k:k+2],T.G[k:k+2]),axis=-1).reshape(-1,3)
        if np.max(abs(H[:,(0,0,1),(0,1,1)]-check))>5e-12:raise ArithmeticError("Native marked target and its first-jet frame disagree")
        for dest,v in zip(bits,(Fu,Gs),strict=True):dest.append(v.reshape(-1,len(T.u)))
    return tuple(np.concatenate(x) for x in bits)


def angular_acceleration(F,t,u):
    base=NS(**vars(F));base.active=[]
    T=R.Tensor(base,t,u,[(0,2)],False);d=T.X[0,2]
    for (a,b),m,co in F.records:
        take=(t>=a)&(t<=b)
        if not np.any(take):continue
        radial=F.br.radial((t[take]-a)/(b-a),len(co)+1,0)@co
        d[take]+=np.einsum("tn,ucn->tuc",radial,F.br.angular(R.desc(m),u,2),optimize=True)
    return d,T


def speed(V,U,D,E,Fcross,G,Fu,Gs,decay):
    """On each regular true latitude, prescribe v·U, v·D and |v| using its original binormal branch."""
    un=np.linalg.norm(U,axis=-1);T=U/un[...,None]
    dt=B.dot(D,T);npv=D-dt[...,None]*T;nn=np.linalg.norm(npv,axis=-1)
    if un.min()<=1e-8:raise ArithmeticError("Degenerate native ring tangent")
    N=npv/np.maximum(nn,1e-50)[...,None];binormal=np.cross(T,N)
    shear=Fcross/un
    rhs=Fu-.5*Gs+.5*decay*(un**2-G)
    normal=(rhs-dt*shear)/np.maximum(nn,1e-50)
    gap=E-shear*shear-normal*normal
    branch=B.dot(V,binormal)
    sign=np.sign(np.median(branch[0]))
    v=shear[...,None]*T+normal[...,None]*N+sign*np.sqrt(np.maximum(0.,gap))[...,None]*binormal
    good=(nn>1e-7)&(gap>1e-8)&(sign*branch>1e-6)
    return v-V,good,(gap,sign*branch,nn)


def directions(F):
    x,_=B.greville(F,F.n);cuts=(.032,.065,.105,.16,.24,.36)
    edges=np.unique(np.r_[0.,cuts,A.HOT,x[x<=.36],np.linspace(0,.36,165),np.linspace(0,.1,70),
                          np.linspace(0,.0001,17)])
    nodes,w=np.polynomial.legendre.leggauss(4)
    t=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
    u=(np.arange(151)+.5)*np.pi/(3*151)
    P=A.Tensor(F,t,u);D,accel=angular_acceleration(F,t,u);Fu,Gs=target_derivatives(F,P)
    for decay in (0.,12.,48.):
        for it in (1,2):
            if it==1:
                dv,good,guard=speed(P.V,P.U,D,P.E,P.cross,P.G,Fu,Gs,decay)
                for end in cuts:
                    take=t<=end
                    B.emit("physical-ring-curvature-flow-branch",through=end,decay=decay,
                           minimum_squared_binormal_speed=float(np.min(guard[0][take])),
                           minimum_original_oriented_speed=float(np.min(guard[1][take])),
                           minimum_projected_ring_acceleration=float(np.min(guard[2][take])),
                           all_sampled_regular=bool(np.all(good[take])))
            for end in cuts:
                take=t<=end
                if not np.all(good[take]):continue
                for ramp in ("endpoint","taper"):
                    d=dv.copy();d[~take]=0
                    first=A.fit(F,edges,u,d,end,ramp,4)
                    if it==1:yield (end,ramp,decay,it),first
                    else:
                        newu=P.U+P.delta(first)[1];newd=D+accel.add(first,0,2)
                        delta,ok,_=speed(P.V,newu,newd,P.E,P.cross,P.G,Fu,Gs,decay)
                        if not np.all(ok[take]):continue
                        delta[~take]=0
                        yield (end,ramp,decay,it),A.fit(F,edges,u,delta,end,ramp,4)


def fixture():
    theta=2*np.pi*np.arange(90)/90;rho=1.13;fp=.24;h=.41;e=.91
    tangent=np.stack((-rho*np.sin(theta),rho*np.cos(theta),np.zeros_like(theta)),axis=-1)[None,:,:]
    accel=np.stack((-rho*np.cos(theta),-rho*np.sin(theta),np.zeros_like(theta)),axis=-1)[None,:,:]
    V=np.broadcast_to([.04,.03,.9],tangent.shape)
    Fcross=np.full(tangent.shape[:-1],h);g=np.full_like(Fcross,rho*rho-.001)
    zero=np.zeros_like(Fcross);gs=np.full_like(Fcross,2*rho*fp)
    dv,good,_=speed(V,tangent,accel,e,Fcross,g,zero,gs,8.)
    now=V+dv
    if not np.all(good):raise ArithmeticError("Synthetic regular binormal branch disappeared")
    rhs=-gs/2+4*(B.dot(tangent,tangent)-g)
    err=max(np.max(abs(B.dot(now,now)-e)),np.max(abs(B.dot(now,tangent)-Fcross)),np.max(abs(B.dot(now,accel)-rhs)))
    J=np.array([[1.04,.012,.023,.983]]);hess=[np.array([[v,w]]) for v,w in ((.037,.029),(-.008,.011),(.042,-.032))]
    metric=np.array([[1.13,.92]]);prime=np.array([[.075,-.43]])
    H,fu,gs0=native_derivatives(J,hess,metric,prime)
    mat=np.array([[J[0,0],J[0,2]],[J[0,1],J[0,3]]]);inv=np.linalg.inv(mat);eps=2e-6
    vals=[]
    for jj in (0,1):
        dz=inv[:,jj]
        dj=np.column_stack((dz[0]*hess[0][0]+dz[1]*hess[1][0],dz[0]*hess[1][0]+dz[1]*hess[2][0]))
        pair=[]
        for eps0 in (-eps,eps):
            z=np.linalg.inv(mat+eps0*dj);pair.append(z.T@np.diag(metric[0]+eps0*prime[0]*dz[0])@z)
        vals.append((pair[1]-pair[0])/(2*eps))
    ed=max(abs(vals[1][0,1]-fu[0]),abs(vals[0][1,1]-gs0[0]))
    if err>4e-14 or ed>4e-9:raise ArithmeticError(("Physical closed-ring speed or marked metric derivative fixture failed",err,ed))
    B.emit("closed-ring-curvature-flow-physical-fixture",norm_shear_rate_error=err,nonidentity_chart_derivative_error=ed)


def run(F,work):
    raw=list(directions(F))
    if not raw:raise ArithmeticError("The physical seed has no regular complete branch on the tested intervals")
    t=np.unique(np.r_[0.,.36,A.HOT,np.linspace(0,.36,177),np.linspace(0,.12,81)]);u=np.unique(np.r_[0.,np.pi/3,A.PHASES,(np.arange(129)+.357)*np.pi/(3*129)])
    p,co=zip(*raw,strict=True);cs=np.stack(co)
    work.mkdir(parents=True,exist_ok=True);out=work/"closed-ring-fields";out.mkdir(exist_ok=False)
    rows=[(0.,0,np.zeros(len(raw)))]
    for end in (.105,.36):
        train=A.Tensor(F,t[t<=end],u);_,_,history=C.nonlinear_fit(F,train,raw)
        rows.extend((end,n,w) for n,(_,w) in enumerate(history,1))
    tt=np.unique(np.r_[0.,1.,A.HOT,B.SITES,(np.arange(589)+.371)/589,.36*(np.arange(239)+.117)/239])
    uu=np.unique(np.r_[0.,np.pi/3,A.PHASES,(np.arange(433)+.293)*2*np.pi/433])
    valid=A.Tensor(F,tt,uu);geom=A.geom_tensor(F)
    for end,j,w in rows:
        delta=np.einsum("k,kab->ab",w,cs)
        v,z=valid.delta(delta);vc,uc=valid.white(valid.V+v,valid.U+z)
        Q=B.normalized(vc,uc,np.ones(len(tt)),np.ones(len(tt)));a=B.spectral(Q)
        obs=[]
        for lo,hi in ((0.,1.),(0.,.105),(.105,.36),(.36,1.)):
            use=(tt>=lo)&(tt<=hi);ix,iy=np.unravel_index(np.argmax(a[use]),a[use].shape)
            obs.append(dict(interval=[lo,hi],peak=float(a[use][ix,iy]),native_t=float(tt[use][ix]),
                            native_u=float(uu[iy]),normalized_E_cross_G=Q[use][ix,iy].tolist()))
        path=out/f"flow-{end}-{j}.npz"
        np.savez_compressed(path,C=delta,parent=F.parent,frozen=F.ids[2],mark=F.positive_chart,source=source_sha())
        B.emit("complete-physical-position-after-closed-ring-flow-projection",limit=end,step=j,directions=p,
               actual_inputs=F.ids,parent=F.parent,frozen=F.ids[2],mark=F.positive_chart,source=source_sha(),
               compact_controls=[float(z).hex() for z in w],sampled=obs,sampled_geometry=R.geometry(geom,delta),
               material_phase_comparison=A.phase_score(F,delta),physical_sha256=B.digest(path),
               proves_continuous_gram_or_new_complete_geometry=False)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("work",nargs="?",type=Path)
    parser.add_argument("--legacy-source",type=Path);parser.add_argument("--manifest",type=Path)
    parser.add_argument("--prepared",type=Path);parser.add_argument("--fixture",action="store_true")
    o=parser.parse_args();fixture()
    if not o.fixture:
        if not o.work or sum(x is not None for x in (o.prepared,o.manifest,o.legacy_source))!=1:parser.error("Supply one actual input")
        if o.prepared:
            fs=json.loads(o.prepared.read_text())
            paths={k:Path(v["path"]) for k,v in fs.items()}
            if any(B.digest(p)!=fs[k]["sha256"] for k,p in paths.items()):raise ArithmeticError("Changed true shared prefix")
            A.R.B.original_prefix=lambda _:([paths[k] for k in ("collar","port","frozen","seed")],paths["native_grid"],paths["native_coeff"])
        run(A.initial(o),o.work)
