"""Genuine two-component registered three-entry Gram of the fixed complete 159th chiral cap."""
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import solve
import r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths as model

PI=np.pi


class PairedWorld:
    """Same Cartesian position formula as the tensor-grid source, evaluated at arbitrary physical feet."""
    def __init__(self,base,correction,cfg):
        self.cfg=cfg
        self.banks=[]
        for control,b in [(base,cfg["old_basis"]),(correction,cfg)]:
            nb=b["basis_functions"]
            knots=np.r_[np.zeros(4),np.arange(1,nb-3)/(nb-3),np.ones(4)]
            spl=BSpline(knots,np.eye(nb),3)
            groups=[];k=0
            for j in range(b["max_frequency"]+1):
                for sine in (range(2) if j else range(1)):
                    coef=np.zeros((nb,3))
                    for axis in ([2] if j%2==0 else [0,1]):
                        coef[:,axis]=control[k:k+nb];k+=nb
                    groups.append((j,sine,coef))
            assert k==len(control)
            self.banks.append((spl,groups))
        L=model.LENGTH;d=model.TRANS
        self.breaks=np.unique([0.,.05,.35,L-d/2,L+d/2,PI/2,PI-L-d/2,PI-L+d/2,PI])
        y=np.zeros(2);self.parts=[]
        for a,b in zip(self.breaks[:-1],self.breaks[1:]):
            sol=solve_ivp(lambda t,z:model.exact_waist(np.array([t]))[0][0],(a,b),y,
                          method="DOP853",rtol=1e-13,atol=1e-15,dense_output=True)
            self.parts.append(sol.sol);y=sol.y[:,-1]
        self.half=y

    def phase(self,u):
        q=np.mod(u,PI);turn=np.floor(u/PI).astype(int)
        sel=np.minimum(len(self.parts)-1,np.searchsorted(self.breaks,q,side="right")-1)
        P=np.empty((len(u),2))
        for j,part in enumerate(self.parts):
            active=sel==j
            if active.any():P[active]=part(q[active]).T
        return (P-self.half/2)*np.where(turn%2,-1.,1.)[:,None]

    def jets(self,t,u):
        r,rt,rtt,s,st,stt,h,ht,htt=model.reference(t)
        rad=(r,rt,rtt);sj=(s,st,stt);one=(1-s,-st,-stt)
        wa=self.phase(u);T,k=model.exact_waist(u)
        wuu=k[:,None]*np.stack((-T[:,1],T[:,0]),axis=-1)
        e=np.stack((np.cos(u),np.sin(u)),axis=1);eu=np.stack((-e[:,1],e[:,0]),axis=1)
        term=[(rad,[e,eu,-e]),(model.times(rad,model.power(sj,3)),[wa-e,T-eu,wuu+e])]
        jets=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        xy=[sum(a[d][:,None]*b[j] for a,b in term) for d,j in jets]
        X,Xt,Xu,Xtt,Xtu,Xuu=xy
        psi=self.cfg["section_twist"]*np.sin(PI*s)**2
        p=self.cfg["section_twist"]*PI*np.sin(2*PI*s)*st
        pp=self.cfg["section_twist"]*(2*PI**2*np.cos(2*PI*s)*st**2+PI*np.sin(2*PI*s)*stt)
        def ninety(x):return np.stack((-x[:,1],x[:,0]),axis=1)
        p=p[:,None];pp=pp[:,None]
        xy=[X,Xt+p*ninety(X),Xu,Xtt+2*p*ninety(Xt)+pp*ninety(X)-p*p*X,
            Xtu+p*ninety(Xu),Xuu]
        rot=lambda a:np.cos(psi)[:,None]*a+np.sin(psi)[:,None]*ninety(a)
        b,bt,btt=model.power(one,3);drop=self.cfg["polar_drop"]
        v=[h-drop*b,ht-drop*bt,0*h,htt-drop*btt,0*h,0*h]
        F=np.stack([np.column_stack((rot(a),w)) for a,w in zip(xy,v)])
        for spl,groups in self.banks:
            B=spl(s);Bs=spl(s,1);Bss=spl(s,2)
            for j,sine,coeff in groups:
                z=B@coeff;zs=Bs@coeff;zss=Bss@coeff
                jet=(z,zs*st[:,None],zss*st[:,None]**2+zs*stt[:,None])
                w=model.times(model.power(rad,j),one)
                rr=model.times(tuple(c[:,None] for c in w),jet)
                trig=np.sin(j*u) if sine else np.cos(j*u)
                der=j*np.cos(j*u) if sine else -j*np.sin(j*u)
                angular=(trig,der,-j*j*trig)
                for i,(d,l) in enumerate(jets):F[i]+=rr[d]*angular[l][:,None]
        return F


