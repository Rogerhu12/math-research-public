"""Three reflected material planes. Exact harmonic Codazzi inversion before
pricing the remaining Gauss scalar on the whole round parametrization.
Use dOmega/(4*pi) as the integration measure. Independent spatial quadrature
and independent transition clocks are reserved for the output checks.
"""
from pathlib import Path
import json,sys,hashlib,time
import numpy as np
from scipy.special import lpmv,gammaln,roots_legendre
from scipy.optimize import minimize

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)

def harm(z,phi,l,m,odd=False):
    u=np.sin(m*phi) if odd else np.cos(m*phi)
    v=m*np.cos(m*phi) if odd else -m*np.sin(m*phi)
    scale=np.sqrt((2*l+1)*(2 if m else 1))*np.exp(.5*(gammaln(l-m+1)-gammaln(l+m+1)))
    a=scale*lpmv(m,l,z)
    b=0. if m==l else scale*lpmv(m,l-1,z)
    s=np.sqrt(1.-z*z);d=((l+m)*b-l*z*a)/s**2
    L=l*(l+1)
    # Round orthonormal basis (increasing colatitude, increasing longitude).
    # Scalar, gradient, laplacian, and trace-free Hessian entries 11,12.
    return np.stack([a*u,-s*d*u,a*v/s,-L*a*u,(z*d+(-L/2+m*m/s**2)*a)*u,
                     -(d+z*a/s**2)*v])

def build(z,phi,deg,odd=False):
    # m even. Under z reflection pseudoscalars are odd, scalars even.
    def gen():
        for l in range(int(odd),deg+1,2):
            for m in range(2*int(odd),l+1,2):yield l,m
    ids=list(gen())
    F=np.stack([harm(z,phi,l,m,odd) for l,m in ids],axis=-1)
    return np.asarray(ids),F

def axis_grid(n):
    from numpy.polynomial import legendre as L
    x,w=roots_legendre(n)
    P=L.legvander(x,n)
    I=L.legint(np.eye(n),lbnd=-1.,axis=0)
    A=P[:,:-1].T*w*(np.arange(n)[:,None]+.5)
    t=np.pi/4
    return (x+1)*t,t*w,np.vstack([t*P@I@A,t*w])

def blocks(cfg,d,e,q,n):
    C=cfg["C"]
    mu,w=roots_legendre(2*q)
    Z=np.repeat(mu[q:],n)
    phi=(np.tile(np.arange(n),q)+.5)*(np.pi/(2*n))
    weights=np.repeat(w[q:]/n,n)
    # Extra samples have zero quadrature weight. The rim is exact.
    step=cfg.get("edge_count",n+1)
    z=np.r_[Z,np.zeros(step)]
    x=np.r_[phi,np.linspace(0,np.pi/2,step)]
    weights=np.r_[weights,np.zeros(step)]
    beta,_,_=axis_grid(q+26)
    z=np.r_[z,np.sin(beta),np.sin(beta)]
    x=np.r_[x,np.zeros(len(beta)),np.full(len(beta),np.pi/2)]
    weights=np.r_[weights,np.zeros(2*len(beta))]
    ids,Y=build(z,x,d+e)
    odd,W=build(z,x,d+e,True)
    keep=np.where(ids[:,0]<=e)[0]
    raw=np.where((ids[:,0]<=d-2)&(ids[:,1]%4==0))[0]
    P=Y[:4,:,raw]
    F=np.zeros_like(P)
    u=z[:,None];g=-2*u*np.sqrt(1.-u*u)
    F[0]=u*u*P[0]
    F[1]=u*u*P[1]+g*P[0]
    F[2]=u*u*P[2]
    F[3]=u*u*P[3]+2*g*P[1]+(2-6*u*u)*P[0]
    # Concatenate the two potentials. Rows of the input are the two
    # orthonormal entries of omega. The output is B_11, B_12.
    def inverse(K,par):
        L=K[:,0]*(K[:,0]+1)
        return -2*par/(L*(L-2))
    # div omega has coefficients -<grad Y,omega>. For the oriented
    # potential they are <grad W,star omega> = -<star grad W,omega>.
    A=np.concatenate([inverse(ids[1:],Y[1:3,:,1:]),
        inverse(odd,np.stack([-W[2],W[1]]))],axis=2)
    A*=weights[None,:,None]
    T=np.concatenate([Y[4:6,:,1:],np.stack([-W[5],W[4]])],axis=2)
    # angular domain for the optional cylinder reconstruction
    return x,z,weights,ids[keep],F,Y[:3,:,keep],A,T

