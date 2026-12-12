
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

def waist(cfg,t,p):
    coeff=np.array(cfg["arclength_modes"])
    coeff[0]+=t*cfg["first_motion"]
    f=2*np.arange(1,len(coeff)+1)
    U=np.outer(p,f)
    g=1+np.cos(U)@coeff
    a=p+np.sin(U)@(coeff/f)
    gp=-np.sin(U)@(coeff*f)
    gpp=-np.cos(U)@(coeff*f*f)
    rho=C0(cfg)/g
    return a,rho,-rho*gp/g,rho*(2*(gp/g)**2-gpp/g)

def oval_points(cfg,t,p):
    q,w=np.polynomial.legendre.leggauss(66)
    def primitive(p):
        x=p[:,None]*(1+q)/2
        a=waist(cfg,t,x.ravel())[0].reshape(x.shape)
        return (C0(cfg)*p/2)[:,None]*np.column_stack([-np.sin(a)@w,np.cos(a)@w])
    anchor=-primitive(np.array([np.pi/2]))[0,0]
    phase=np.asarray(p)%(2*np.pi)
    m=phase%np.pi
    z=primitive(np.minimum(m,np.pi-m))+np.array([anchor,0])
    z[m>np.pi/2,0]*=-1
    z[phase>=np.pi]*=-1
    return np.column_stack([z,np.zeros(len(p))])


def waist_angles(cfg,t,p,w):
    c=dict(cfg,arclength_modes=drift(cfg,t,w))
    C=C0(cfg)
    a,rho,rp,rpp=waist(c,t,p)
    if not np.iscomplexobj(w) and np.min(C/rho)<.04:raise ValueError("waist turn")
    N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
    O=[oval_points(c,t,p)[:,:2].T,C*T,-C*C*N/rho]
    jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
    return np.stack([O,jet])

