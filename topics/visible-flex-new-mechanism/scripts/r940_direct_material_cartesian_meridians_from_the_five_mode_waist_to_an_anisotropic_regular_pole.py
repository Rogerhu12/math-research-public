
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def spline(cfg,name,left,right):
    x=cfg[name]
    return BSpline(np.r_[[0.]*5,x,[1.]*5],np.eye(len(x)+4)[:,left:-right],5)
def C0(cfg):return cfg["perimeter_scale"]

def dot(X,Y):
    return np.sum(X*Y,axis=0)
def cross(X,Y):
    return np.cross(X,Y,axis=0)
def gram(Y):
    F,V,W=Y[:3]
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])
def pencil(X,P):
    a,b,c=X
    p,q,r=P
    D=a*c-b*b
    e=p/a;f=(q-e*b)/np.sqrt(D)
    m=(r*a-2*q*b+p*c)/(2*D)
    gap=np.sqrt((m-e)**2+f*f+1.e-28)
    return e,np.sqrt(2.)*f,2*m-e,m+gap,m-gap

# The material coordinates and the physical maps are carried over.
# The shared waist Gauss curvature is now a trigonometric polynomial.
# The pole determinant is also a joint variable.  The first half consists
# of independent physical positions coupled by an actual reference map.
class Nodes:
    def __init__(self,cfg,st,M):
        self.cfg=cfg;self.st=st;self.M=M
        self.nk=cfg["seam_order"]+1
        self.ns=2*self.nk
        self.nh=self.ns+19
        self.L=L=cfg["length"];self.C=C=cfg["perimeter_scale"]
        a=np.array(cfg["knots"]);self.nseg=len(a)-1
        self.p=len(a)-2
        t=np.r_[[0.]*5,a,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.nv=len(st["off"])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),st["off"])).ravel()
        self.radial=1.-v[:,None]
        self.phi=phi=np.r_[0.,(np.arange(st["az"])+st["shift"])/st["az"],.5]*np.pi
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.basis=[];self.seam=[];self.tail=[]
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.freq=np.r_[4*np.arange(self.nk),4*np.arange(self.nk-1)+2]
        phase=np.r_[np.zeros(self.nk),np.ones(self.nk-1)]*np.pi/2
        self.kwaves=np.stack([np.cos(np.outer(self.freq,phi)+j*np.pi/2-phase[:,None])*self.freq[:,None]**j for j in range(3)])
        def modes(x,j):
            f=2*np.arange(1,9)
            A=np.outer(np.r_[f,f],x)-np.r_[np.zeros(8),np.ones(8)][:,None]*np.pi/2
            return (np.r_[f,f].astype(float)**j)[:,None]*np.cos(A+j*np.pi/2)
        self.turn=modes(np.linspace(0.,np.pi,901),0)
        # Preserve the full nonaxisymmetric turn and curvature at every
        # longitude. Apply a common positive reconstruction to four
        # linear waist tests in the variable 2*phi.
        n=cfg["rim_N"]
        deg=max(8,int(self.freq.max()//2))
        m=2*n-1-deg
        h=np.pi/(m+2)
        def rho(j):return ((m+1-j)*np.cos(j*h)+np.sin((j+1)*h)/np.sin(h))/(m+2)
        phi0=np.pi*np.arange(2*n)/(2*n)
        F=np.tile(np.arange(1,9),2)
        self.rim_turn=modes(phi0,0)/rho(F)[:,None]
        self.rim_K=np.cos(np.outer(self.freq,phi0)-phase[:,None])/rho(self.freq/2)[:,None]
        self.Modes=[modes(phi,j) for j in range(-1,3)]
        # Central symmetry determines the entire primitive from the
        # integral of its tangent over each following half turn.
        q,w=np.polynomial.legendre.leggauss(st.get("order",48))
        self.q=phi[:,None]+np.concatenate([np.pi*(2*i+1+q)/6 for i in range(3)])
        self.qw=np.tile(w,3)*np.pi/6
        self.Q=modes(self.q.ravel(),-1)
        for i,j in self.pairs:
            scale=L**(-i)*(C*(1.-v))**(-j)
            bs=B(v,i)
            self.basis.append(scale[:,None]*bs[:,3:-3])
            self.seam.append(np.stack([e.deriv(i)(v),L*f.deriv(i)(v),
                -L*L*bs[:,2]*a[1]*a[2]/20])*scale)
            c0=(-1)**i*e.deriv(i)(1.-v)*scale
            c1=(-1)**i*L*f.deriv(i)(1.-v)*scale
            c2=-L*L*bs[:,-3]*(1.-a[-2])*(1.-a[-3])*scale/20.
            poles=np.zeros((5,3,len(v),len(phi)))
            poles[0,0]=c1[:,None]*np.cos(phi+j*np.pi/2)
            poles[0,1]=c1[:,None]*np.sin(phi+j*np.pi/2)
            poles[1,2]=c0[:,None]*int(j==0)
            poles[2,2]=c2[:,None]*int(j==0)
            poles[3,2]=c2[:,None]*(2**j)*np.cos(2*phi+j*np.pi/2)
            poles[4,2]=c2[:,None]*(2**j)*np.sin(2*phi+j*np.pi/2)
            self.tail.append(poles)
    def seamjet(self,z):
        S=z[:self.ns];w=z[self.ns:self.ns+16];H,b,c=z[-3:]
        C=self.C
        a,g,gp,gpp=[w@m for m in self.Modes]
        a=self.phi+a;g=1.+g
        rho=C/g;rp=-rho*gp/g;rpp=rho*(2*(gp/g)**2-gpp/g)
        n=np.stack([np.cos(a),np.sin(a)]);t=np.stack([-n[1],n[0]])
        theta=self.q+(w@self.Q).reshape(self.q.shape)
        curve=C*.5*np.stack([np.sin(theta)@self.qw,-np.cos(theta)@self.qw])
        gap=np.sqrt(np.sum(curve[:,0]**2))-np.sqrt(np.sum(curve[:,-1]**2))
        W=[rho*n,rp*n+C*t,(rpp-C*C/rho)*n+C*rp/rho*t]
        D=np.einsum("k,jkp->jp",S[:-1],self.kwaves)
        X=np.zeros((3,3,3,len(self.phi)),dtype=z.dtype)
        X[0,:,:2]=np.stack([curve,C*t,-C*C*n/rho])
        X[1,0,2]=1.
        for j in range(3):
            X[2,j,:2]=sum(comb(j,i)*W[i]*D[j-i] for i in range(j+1))
        h=np.exp(S[-1]);s=b*b+c*c
        if abs(s)<1.e-10:
            E=1+s*(.5+s/24.);F=1+s*(1./6+s/120.)
        else:
            q=np.sqrt(s);E=np.cosh(q);F=np.sinh(q)/q
        return X,np.array([1.,H,h*E,h*b*F,h*c*F]),gap
    def residual(self,A,Y,initial,center=False,detail=False):
        # A is the central reference, Y is a moving position.
        F,V,W,B,C,D=Y
        a,b,c=dot(V,V),dot(V,W),dot(W,W)
        det=a*c-b*b
        if not np.iscomplexobj(Y) and np.min(det)<.01:raise ValueError("immersion")
        N=cross(W,V)/np.sqrt(det);R=self.cfg["R"]
        L=[-R*dot(N,S) for S in [B,C,D]]
        _,_,_,kh,kl=pencil((a,b,c),L)
        vert=V[2]/self.radial;rad=np.sqrt(dot(F,F))
        e,f,g,hi,lo=pencil(gram(A),(a,b,c))
        if detail:
            def worst(v):
                i,j=np.unravel_index(np.argmax(v),v.shape)
                return [float(v[i,j]),float(self.v[i]),float(self.phi[j])]
            d=np.maximum(hi-1.,1.-lo)
            cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
            return dict(peak=worst(d),rms=float(np.sqrt(np.mean(d**2))),focus=worst(np.maximum(kh,-kl)),
                height=worst(-vert),cylinder=worst(-cyl),radius=worst(rad),area=float(np.min(np.sqrt(det))))
        def pos(z,h=None):
            if h is None:h=self.smoothing
            d=.5*(z+np.sqrt(z*z+h*h))
            return d
        t=self.threshold;spec=self.spec
        r=[e-1.,f,g-1.,spec*pos(hi-1.-t,.038*t),spec*pos(1.-lo-t,.038*t)] if not center else []
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.057-vert)])
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.00011))
        return np.stack(r)
    def deriv(self,A,Y,initial,center=False):
        r=self.residual(A,Y,initial,center)
        d=np.zeros((len(r),*Y.shape))
        h=np.zeros((len(r),*Y.shape))
        y=Y.astype(complex);a=A.astype(complex)
        for j in range(int(not initial),6):
            for k in range(3):
                y[j,k]+=1.e-21j
                d[:,j,k]=self.residual(A,y,initial,center).imag*1.e21
                y[j,k]=Y[j,k]
                if not center and j in (1,2):
                    a[j,k]+=1.e-21j
                    h[:,j,k]=self.residual(a,Y,initial,center).imag*1.e21
                    a[j,k]=A[j,k]
        return r,d,h

