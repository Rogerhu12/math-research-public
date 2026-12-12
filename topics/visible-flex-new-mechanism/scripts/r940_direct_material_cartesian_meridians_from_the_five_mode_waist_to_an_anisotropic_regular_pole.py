"""One closed waist and one polar jet from the mixed entry.
Fit a longitude-dependent metric. Set the turn moments through the mixed-entry degree exactly and price the remaining modes.
All radial antiderivatives are polynomial, evaluated in Legendre form.
"""
from pathlib import Path
import sys,json,time,hashlib
import numpy as np
from numpy.polynomial import legendre as lg
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline,BPoly
from scipy.optimize import minimize
from scipy.linalg import solve_triangular

def log(tag,**kw):
    print(tag,json.dumps(kw),flush=True)

def basis(x,n,i,j,length):
    s=2*x-1
    P=lg.legvander(s,n-1)
    vals=[P]
    for order in range(1,3):
        coeff=lg.legder(np.eye(n),m=order,scl=2,axis=0)
        vals.append(P[:,:len(coeff)]@coeff)
    u=x[:,None];v=1-u
    W=u**i*v**j
    A=i/u-j/v
    return np.stack([W*P,W*(vals[1]+A*P)/length,
        W*(vals[2]+2*A*vals[1]+(A*A-i/u**2-j/v**2)*P)/length**2])

def quad(n,H):
    s,w=roots_legendre(n)
    P=lg.legvander(s,n)
    L=lg.legint(np.eye(n),lbnd=1,axis=0)
    coeff=P[:,:-1].T*w*(np.arange(n)[:,None]+.5)
    # Negative integral from r to H.
    W=H*.5*P@L@coeff
    return (s+1)*.5,w*H/2,W

def interp(frames,sub):
    m=(frames-1)//2
    t=np.linspace(0,.5,(frames-1)*sub+1)
    nodes=t[::sub]
    eye=np.eye(frames)
    def part(k):
        g=slice(k*m,k*m+m+1)
        return CubicSpline(nodes[g],eye[g])(t[k*m*sub:k*m*sub+m*sub+1])
    return t,np.vstack([part(0)[:-1],part(1)])

def chol(A):
    return solve_triangular(np.linalg.cholesky(A).T,np.eye(len(A)))