def drift(cfg,t,w):
    n=len(cfg["arclength_modes"])
    start=np.array(cfg["arclength_modes"])+w[:n]
    if len(w)==n:return start
    # Physical and material longitudes now agree. The opposite
    # endpoint has been rotated back in space. Its signed body
    # coefficients carry the exact quarter-period Fourier factors.
    end=(start+np.r_[cfg["first_motion"],w[n:2*n-1]])*((-1.)**np.arange(1,n+1))
    mid=w[2*n-1:]
    out=(1-t)*start+t*end+(4*t*(1-t))*mid
    out[0]-=t*cfg["first_motion"]
    return out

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
        self.ns=self.nk+1
        self.nw=cfg["waist"];self.nh=self.ns+self.nw+2
        self.L=L=cfg["length"];self.C=C=cfg["perimeter_scale"]
        a=np.array(cfg["knots"]);self.nseg=len(a)-1
        self.p=len(a)-2
        t=np.r_[[0.]*5,a,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.nv=len(st["off"])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),st["off"])).ravel()
        self.radial=1.-v[:,None]
        self.phi=phi=np.unique(np.r_[0.,(np.arange(st["az"])+st["shift"])/st["az"]*np.pi/2,st.get("extra",[]),np.pi/2])
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.basis=[];self.seam=[];self.tail=[]
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.freq=4*np.arange(self.nk)
        self.kwaves=np.stack([np.cos(np.outer(self.freq,phi)+j*np.pi/2)*self.freq[:,None]**j for j in range(3)])
        self.turn=np.cos(np.outer(2*np.arange(1,self.nw+1),np.linspace(0.,np.pi/2,401)))
        P=np.polynomial.Polynomial
        u=P([0.,1./a[1]])
        relief=.5*a[1]**2*cfg['relief']*u**2*(1.-u)**3
        for i,j in self.pairs:
            scale=L**(-i)*(C*(1.-v))**(-j)
            bs=B(v,i)
            self.basis.append(scale[:,None]*bs[:,3:-3])
            self.seam.append(np.stack([e.deriv(i)(v),L*f.deriv(i)(v),
                -L*L*(bs[:,2]*a[1]*a[2]/20-np.where(v<a[1],relief.deriv(i)(v),0.))])*scale)
            c0=(-1)**i*e.deriv(i)(1.-v)*scale
            c1=(-1)**i*L*f.deriv(i)(1.-v)*scale
            c2=-L*L*bs[:,-3]*(1.-a[-2])*(1.-a[-3])*scale/20.
            poles=np.zeros((4,3,len(v),len(phi)))
            poles[0,0]=c1[:,None]*np.cos(phi+j*np.pi/2)
            poles[0,1]=c1[:,None]*np.sin(phi+j*np.pi/2)
            poles[1,2]=c0[:,None]*int(j==0)
            poles[2,2]=c2[:,None]*int(j==0)
            poles[3,2]=c2[:,None]*(2**j)*np.cos(2*phi+j*np.pi/2)
            self.tail.append(poles)
    def seamjet(self,z):
        S=z[:self.ns];w=z[self.ns:self.ns+self.nw];H,b=z[self.ns+self.nw:self.nh]
        c=dict(self.cfg,arclength_modes=w)
        O,W=waist_angles(c,0.,self.phi,np.zeros(self.nw,dtype=z.dtype))
        D=np.einsum("k,jkp->jp",S[:-1],self.kwaves)
        X=np.zeros((3,3,3,len(self.phi)),dtype=z.dtype)
        X[0,:,:2]=O
        X[1,0,2]=1.
        for j in range(3):
            X[2,j,:2]=sum(comb(j,i)*W[i]*D[j-i] for i in range(j+1))
        h=np.exp(S[-1])
        return X,np.array([1.,H,h*np.cosh(b),h*np.sinh(b)]),O[0,0,0]-O[0,1,-1]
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
        self.nm=M+1+(M//2+1) if self.center else 3*(M+1)
        self.h=np.r_[np.arange(N.ns),N.ns+np.r_[np.arange(1,N.nw,2),N.nw]] if self.center else np.arange(N.nh)
        if not self.center and not self.end:self.h=self.h[self.h!=N.ns]
        self.nh=len(self.h);self.dim=self.nh+self.nm*N.p
        self.waves=np.zeros((6,3,self.nm,len(N.phi)))
        for k,(_,j) in enumerate(N.pairs):
            for i in range(3):
                u=np.arange(M+1)
                if self.center and i==2:u=u[::2]
                f=2*u+int(i!=2)
                W=np.cos(np.outer(f,N.phi)+(j-int(i==1))*np.pi/2)*f[:,None]**j
                if self.center:
                    if i==1:W*=(-1.)**u[:,None]
                    if i==2:self.waves[k,i,M+1:]=W
                    else:self.waves[k,i,:M+1]=W
                else:self.waves[k,i,i*(M+1):(i+1)*(M+1)]=W
        self.blocks=[]
        for s in range(N.nseg):
            rr=slice(s*N.nv,(s+1)*N.nv)
            active=np.flatnonzero(np.any(N.basis[0][rr]!=0.,axis=0))
            ids=np.r_[np.arange(self.nh),self.nh+(active[:,None]*self.nm+np.arange(self.nm)).ravel()]
            self.blocks.append((rr,ids,[P[rr][:,active] for P in N.basis]))
    def pack(self,row,K):
        N=self.N;M=N.M+1
        D=row[N.nw+3:].reshape(3,-1)
        assert row[N.nw+2]==0. and not D[:,N.p*M:].any()
        X,Y,Z=D[:,:N.p*M].reshape(3,N.p,M)
        if self.center:
            assert np.max(abs(X-Y*(-1.)**np.arange(M)))<1.e-11 and np.max(abs(Z[:,1::2]))<1.e-11
            assert np.max(abs(row[0:N.nw:2]))<1.e-11
            U=np.column_stack([X,Z[:,::2]])
        else:U=np.column_stack([X,Y,Z])
        self.init=np.r_[N.cfg['start_K'],np.zeros(N.nk-1),.5*np.log(K),row[:N.nw+1],row[N.nw+1]-.5*np.log(K)]
        if self.center:self.init[-1]=0.
        return np.r_[self.init[self.h],U.ravel()]
    def header(self,x):
        z=self.init.copy()
        z[self.h]=x[:self.nh]
        return z
    def map(self,x,der=False):
        N=self.N;z=self.header(x)
        if abs(z[-1])>4. or abs(z[N.ns-1])>3.:raise ValueError("pole")
        w=z[N.ns:N.ns+N.nw]
        turn=1.+w@N.turn
        if turn.min()<.047 or turn.max()>4.:raise ValueError("waist")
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
        lo=turn<.089;hi=turn>3.42
        r=np.r_[turn[lo]-.089,turn[hi]-3.42]
        G=np.zeros((len(r),N.nh))
        G[:,N.ns:N.ns+N.nw]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
        G=G[:,self.h]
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
                if alpha<.9 or ratio<.4:mu=min(.00024,mu*1.84)
                elif ratio>.81:mu=max(2.e-12,mu*.52)
                else:mu=max(2.e-12,mu*.92)
        return x

def physical(o,x):
    # Return the actual physical coefficients, including the fixed harmonic
    # and the full body of the symmetric reference position.
    z=o.header(x)
    B=x[o.nh:].reshape(o.N.p,-1)
    if not o.center:return z,B.reshape(o.N.p,3,-1)
    m=o.N.M+1
    A=np.zeros((o.N.p,3,m))
    A[:,0]=B[:,:m]
    A[:,1]=B[:,:m]*(-1.)**np.arange(m)
    A[:,2,::2]=B[:,m:]
    return z,A
def mul(a,b):
    return np.stack([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))])
