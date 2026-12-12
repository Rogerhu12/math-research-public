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

import ctypes,subprocess,tempfile
def build():
    with tempfile.TemporaryDirectory() as folder:
        target=str(Path(folder)/"transport.so")
        source=r"""
#include <array>
#include <cmath>
#include <vector>
#include <algorithm>
using V=std::array<double,6>;
static inline V push(const V &z,double f,const V &y){
    V t;
    for(int i=0;i<6;i++)t[i]=z[i]+f*y[i];
    return t;
}
static inline V f(const V &x,const double *s){
    double h=s[0],l=s[1];
    return {-h*x[2],-l*x[2],h*x[0]+l*x[1]+s[2],
            -h*x[5]-x[2],-l*x[5],h*x[3]+l*x[4]+x[0]};
}
static inline V back(const V &x,const double *s,const V &b,double *g){
    const double h=s[0],l=s[1];
    g[0]+=x[0]*b[2]-x[2]*b[0]+x[3]*b[5]-x[5]*b[3];
    g[1]+=x[1]*b[2]-x[2]*b[1]+x[4]*b[5]-x[5]*b[4];
    g[2]+=b[2];
    return {h*b[2]+b[5],l*b[2],-h*b[0]-l*b[1]-b[3],h*b[5],l*b[5],-h*b[3]-l*b[4]};
}
struct Step{
    V a,b,c,d;
    inline V apply(V z,const double *s,int stride,double dt){
        a=z;
        V k=f(a,s);
        b=push(z,.5*dt,k);
        V l=f(b,s+stride);
        c=push(z,.5*dt,l);
        V m=f(c,s+stride);
        d=push(z,dt,m);
        V n=f(d,s+2*stride);
        for(int i=0;i<6;i++)z[i]+=dt/6.*(k[i]+n[i]+2*(l[i]+m[i]));
        return z;
    }
    inline V reverse(V z,const double *s,int stride,double dt,double *g)const{
        V r=z;
        V j=back(d,s+2*stride,push({},dt/6.,z),g+2*stride);
        r=push(r,1.,j);
        j=back(c,s+stride,push(push({},dt/3.,z),dt,j),g+stride);
        r=push(r,1.,j);
        j=back(b,s+stride,push(push({},dt/3.,z),.5*dt,j),g+stride);
        r=push(r,1.,j);
        j=back(a,s,push(push({},dt/6.,z),.5*dt,j),g);
        return push(r,1.,j);
    }
};
extern "C" double trajectory(int n,int count,double H,const double *inp,double *grad,
                             double *report,double end,double interior){
    // n steps on each side, four values h,l,P,a at each half-step.
    double loss=0.;
    std::vector<Step> step(2*n);
    std::vector<V> states(2*n);
    for(int t=0;t<count;t++){
        auto get=[&](int i,int j){return i?4*n-2*j:2*j;};
        for(int i=0;i<2;i++){
            V z{};
            for(int j=0;j<n;j++){
                int k=i*n+j;
                z=step[k].apply(z,inp+4*get(i,j),i?-4:4,(i?-1.:1.)*H/(2*n));
                states[k]=z;
            }
        }
        V diff=push(states[n-1],-1.,states[2*n-1]);
        for(int j=0;j<6;j++){
            loss+=.5*end*diff[j]*diff[j];
            report[j]=diff[j];
        }
        double maxerr=0.,maxnormal=0.;
        for(int i=0;i<2;i++){
            V adj=push({},i?-end:end,diff);
            for(int j=n-1;j>=0;j--){
                int k=i*n+j,ix=4*get(i,j+1);
                double a=inp[ix+3];
                const V &z=states[k];
                const double x=z[3]/a,y=z[4]/a,w=z[5]/a;
                const double A=x*x+y*y+w*w+2*x;
                double mu=interior/(2*n);
                loss+=.5*mu*(A*A+2*y*y);
                const double da=mu*A;
                const double dx=2*(x+1.)*da,dy=2*y*(da+mu),dw=2*w*da;
                adj[3]+=dx/a;adj[4]+=dy/a;adj[5]+=dw/a;
                grad[ix+3]-=(x*dx+y*dy+w*dw)/a;
                maxerr=std::max(maxerr,.5*(std::abs(A)+std::sqrt(A*A+4*y*y)));
                maxnormal=std::max(maxnormal,std::abs(w));
                adj=step[k].reverse(adj,inp+4*get(i,j),i?-4:4,(i?-1.:1.)*H/(2*n),grad+4*get(i,j));
            }
        }
        report[6]=maxerr;report[7]=maxnormal;
        inp+=4*(4*n+1);grad+=4*(4*n+1);report+=8;
    }
    return loss;
}
"""
        subprocess.run(["g++","-O3","-fPIC","-std=c++17","-shared","-o",target,"-x","c++","-"],
            input=source.encode(),check=True)
        lib=ctypes.CDLL(target)
        ptr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        f=lib.trajectory
        f.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_double,ptr,ptr,ptr,ctypes.c_double,ctypes.c_double]
        f.restype=ctypes.c_double
        return f
