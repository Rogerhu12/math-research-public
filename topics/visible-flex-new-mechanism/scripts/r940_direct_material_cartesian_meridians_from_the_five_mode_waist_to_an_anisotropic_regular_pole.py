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

def matrix(u,w,H,n):
    P=lg.legvander(2*u-1,len(u)-1)
    V=lg.legvander(np.linspace(-1.,1.,4*n+1),len(u)-1)
    return V@((P.T*(w/H))*np.arange(1,2*len(u),2)[:,None])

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
        r=3*d+2*e+23+extra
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

        self.nsteps=cfg["steps"]*(2 if extra else 1)
        self.sample=matrix(u,w,self.H,self.nsteps)
        self.audit=extra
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
            y[:len(data["y"]),:data["y"].shape[1]]=data["y"]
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
        return closed(self,h,L,a,rim)

def closed(obj,h,L,a,rim):
    # Physical meridians. Use radial RK4, analytic radial derivatives,
    # and the full periodic angular differentiation of the joined position.
    n=obj.nsteps
    r=obj.H*np.linspace(0.,1.,2*n+1)[:,None]
    step=obj.H/(2*n)
    C=obj.C;R=obj.cfg["R"];H=obj.H
    phi=obj.phi
    degree=4*(len(phi)-1)
    frequency=np.fft.rfftfreq(degree,d=C*2*np.pi/degree)*2*np.pi
    def reflect(V):
        x=V[...,:-1,:][...,::-1,:]*np.array([-1.,1.,1.])
        W=np.concatenate([V,x],axis=-2)
        return np.concatenate([W,W[...,1:-1,:]*np.array([-1.,-1.,1.])],axis=-2)
    def angular(V,order):
        y=reflect(V)
        assert y.shape[-2]==degree
        u=np.fft.rfft(y,axis=-2)
        d=(1.j*frequency)**order
        return np.fft.irfft(u*d[:,None],axis=-2)[...,:len(phi),:]
    def up(V):
        return obj.sample@V
    ref=up(a)[::2]
    def start(w):
        k=np.arange(1,len(w))
        theta=phi+(C*w[1:]/(2*k))@np.sin(np.outer(k*2,phi))
        sn=np.sin(theta);cs=np.cos(theta);z=np.zeros_like(sn)
        T=np.stack([-sn,cs,z],axis=-1)
        Q=np.stack([z,z,z+1.],axis=-1)
        B=np.stack([cs,sn,z],axis=-1)
        # Primitive on one quadrant with exact mirror integration constants.
        gx,gw=roots_legendre(224)
        grid=phi[:,None]*(gx[None,:]+1.)/2
        ang=grid+((C*w[1:]/(2*k))@np.sin(np.outer(k*2,grid.ravel()))).reshape(grid.shape)
        X=-.5*C*phi*(np.sin(ang)@gw)
        Y=.5*C*phi*(np.cos(ang)@gw)
        F=np.stack([X-X[-1],Y,z],axis=-1)
        return np.stack([T,Q,B,F])
    def cap():
        z=np.zeros(len(phi))
        return np.array([[-np.sin(phi),np.cos(phi),z],[-np.cos(phi),-np.sin(phi),z],
            [z,z,z+1],[z,z,z]]).transpose(0,2,1)
    def rhs(X,k):
        T,Q,B,F=X
        return np.stack([-hs[k]*B,-ls[k]*B,hs[k]*T+ls[k]*Q,Q])
    def solve(X,dr):
        rows=[X]
        for i in range(2*n):
            j=2*i if dr>0 else 4*n-2*i
            dt=dr*step
            A=rhs(X,j)
            B=rhs(X+dt*.5*A,j+dr)
            D=rhs(X+dt*.5*B,j+dr)
            F=rhs(X+dt*D,j+2*dr)
            X=X+dt*(A+2.*(B+D)+F)/6.
            rows.append(X)
        mat=np.stack(rows[::dr])
        return mat[:,3],mat[:,1],-ls[::2]*mat[:,2]
    def dot(u,v):return np.sum(u*v,axis=-1)
    def eig(a,b,c,x,y,z):
        J=a*c-b*b
        v=(c*x-2*b*y+a*z)/(2*J)
        d=np.hypot(v-x/a,(y-b*x/a)/np.sqrt(J))
        return v+d,v-d
    def lam(width):
        low=.5-.5*width
        v=np.maximum(0.,np.minimum(1.,(r/H-low)/width))
        p=v**3*(10.-15.*v+6.*v*v)
        d=30.*v*v*(1.-v)**2/(H*width)
        f=60.*v*(1.-v)*(1.-2.*v)/(H*width)**2
        return p[...,None],d[...,None],f[...,None]
    out={str(w):{} for w in obj.cfg["widths"]}
    details=[]
    for i,t in enumerate(obj.t):
        hs=up(h[i])[...,None];ls=up(L[i])[...,None]
        S=start(rim[i]@obj.tail)
        U=solve(S,1)
        V=solve(cap(),-1)
        height=float(np.mean(U[0][n,:,2]-V[0][n,:,2]))
        V[0][:,:,2]+=height
        details.append([float(t),height,float(S[-1,0,0]-S[-1,-1,1])])
        for key,checks in out.items():
            width=float(key)
            p,d,f=lam(width)
            Y=(1.-p)*U[0]+p*V[0]
            B=(1.-p)*U[1]+p*V[1]+d*(V[0]-U[0])
            D=(1.-p)*U[2]+p*V[2]+2.*d*(V[1]-U[1])+f*(V[0]-U[0])
            X=angular(Y,1)[:-1];M=angular(Y,2)[:-1];J=angular(B,1)[:-1]
            Y=Y[:-1];B=B[:-1];D=D[:-1]
            a=dot(X,X);b=dot(X,B);c=dot(B,B)
            det=a*c-b*b
            normal=np.cross(X,B)/np.sqrt(det)[...,None]
            F=-R*dot(normal,M);G=-R*dot(normal,J);E=-R*dot(normal,D)
            hi,lo=eig(a,b,c,F,G,E)
            rel=ref[:-1]
            s=a/rel**2;u=b/rel
            mid=(s+c)/2;dev=np.hypot((s-c)/2,u)
            values=dict(metric=np.abs(mid-1)+dev,angular=abs(s-1.),cross=abs(u),radial=abs(c-1.),
                focus=np.maximum(hi,-lo),up=-B[:,:,2]/rel,
                cyl=(R*dot(normal[:,:,:2],normal[:,:,:2])-dot(normal[:,:,:2],Y[:,:,:2]))/rel**2,
                norm=np.sqrt(dot(Y,Y)))
            if not i:values['initial']=values['norm']
            for name,mat in values.items():
                if not np.isfinite(mat).all():raise ValueError("nonregular")
                j,k=np.unravel_index(mat.argmax(),mat.shape)
                if name not in checks or mat[j,k]>checks[name][0]:
                    checks[name]=[float(mat[j,k]),float(t),float(r[j,0]),float(phi[k])]
    return dict(steps=2*n,quadrant=len(phi)-1,count=len(obj.t),fields=out,
                initial=details[0],heights=[min(v[1] for v in details),max(v[1] for v in details)])

def run(cfg,out):
    stage=cfg['stages'][-1]
    for i,case in enumerate(cfg['grids']):
        obj=Shell(dict(cfg,steps=case['half'],audit=case['time']),stage,case['extra'])
        x=obj.init(None,None)
        trial=obj.evaluate(x,[],True)
        dst=out/f"physical-{i}.json"
        dst.write_text(json.dumps(trial))
        log("PHYSICAL",sha=hashlib.sha256(dst.read_bytes()).hexdigest(),**trial)
if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    run(cfg,out)