def exp_series(a):
    y=[np.exp(a[0])]
    for k in range(1,len(a)):y.append(sum(i*a[i]*y[k-i] for i in range(1,k+1))/k)
    return np.stack(y)
def reciprocal(a):
    y=[1./a[0]]
    for k in range(1,len(a)):y.append(-sum(a[i]*y[k-i] for i in range(1,k+1))*y[0])
    return np.stack(y)

class MetricSeries:
    def __init__(self,cfg,stage,raw):
        K=float(raw["K"]);rows=raw["rows"]
        joint=Joint(cfg,stage,rows,K)
        disk=joint.ims[0]
        self.N=N=joint.N
        self.z,self.B=physical(disk,raw["x"][:disk.dim])
        self.wave=joint.ims[1].waves
        self.header_index={u:np.r_[np.arange(1-u,N.nw,2),N.nw+u].astype(int) for u in (0,1)}
        self.basis={}
        M=N.M+1
        for parity in [0,1]:
            sign=(-1.)**(np.arange(M)+parity)
            xy=self.wave[:,:,:M]+self.wave[:,:,M:2*M]*sign[None,None,:,None]
            self.basis[parity]=np.concatenate([xy,self.wave[:,:,2*M+parity::2]],axis=2)
        Y=self.eval(self.z,self.B)
        self.center=Y
        _,U,V=Y[:3]
        a,b,c=gram(Y);self.area=np.sqrt(a*c-b*b)
        self.white=(1./np.sqrt(a),-b/(np.sqrt(a)*self.area),np.sqrt(a)/self.area)
        P,Q=self.whitepair(Y);zero=np.zeros_like(P)
        row=np.array([[2*P,zero],[np.sqrt(2.)*Q,np.sqrt(2.)*P],[zero,2*Q]])
        l,m,n=self.white
        self.der=np.stack([row[:,0]*l+row[:,1]*m,row[:,1]*n],axis=1)
    def calc(self,jets,tail,body):
        N=self.N
        Y=[]
        for j,(_,order) in enumerate(N.pairs):
            a=np.einsum("sr,scp->crp",N.seam[j],jets[:,order])
            a+=np.einsum("i,icrp->crp",tail,N.tail[j])
            U=N.basis[j]@body.reshape(N.p,-1)
            for i in range(3):a[i]+=U@self.wave[j,i]
            Y.append(a)
        return np.stack(Y)
    def eval(self,z,B):
        return self.calc(*self.N.seamjet(z)[:2],B)
    def whitepair(self,Y):
        l,m,n=self.white
        return np.array([Y[1]*l,Y[1]*m+Y[2]*n])
    def gram_coeff(self,F,k):
        z=[self.whitepair(V) for V in F]
        v=sum(np.einsum("acrp,bcrp->abrp",z[i],z[k-i]) for i in range(k+1))
        return np.stack([v[0,0],np.sqrt(2.)*v[0,1],v[1,1]])
    def order(self,Z,B):
        # Actual nonlinear Cartesian coefficient at the last order.
        N=self.N;C=N.C;phi=N.phi;z=np.stack(Z)
        order=len(Z)-1
        if not order:return self.center.copy()
        w=z[:,N.ns:N.ns+N.nw]
        f=2*np.arange(1,N.nw+1)
        def normal(args):
            a=(w/f)@np.sin(np.outer(f,args));a[0]+=args
            return exp_series(1j*a)
        # Y_x(0) uses the same arclength quadrature as the disk code.
        nodes,weights=np.polynomial.legendre.leggauss(66)
        x=phi[:,None]*(1+nodes)/2
        d=normal(x.ravel())[-1].reshape(x.shape)
        P=1j*C*phi/2*(d@weights)
        assert phi[-1]==np.pi/2
        P=P-P[-1].real
        F=np.outer(f,phi)
        q=w@np.cos(F);q[0]+=1.
        qp=-(w*f)@np.sin(F);qpp=-(w*f**2)@np.cos(F)
        m=reciprocal(q)
        rho=C*m
        b=mul(m,qp);rp=-mul(rho,b)
        rpp=mul(rho,2.*mul(b,b)-mul(m,qpp))
        a=normal(phi);ja=1j*a
        O=[P,C*ja[-1],-C*mul(q,a)[-1]]
        W=[mul(rho,a)[-1],(mul(rp,a)+C*ja)[-1],
            (mul(rpp-C*q,a)-C*mul(b,ja))[-1]]
        D=np.einsum("k,jkp->jp",self.z[:N.nk],N.kwaves)
        J=np.zeros((3,3,3,len(phi)))
        for l in range(3):
            J[0,l,:2]=[O[l].real,O[l].imag]
            v=sum(comb(l,i)*W[i]*D[l-i] for i in range(l+1))
            J[2,l,:2]=[v.real,v.imag]
        t=z[:,-1]
        g=np.exp(self.z[N.ns-1])
        pos=exp_series(t)[-1];neg=exp_series(-t)[-1]
        T=np.array([0.,z[-1,-2],g*(pos+neg)/2,g*(pos-neg)/2])
        return self.calc(J,T,B[-1])
    def build(self,parity):
        N=self.N;v=N.v;p=N.phi
        # Left-right parity eliminates the reflected body coefficients.
        g=self.basis[parity];m=g.shape[2]
        ids=N.ns+self.header_index[parity]
        raw=[]
        for i in ids:
            z=self.z.astype(complex)
            z[i]+=1.e-22j
            raw.append(self.eval(z,np.zeros_like(self.B)).imag*1.e22)
        raw=np.stack(raw,axis=-1)
        lead=len(ids);dim=lead+N.p*m
        J=np.zeros((3,len(v),len(p),dim))
        J[:,:,:,:lead]=np.einsum('sjcrp,jcrph->srph',self.der,raw[1:3],optimize=True)
        D=np.zeros((dim,dim))
        for j,weight in enumerate([1.e-3,1.,1.,1.e-5,2.e-5,1.e-5]):
            H=N.basis[j]
            # Squared norm of velocity and its derivative fields.
            D[:lead,:lead]+=weight*np.einsum('crph,crpk->hk',raw[j],raw[j],optimize=True)
            D[lead:,lead:]+=weight*np.kron(H.T@H,np.einsum('cmp,cnp->mn',g[j],g[j]))
            D[:lead,lead:]+=weight*np.einsum('crph,rd,cmp->hdm',raw[j],H,g[j],optimize=True).reshape(lead,-1)
        D[lead:,:lead]=D[:lead,lead:].T
        for j in (1,2):
            T=np.einsum('scrp,cmp->srpm',self.der[:,j-1],g[j],optimize=True)
            for k in range(N.p):
                h=N.basis[j][:,k]
                ix=np.flatnonzero(h)
                start=lead+k*m
                J[:,ix,:,start:start+m]+=T[:,ix]*h[ix][None,:,None,None]
        J=J.reshape(-1,dim)
        return J,J.T@J,D+1.e-11*np.eye(dim)
    def unpack(self,u,parity):
        N=self.N
        z=np.zeros_like(self.z)
        ids=N.ns+self.header_index[parity]
        z[ids]=u[:len(ids)]
        B=np.zeros_like(self.B);M=N.M+1
        a=u[len(ids):].reshape(N.p,-1)
        B[:,0]=a[:,:M];B[:,1]=B[:,0]*(-1.)**(np.arange(M)+parity);B[:,2,parity::2]=a[:,M:]
        return z,B
    def audit(self,Z,B):
        N=self.N;results=[]
        for x in N.cfg["trials"]:
            def at(V):return sum(a*x**j for j,a in enumerate(V))
            z=at(Z)
            turn=1.+z[N.ns:N.ns+N.nw]@N.turn
            if min(turn)<.041 or abs(z[-1])>10:
                results.append(dict(x=x,turn=float(min(turn))));continue
            F=self.eval(z,at(B))
            try:info=N.residual(self.center,F,False,False,True)
            except ValueError:
                results.append(dict(x=x,turn=float(min(turn)),immersion=False));continue
            K0=self.z[:N.nk]@N.kwaves[0]
            q=1.+z[N.ns:N.ns+N.nw]@np.cos(np.outer(2*np.arange(1,N.nw+1),N.phi))
            ratio=N.cfg['R']*np.max(np.maximum(q/N.C,(1.-N.cfg['relief'])*N.C*np.abs(K0)/q))
            results.append(dict(x=x,turn=float(min(turn)),ratio=float(ratio),**info))
        return results
    def report(self,H,F):
        a,b,c=H;b=b/np.sqrt(2.)
        e=.5*(abs(a+c)+np.hypot(a-c,2*b))
        i,j=np.unravel_index(np.argmax(e),e.shape)
        return dict(spec=[float(e[i,j]),float(self.N.v[i]),float(self.N.phi[j])],
            rms=float(np.sqrt(np.mean(e**2))),size=np.max(np.sqrt(np.sum(F**2,axis=1)),axis=(1,2)).tolist())

