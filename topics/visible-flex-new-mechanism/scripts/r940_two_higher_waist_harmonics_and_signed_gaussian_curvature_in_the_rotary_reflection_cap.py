"""Variable higher harmonics of both height derivatives and the full opposing support cells."""
from scipy.sparse.linalg import splu
import numpy as np
from scipy import sparse as sp
from scipy.integrate import cumulative_simpson
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
from pathlib import Path
import sys,json,hashlib
from r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring import Grid,solve,hits,check,log,norm,parent
from r940_jointly_move_both_poles_and_all_physical_caps_of_the_space_waist_using_cross_diameter_supports import Supports,directions
W=np.pi/4

def mul(x,Y):return x[:,None]*Y
def flip(Y):return Y[:,[1,0,2]]*[1,1,-1]
class Jet:
    __array_priority__=10000
    def __init__(self,x,u=0.,v=0.):self.x=x;self.u=u;self.v=v
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(self.x+b.x,self.u+b.u,self.v+b.v)
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,-self.u,-self.v)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(self.x*b.x,self.x*b.u+self.u*b.x,self.v*b.x+2*self.u*b.u+self.x*b.v)
    __rmul__=__mul__
    def __pow__(self,p):
        return Jet(self.x**p,p*self.x**(p-1)*self.u,
             p*self.x**(p-1)*self.v+p*(p-1)*self.x**(p-2)*self.u**2)
    def __truediv__(self,b):return self*(b**(-1.))
    def __rtruediv__(self,b):return self**(-1.)*b