transfer=build()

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
    def carry(self,h,L,P,a,end,interior,audit):
        q=self.sample
        nt,nr,m=h.shape
        A=q@a
        def space(D):return (q@D).transpose(0,2,1)
        field=np.stack([space(h),space(L),space(P),np.broadcast_to(A.T,(nt,m,len(q)))],axis=-1)
        field=np.ascontiguousarray(field)
        g=np.zeros_like(field)
        out=np.zeros((nt,m,8))
        count=nt*m
        value=transfer(self.nsteps,count,self.H,field,g,out,end/count,interior/count)
        if audit:
            def peak(r):
                i,j=np.unravel_index(r.argmax(),r.shape)
                return [float(r[i,j]),float(self.t[i]),float(self.phi[j])]
            return dict(spin=peak(np.linalg.norm(out[:,:,:3],axis=2)),
                        shift=peak(np.linalg.norm(out[:,:,3:6],axis=2)),
                        metric=peak(out[:,:,6]),normal=peak(out[:,:,7]))
        def pull(j):return q.T@np.ascontiguousarray(g[:,:,:,j].transpose(0,2,1))
        return value,pull(0),pull(1),pull(2),q.T@g[:,:,:,3].sum(axis=0).T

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
            return dict(carry=self.carry(h,L,E*a,a,1.,1.,True),E=key(absE),P=key(a*absE),rms=float(np.sqrt(np.mean(self.w@(E*E))/self.H)),
                focus=key(R*(np.abs(mid)+rad)),mass=float(np.max(I[:,-1])),
                mean_abs=float(np.mean(I[:,-1])),a=float(np.min(a/self.base[0,:,None])),
                pole=float(np.max(Lt+np.abs(bt))),turn=float(np.max(np.abs(self.q-rim@self.extract))),
                tail=float(np.max(np.abs(drim))),minimum=float(self.C*np.min(rim)),gap=float(gap),
                min_k=float(K.min()),max_l=float(L.max()),area=float(4*np.pi*self.C*(self.w@a@self.extract[:,0])))

        price,exc,mix,damp,edge,gs,end,interior=pars
        measure=self.w[None,:,None]/(self.H*len(T)*len(self.phi))
        weight=mix+(1.-mix)*a*a
        value=0.
        def charge(y,w,r=0.):
            nonlocal value
            value+=np.sum(y*y*w*(.5+.25*r*y*y))
            return w*y*(1.+r*y*y)
        value,fh,fl,fp,fa=self.carry(h,L,E*a,a,end,interior,False)
        g=charge(E,gs*measure*weight,exc)+fp*a
        up=charge(np.maximum(R*(mid+rad)-.966,0.),measure*price)
        dn=charge(np.maximum(R*(-mid+rad)-.966,0.),measure*price)
        u0=.5*R*(up-dn);u1=R*(up+dn)/rad
        gk=L*g+u0+.5*u1*dif
        gl=K*g+u0-.5*u1*dif+fl
        gh=D*(-2*g+u1)+fh
        ga=fa+np.sum(fp*E+gs*measure*(1.-mix)*a*E*E*(1.+.5*exc*E*E)-g*a2/(a*a)-gk*K/a,axis=0)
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