class Image:
    def __init__(self,N,id):
        self.N=N;self.id=id
        self.center=id==18;self.end=id==0
        M=N.M
        m=M+1
        self.nm=3*m if self.center else 6*m-1
        # At the center use the even cosine and odd sine waist speeds,
        # and no diagonal anisotropy. Center first sine is prescribed.
        self.h=np.r_[np.arange(N.ns),N.ns+np.array([1,3,5,7,10,12,14,16,18])] if self.center else np.arange(N.nh)
        if not self.center and not self.end:self.h=self.h[self.h!=N.ns]
        self.nh=len(self.h);self.dim=self.nh+self.nm*N.p
        self.waves=np.zeros((6,3,self.nm,len(N.phi)))
        k=np.arange(m)
        sign=(-1.)**k
        for a,(_,j) in enumerate(N.pairs):
            def waves(f):
                u=np.outer(f,N.phi)+j*np.pi/2
                return np.cos(u)*f[:,None]**j,np.sin(u)*f[:,None]**j
            U,V=waves(2*k+1)
            A,B=waves(2*k)
            Y=self.waves[a]
            Y[0,:m]=U;Y[0,m:2*m]=V
            if self.center:
                Y[1,:m]=V*sign[:,None];Y[1,m:2*m]=U*sign[:,None]
                Y[2,2*m:]=np.where((k%2)[:,None]==0,A,B)
            else:
                Y[1,2*m:3*m]=V;Y[1,3*m:4*m]=U
                Y[2,4*m:5*m]=A;Y[2,5*m:]=B[1:]
        self.blocks=[]
        for s in range(N.nseg):
            rr=slice(s*N.nv,(s+1)*N.nv)
            active=np.flatnonzero(np.any(N.basis[0][rr]!=0.,axis=0))
            ids=np.r_[np.arange(self.nh),self.nh+(active[:,None]*self.nm+np.arange(self.nm)).ravel()]
            self.blocks.append((rr,ids,[P[rr][:,active] for P in N.basis]))
    def pack(self,row,K):
        N=self.N
        self.init=np.r_[N.cfg['start_K'],np.zeros(N.ns-2),.5*np.log(K),row[:8],np.zeros(8),row[8],row[9]-.5*np.log(K),0.]
        if self.center:
            self.init[N.ns+8]=N.st.get("z1",0.)
            self.init[-2]=0.
        return np.r_[self.init[self.h],np.zeros(self.nm*N.p)]
    def header(self,x):
        z=self.init.copy()
        z[self.h]=x[:self.nh]
        return z
    def map(self,x,der=False):
        N=self.N;z=self.header(x)
        if abs(z[-1])+abs(z[-2])>5. or abs(z[N.ns-1])>3.:raise ValueError("pole")
        w=z[N.ns:N.ns+16]
        turn=1.+w@N.turn
        if turn.min()<.035 or turn.max()>4.:raise ValueError("waist")
        J,T,gap=N.seamjet(z)
        dJ=[];dT=[];dg=[]
        if der:
            for j in self.h:
                v=z.astype(complex);v[j]+=1.e-22j
                a,b,c=N.seamjet(v)
                dJ.append(a.imag*1.e22);dT.append(b.imag*1.e22);dg.append(c.imag*1.e22)
            dJ=np.stack(dJ);dT=np.stack(dT)
        body=x[self.nh:].reshape(N.p,-1)
        Y=[];Z=[]
        for j,(_,order) in enumerate(N.pairs):
            a=np.einsum("sr,scp->crp",N.seam[j],J[:,order])
            a+=np.einsum("i,icrp->crp",T,N.tail[j])
            for axis in range(3):a[axis]+=N.basis[j]@body@self.waves[j,axis]
            Y.append(a)
            if der:
                b=np.einsum("sr,hscp->crph",N.seam[j],dJ[:,:,order])
                b+=np.einsum("hi,icrp->crph",dT,N.tail[j])
                Z.append(b)
        self.aux=dict(gap=float(gap),turn=[float(turn.min()),float(turn.max())],w=w.tolist())
        true_curv=z[:N.ns-1]@N.rim_K
        sharp=1.+w@N.rim_turn
        fac=N.cfg['R']*N.C
        raw=fac*np.abs(true_curv)/sharp
        self.aux.update(sharp_normal=float(np.max(raw)),sharp_curve=float(sharp.max()*N.cfg['R']/N.C),
            sharp_min=float(sharp.min()))
        penalty=N.cfg["rim_weight"]
        limit=N.cfg["rim_limit"]
        rr=[];gg=[]
        for alpha,beta,u0 in [(1.,0.,-.085),(-1.,0.,limit*N.C/N.cfg["R"]),
                               (limit,fac,0.),(limit,-fac,0.)]:
            q=alpha*sharp+beta*true_curv+u0
            cut=q<0.
            s=np.zeros((int(cut.sum()),N.nh))
            s[:,N.ns:N.ns+16]=alpha*N.rim_turn[:,cut].T
            s[:,:N.ns-1]=beta*N.rim_K[:,cut].T
            rr.append(q[cut]*penalty);gg.append(s[:,self.h]*penalty)
        r=np.concatenate(rr)
        G=np.vstack(gg)
        if self.end and gap<N.cfg["gap"]:
            r=np.r_[r,85.*(gap-N.cfg["gap"])]
            if der:G=np.vstack([G,85.*np.array(dg)])
        self.r=r;self.dg=G
        self.Y=np.stack(Y)
        if der:self.Z=np.stack(Z)
        return self.Y

    def damping(self,mu):
        H=np.zeros((self.dim,self.dim))
        H[:self.nh,:self.nh]=np.diag(mu*(.006+np.sum(self.Z[1:3]**2,axis=(0,1,2,3))))
        for j,a in enumerate((0.,1.,1.,.000018,.000036,.000018)):
            if a:
                w=self.waves[j]
                H[self.nh:,self.nh:]+=mu*a*np.kron(self.N.basis[j].T@self.N.basis[j],np.einsum("kip,kjp->ij",w,w))
        H[:self.nh,:self.nh]+=self.dg.T@self.dg
        H.flat[::self.dim+1]+=1.e-14
        b=np.zeros(self.dim);b[:self.nh]=self.dg.T@self.r
        return H,b
    def jac(self,s,k,h,t,u,jets,i0,i1):
        rr,ids,P=self.blocks[s]
        B=np.zeros((len(u),P[0].shape[1],self.nm))
        for j in range(i0,i1):
            w=self.waves[j]
            x=h[k,j,:,rr][:,t,u]
            a=np.einsum("cn,cmn->nm",x,w[:,:,u])
            B+=P[j][t,:,None]*a[:,None,:]
        return np.column_stack([jets[k,rr][t,u],B.reshape(len(u),-1)])

