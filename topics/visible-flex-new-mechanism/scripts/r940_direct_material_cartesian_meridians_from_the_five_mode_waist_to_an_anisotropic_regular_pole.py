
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
        self.nh=self.ns+10
        self.L=L=cfg["length"];self.C=C=cfg["perimeter_scale"]
        a=np.array(cfg["knots"]);self.nseg=len(a)-1
        self.p=len(a)-2
        t=np.r_[[0.]*5,a,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.nv=len(st["off"])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),st["off"])).ravel()
        self.radial=1.-v[:,None]
        self.phi=phi=np.r_[0.,(np.arange(st["az"])+st["shift"])/st["az"],1.]*np.pi/2
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.basis=[];self.seam=[];self.tail=[]
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.freq=4*np.arange(self.nk)
        self.kwaves=np.stack([np.cos(np.outer(self.freq,phi)+j*np.pi/2)*self.freq[:,None]**j for j in range(3)])
        self.turn=np.cos(np.outer(2*np.arange(1,9),np.linspace(0.,np.pi/2,401)))
        for i,j in self.pairs:
            scale=L**(-i)*(C*(1.-v))**(-j)
            bs=B(v,i)
            self.basis.append(scale[:,None]*bs[:,3:-3])
            self.seam.append(np.stack([e.deriv(i)(v),L*f.deriv(i)(v),
                -L*L*bs[:,2]*a[1]*a[2]/20])*scale)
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
        S=z[:self.ns];w=z[self.ns:self.ns+8];H,b=z[self.ns+8:self.nh]
        c=dict(self.cfg,arclength_modes=w)
        O,W=waist_angles(c,0.,self.phi,np.zeros(8,dtype=z.dtype))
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
        self.h=np.r_[np.arange(N.ns),N.ns+np.array([1,3,5,7,8])] if self.center else np.arange(N.nh)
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
        D=row[11:].reshape(3,-1)
        assert row[10]==0. and not D[:,N.p*M:].any()
        X,Y,Z=D[:,:N.p*M].reshape(3,N.p,M)
        if self.center:
            assert np.max(abs(X-Y*(-1.)**np.arange(M)))<1.e-11 and np.max(abs(Z[:,1::2]))<1.e-11
            assert np.max(abs(row[0:8:2]))<1.e-11
            U=np.column_stack([X,Z[:,::2]])
        else:U=np.column_stack([X,Y,Z])
        self.init=np.r_[N.cfg['start_K'],np.zeros(N.nk-1),.5*np.log(K),row[:9],row[9]-.5*np.log(K)]
        if self.center:self.init[-1]=0.
        return np.r_[self.init[self.h],U.ravel()]
    def header(self,x):
        z=self.init.copy()
        z[self.h]=x[:self.nh]
        return z
    def map(self,x,der=False):
        N=self.N;z=self.header(x)
        if abs(z[-1])>4. or abs(z[N.ns-1])>3.:raise ValueError("pole")
        w=z[N.ns:N.ns+8]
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
        G[:,N.ns:N.ns+8]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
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

class Held:
    def __init__(self,cfg,st,rows,K,x):
        j=Joint(cfg,st,rows,K)
        self.N=N=j.N
        self.o=o=j.ims[2]
        self.k=N.ns
        a,b,c=j.unpack(x)
        self.s=a[:N.ns]
        self.A=j.ims[0].map(a)
        h,B=physical(j.ims[0],a)
        self.seed=np.stack([b[N.ns:],np.r_[o.init[N.ns],c[N.ns:]],np.r_[h[N.ns:],B.ravel()]])
    def check(self,x):
        y=self.o.map(x)
        return dict(**self.N.residual(self.A,y,False,False,True),turn=self.o.aux["turn"])
    def cost(self,x):
        o=self.o;Y=o.map(x)
        return np.sum(self.N.residual(self.A,Y,False)**2)+o.r@o.r
    def linear(self,x,mu):
        o=self.o;N=self.N;Y=o.map(x,True)
        v,d,h=N.deriv(self.A,Y,False)
        j1=np.einsum("ijkrp,jkrpa->irpa",d,o.Z)
        H,b=o.damping(mu)
        for s,(rr,ind,_) in enumerate(o.blocks):
            D=np.zeros((len(ind),len(ind)));e=np.zeros(len(ind))
            for j,row in enumerate(v):
                mask=np.ones_like(row[rr],dtype=bool) if j<3 else row[rr]>1.e-9
                if not mask.any():continue
                t,u=np.nonzero(mask)
                C=o.jac(s,j,d,t,u,j1,1,3 if j<5 else 6)
                D+=C.T@C
                e+=C.T@row[rr][mask]
            H[np.ix_(ind,ind)]+=D;b[ind]+=e
        y=cho_solve(cho_factor(H[self.k:,self.k:],lower=True,check_finite=False),b[self.k:],check_finite=False)
        return np.sum(v*v)+o.r@o.r,b[self.k:],np.r_[np.zeros(self.k),-y]
    def solve(self,x):
        start=time.monotonic()
        for order,(steps,mu,t,spec,guard,gw,sm) in enumerate(self.N.st['prices']):
            self.N.threshold=t;self.N.spec=spec;self.N.guard=guard;self.N.guard_w=gw;self.N.smoothing=sm
            for j in range(steps):
                try:v,g,dx=self.linear(x,mu)
                except np.linalg.LinAlgError:
                    mu*=7.
                    if mu>.1:raise
                    continue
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
                ratio=(v-w)/(-alpha*g@dx[self.k:])
                if alpha<.9 or ratio<.4:mu=min(.00051,mu*1.9)
                elif ratio>.81:mu=max(2.e-10,mu*.45)
                else:mu=max(2.e-10,mu*.92)
        return x