# A variable central map coupled to an actual odd velocity field.
def seam_velocity(N,z,v):
    # Differentiate the arclength primitive, normal, reciprocal turn
    # and common waist jet at a moving central disk.
    C=N.C;p=N.phi
    w=z[N.ns:N.ns+N.nw];u=v[N.ns:N.ns+N.nw]
    typ=np.result_type(z,v)
    f=2*np.arange(1,N.nw+1)
    def angled(phi):
        S=np.sin(np.outer(f,phi))/f[:,None]
        a=phi+w@S
        return np.stack([np.cos(a),np.sin(a)]),u@S
    g,eta=angled(p)
    t=np.array([-g[1],g[0]])
    q,l=[np.stack([(b*f**j)@np.cos(np.outer(f,p)+j*np.pi/2) for j in range(3)]) for b in (w,u)]
    q[0]+=1.
    b=l[0]/q[0]
    b1=(l[1]-b*q[1])/q[0]
    b2=(l[2]-2*b1*q[1]-b*q[2])/q[0]
    r=C/q[0];r1=-r*q[1]/q[0]
    r2=r*(2*(q[1]/q[0])**2-q[2]/q[0])
    dr=-r*b;dr1=-r1*b-r*b1;dr2=-r2*b-2*r1*b1-r*b2
    dW=[dr*g+r*eta*t,
         (dr1-C*eta)*g+r1*eta*t,
         (dr2-C*l[0]-C*r1/r*eta)*g+((r2-C*q[0])*eta-C*b1)*t]
    D=np.einsum("k,jkp->jp",z[:N.nk],N.kwaves)
    J=np.zeros((3,3,3,len(p)),dtype=typ)
    nodes,weights=np.polynomial.legendre.leggauss(66)
    x=p[:,None]*(nodes+1.)/2
    O,E=angled(x.ravel())
    a=-C*p/2*((O*E).reshape(2,len(p),-1)@weights)
    a[0]-=a[0,-1].copy()
    J[0,0,:2]=a
    J[0,1,:2]=-C*g*eta
    J[0,2,:2]=-C*(l[0]*g+q[0]*eta*t)
    for j in range(3):
        J[2,j,:2]=sum(comb(j,i)*dW[i]*D[j-i] for i in range(j+1))
    return J,np.array([0.,0.,0.,np.exp(z[N.ns-1])*v[-1]],dtype=typ)