def addlocal(c,o,der,H,b,mu):
    # Variable order for each joint solve is central position and
    # moving position with just the shared scalars removed from the latter.
    N=c.N;ns=N.ns
    v,d,h=der
    core=o.center
    if not core:
        U,w=o.damping(mu)
        B=np.zeros((c.dim,o.dim))
        j0=np.einsum("ijkrp,jkrpa->irpa",h[:5],c.Z)
    j1=np.einsum("ijkrp,jkrpa->irpa",d,o.Z)
    for s,(rr,ind,_) in enumerate(o.blocks):
        ic=c.blocks[s][1]
        cols=len(ind)+(0 if core else len(ic))
        D=np.zeros((cols,cols));e=np.zeros(cols)
        for j,x in enumerate(v):
            metric=not core and j<5
            mask=np.ones_like(x[rr],dtype=bool) if metric and j<3 else x[rr]>1.e-9
            if not mask.any():continue
            t,u=np.nonzero(mask)
            J=o.jac(s,j,d,t,u,j1,int(metric or not o.end),3 if metric else 6)
            if metric:
                Q=c.jac(s,j,h,t,u,j0,1,3)
                J=np.column_stack([J,Q])
            D[:J.shape[1],:J.shape[1]]+=J.T@J
            e[:J.shape[1]]+=J.T@x[rr][mask]
        l=len(ind)
        if core:H[np.ix_(ind,ind)]+=D;b[ind]+=e
        else:
            U[np.ix_(ind,ind)]+=D[:l,:l];w[ind]+=e[:l]
            H[np.ix_(ic,ic)]+=D[l:,l:];b[ic]+=e[l:]
            B[np.ix_(ic,ind)]+=D[l:,:l]
    if core:return
    H[:ns,:ns]+=U[:ns,:ns]
    H[:,:ns]+=B[:,:ns]
    H[:ns,:]+=B[:,:ns].T
    b[:ns]+=w[:ns]
    B[:ns,ns:]+=U[:ns,ns:]
    return U[ns:,ns:],w[ns:],B[:,ns:]