def walk(spec):
    side,sign=spec
    start=time.monotonic()
    obs=[Held(cfg,st,rows,K,x0) for st in cfg["fit"]]
    test=Held(cfg,cfg['check'],rows,K,x0)
    n=cfg["substeps"]
    i0=side if sign==1 else side+1
    i1=side+1 if sign==1 else side
    P=test.seed
    y=P[i0];z=P[i1]
    cur=[y.copy()]
    for j in range(1,n//2+1):
        f=j/n
        first=(1.-f)*y[0]+f*z[0]
        if j==1:a=y+f*(z-y)
        else:
            fac=min(.94,(y[0]-z[0])**2*6.)
            u=cur[-1]+fac*(cur[-1]-cur[-2])+(1.-fac)*(z-cur[-1])/(n-j+1)
            a=u
            for q in range(12):
                if np.min(1.+a[:8]@test.N.turn)>.065:break
                a=.5*(a+cur[-1]+(z-cur[-1])/(n-j+1))
        a[0]=first
        b=np.r_[test.s,a[1:]]
        for ob in obs:
            ob.o.init[ob.k]=first
            b=ob.solve(b)
        test.o.init[test.k]=first
        result=test.check(b)
        w=np.r_[first,b[test.k:]]
        cur.append(w)
        path=out/f"walk-{side}-{sign}-{j}.npz"
        np.savez_compressed(path,state=w)
        log("WALK",side=side,direction=sign,step=j,first=first,seconds=time.monotonic()-start,
            state=result,sha=hashlib.sha256(path.read_bytes()).hexdigest())
    return np.stack(cur)
def main():
    global cfg,rows,K,x0,out
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    prev=np.load(source,allow_pickle=False);x0=prev["x"]
    K=float(prev["K"]);rows=prev["rows"]
    assert len(rows)==37
    with mp.get_context('fork').Pool(4) as pool:
        T=pool.map(walk,[(i,s) for i in (0,1) for s in (1,-1)])
    test=Held(cfg,cfg["check"],rows,K,x0)
    def jets(v):
        test.o.init[test.k]=v[0]
        return test.o.map(np.r_[test.s,v[1:]])
    for i in range(2):
        A=jets(T[2*i][-1]);B=jets(T[2*i+1][-1])
        def diff(X,Y):
            D=X-Y
            return [float(np.max(np.sqrt(dot(d,d)))) for d in D]
        log("WALK_MATCH",side=i,first=[T[2*i][-1,0],T[2*i+1][-1,0]],difference=diff(A,B),
            average=test.N.residual(test.A,(A+B)/2,False,False,True))
    fields=np.vstack([T[0],T[1][::-1],T[2][1:],T[3][::-1]])
    path=out/'bridge.npz'
    np.savez_compressed(path,K=K,rows=rows,x=x0,field=fields)
    log("WALK_DATA",n=len(fields),sha=hashlib.sha256(path.read_bytes()).hexdigest())
    # Positive linear interpolation of coefficients on every segment.
    # Re-evaluate both exact boundary jets at every independent clock.
    a=Held(cfg,cfg["audit"],rows,K,x0)
    records=[];best={}
    def check(u,t):
        a.o.init[a.k]=u[0]
        data=a.check(np.r_[a.s,u[1:]])
        for k in ["peak","focus","height","cylinder"]:
            val=data[k]
            if k not in best or val[0]>best[k][0]:best[k]=val+[t]
        return data
    for j,(u,v) in enumerate(zip(fields,fields[1:])):
        data=[check(u+(v-u)*f,j+f) for f in np.linspace(0.,1.,cfg["audit"]["counts"]+1)]
        records.append([max(r["peak"][0] for r in data),max(r["focus"][0] for r in data)])
    log("WALK_AUDIT",best=best,segments=records)
if __name__=="__main__":main()