class Velocity(Image):
    def __init__(self,c):
        N=c.N
        self.c=c;self.N=N;self.id=99;self.center=False;self.end=False
        # The initial ns entries of this block are dummy entries, so that
        # this block has exactly the same elimination order as other poses.
        # Shared variables enter its map through the central derivatives.
        self.h=np.r_[np.arange(N.ns),N.ns+np.arange(2,N.nw,2),N.nh-1].astype(int)
        self.nh=len(self.h)
        M=N.M+1;self.nm=M+M//2;self.dim=self.nh+self.nm*N.p
        self.waves=np.zeros((6,3,self.nm,len(N.phi)))
        for j,(_,k) in enumerate(N.pairs):
            for a in range(3):
                m=np.arange(M) if a<2 else np.arange(1,M,2)
                f=2*m+int(a<2)
                W=np.cos(np.outer(f,N.phi)+(k-int(a==1))*np.pi/2)*f[:,None]**k
                if a==1:W*=(-1.)**(m+1)[:,None]
                if a<2:self.waves[j,a,:M]=W
                else:self.waves[j,a,M:]=W
        self.cut=self.nh
        self.h=np.r_[self.h,c.h[N.ns:]]
        self.nh=len(self.h)
        self.odd=self.nm
        self.nm+=c.nm
        self.dim=self.nh+self.nm*N.p
        self.waves=np.concatenate([self.waves,c.waves],axis=2)
        # first field is the odd velocity, then the full step, then
        # the physical value for half of this parameter variation.
        self.mul=np.array([[1.,0.],[1.,1.],[.375,.375**2],[.72,.72**2]])
        self.mult=self.mul[:,(np.arange(self.nm)>=self.odd).astype(int)]
        self.blocks=[]
        for s in range(N.nseg):
            rr=slice(s*N.nv,(s+1)*N.nv)
            ac=np.flatnonzero(np.any(N.basis[0][rr]!=0.,axis=0))
            ids=np.r_[np.arange(self.nh),self.nh+(ac[:,None]*self.nm+np.arange(self.nm)).ravel()]
            self.blocks.append((rr,ids,[P[rr][:,ac] for P in N.basis]))
    def front(self,z,v):
        N=self.N
        odd=v.copy();odd[self.h[self.cut:]]=0.
        V,T=seam_velocity(N,z,odd)
        j,t,_=N.seamjet(z+v);a,b,_=N.seamjet(z)
        U=[V,j-a];W=[T,t-b]
        for l,q in self.mul[2:]:
            k,p,_=N.seamjet(z+q*v+(l-q)*odd)
            U.append(k-a);W.append(p-b)
        return np.stack(U),np.stack(W)
    def map(self,x,der=False):
        N=self.N;c=self.c
        z=c.header(c.at);v=np.zeros_like(z)
        v[N.ns]=N.amplitude;v[self.h[N.ns:]]=x[N.ns:self.nh]
        self.z=z;self.v=v
        w=(z+v)[N.ns:N.ns+N.nw];turn=1.+w@N.turn
        if min(turn)<.046 or max(turn)>3.65 or abs(v[-1])>2.:raise ValueError("odd motion")
        u=z+.25*v;u=u.copy();u[N.ns]+=.25*v[N.ns]
        u[self.h[N.ns:self.cut]]+=.25*v[self.h[N.ns:self.cut]]
        q=1.+u[N.ns:N.ns+N.nw]@N.turn
        if min(q)<.046 or max(q)>3.65:raise ValueError("halfway")
        V,T=self.front(z,v)
        def decode(A,B):
            return np.stack([np.einsum('sr,dscp->dcrp',N.seam[j],A[:,:,k])+
                np.einsum('di,icrp->dcrp',B,N.tail[j]) for j,(_,k) in enumerate(N.pairs)],axis=1)
        Y=decode(V,T)
        body=x[self.nh:].reshape(N.p,self.nm)
        for j in range(6):
            H=N.basis[j]@body
            for i in range(3):Y[:,j,i]+=(H[None]*self.mult[:,None,:])@self.waves[j,i]
        self.aux=dict(turn=[float(min(turn)),float(max(turn))],w=w.tolist(),axis=float(v[-1]))
        self.r=np.zeros(0);self.dg=np.zeros((0,self.nh))
        if der:
            self.Zc=np.empty((*Y.shape,c.nh))
            self.Zv=np.zeros((*Y.shape,self.nh))
            for b,indices,dst in [(0,c.h,self.Zc),(1,self.h[N.ns:],self.Zv)]:
                for k,i in enumerate(indices):
                    a=[z.astype(complex),v.astype(complex)]
                    a[b][i]+=1.e-21j
                    r,t=self.front(*a)
                    dst[...,k+(N.ns if b else 0)]=decode(r.imag*1.e21,t.imag*1.e21)
            self.Z=self.Zv[1]
        return Y
    def residual(self,A,Y,detail=False):
        N=self.N
        V,X,Q2,Q3=Y
        P,Q=A[1:3];U,W=V[1:3]
        da=2*dot(P,U);db=dot(U,Q)+dot(P,W);dc=2*dot(Q,W)
        e,f,g,hi,lo=pencil(gram(A),(da,db,dc))
        if detail:
            out=N.residual(A,A+X,False,False,True)
            val=np.maximum(hi,-lo)/N.amplitude
            r,p=np.unravel_index(np.argmax(val),val.shape)
            out["linear"]=[float(val[r,p]),float(N.v[r]),float(N.phi[p])]
            out["energy"]=float(np.sqrt(np.mean(val**2)))
            out['early']=N.residual(A,A+Q2,False,False,True)
            out['late']=N.residual(A,A+Q3,False,False,True)
            return out
        # Fit both the infinitesimal equation and a physical finite excursion.
        m=N.st["weight"]/N.amplitude
        return np.concatenate([m*np.stack([e,f,g]),N.residual(A,A+X,False,False),N.residual(A,A+Q2,False,False),N.residual(A,A+Q3,False,False)],axis=0)
    def linearize(self,A,Y):
        r=self.residual(A,Y)
        a=A.astype(complex);y=Y.astype(complex)
        h=np.zeros((len(r),*A.shape));d=np.zeros((len(r),*Y.shape))
        for j in range(1,6):
            for k in range(3):
                a[j,k]+=1.e-21j;h[:,j,k]=self.residual(a,Y).imag*1.e21
                a[j,k]=A[j,k]
                for b in ([0,1,2,3] if j<=2 else [1,2,3]):
                    y[b,j,k]+=1.e-21j;d[:,b,j,k]=self.residual(A,y).imag*1.e21
                    y[b,j,k]=Y[b,j,k]
        return r,d,h
    def combine(self,der,H,b,mu):
        v,d,h=der;c=self.c;N=self.N
        U,w=self.damping(mu)
        B=np.zeros((c.dim,self.dim))
        Q=np.einsum("ijkrp,jkrpa->irpa",h,c.Z)
        for i in range(4):Q+=np.einsum("ijkrp,jkrpa->irpa",d[:,i],self.Zc[i])
        J=sum(np.einsum("ijkrp,jkrpa->irpa",d[:,i],self.Zv[i]) for i in range(4))
        t=d.sum(axis=1)
        for s,(rr,ind,_) in enumerate(self.blocks):
            ic=c.blocks[s][1];l=len(ind);m=l+len(ic)
            D=np.zeros((m,m));e=np.zeros(m)
            for j,x in enumerate(v):
                mask=np.ones_like(x[rr],dtype=bool) if j<3 or (j-3)%8<3 else x[rr]>1.e-9
                if not mask.any():continue
                a,u=np.nonzero(mask)
                k=3 if j<3 or (j-3)%8<5 else 6
                M=self.jac(s,j,t,a,u,J,1,k)
                which=0 if j<3 else 1+(j-3)//8
                M[:,self.nh:]*=np.tile(self.mult[which],(M.shape[1]-self.nh)//self.nm)
                T=np.column_stack([M,c.jac(s,j,h,a,u,Q,1,k)])
                D+=T.T@T;e+=T.T@x[rr][mask]
            U[np.ix_(ind,ind)]+=D[:l,:l];w[ind]+=e[:l]
            H[np.ix_(ic,ic)]+=D[l:,l:];b[ic]+=e[l:]
            B[np.ix_(ic,ind)]+=D[l:,:l]
        ns=N.ns
        return U[ns:,ns:],w[ns:],B[:,ns:]

class Combined:
    def __init__(self,cfg,stage,rows,K):
        self.cfg=cfg
        N=self.N=Nodes(cfg,stage,cfg["modes"])
        self.ims=[Image(N,i) for i in cfg["ids"]]
        c=self.ims[0];assert c.center
        self.x=np.concatenate([im.pack(rows[im.id],K)[0 if im.center else N.ns:] for im in self.ims])
        self.pivot=c.dim
        self.ims.append(Velocity(c))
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
            if o.center:o.at=a
            Y=o.map(a)
            if o.center:A=Y
            out.append(dict(id=o.id,**o.aux,**(o.residual(A,Y,True) if o.id==99 else N.residual(A,Y,o.end,o.center,True))))
        return out
    def cost(self,x):
        v=0.
        for o,a in zip(self.ims,self.unpack(x)):
            if o.center:o.at=a
            Y=o.map(a)
            if o.center:A=Y
            v+=np.sum((o.residual(A,Y) if o.id==99 else self.N.residual(A,Y,o.end,o.center))**2)+o.r@o.r
        return v
    def linear(self,x,mu):
        from scipy.linalg import solve_triangular
        v=0.;leaves=[];G=[]
        c=self.ims[0]
        for o,a in zip(self.ims,self.unpack(x)):
            if o.center:o.at=a
            Y=o.map(a,True)
            if o.center:
                A=Y;H,b=o.damping(mu);bb=b.copy()
            der=o.linearize(A,Y) if o.id==99 else self.N.deriv(A,Y,o.end,o.center)
            v+=np.sum(der[0]**2)+o.r@o.r
            node=o.combine(der,H,b,mu) if o.id==99 else addlocal(c,o,der,H,b,mu)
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
                        peak=[p["peak"][0] for p in a],focus=max(p["focus"][0] for p in a),linear=a[-1]['linear'][0],radius=a[1]["radius"][0],gap=a[1]["gap"])
                if alpha<.9 or ratio<.4:mu=min(.00024,mu*1.84)
                elif ratio>.81:mu=max(2.e-12,mu*.52)
                else:mu=max(2.e-12,mu*.92)
        return x