class Joint:
    def __init__(self,cfg,stage,rows,K):
        self.cfg=cfg
        N=self.N=Nodes(cfg,stage,cfg["modes"])
        self.ims=[Image(N,i) for i in cfg["ids"]]
        c=self.ims[0];assert c.center
        self.x=np.concatenate([im.pack(rows[im.id],K)[0 if im.center else N.ns:] for im in self.ims])
        self.pivot=c.dim
    def unpack(self,x):
        i=self.pivot
        yield x[:i]
        for o in self.ims[1:]:
            n=o.dim-self.N.ns
            yield np.r_[x[:self.N.ns],x[i:i+n]]
            i+=n
        assert i==len(x)
    def audit(self,x):
        out=[]
        N=self.N
        for o,a in zip(self.ims,self.unpack(x)):
            Y=o.map(a)
            if o.center:A=Y
            out.append(dict(id=o.id,**o.aux,**N.residual(A,Y,o.end,o.center,True)))
        return out
    def cost(self,x):
        v=0.
        for o,a in zip(self.ims,self.unpack(x)):
            Y=o.map(a)
            if o.center:A=Y
            v+=np.sum(self.N.residual(A,Y,o.end,o.center)**2)+o.r@o.r
        return v
    def linear(self,x,mu):
        from scipy.linalg import solve_triangular
        v=0.;leaves=[];G=[]
        c=self.ims[0]
        for o,a in zip(self.ims,self.unpack(x)):
            Y=o.map(a,True)
            if o.center:
                A=Y;H,b=o.damping(mu);bb=b.copy()
            der=self.N.deriv(A,Y,o.end,o.center)
            v+=np.sum(der[0]**2)+o.r@o.r
            node=addlocal(c,o,der,H,b,mu)
            del der
            if node is None:continue
            U,w,B=node
            G.append(w)
            T=cho_factor(U,lower=True,check_finite=False)[0]
            Z=solve_triangular(T,B.T,lower=True,check_finite=False)
            y=solve_triangular(T,w,lower=True,check_finite=False)
            H-=Z.T@Z
            leaves.append((T,Z,y))
            del o.Z
        g=np.concatenate([b,*G])
        for T,Z,y in leaves:b-=Z.T@y
        u=-cho_solve(cho_factor(H,lower=True,check_finite=False),b,check_finite=False)
        dx=np.concatenate([u,*[-solve_triangular(T,y+Z@u,lower=True,trans="T",check_finite=False) for T,Z,y in leaves]])
        return v,g,dx
    def solve(self,x,stage):
        start=time.monotonic()
        for order,(steps,mu,t,spec,guard,gw,sm) in enumerate(stage['prices']):
            self.N.threshold=t;self.N.spec=spec;self.N.guard=guard;self.N.guard_w=gw;self.N.smoothing=sm
            for j in range(steps):
                try:v,g,dx=self.linear(x,mu)
                except np.linalg.LinAlgError:
                    mu*=12.
                    if mu>.2:raise
                    continue
                if j==0:
                    b=g/np.linalg.norm(g);errors=[]
                    for u in [1.e-6,1.e-7,1.e-8,1.e-9,1.e-10,1.e-11]:
                        f=(self.cost(x+u*b)-self.cost(x-u*b))/(4*u)
                        errors.append(float(abs(f-g@b)/max(1.e-14,abs(g@b))))
                    log("PIVOT_DERIV",errors=errors)
                    if min(errors)>.0005:raise ValueError("gradient")
                alpha=1.
                for q in range(13):
                    try:w=self.cost(x+alpha*dx)
                    except ValueError:w=np.inf
                    if w<v:break
                    alpha*=.5
                else:
                    mu*=6.
                    if mu>.1:break
                    continue
                x=x+alpha*dx
                ratio=(v-w)/(-alpha*g@dx)
                if j%5==0 or j==steps-1:
                    a=self.audit(x)
                    log("PIVOT_STEP",stage=order,index=j,alpha=alpha,cost=w,mu=mu,ratio=ratio,elapsed=time.monotonic()-start,
                        peak=[p["peak"][0] for p in a],focus=max(p["focus"][0] for p in a),radius=a[1]["radius"][0],gap=a[1]["gap"])
                if alpha<.9 or ratio<.4:mu=min(.003,mu*1.84)
                elif ratio>.81:mu=max(2.e-12,mu*.52)
                else:mu=max(2.e-12,mu*.92)
        return x