class Shell:
    def __init__(self,cfg,stage,extra=0):
        self.cfg=cfg
        H=self.H=cfg["H"];C=self.C=cfg["C"];K=self.K=cfg["K"]
        d,e,m=stage["size"];self.d=d;self.e=e;self.m=m
        r=2*d+e+17+extra
        f=self.f=cfg["frames"]
        t,self.B=interp(f,stage["split"] if not extra else cfg["audit"])
        self.t=t
        u,w,self.W=quad(r,H);self.u=u;self.w=w
        alpha=BPoly.from_derivatives([0.,H],[[1.,0.,0.],[0.,-1./C,0.,K/C]])
        self.base=np.stack([alpha(H*u,nu=i) for i in range(3)])
        self.F=basis(u,d,3,4,H)
        self.Z=basis(u,e,2,1,H)
        self.Y=basis(u,e,1,1,H)
        self.mu=np.arange(m+1)*2./C
        self.im=-1./np.r_[1.,self.mu[1:]]
        self.im[0]=0.
        phi=self.phi=np.linspace(0,np.pi/2,3*m+10+extra)
        self.cos=np.cos(np.outer(np.arange(m+1)*2,phi))
        self.sin=np.sin(np.outer(np.arange(m+1)*2,phi))
        v=np.array([cfg["waist_data"][k] for k in ("A","B","M")])
        rows=1.-np.abs(t[:,None]*4.-np.arange(3))
        self.q=np.zeros((len(t),m+1))
        self.q[:,0]=1.;self.q[:,1:9]=np.maximum(rows,0.)@v
        self.q/=C
        self.mask=np.ones((f,m+1,e),bool);self.mask[-1,1::2]=False
        self.count=d+f-1+int(self.mask.sum())
        self.P=chol((self.F[2].T*(w/self.base[0]))@self.F[2]+1.e-15*np.eye(d))
        self.precond()

        self.j=stage["angular"]+1
        self.nd=d*self.j
        self.count+=self.nd-d
        self.Gamma=np.cos(np.outer(np.arange(self.j)*4,self.phi))
        omega=np.ones(len(phi))/(len(phi)-1);omega[[0,-1]]*=.5
        self.extract=self.cos.T*omega[:,None]
        self.extract[:,1:]*=2.
        k=np.arange(1,m+2*self.j+1)
        F=np.outer(k*2,phi)
        self.primitive=-((np.sin(F).T*omega[:,None])*(C/k))@np.cos(F)
        self.tail=np.column_stack((self.extract[:,0],2*omega[:,None]*np.cos(F).T))
        assert len(phi)>m+2*self.j+1
        self.H1=self.Z[0,:,0,None]*self.sin[:,None,:]
        self.Hp1=self.Z[1,:,0,None]*self.sin[:,None,:]
        self.D1=self.Z[0,:,0,None]*(self.cos*self.mu[:,None])[:,None,:]

    def unpack(self,x):
        b=np.r_[x[self.nd:self.nd+self.f-1],0.]
        c=np.zeros(self.mask.shape)
        c[self.mask]=x[self.nd+self.f-1:]
        return x[:self.nd].reshape(self.d,self.j),b,c
    def pack(self,y,b,c):
        return np.r_[y.ravel(),b[:-1],c[self.mask]]
    def init(self,prev,x):
        y,b,c=self.unpack(np.zeros(self.count))
        if prev is not None:
            p,k,a=prev.unpack(x)
            y[:len(p),:p.shape[1]]=p;b[:]=k;c[:,:a.shape[1],:a.shape[2]]=a
        elif self.cfg.get("sources"):
            spec=self.cfg["sources"][0];p=Path(spec["input"])
            assert hashlib.sha256(p.read_bytes()).hexdigest()==spec["sha"]
            data=np.load(p)
            a=data["c"]
            b[:]=data["b"]
            assert a.shape[1]<=c.shape[1]
            y[:len(data["y"]),0]=data["y"]
            c[:,:a.shape[1],:a.shape[2]]=a
        else:b[:]=np.linspace(.47,0.,self.f)
        return self.pack(y,b,c)

    def precond(self):
        # One approximate field norm per Fourier block.
        a,p,j=self.base
        w=self.w
        G=[]
        for i in range(self.m+1):
            L=self.Y[0] if not i else self.im[i]*(a[:,None]*self.Z[1]+2*p[:,None]*self.Z[0])
            D=self.Z[0] if i else self.Z[0]*0.
            T=self.mu[i]*D+p[:,None]*L
            U=self.W@T/a[:,None]
            A=sum((M.T*w)@M for M in [D,L,U])
            # The moment removes one direction. Retain a coercive price there.
            G.append(chol(A+1.e-13*np.eye(len(A))))
        self.G=np.stack(G)
    def pre(self,x,adj=False):
        y,b,c=self.unpack(x)
        F=self.P.T if adj else self.P
        G=self.G.transpose(0,2,1) if adj else self.G
        return self.pack(.7*(F@y),.47*b,np.einsum('mij,tmj->tmi',G,c)*np.sqrt(self.f)*.82)

    def evaluate(self,x,pars,audit=False):
        y,b,c=self.unpack(x)
        T=self.B
        bt=T@b
        Lt=np.hypot(bt,np.sqrt(self.K))
        z=(T@c.reshape(self.f,-1)).reshape(len(T),self.m+1,self.e)
        a,p,a2=self.base[:,:,None]+(self.F@y)@self.Gamma
        if np.min(a/self.base[0,:,None])<.055:raise ValueError("a")
        u=self.u;w=self.w[:,None];O=self.primitive
        c0=z@self.Z[0].T;c1=z@self.Z[1].T
        c0[:,1]+=bt[:,None]*u**2
        c1[:,1]+=2*bt[:,None]*u/self.H
        h=c0.transpose(0,2,1)@self.sin
        hp=c1.transpose(0,2,1)@self.sin
        dh=(c0.transpose(0,2,1)*self.mu)@self.cos
        l0=z[:,0]@self.Y[0].T+Lt[:,None]*u
        L=(a*hp+2*p*h)@O+l0[:,:,None]
        Y=dh+p*L
        # Correct the cosine moments including the exact period.
        L1=(a*self.Hp1+2*p*self.H1)@O
        L1[0]+=self.Y[0,:,0,None]
        Y1=self.D1+p*L1
        M=(self.w@Y1)@self.extract
        error=-self.q-(self.w@Y)@self.extract
        shifts=np.linalg.solve(M.T,error.T).T
        def add(V):
            return (shifts@V.reshape(len(V),-1)).reshape(h.shape)
        L+=add(L1)
        h+=add(self.H1)
        hp+=add(self.Hp1)
        Y+=add(Y1)
        X=self.W@Y
        K=X/a;D=h
        E=K*L-D**2+a2/a
        mid=(K+L)*.5;dif=(K-L)*.5
        rad=np.sqrt(dif*dif+D*D+1.e-24)
        R=self.cfg["R"]
        rim=-self.w@Y
        drim=rim-self.q@self.cos
        if audit:
            def key(v):
                i,j,k=np.unravel_index(v.argmax(),v.shape)
                return [float(v[i,j,k]),float(self.t[i]),float(self.H*u[j]),float(self.phi[k])]
            absE=np.abs(E)
            I=np.cumsum(self.w[None,:,None]*a*absE,axis=1)
            q=self.C*rim@self.tail
            v,w0=roots_legendre(176)
            j=np.arange(1,q.shape[1])*2;ang=(v+1)*np.pi/4
            theta=ang+(q[0,1:]/j)@np.sin(np.outer(j,ang))
            gap=self.C*np.pi/4*(w0@(np.sin(theta)-np.cos(theta)))
            return dict(E=key(absE),P=key(a*absE),rms=float(np.sqrt(np.mean(self.w@(E*E))/self.H)),
                focus=key(R*(np.abs(mid)+rad)),mass=float(np.max(I[:,-1])),
                mean_abs=float(np.mean(I[:,-1])),a=float(np.min(a/self.base[0,:,None])),
                pole=float(np.max(Lt+np.abs(bt))),turn=float(np.max(np.abs(self.q-rim@self.extract))),
                tail=float(np.max(np.abs(drim))),minimum=float(self.C*np.min(rim)),gap=float(gap),
                min_k=float(K.min()),max_l=float(L.max()),area=float(4*np.pi*self.C*(self.w@a@self.extract[:,0])))

        price,exc,mix,damp,edge=pars
        measure=self.w[None,:,None]/(self.H*len(T)*len(self.phi))
        weight=mix+(1.-mix)*a*a
        value=0.
        def charge(y,w,r=0.):
            nonlocal value
            value+=np.sum(y*y*w*(.5+.25*r*y*y))
            return w*y*(1.+r*y*y)
        g=charge(E,measure*weight,exc)
        up=charge(np.maximum(R*(mid+rad)-.966,0.),measure*price)
        dn=charge(np.maximum(R*(-mid+rad)-.966,0.),measure*price)
        u0=.5*R*(up-dn);u1=R*(up+dn)/rad
        gk=L*g+u0+.5*u1*dif
        gl=K*g+u0-.5*u1*dif
        gh=D*(-2*g+u1)
        ga=np.sum(measure*(1.-mix)*a*E*E*(1.+.5*exc*E*E)-g*a2/(a*a)-gk*K/a,axis=0)
        gj=np.sum(g,axis=0)/a
        gy=self.W.T@(gk/a)-w*charge(drim,edge/drim.size)[:,None,:]
        def contract(dy,v):
            return dy.reshape(len(dy),-1)@v.reshape(len(v),-1).T
        gw=contract(gy,Y1)+contract(gl,L1)+contract(gh,self.H1)
        mult=np.linalg.solve(M,gw.T).T
        gy-=w*(mult@self.extract.T)[:,None,:]
        gp=np.sum(gy*L,axis=0)
        gl+=gy*p
        gt=gl@O.T
        ga+=np.sum(gt*hp,axis=0)
        gp+=2*np.sum(gt*h,axis=0)
        gh=(gh+2*p*gt)@self.sin.T+(gy@self.cos.T)*self.mu
        ghp=(a*gt)@self.sin.T
        ga-=charge(np.maximum(.36-a/self.base[0,:,None],0.),w*67./a.shape[1])/self.base[0,:,None]
        dy=(self.F[0].T@ga+self.F[1].T@gp+self.F[2].T@gj)@self.Gamma.T
        g0=gl.sum(axis=-1)
        db=gh[:,:,1]@(u*u)+ghp[:,:,1]@(2*u/self.H)+(g0@u)*bt/Lt
        dc=gh.transpose(0,2,1)@self.Z[0]+ghp.transpose(0,2,1)@self.Z[1]
        dc[:,0]=g0@self.Y[0]
        grad=self.pack(dy,T.T@db,(T.T@dc.reshape(len(T),-1)).reshape(c.shape))
        return float(value+.5*damp*(x@x)),grad+damp*x