class Shear:
    def __init__(self,cfg):
        n=cfg["radial_basis"];self.n=n;self.band=cfg["chart_band"]
        self.a=.012;self.b=PI/2-.007
        k=np.r_[np.zeros(4),np.arange(1,n-3)/(n-3),np.ones(4)]*(self.b-self.a)+self.a
        self.knots=k;self.sp=BSpline(k,np.eye(n),3,extrapolate=False)
        self.harm=np.array([j for j in range(0,self.band+1,2) for _ in range(1 if j==0 else 2)])
        self.size=(n-6)*len(self.harm)
    def bases(self,t,u):
        x=np.clip(t,self.a,self.b);B=self.sp(x)[:,3:-3];Bt=self.sp(x,1)[:,3:-3]
        trig=[np.ones_like(u)];du=[np.zeros_like(u)]
        for j in range(2,self.band+1,2):
            c=np.cos(j*u);s=np.sin(j*u);trig.extend((c,s));du.extend((-j*s,j*c))
        T=np.stack(trig,axis=1);D=np.stack(du,axis=1)
        return tuple((x[:,:,None]*y[:,None,:]).reshape(len(t),-1) for x,y in ((B,T),(Bt,T),(B,D)))
    def limits(self,d):
        a,b=np.split(d,2)
        def full(co):return np.pad(co.reshape(self.n-6,-1),((3,3),(0,0)))
        A=full(a);H=full(b)
        dr=3*np.diff(A,axis=0)/(self.knots[4:4+self.n-1]-self.knots[1:self.n])[:,None]
        return np.max(np.sum(abs(dr),axis=1)),np.max(np.sum(abs(H)*self.harm[None,:],axis=1))
    def apply(self,q,J,d):
        a,b=np.split(d,2);t,u=q.T
        f,ft,fu=self.bases(t,u)
        nt=t+f@a
        g,gt,gu=self.bases(nt,u)
        d0=1+ft@a;d1=fu@a;e0=gt@b;e1=1+gu@b
        L=np.stack((d0,d1,e0*d0,e1+e0*d1),axis=1).reshape(-1,2,2)
        return np.column_stack((nt,u+g@b)),L@J


def grid(n,m,offset):
    t=(np.arange(n)+.5+offset*.22)*PI/(2*n);u=(np.arange(m)+.23*offset)*2*PI/m
    q=np.column_stack((np.repeat(t,m),np.tile(u,n)));J=np.repeat(np.eye(2)[None],n*m,axis=0)
    ref=model.reference(t);scale=np.repeat(np.stack((np.hypot(ref[1],ref[7]),ref[0]),axis=1),m,axis=0)
    return q,J,scale,(n,m)


def price(world,shape,state,derivative):
    q,J,scale,(n,m)=state
    F=world.jets(q[:,0],q[:,1]);P=F[1:3].transpose(1,2,0);U=(P@J)/scale[:,None,:]
    G=U.swapaxes(1,2)@U;H=G.reshape(n,m,2,2).mean(axis=1)
    W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),m,axis=0)
    E=W@G@W.swapaxes(1,2)
    eig=np.linalg.eigvalsh(E);peak=np.max(abs(eig-1),axis=1)
    weight=np.sqrt(1+16*(peak/max(.01,np.max(peak)))**4)
    R=np.stack((E[:,0,0]-1,np.sqrt(2)*E[:,0,1],E[:,1,1]-1),axis=1)
    vals={"peak":float(peak.max()),"rms":float(np.sqrt(np.mean((eig-1)**2))),
          "quantile99":float(np.quantile(peak,.99)),"det_chart_min":float(np.min(np.linalg.det(J))),
          "merit":float(np.mean(R**2)+.25*np.mean(peak**6)**(1/3))}
    if not derivative:return vals
    base,dt,du=shape.bases(q[:,0],q[:,1]);N=len(q);p=shape.size
    A=[]
    for k in range(2):
        H0=F[3] if k==0 else F[4];H1=F[4] if k==0 else F[5]
        # Each raw directional derivative is expressed in the incumbent material chart.
        left=[H0,H1];gk=P[:,:,k]
        def partial(j):
            hess=J[:,0,j,None]*left[0]+J[:,1,j,None]*left[1]
            gradient=dt*J[:,0,j,None]+du*J[:,1,j,None]
            return (hess[:,:,None]*base[:,None,:]+gk[:,:,None]*gradient[:,None,:])/scale[:,j,None,None]
        u0=partial(0);u1=partial(1)
        dot=lambda a,b:np.einsum("nk,nkp->np",a,b)
        g0=2*dot(U[:,:,0],u0);g1=dot(U[:,:,0],u1)+dot(U[:,:,1],u0);g2=2*dot(U[:,:,1],u1)
        a=W[:,0,0,None];b=W[:,1,0,None];c=W[:,1,1,None]
        x=a*a*g0;y=a*(b*g0+c*g1);z=b*b*g0+2*b*c*g1+c*c*g2
        mean=lambda v:np.repeat(v.reshape(n,m,p).mean(axis=1),m,axis=0)
        # Cholesky whitening derivative. L^{-1}dL has half the normalized diagonal.
        hx=mean(x)/2;hy=mean(y);hz=mean(z)/2
        x-=2*hx*E[:,0,0,None]
        y-=hx*E[:,0,1,None]+hy*E[:,0,0,None]+hz*E[:,0,1,None]
        z-=2*hy*E[:,0,1,None]+2*hz*E[:,1,1,None]
        A.append((np.stack((x,np.sqrt(2)*y,z),axis=1)*weight[:,None,None]).reshape(-1,p))
    return vals,(R*weight[:,None]).ravel(),np.hstack(A)