def expand(physical,prev):
    # The parent ordered its shared variables first, then the
    # independent center, the end and the inner pose in that order.
    P=prev["x"];N=physical.N;m=N.M+1;p=N.p
    assert N.nk==6 and m==21
    shared=np.r_[P[:6],np.zeros(5),P[6]]
    i=7
    z=np.zeros((p,m))
    parts=[]
    for obj in physical.ims:
        if obj.center:
            header=np.r_[P[i:i+4],np.zeros(3),P[i+4],0.];i+=5
            n=m+(m+1)//2
            q=P[i:i+p*n].reshape(p,n);i+=p*n
            Y=z.copy();Y[:,::2]=q[:,m:]
            field=np.column_stack([q[:,:m],z,Y])
            parts.extend([shared,header,field.ravel()])
        else:
            a=8 if obj.end else 7
            header=np.r_[P[i:i+a],np.zeros(8),P[i+a:i+a+2],0.]
            i+=a+2
            q=P[i:i+p*3*m].reshape(p,3,m);i+=p*3*m
            field=np.column_stack([q[:,0],z,q[:,1],z,q[:,2],z[:,1:]])
            parts.extend([header,field.ravel()])
    assert i==len(P)
    x=np.concatenate(parts)
    assert len(x)==len(physical.x)
    return x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    prev=np.load(source,allow_pickle=False)
    K=float(prev["K"]);rows=prev["rows"]
    assert len(rows)==37
    test=Joint(cfg,dict(cfg["check"],z1=float(prev["z1"]) if "z1" in prev else 0.),rows,K)
    x=expand(test,prev) if cfg["lift"] else prev["x"].copy()
    log("PIVOT_START",n=len(x),positions=test.audit(x),shared=x[:test.N.ns].tolist())
    start=time.monotonic()
    for j,st in enumerate(cfg["fit"]):
        test=Joint(cfg,dict(cfg["check"],z1=st["z1"]),rows,K)
        control=Joint(cfg,st,rows,K)
        log("DIAGONAL_ENTER",z=st["z1"],work=control.audit(x))
        x=control.solve(x,st)
        file=out/f"pivot-{j}.npz"
        np.savez_compressed(file,x=x,rows=rows,K=K,z1=st["z1"])
        log("PIVOT_END",stage=j,work=control.audit(x),check=test.audit(x),shared=x[:test.N.ns].tolist(),
            seconds=time.monotonic()-start,sha=hashlib.sha256(file.read_bytes()).hexdigest())
if __name__=="__main__":main()