def lift(V,v):
    n=V.N.ns
    no=V.cut-n
    b=np.zeros((V.N.p,V.nm))
    b[:,:V.odd]=v[no:].reshape(V.N.p,V.odd)
    return np.r_[v[:no],np.zeros(V.nh-V.cut),b.ravel()]

def scale(V,v,alpha):
    n=V.N.ns
    w=v.copy()
    w[:V.cut-n]*=alpha;w[V.cut-n:V.nh-n]*=alpha*alpha
    B=w[V.nh-n:].reshape(V.N.p,V.nm)
    B[:,:V.odd]*=alpha
    B[:,V.odd:]*=alpha*alpha
    return w

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    raw=np.load(source,allow_pickle=False)
    K=float(raw["K"]);rows=raw["rows"];n=len(raw["x"])
    start=time.monotonic()
    test=Combined(cfg,cfg["check"],rows,K)
    V=test.ims[-1]
    amp=float(raw["amplitude"])
    test.N.amplitude=amp
    x=np.r_[raw["x"],scale(V,raw["coefficients"],amp)]
    before=test.audit(x)
    log("TANGENT_INPUT",positions=before,shared=x[:test.N.ns].tolist())
    assert before[-1]["peak"][0]<.0006
    for j,st in enumerate(cfg["fit"]):
        work=Combined(cfg,st,rows,K)
        # Retain both physical coefficient functions on amplitude changes.
        request=st["amplitude"]
        for fraction in [1.,.75,.5,.35,.2,.1,.05,0.]:
            target=amp+fraction*(request-amp)
            work.N.amplitude=target
            test.N.amplitude=target
            z=x.copy()
            z[n:]=scale(V,x[n:],target/amp)
            try:
                if test.audit(z)[-1]["turn"][0]<.049 and fraction:continue
                work.audit(z)
            except ValueError:continue
            break
        else:raise RuntimeError("input")
        log("STRETCH",old=amp,request=request,target=target)
        amp=target
        x=work.solve(z,st)
        file=out/f"accelerated-{j}.npz"
        np.savez_compressed(file,x=x[:n],coefficients=scale(V,x[n:],1./amp),rows=rows,K=K,amplitude=amp)
        audits=[]
        for a in np.unique(np.r_[cfg["test_amplitudes"],amp*np.linspace(.025,1.,40)]):
            z=x.copy();z[n:]=scale(V,z[n:],a/amp)
            test.N.amplitude=a
            try:
                c=test.ims[0];args=list(test.unpack(z));c.at=args[0]
                A=c.map(args[0]);Y=V.map(args[-1])
                result=test.N.residual(A,A+Y[1],False,False,True)
                audits.append(dict(a=float(a),turn=V.aux['turn'][0],**result))
            except ValueError:audits.append(dict(a=float(a),invalid=True))
        test.N.amplitude=amp
        report=out/f"audits-{j}.json";report.write_text(json.dumps(audits))
        group=[p for p in audits if p["a"]<=amp]
        ok=[v for v in group if not v.get('invalid')]
        logs={f:max(ok,key=lambda q:q[f][0]) for f in ['peak','focus','height','cylinder']}
        log("ACCELERATION",stage=j,amplitude=amp,steps=len(group),bad=len(group)-len(ok),
            check=test.audit(x),shared=x[:test.N.ns].tolist(),worst=logs,report=hashlib.sha256(report.read_bytes()).hexdigest(),
            seconds=time.monotonic()-start,sha=hashlib.sha256(file.read_bytes()).hexdigest())
        del work
if __name__=="__main__":main()