class Rim(parent.Rim):
    def __init__(self,cfg):
        self.cfg=cfg
        n=self.n=cfg["nodes"];self.C=1.;self.q=0.
        r,d,e,K=map(float,cfg["shape"])
        b=cfg["b"]-r/3;a=float(np.sqrt(1-b*b))
        u=np.arange(n+1)*(2*np.pi/n)
        s=np.sin(2*u);t=np.cos(2*u)
        v=t*t;B=s*(b+r*v);h=np.sqrt(1.-B*B)
        def fields(c):
            P=c+v*(d+e*v)
            M=b*b-2*b*r+(2*b*r-r*r)*v+r*r*v*v+(2*a-v*P)*P
            q=np.sqrt(np.maximum(1.e-15,M))
            A=a-v*P
            return A,q,2*(b+r*(3*v-2))*A/(h*h*q),M
        low,high=-.15,.96
        for _ in range(50):
            c=.5*(low+high)
            if np.mean(fields(c)[2][:-1])>1:low=c
            else:high=c
        A,q,w,M=fields(c)
        if min(M)<.14 or A.min()<.018 or abs(w[:-1].mean()-1)>2.e-12:raise ValueError("no admissible turn")
        p=cumulative_simpson(w,x=u,initial=0)
        T=np.column_stack((-h*np.sin(p),h*np.cos(p),B))
        X=cumulative_simpson(T,x=u,axis=0,initial=0)
        X[:,0]-=X[n//4,0];X[:,2]=-t*(b+r*v/3)*.5
        N=np.column_stack(((A*np.cos(p)-q*t*B*np.sin(p))/h,
                           (A*np.sin(p)+q*t*B*np.cos(p))/h,-q*t))
        V=np.cross(N,T)
        S=Jet(s,2*W*t,-4*W*W*s);C=Jet(t,-2*W*s,-4*W*W*t)
        Z=C*C;P=c+Z*(d+e*Z)
        Q=(b*b-2*b*r+(2*b*r-r*r)*Z+r*r*Z*Z+(2*a-Z*P)*P)**.5
        D=2*(b+r*(3*Z-2))/Q
        G=4*S*(c+2*d*Z+3*e*Z*Z)/Q
        L=(K+G*G)/D
        k,kx=D.x,D.u;m,mx=G.x,G.u;l,lx,lxx=L.x,L.u,L.v
        if min(k)<.19 or min(X[0,0],X[n//4,1])<.62:raise ValueError("invalid axis")
        Nx=mul(W*k,T)+mul(W*m,V)
        Nxx=mul(W*kx,T)+mul(W*mx,V)-mul(W**2*(k*k+m*m),N)
        self.Z=np.stack([[X,V,-mul(l,N)],
                 [W*T,-mul(W*m,N),-mul(lx,N)-mul(l,Nx)],
                 [-mul(W**2*k,N),-mul(W*mx,N)-mul(W*m,Nx),-mul(lxx,N)-2*mul(lx,Nx)-mul(l,Nxx)]])
        self.X=X[:n//4+1];self.N=N[:n//4+1]
        self.k=(np.fft.rfftfreq(n)*n*W)[:,None]
        self.f=f=np.fft.rfft(self.Z[0,:,:-1],axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]
        assert np.max(abs(self.tail(np.arange(0,n//4+1,4))))<1.e-4
        if cfg.get("detail",False):log("GEODESIC",c=c,turn=float(p[-1]),endpoint=norm(X[-1:]-X[:1]).tolist(),start=X[0].tolist(),
            seam=np.max(abs(self.tail(np.arange(0,n//4+1,4))),axis=(2,3)).tolist(),
            focal=float(.5*cfg['R']*np.max(abs(k+l)+np.hypot(k-l,2*m))))
    def physical(self,ix):return self.Z[:,:,ix].copy()

class Contact:
    def __init__(self,rim,cfg,y,ix):
        self.rim=rim
        self.grid=Grid(rim,cfg,y,ix,True)
        self.cfg=cfg
    def value(self,x,jac,sites):
        o=self.grid
        cfg=self.cfg
        X,E,F=o.jets(x)[0][:3]
        V=np.cross(E,F);n2=(V*V).sum(axis=1)
        N=V/np.sqrt(n2[:,None])
        if jac:
            dx=np.cross(F,V)/n2[:,None];dy=np.cross(V,E)/n2[:,None]
        R=cfg["R"]
        weight=cfg["contact"]*np.sqrt(sites/len(X))
        f=np.zeros(2*len(X));J=[];which_rows=[]
        for sign,h in enumerate((R,-R)):
            P=X+h*N;Q=X-h*N
            tree=cKDTree(Q)
            choices=[]
            for s in [[1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]]:
                for rotor in [False,True]:
                    Z=flip(P*s) if rotor else P*s
                    d,i=tree.query(Z)
                    choices.append((d,i,s,rotor))
            which=np.argmin([a[0] for a in choices],axis=0)
            index=np.arange(len(P))
            for p,(d,i,s,rotor) in enumerate(choices):
                mask=(which==p)&(d<2*R-1.e-10)
                if not mask.any():continue
                I=index[mask];B=i[mask]
                L=P[I]-(flip(Q[B]) if rotor else Q[B])*s
                frame=I+sign*len(X);f[frame]=(R-(L*L).sum(axis=1)/(4*R))*weight
                which_rows.append(frame)
                if not jac:continue
                def at(I,g,r):
                    # Allow repeated indices at the other foot.
                    a=-r*(g*dx[I]).sum(axis=1);b=-r*(g*dy[I]).sum(axis=1)
                    coeff=(g,mul(a,N[I]),mul(b,N[I]))
                    C=sum(np.einsum('ni,nip->np',u,o.P[j,I]) for j,u in enumerate(coeff))
                    rows=[sp.csr_matrix(C),sp.csr_matrix((len(I),o.nu-3))]
                    for ell in range(3):
                        rows.append(sum(o.ops[ell][j][I].multiply(u[:,ell,None]) for j,u in enumerate(coeff)))
                    return sp.hstack(rows,format="csr")
                A=at(I,L,h)-at(B,flip(L*s) if rotor else L*s,-h)
                J.append(A*(-weight/(2*R)))
        if not jac:return f
        if not J:return f,sp.csr_matrix((len(f),len(x)))
        rows=np.concatenate(which_rows)
        S=sp.csr_matrix((np.ones(len(rows)),(rows,np.arange(len(rows)))),shape=(len(f),len(rows)))
        return f,S@sp.vstack(J,format="csr")

class Domain:
    def __init__(self,rim,cfg,y,ix):
        self.obj=Grid(rim,cfg,y,ix,True)
        self.support=Supports(rim,cfg,np.unique(np.r_[.0025,y[::2],.996]),np.unique(np.r_[ix[::2],rim.n//4]))
        self.n=self.obj.n
        self.touch=Contact(rim,cfg,np.unique(np.r_[.00011,y[::2],.998]),np.unique(np.r_[ix[::2],rim.n//4]))
        D=directions()
        d=np.vstack([D,D*[1,1,-1]])
        self.u=np.vstack([d,flip(d)]);self.cfg=cfg
    def evaluate(self,x,jac=False,info=False):
        raw=self.obj.evaluate(x,jac,info)
        if info:return raw
        contact=self.touch.value(x,jac,self.n)
        if contact is not None:
            if jac:raw=(np.r_[raw[0],contact[0]],sp.vstack([raw[1],contact[1]],format="csr"))
            else:raw=np.r_[raw,contact]
        h,G=self.support.trace(x,self.u,jac)
        a,b=np.split(h,2);m=len(a)//2
        w=np.maximum(a,b)
        z=(w[:m]+w[m:]-self.cfg["cap_diam"])/.004
        rate=self.cfg["span_price"]*np.sqrt(self.n/m)
        r=.004*rate*np.logaddexp(z,0.)
        if not jac:return np.r_[raw,r]
        i=np.arange(2*m)+2*m*(a<b)
        A=G[i[:m]]+G[i[m:]]
        return np.r_[raw[0],r],sp.vstack([raw[1],A.multiply((rate*np.exp(-np.logaddexp(-z,0.)))[:,None])],format="csr")

def across(rim,cfg,x):
    y=np.unique(np.r_[np.linspace(.00021,.9999,65),.00001,.002,.006,.015,.023,.041])
    g=Grid(rim,cfg,y,np.linspace(0,rim.n//4,75).astype(int),False)
    X,N=g.evaluate(x,points=True)
    X=np.vstack([X,rim.X[::7],[[0.,0.,x[0]]]])
    N=np.vstack([N,rim.N[::7],[[0.,0.,1.]]])
    diameter=0.;ratio=0.;witness=[]
    for z in ([1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]):
        Y=flip(X)*z
        for i in range(0,len(X),256):
            T=X[i:i+256];U=N[i:i+256]
            d=cdist(T,Y,'sqeuclidean')
            diameter=max(float(np.sqrt(np.max(d))),diameter)
            
            Q=2*cfg["R"]*abs(U@Y.T-np.sum(T*U,axis=1)[:,None])/np.maximum(d,1.e-18)
            Q[d<1.e-13]=0
            a,b=np.unravel_index(int(np.argmax(Q)),Q.shape)
            if Q[a,b]>ratio:
                ratio=float(Q[a,b]);witness=[T[a].tolist(),Y[b].tolist()]
    return dict(cross_diameter=diameter,cross_ratio=ratio,feet=witness)

def joint(cfg,z,verbose=False):
    if any(abs(z)>np.array(cfg['bounds'])):raise ValueError("shape")
    c=dict(cfg,shape=z.tolist(),start_K=float(z[-1]),detail=verbose)
    rim=Rim(c);n=rim.n
    y=hits(np.array(cfg['knots']),cfg['off'])
    y=np.unique(np.r_[y,cfg['ys']])
    ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
             np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
    return Domain(rim,c,y,ix)

def residual(cfg,z,x):return joint(cfg,z).evaluate(x)

def full_step(cfg,x,z,mu):
    v=joint(cfg,z)
    f,J=v.evaluate(x,True)
    n=v.n;del v
    cost=f@f
    trial=[]
    for i,rate in enumerate(cfg["rates"]):
        e=np.eye(len(z))[i]*rate
        u=2.e-5
        p=residual(cfg,z+u*e,x)
        m=residual(cfg,z-u*e,x)
        trial.append((p-m)/(2*u))
    T=np.stack(trial,axis=1)
    H=(J.T@J).tocsc();g=J.T@f
    B=J.T@T;M=T.T@T;h=T.T@f
    del J,T,trial
    rates=np.array(cfg["rates"])
    diag=np.maximum(H.diagonal(),n*1.e-4)
    floor=np.maximum(M.diagonal(),n*.0005)
    for i in range(6):
        S=splu(H+sp.diags(diag*mu,format="csc"),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        Y=S.solve(np.column_stack([g,B]))
        del S
        b=Y[:,0];C=Y[:,1:]
        a=np.linalg.solve(M+mu*np.diag(floor)-B.T@C,B.T@b-h)
        d=-b-C@a;w=rates*a
        pred=float(-(g@d+h@a)+mu*(diag@(d*d)+floor@(a*a)))
        for j in range(7):
            alpha=2.**(-j)
            p=x+alpha*d;q=z+alpha*w
            try:
                r=residual(cfg,q,p)
                score=r@r
            except (ValueError,AssertionError,FloatingPointError):continue
            if score<cost:
                gain=(cost-score)/max(1.e-20,pred)
                log("WAIST_STEP",old=float(cost),new=float(score),mu=mu,ratio=float(gain),alpha=alpha,
                    shape=q.tolist(),direction=w.tolist(),eigen=float(np.linalg.eigvalsh(M+mu*np.diag(floor)-B.T@C).min()))
                return p,q,max(1.e-7,mu*(.55 if gain>.67 else 1.2 if gain>.21 else 4))
        mu*=6
    log("WAIST_STEP",retained=True,shape=z.tolist())
    return x,z,mu


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False);x=v['x'].copy()
    assert int(v['angles'])==cfg['na'] and np.array_equal(v['knots'],cfg['knots'])
    z=v['z'].copy() if 'z' in v else np.array([0.,0.,0.,cfg['start_K']])
    report=[]
    for k,level in enumerate(cfg['schedule']):
        cfg.update(level)
        mu=cfg["mu"]
        for j in range(cfg['waves']):
            x,z,mu=full_step(cfg,x,z,mu)
        obj=joint(cfg,z,True)
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        rim=obj.obj.rim;del obj
        f=dest/f'rich-geodesic-{k}.npz'
        np.savez_compressed(f,x=x,z=z,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        test=check(rim,rim.cfg,x);test.update(across(rim,rim.cfg,x))
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,shape=z.tolist(),train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'physical.json').write_text(json.dumps(report,indent=2))
        log("GEODESIC_LIDS",**row)
if __name__=='__main__':main()