class Family:
    def __init__(self,cfg,d,e,quad,angles,frames,split):
        self.cfg=cfg
        self.C=cfg["C"];self.R=cfg["R"]
        self.x,self.z,self.w,ids,self.F,self.Y,self.A,self.T=blocks(cfg,d,e,quad,angles)
        self.ids=ids
        self.times=np.linspace(0.,.5,(frames-1)*split+1)
        self.coll=np.linspace(0.,.5,frames)
        self.B=np.maximum(1.-np.abs(self.times[:,None]-self.coll[None,:])*2*(frames-1),0.)
        self.nf=self.F.shape[2]
        self.nh=self.Y.shape[2]
        self.mask=np.ones((frames,self.nh),bool)
        self.mask[-1,ids[:,1]%4!=0]=False
        self.count=self.nf+int(self.mask.sum())
        self.rim=np.flatnonzero(self.z==0.)
        self.arrays=np.array([cfg["waist_data"][v] for v in ("A","B","M")])
        self.goals=(1.+np.maximum(1.-np.abs(self.times[:,None]-np.arange(3)[None,:]*.25)*4.,0.)@self.arrays@
                    np.cos(np.outer(np.arange(1,9)*2,self.x[self.rim])))/self.C
        self.ref=np.zeros(self.count)
        self.wt=np.sqrt(self.w)
        self.parity=((-1.)**(ids[:,1]//2))
        # Eliminate the Fourier coefficients of the physical rim turn through e.
        m=np.arange(0,e+1,2)
        xx=self.x[self.rim]
        Y0=np.cos(np.outer(m,xx))
        D=Y0/float(len(xx)-1)
        D[:,[0,-1]]*=.5;D[1:]*=2.
        trig=D@self.T[0,self.rim]
        Mat1=trig@self.A[0].T
        Mat2=trig@self.A[1].T
        proj=-Mat1[:,:,None]*self.Y[1]-Mat2[:,:,None]*self.Y[2]
        self.Dm=(proj.transpose(0,2,1)@self.F[0])/self.C**2
        self.M0=D@self.Y[0,self.rim]+proj.sum(axis=1)
        keep=np.arange(0,len(self.times),split)
        self.rhs=(self.goals[keep]-1./self.C)@D.T
        from scipy.interpolate import CubicSpline
        h=(frames-1)//2
        eye=np.eye(frames)
        self.B[:h*split+1]=CubicSpline(self.coll[:h+1],eye[:h+1])(self.times[:h*split+1])
        self.B[h*split:]=CubicSpline(self.coll[h:],eye[h:])(self.times[h*split:])
        assert np.max(np.abs(self.B@self.rhs-(self.goals-1./self.C)@D.T))<1.e-11

        n=quad+26
        self.ax=np.arange(len(self.x)-2*n,len(self.x)).reshape(2,n)
        self.beta,self.weights,self.S=axis_grid(n)
        m=np.arange(0,d+e+1,2)
        U=np.cos(np.outer(m,self.x[self.rim]))/(len(self.rim)-1)
        U[1:]*=2.;U[:,[0,-1]]*=.5
        T=np.sin(np.outer(self.beta,m))/np.maximum(1,m)
        T[:,0]=self.beta
        self.waist_angles=self.C*(T@U)

    def sections(self,H,a,f,k,detail=False,norm=None,weight=0.):
        Q=self.S
        ids=self.ax
        b=self.beta
        nt=len(self.times)
        R=self.R
        w=self.weights
        # Longitudes 0 and pi/2 are fixed geodesics.
        alpha=k@self.waist_angles.T
        start=self.C*np.column_stack((np.sin(alpha)@w,np.cos(alpha)@w))
        v=np.sqrt(f[ids])
        l=(H+a)[:,ids]
        theta=(l*v)@Q.T
        S=np.sin(theta[:,:,:-1]);C=np.cos(theta[:,:,:-1])
        x=start[:,:,None]-(S*v)@Q.T
        z=(C*v)@Q.T
        u=x[:,:,:-1]-R*C
        h=z[:,:,:-1]-R*S
        distance=np.sqrt(u[0]**2+h[0]**2+1.e-22)
        top=z[:,0,-1]-z[:,1,-1]
        stop=theta[:,:,-1]-np.pi/2
        if detail:
            return dict(rim=start[0].tolist(),reach_ball=float(R+distance.max()),
                pole_error=float(np.max(np.abs(x[:,:,-1]))),
                mismatch=float(np.max(np.abs(top))),turn_stop=float(np.max(np.abs(stop))),
                height0=z[0,:,-1].tolist(),length=(v@w).tolist(),
                lower=float(C.min()),inward=float(u.min()),north=float(z[:,:,-1].min()))
        dx=np.zeros_like(x);dz=np.zeros_like(z);dt=np.zeros_like(theta)
        dx[:,:,-1]=norm(x[:,:,-1],weight*.8/nt)
        dt[:,:,-1]=norm(stop,weight*.5/nt)
        dz[:,0,-1]=norm(top,weight/nt)
        dz[:,1,-1]=-dz[:,0,-1]
        W=(weight*10./nt)*w
        du=norm(np.minimum(u-.022*np.cos(b),0.),W)
        dh=np.zeros_like(du)
        R0=self.cfg["initial"]
        cell=norm(np.maximum(distance+R-R0,0.),weight*40*w)/distance
        du[0]+=u[0]*cell;dh[0]=h[0]*cell
        dx[:,:,:-1]=du;dz[:,:,:-1]=dh
        dt[:,:,:-1]=R*(du*S-dh*C)-S*norm(np.minimum(C-.02*np.cos(b),0.),W)
        dz[:,:,-1]+=norm(np.minimum(z[:,:,-1]-R-.06,0.),weight*4./nt)
        p=-(dx@Q);q=dz@Q
        dt[:,:,:-1]+=(p*C-q*S)*v
        dl=(dt@Q)*v
        df=.5*np.sum(p*S+q*C+(dt@Q)*l,axis=0)/v
        dc=dx.sum(axis=2)
        dk=self.C*((dc[:,0,None]*np.cos(alpha)-dc[:,1,None]*np.sin(alpha))*w)@self.waist_angles
        return dl,df,dk

    def rectify(self,x):
        y,V=self.unpack(x)
        M=self.M0+self.Dm@y
        s=M@M.T
        W=np.linalg.solve(s,(self.rhs-V@M.T).T).T
        H=V+W@M
        assert np.max(np.abs(H@M.T-self.rhs))<1.e-9
        def adj(A):
            Z=np.linalg.solve(s,(A@M.T).T).T
            P=A-Z@M
            dM=W.T@P-Z.T@H
            return np.einsum('kjn,kj->n',self.Dm,dM),P
        return y,H,adj
    def unpack(self,x):
        H=np.zeros_like(self.mask,dtype=float)
        H[self.mask]=x[self.nf:]
        return x[:self.nf],H
    def initialize(self,other,y):
        g,G=other.unpack(y);f,H=self.unpack(self.ref)
        f[:len(g)]=g
        H[:,:G.shape[1]]=G
        return np.r_[f,H[self.mask]]

    def evaluate(self,x,pars,detail=False):
        C=self.C;R=self.R
        y,V,adj=self.rectify(x)
        U=self.B@V
        f,f1,f2,lap=self.F@y
        f+=C*C
        if np.min(f)<.04:raise ValueError("metric")
        H,h1,h2=U@self.Y.transpose(0,2,1)
        H+=1./C
        v=(f*h1)@self.A[0]+(f*h2)@self.A[1]
        l,m=v@self.T.transpose(0,2,1)
        a=l/f;b=m/f
        curv=1.-.5*lap/f+.5*(f1*f1+f2*f2)/f**2
        scalar=f*(H*H-a*a-b*b)-curv
        k=H[:,self.rim]-a[:,self.rim]
        J=np.sqrt(a*a+b*b+1.e-22)
        error=k-self.goals

        if detail:
            def high(Y):
                i,j=np.unravel_index(Y.argmax(),Y.shape)
                return [float(Y[i,j]),float(self.times[i]),float(self.z[j]),float(self.x[j])]
            ae=np.abs(scalar);focus=R*(np.abs(H)+J)
            turn=k*C
            dt=turn[:,:-1]+turn[:,1:]
            ang=np.column_stack([np.zeros(len(turn)),np.cumsum(dt*np.pi/(4*(turn.shape[1]-1)),axis=1)])
            def integrate(y):
                return C*np.sum(y[:,:-1]+y[:,1:],axis=1)*np.pi/(4*(y.shape[1]-1))
            gap=integrate(np.sin(ang)-np.cos(ang))
            return dict(axis=self.sections(H,a,f,k,True),peak=high(ae),ordinary=high(ae/f),tight=high(ae/(2*f)),area=4*np.pi*float(self.w@f),rms=float(np.sqrt(np.mean((ae**2)@self.w))),focus=high(focus),
                lower=float(f.min()),upper=float(f.max()),turn=float(turn.min()),
                rim=float(np.max(np.abs(error))),period=float(np.max(np.abs(ang[:,-1]-np.pi/2))),
                proxy=float(gap[0]),mean_range=[float(H.min()),float(H.max())])
        # E is f times the signed difference of extrinsic and intrinsic curvature.
        wall,edge,penalty,raised,smooth,axes,area_price,area_limit=pars
        mass=(.94*self.w+.06/len(f))/len(U)
        val=0.
        def norm(y,w,slope=0.):
            nonlocal val
            z=y*w
            val+=np.sum(z*y*(.5+.25*slope*y*y))
            return z*(1.+slope*y*y)
        g=norm(scalar,mass,raised)
        d=norm(error,edge/error.size)
        # Align the four meridional axes even before precise turn fitting.
        z=C*np.pi/(2*(k.shape[1]-1))*np.r_[.5,np.ones(k.shape[1]-2),.5]
        d+=norm((k@z-np.pi/2)[:,None],4*edge/len(U))@z[None,:]
        p=norm(np.maximum(R*(H+J)-.964,0.),penalty*mass)
        q=norm(np.maximum(R*(-H+J)-.964,0.),penalty*mass)
        Hbar=2*f*H*g+R*(p-q)
        ab=-2.*f*g+R*(p+q)/J
        A=ab*a;B=ab*b
        dl,df0,dk=self.sections(H,a,f,k,False,norm,axes)
        Hbar[:,self.ax]+=dl
        A[:,self.ax]+=dl
        d+=dk
        Hbar[:,self.rim]+=d
        A[:,self.rim]-=d
        t0=H*H-a*a-b*b-.5*lap/f**2+(f1*f1+f2*f2)/f**3
        c=np.sum(g,axis=0)
        df=np.sum(g*t0-(A*a+B*b)/f,axis=0)
        df[self.ax]+=df0
        df+=norm(np.maximum(4*np.pi*(self.w@f)-area_limit,0.),area_price)*4*np.pi*self.w
        df-=norm(np.maximum(.19-f,0.),wall*(self.w+.02/len(f)))
        G=A/f@self.T[0]+B/f@self.T[1]
        D1=G@self.A[0].T;D2=G@self.A[1].T
        df+=np.sum(D1*h1+D2*h2,axis=0)
        D=df@self.F[0]-(c*f1/f**2)@self.F[1]-(c*f2/f**2)@self.F[2]+(.5*c/f)@self.F[3]
        W=self.B.T@(Hbar@self.Y[0]+(f*D1)@self.Y[1]+(f*D2)@self.Y[2])
        dg,W=adj(W)
        D+=dg
        damp=np.r_[.1*np.ones(len(D)),np.broadcast_to((self.ids[:,0]*(1.+self.ids[:,0]))**2,V.shape)[self.mask]]
        val+=.5*smooth*(damp*x)@x
        return float(val),np.r_[D,W[self.mask]]+smooth*damp*x

    def condition(self):
        from scipy.linalg import solve_triangular
        F=self.F
        A=.04*F[0].T@(self.w[:,None]*F[0])+.225*F[3].T@(self.w[:,None]*F[3])
        P=solve_triangular(np.linalg.cholesky(A).T,np.eye(self.nf),check_finite=False)
        def pre(z,ad=False):
            q=z.copy()
            q[:self.nf]=(P.T if ad else P)@z[:self.nf]
            q[self.nf:]*=.31*np.sqrt(len(self.mask))
            return q
        return pre

def solve(cfg,out):
    last=None
    begin=time.monotonic()
    for order,st in enumerate(cfg["stages"]):
        d,e=st["degrees"];m=cfg["frames"];q=d+e+1
        obj=Family(cfg,d,e,q,q+4,m,st["split"])
        if last is None and cfg.get("sources"):
            item=cfg["sources"][0];file=Path(item["input"])
            assert hashlib.sha256(file.read_bytes()).hexdigest()==item["sha"]
            data=np.load(file)
            x=data["x"]
            assert len(x)==obj.count and np.array_equal(data["ids"],obj.ids)
        else:x=obj.ref.copy() if last is None else obj.initialize(last,x)
        last=obj
        pre=obj.condition()
        log("MATERIAL_INPUT",stage=order,n=len(x),initial=obj.evaluate(x,[],True))
        for steps,params in st["loss"]:
            _,H,_=obj.rectify(x)
            origin=np.r_[x[:obj.nf],H[obj.mask]]
            def evaluate(z):
                v=origin+pre(z)
                try:
                    a,b=obj.evaluate(v,params)
                    return a,pre(b,True)
                except ValueError:return 1.e7+float(z@z),2*z
            z=np.zeros_like(x)
            val,g=evaluate(z)
            V=np.random.default_rng(937+order).normal(size=len(z))
            w=.003*V/np.linalg.norm(V)
            _,grad=evaluate(w)
            u=grad/np.linalg.norm(grad)
            rng=np.random.default_rng(307+order)
            errors=[]
            for a in (u,rng.normal(size=len(z))/np.sqrt(len(z))):
                seq=[]
                for h in [1.e-4,1.e-5,1.e-6]:
                    fd=(evaluate(w+h*a)[0]-evaluate(w-h*a)[0])/(2*h)
                    seq.append(float(abs(fd-grad@a)/max(1.e-7,abs(grad@a))))
                errors.append(seq)
            log("SCALAR_DERIV",errors=errors)
            assert max(min(s) for s in errors)<.00015
            r=minimize(evaluate,z,jac=True,method="L-BFGS-B",
                options=dict(gtol=1.e-11,maxiter=steps,maxcor=35,maxls=48,ftol=1.e-15))
            x=origin+pre(r.x)
            log("SCALAR_FIT",stage=order,steps=r.nit,reason=str(r.message),cost=float(r.fun),
                now=obj.evaluate(x,[],True),seconds=time.monotonic()-begin)
        audit=Family(cfg,d,e,q+12,q+17,m,cfg["audit"])
        path=out/f"scalar-{order}.npz"
        raw,H,_=obj.rectify(x)
        x=np.r_[raw,H[obj.mask]]
        np.savez_compressed(path,x=x,controls=H,metric=raw,ids=obj.ids,times=obj.coll)
        log("GAUSS",index=order,checked=audit.evaluate(x,[],True),n=len(x),sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
        del audit

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    solve(cfg,out)
if __name__=="__main__":main()