def run(cfg,out):
    begin=time.monotonic()
    last=x=None
    for order,stage in enumerate(cfg["stages"]):
        obj=Shell(cfg,stage)
        x=obj.init(last,x);last=obj
        log("START",order=order,n=len(x),trial=obj.evaluate(x,[],True))
        for steps,params in stage["loss"]:
            y=x.copy()
            def calc(z):
                try:
                    v,g=obj.evaluate(y+obj.pre(z),params)
                    return v,obj.pre(g,True)
                except ValueError:
                    return 1.e9+z@z,2*z
            rng=np.random.default_rng(266+order)
            z=np.zeros_like(y);w=.004*rng.normal(size=len(z))/np.sqrt(len(z))
            val,grad=calc(w)
            errors=[]
            for a in [grad/np.linalg.norm(grad),rng.normal(size=len(z))/np.sqrt(len(z))]:
                seq=[]
                for h in [1.e-4,1.e-5,1.e-6]:
                    fd=(calc(w+h*a)[0]-calc(w-h*a)[0])/(2*h)
                    seq.append(float(abs(fd-grad@a)/max(1.e-8,abs(grad@a))))
                errors.append(seq)
            log("DERIV",errors=errors)
            assert max(min(t) for t in errors)<.0003
            fit=minimize(calc,z,jac=True,method="L-BFGS-B",
                options=dict(gtol=1.e-11,maxiter=steps,maxcor=44,maxls=40,ftol=2.e-15))
            x=y+obj.pre(fit.x)
            log("FIELD",steps=fit.nit,loss=fit.fun,why=str(fit.message),checked=obj.evaluate(x,[],True),
                seconds=time.monotonic()-begin)
        test=Shell(cfg,stage,23)
        p=out/f"moment-{order}.npz"
        y,b,c=test.unpack(x)
        np.savez_compressed(p,x=x,y=y,b=b,c=c)
        log("MOMENT",stage=order,n=len(x),checked=test.evaluate(x,[],True),
            seconds=time.monotonic()-begin,sha=hashlib.sha256(p.read_bytes()).hexdigest())

if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    run(cfg,out)
