"""Optimize two material metric components on a complete, area-registered torus."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.linalg import block_diag

TAU = 2 * np.pi
A = .5
CORRUGATION = .005
AREA_DENSITY = A
RHO = .31
MODE_R = [(k,n) for k in range(3) for n in range(4)]
MODE_Z = [(k,n) for k in range(3) for n in range(1,4) if (k,n)!=(0,1)]
SHAPE_N = len(MODE_R)+len(MODE_Z)
PARAM_N = SHAPE_N+11


def raw_field(u,v,theta,b):
    u,v=np.broadcast_arrays(u,v)
    cu,su=np.cos(u),np.sin(u)
    cv,sv=np.cos(v),np.sin(v)
    g=sv**2+np.sin(2*u)**2
    gu,gv=2*np.sin(4*u),np.sin(2*v)
    dr=np.zeros_like(u);dru=dr.copy();drv=dr.copy()
    tube=A+CORRUGATION*(np.cos(4*u)-1)
    tube_u=-4*CORRUGATION*np.sin(4*u)
    z=tube*sv;zu=tube_u*sv;zv=tube*cv
    for a,(k,n) in zip(theta[:len(MODE_R)],MODE_R):
        if a==0: continue
        x,y=np.cos(2*k*u),np.cos(n*v)
        dr+=a*x*y
        dru-=2*k*a*np.sin(2*k*u)*y
        drv-=n*a*x*np.sin(n*v)
    r=1+tube*cv+g*dr
    ru=tube_u*cv+gu*dr+g*dru
    rv=-tube*sv+gv*dr+g*drv
    for a,(k,n) in zip(theta[len(MODE_R):SHAPE_N],MODE_Z):
        if a==0:continue
        x,y=np.cos(2*k*u),np.sin(n*v)
        z+=a*x*y
        zu-=2*k*a*np.sin(2*k*u)*y
        zv+=n*a*x*np.cos(n*v)
    X=np.stack([r*cu,b*r*su,z],axis=-1)
    Xu=np.stack([ru*cu-r*su,b*(ru*su+r*cu),zu],axis=-1)
    Xv=np.stack([rv*cu,b*rv*su,zv],axis=-1)
    return X,Xu,Xv


def periodic_primitive(f,axis):
    n=f.shape[axis]
    k=np.fft.fftfreq(n,1/n);q=1/(1j*np.where(k==0,1,k));q[k==0]=0
    shape=[1]*f.ndim;shape[axis]=n
    val=np.fft.ifft(np.fft.fft(f,axis=axis)*q.reshape(shape),axis=axis).real
    return val-np.expand_dims(np.take(val,0,axis=axis),axis)


def partial(f,axis):
    n=f.shape[axis]
    k=np.fft.fftfreq(n,1/n)
    if n%2==0:k[n//2]=0
    shape=[1]*f.ndim;shape[axis]=n
    return np.fft.ifft(np.fft.fft(f,axis=axis)*(1j*k.reshape(shape)),axis=axis).real


def canonical(p,q,t,z):
    S=np.zeros(p.shape+(2,2));S[...,0,0]=1;S[...,1,1]=1
    q=q+np.pi*t*np.cos(p)**2
    S[...,1,0]=-np.pi*t*np.sin(2*p)
    # Elementary area-preserving shears. Their endpoint derivatives may vary.
    for block,(side,modes) in enumerate(((0,(1,2,3)),(1,(2,4)),(0,(1,2,3)),(1,(2,4,6)))):
        v=q if side==0 else p
        f=np.zeros_like(v);df=f.copy()
        for m in modes:
            a=z[0];z=z[1:]
            if side==1 and block==3:
                f+=a*(np.cos(2*m*v)-1)
                df-=2*m*a*np.sin(2*m*v)
            else:
                f+=a*np.sin(m*v);df+=m*a*np.cos(m*v)
        if side==0:p=p+f
        else:q=q+f
        S[...,side,:]+=df[...,None]*S[...,1-side,:]
    return p%TAU,q%TAU,S


def periodic_interp(d,u,v):
    return map_coordinates(d,np.stack((u,v),axis=0)*d.shape[0]/TAU,
                           mode="grid-wrap",order=3,prefilter=False)


class Chart:
    def __init__(self,t,pars,n):
        self.t=t; self.pars=pars; self.b=1+.02*t
        x=TAU*np.arange(n)/n
        u,v=np.meshgrid(x,x,indexing="ij")
        X,Xu,Xv=raw_field(u,v,pars,self.b)
        co=np.cross(Xu,Xv)
        hor=np.sum(co[...,:2]**2,axis=-1);ver=co[...,2]**2
        def area(c):return np.sqrt(c*c*hor+ver).mean()-AREA_DENSITY
        if area(.12)>=0 or area(3.)<=0:raise ValueError("area scaling bracket")
        self.c=brentq(area,.12,3.,xtol=5e-15)
        X[...,2]*=self.c; Xu[...,2]*=self.c; Xv[...,2]*=self.c
        norm=np.cross(Xu,Xv)
        j=np.linalg.norm(norm,axis=-1)
        if j.min()<.012:raise ValueError("singular raw chart")
        self.raw=X;self.normal=norm/j[...,None];self.j=j
        marginal=j.mean(axis=1)/AREA_DENSITY
        cu=periodic_primitive(marginal,0);ca=x+cu
        self.u_inverse=CubicSpline(np.r_[ca,TAU],np.r_[-cu,0.],bc_type="periodic")
        self.Ku=CubicSpline(np.r_[x,TAU],np.r_[marginal,marginal[0]],bc_type="periodic")
        Jv=j/(AREA_DENSITY*marginal[:,None])
        cv=periodic_primitive(Jv,1)
        self.cv,self.cvu,self.cvv=[spline_filter(x,order=3,mode="grid-wrap")
                                   for x in (cv,partial(cv,0),Jv)]
        self.E=np.sum(Xu*Xu,axis=-1);self.F=np.sum(Xu*Xv,axis=-1);self.G=np.sum(Xv*Xv,axis=-1)
        form=[np.sum(w*self.normal,axis=-1)
              for w in (partial(Xu,0),partial(Xu,1),partial(Xv,1))]
        L,M,N=form;det=j*j
        H=(L*self.G-2*M*self.F+N*self.E)/(2*det)
        K=(L*N-M*M)/det
        d=np.sqrt(np.maximum(0,H*H-K))
        self.k=np.stack((H+d,H-d),axis=-1)

    def eval(self,P,Q):
        p,q,S=canonical(P,Q,self.t,self.pars[SHAPE_N:])
        u=(p+self.u_inverse(p))%TAU
        v=q.copy()
        lo=np.zeros_like(q);hi=np.full_like(q,TAU)
        for _ in range(15):
            f=v+periodic_interp(self.cv,u,v)-q
            if np.max(np.abs(f))<3e-13:break
            lo=np.where(f<0,v,lo);hi=np.where(f>0,v,hi)
            yp=periodic_interp(self.cvv,u,v)
            vn=v-f/np.maximum(.05,yp)
            ok=(vn>=lo)&(vn<=hi)
            v=np.where(np.abs(f)<5e-14,v,np.where(ok,vn,(lo+hi)/2))
        err=np.max(np.abs(v+periodic_interp(self.cv,u,v)-q))
        if err>2e-7:raise ValueError(("inverse CDF",err))
        X,Xu,Xv=raw_field(u,v,self.pars,self.b)
        for z in (X,Xu,Xv):z[...,2]*=self.c
        ku=self.Ku(u); kv=periodic_interp(self.cvv,u,v)
        mix=periodic_interp(self.cvu,u,v)
        U=(Xu-Xv*(mix/kv)[...,None])/ku[...,None];V=Xv/kv[...,None]
        D=np.stack((U,V),axis=-1)@S
        G=np.swapaxes(D,-1,-2)@D
        return X,G

    def gates(self,ng):
        step=max(1,self.raw.shape[0]//ng)
        X=self.raw[::step,::step];N=self.normal[::step,::step]
        a=(X+RHO*N).reshape(-1,3);b=(X-RHO*N).reshape(-1,3)
        dist=cKDTree(a).query(b,k=1)[0]
        focal=np.maximum(0,np.abs(self.k[::step,::step])-3.07).ravel()
        ball=np.maximum(0,2*RHO-dist)
        rr=np.linalg.norm(X,axis=-1).ravel()
        cap=np.maximum(0,rr-1.502) if self.t==0 else np.zeros_like(rr)
        penalty=np.r_[1.1*focal,12*ball,12*cap]
        return penalty, [np.abs(self.k).max(),float(np.min(dist-2*RHO)),rr.max(),self.c]


def square_grid(n,shift=0.):
    u=(np.arange(n)+shift)*TAU/n
    return np.meshgrid(u,u,indexing="ij")


def evaluate(t,z,grid,white,n,ng):
    chart=Chart(t,z,n); X,G=chart.eval(*grid)
    # Area coordinates give determinant 1/4. Use trace-free log in a
    # sitewise fixed unimodular frame; it carries both independent components.
    C=white@G@white
    p=(C[...,0,0]-C[...,1,1])/2; q=C[...,0,1]
    r=np.hypot(p,q);scale=np.arcsinh(r)/np.maximum(r,1e-16)
    h=np.stack((p*scale,q*scale),axis=-1).ravel()
    pen,geom=chart.gates(ng)
    return h,pen,geom,G,X


def data(phases,Z,ngrid,ncdf,ng,shift=0):
    grid=square_grid(ngrid,shift)
    chart=Chart(0.,np.zeros(PARAM_N),ncdf)
    _,G=chart.eval(*grid);l,U=np.linalg.eigh(G)
    white=(U*(1/np.sqrt(l))[...,None,:])@np.swapaxes(U,-1,-2)
    return grid,white,[evaluate(t,z,grid,white,ncdf,ng) for t,z in zip(phases,Z)]


def describe(Q):
    G=np.stack([r[3] for r in Q]);L=np.linalg.cholesky(G[0])
    Li=np.linalg.inv(L);wh=Li@G@np.swapaxes(Li,-1,-2)
    eig=np.linalg.eigvalsh(wh)
    return dict(metric_max=float(np.abs(eig-1).max()),metric_rms=float(np.sqrt(np.mean((eig-1)**2))),
                area_density_max_error=float(abs(np.sqrt(np.linalg.det(G))-AREA_DENSITY).max()),
                geometry=[r[2] for r in Q])


def run(cfg,out):
    global AREA_DENSITY
    uv=square_grid(384)
    _,Xu,Xv=raw_field(*uv,np.zeros(PARAM_N),1.)
    AREA_DENSITY=np.linalg.norm(np.cross(Xu,Xv),axis=-1).mean()
    print("TRUE_AREA_REFERENCE",AREA_DENSITY,CORRUGATION,flush=True)
    out.mkdir(parents=True,exist_ok=True)
    phases=np.array(cfg["times"]);nt=len(phases)
    pars=np.zeros((nt,PARAM_N));ngrid=cfg["material_grid"];n=cfg["cdf_grid"];ng=cfg["geometry_grid"]
    P,W,res=data(phases,pars,ngrid,n,ng)
    history=[]
    def objective(q):
        h=np.stack([r[0] for r in q])
        return np.mean((h-h.mean(axis=0))**2)+sum(np.mean(r[1]**2) for r in q)/len(q)
    def check(zz,step):
        times=np.linspace(0,1,2*nt-1)
        z=CubicSpline(phases,zz,bc_type="natural")(times)
        _,_,held=data(times,z,cfg["held_grid"],cfg["held_cdf"],cfg["held_geometry"],.213)
        report=describe(held)
        print("FULL_TORUS",step,json.dumps(report),flush=True)
        np.savez_compressed(out/f"entire_torus_{step}.npz",times=times,parameters=zz,knot_times=phases,
                            world=np.stack([x[4] for x in held]),metric=np.stack([x[3] for x in held]),
                            material_axis=(np.arange(cfg["held_grid"])+.213)*TAU/cfg["held_grid"])
        return report
    initial=check(pars,0)
    for it in range(1,cfg["iterations"]+1):
        hs=np.stack([r[0] for r in res]);hs-=hs.mean(axis=0)
        hp=len(hs[0]);gp=len(res[0][1]);Js=[];Ks=[]
        for k,(t,z) in enumerate(zip(phases,pars)):
            j=[];g=[]
            for a in range(PARAM_N):
                zp=z.copy();zp[a]+=1.0e-6
                v=evaluate(t,zp,P,W,n,ng)
                j.append((v[0]-res[k][0])/1e-6)
                g.append((v[1]-res[k][1])/1e-6)
            Js.append(np.array(j).T/np.sqrt(hp));Ks.append(np.array(g).T/np.sqrt(gp))
        B=block_diag(*Js).reshape(nt,hp,nt*PARAM_N)
        B-=B.mean(axis=0);B=B.reshape(-1,nt*PARAM_N)
        G=block_diag(*Ks)
        rhs=np.r_[hs.ravel()/np.sqrt(hp),np.concatenate([r[1] for r in res])/np.sqrt(gp)]
        mat=np.r_[B,G]
        # Bounds on the actual shape correction protect trial curvature. The
        # canonical material Hamiltonians do not change the physical image.
        d=np.tile(np.r_[np.full(SHAPE_N,.12),np.full(PARAM_N-SHAPE_N,.025)],nt)
        jac=mat.T@mat+np.diag(d*d)
        step=np.linalg.solve(jac,-mat.T@rhs).reshape(nt,PARAM_N)
        mx=max(1.,abs(step[:,:SHAPE_N]).max()/.06,abs(step[:,SHAPE_N:]).max()/.22)
        step/=mx
        best=objective(res);accepted=None
        for eta in [1,.5,.25,.125,.0625,.03125,.015625]:
            zz=pars+eta*step
            try:v=[evaluate(t,z,P,W,n,ng) for t,z in zip(phases,zz)]
            except ValueError:continue
            if any(q[2][0]>3.219 or q[2][1]<-1e-7 for q in v) or v[0][2][2]>1.516:continue
            if objective(v)<best:accepted=(zz,v,eta);break
        if accepted is None:
            print("STOP_TRUST",it,flush=True);break
        pars,res,eta=accepted
        history.append(dict(step=it,alpha=eta,objective=objective(res),work=describe(res)))
        print("ACCEPT_TORUS",it,eta,objective(res),flush=True)
    final=check(pars,len(history)) if history else initial
    (out/"receipt.json").write_text(json.dumps(dict(initial=initial,final=final,history=history),
                                                separators=(",",":"))+"\n")


if __name__=="__main__":run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