def main(cfg,indir,out):
    filename=next(Path(indir).rglob("screened-chiral-world.npz"))
    data=np.load(filename);base,z=data["base_coefficients"],data["correction"]
    world=PairedWorld(base,z,cfg);shape=Shear(cfg)
    # Compare all six jets at ordinary tensor-product addresses before using arbitrary composition feet.
    import r940_exchange_actual_chiral_focal_contacts_including_all_cartesian_knots_and_the_true_waist_arcs as old
    tv=np.array([.19,.55,1.,1.47]);uv=np.array([.08,.42,.97,2.36,4.31,6.12])
    S,C=old.rectangular(tv,uv,cfg,base)
    Y=S+np.einsum("nxdp,p->nxd",C,z)
    ref=model.reference(tv);v=np.hypot(ref[1],ref[7]);r=ref[0]
    scale=np.repeat(np.stack((1+0*r,v,r,v*v,v*r,r*r)),len(uv),axis=1)
    diff=float(np.max(abs(world.jets(np.repeat(tv,len(uv)),np.tile(uv,len(tv)))-Y*scale[:,:,None])))
    if diff>2e-9:raise ValueError(f"world jet reconstruction {diff}")
    work=grid(*cfg["registration_training"],.26);fine=grid(*cfg["registration_validation"],.81)
    initial=price(world,shape,fine,False);layers=[];history=[]
    for i in range(cfg["chart_steps"]):
        v,f,A=price(world,shape,work,True);M=A.T@A;rhs=-A.T@f
        ok=False
        for damp in (.003,.06,.5):
            d=solve(M+np.diag(np.maximum(np.diag(M),1e-9)*damp+1e-6),rhs,assume_a="pos")
            bound=max(shape.limits(d))
            if bound>.78:d*=.78/bound
            for j in range(11):
                delta=2.**(-j)*d
                q,J=shape.apply(work[0],work[1],delta)
                trial=(q,J,*work[2:]);w=price(world,shape,trial,False)
                if w["merit"]<v["merit"]*(1.-1e-7):
                    work=trial;layers.append(delta);history.append([w,list(shape.limits(delta))]);ok=True;break
            if ok:break
        if not ok:break
    for d in layers:
        q,J=shape.apply(fine[0],fine[1],d);fine=(q,J,*fine[2:])
    final=price(world,shape,fine,False)
    result={"parent_sha":hashlib.sha256(filename.read_bytes()).hexdigest(),"steps":len(layers),
            "parent_six_jet_error":diff,"independent_before":initial,"independent_after":final,"history":history}
    (out/"actual-registered-chiral-cap.json").write_text(json.dumps(result,indent=2)+"\n")
    np.savez_compressed(out/"registered-chiral-cap.npz",base_coefficients=base,correction=z,
                        chart=np.asarray(layers),material_feet=data["material_feet"])
    print(json.dumps({k:v for k,v in result.items() if k!="history"}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    main(cfg,sys.argv[2],out)
