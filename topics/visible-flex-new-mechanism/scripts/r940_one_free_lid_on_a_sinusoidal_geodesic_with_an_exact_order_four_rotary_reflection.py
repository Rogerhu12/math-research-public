"""Single regular polar disk on an analytic spatial geodesic. The other disk is its rotated reflection."""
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
class Rim(parent.Rim):
    def __init__(self,cfg):
        self.cfg=cfg
        n=self.n=cfg["nodes"];self.C=1.;self.q=0.
        b=cfg["b"];a=np.sqrt(1.-b*b)
        u=np.arange(n+1)*(2*np.pi/n)
        s=np.sin(2*u);t=np.cos(2*u);h=np.sqrt(1.-(b*s)**2)
        def fields(c):
            q=np.sqrt(b*b+2*a*c-(c*t)**2)
            A=a-c*t*t
            return A,q,2*b*A/(h*h*q)
        low,high=.01,.71
        for _ in range(54):
            c=.5*(low+high)
            if np.mean(fields(c)[2][:-1])>1:low=c
            else:high=c
        A,q,w=fields(c)
        p=cumulative_simpson(w,x=u,initial=0)
        T=np.column_stack((-h*np.sin(p),h*np.cos(p),b*s))
        X=cumulative_simpson(T,x=u,axis=0,initial=0)
        X[:,0]-=X[n//4,0];X[:,2]-=b*.5
        N=np.column_stack(((A*np.cos(p)-q*t*b*s*np.sin(p))/h,
                           (A*np.sin(p)+q*t*b*s*np.cos(p))/h,-q*t))
        V=np.cross(N,T)
        k=2*b/q;m=4*c*s/q;K=cfg["start_K"]
        l=(K+m*m)/k
        g=2*W*c*c*s*t/q**2
        gx=(4*W*W*c*c*(t*t-s*s)/q**2-2*g*g)
        kx=-k*g;mx=8*W*c*t/q-m*g
        mxx=-4*W*W*m-16*W*c*t*g/q+m*(g*g-gx)
        lx=2*m*mx/k+l*g
        lxx=2*(mx*mx+m*mxx)/k+4*m*mx*g/k+l*(g*g+gx)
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
        log("GEODESIC",c=c,turn=float(p[-1]),endpoint=norm(X[-1:]-X[:1]).tolist(),start=X[0].tolist(),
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
        f=[];J=[]
        for h in (R,-R):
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
                f.append((R-(L*L).sum(axis=1)/(4*R))*weight)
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
        if not f:return None
        if jac:return np.concatenate(f),sp.vstack(J,format="csr")
        return np.concatenate(f)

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
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    rim=Rim(cfg)
    n=rim.n
    x=None;report=[]
    for k,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        obj=Domain(rim,cfg,y,ix)
        if x is None:x=np.r_[cfg['pole'],np.zeros(obj.obj.total-3)]
        log("CROWN_INIT",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        del obj
        f=dest/f'geodesic-lid-{k}.npz'
        np.savez_compressed(f,x=x,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        log("CROWN_SAVE",stage=k,sha=sha)
        test=check(rim,cfg,x);test.update(across(rim,cfg,x))
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'geodesic.json').write_text(json.dumps(report,indent=2))
        log("CROWN_HOLDOUT",**row)
if __name__=='__main__':main()
