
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
        self.ns=self.nk+2
        self.nw=cfg["waist"];self.nh=self.ns+self.nw+2
        self.L=L=cfg["length"];self.C=C=cfg["perimeter_scale"]
        a=np.array(cfg["knots"]);self.nseg=len(a)-1
        self.p=len(a)-2
        t=np.r_[[0.]*5,a,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.nv=len(st["off"])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),st["off"])).ravel()
        self.radial=1.-v[:,None]
        one=(np.arange(st['az']//2)+st['shift'])/st['az']
        base=np.r_[one,.5,1.-one[::-1]]
        extra=np.r_[0.,np.asarray(st.get("witness",[.031,.082,.145,.197,.251,.345,.402]))]
        self.phi=phi=np.r_[extra,base,1.-extra[::-1]]*np.pi/2
        self.mark_count=len(extra)
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.basis=[];self.seam=[];self.tail=[]
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.freq=4*np.arange(self.nk)
        self.kwaves=np.stack([np.cos(np.outer(self.freq,phi)+j*np.pi/2)*self.freq[:,None]**j for j in range(3)])
        self.turn=np.cos(np.outer(2*np.arange(1,self.nw+1),np.linspace(0.,np.pi/2,401)))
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
        S=z[1:self.ns];w=z[self.ns:self.ns+self.nw];H,b=z[self.ns+self.nw:self.nh]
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
        self.init=np.r_[0.,N.cfg['start_K'],np.zeros(N.nk-1),.5*np.log(K),row[:N.nw+1],row[N.nw+1]-.5*np.log(K)]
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
        if turn.min()<.024 or turn.max()>4.:raise ValueError("waist")
        if abs(z[0])>.27:raise ValueError('scale')
        scale=self.scale=np.exp(z[0])
        J,T,gap=N.seamjet(z)
        gap*=scale
        dJ=[];dT=[];dg=[]
        if der:
            for j in self.h:
                v=z.astype(complex);v[j]+=1.e-22j
                a,b,c=N.seamjet(v)
                dJ.append(a.imag*1.e22);dT.append(b.imag*1.e22);dg.append(c.imag*1.e22)
            dJ=np.stack(dJ);dT=np.stack(dT)
            dg=np.array(dg)*scale;dg[0]=gap
        body=x[self.nh:].reshape(N.p,-1)
        Y=[];Z=[]
        for j,(_,order) in enumerate(N.pairs):
            a=np.einsum("sr,scp->crp",N.seam[j],J[:,order])
            a+=np.einsum("i,icrp->crp",T,N.tail[j])
            for axis in range(3):a[axis]+=N.basis[j]@body@self.waves[j,axis]
            Y.append(scale*a)
            if der:
                b=np.einsum("sr,hscp->crph",N.seam[j],dJ[:,:,order])
                b+=np.einsum("hi,icrp->crph",dT,N.tail[j])
                b[...,0]=a
                Z.append(scale*b)
        self.aux=dict(scale=float(scale),gap=float(gap),waist=float(gap),mark=[0.,0.],turn=[float(turn.min()),float(turn.max())],w=w.tolist())
        ruler=.981*N.C*scale/N.cfg['R']
        lo=turn<.054;hi=turn>ruler
        r=np.r_[turn[lo]-.054,turn[hi]-ruler]
        G=np.zeros((len(r),N.nh))
        G[:,N.ns:N.ns+N.nw]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
        G[np.count_nonzero(lo):,0]=-ruler
        G=G[:,self.h]
        self.dg=G;self.extra=None
        if self.end:
            # Quarter shift in the material, -pi/2 rotation in the world.
            # For each marked label p apply all eight coordinate signs.
            # The average over this orbit is a true lower bound.
            cut=N.mark_count
            X=Y[0][:,:,:cut]
            L=Y[0][[1,0,2],:,-cut:][:,:,::-1]
            X=X.copy();L=L.copy();X[1,:,0]=0.;L[1,:,0]=0.
            delta=X-L
            dist=np.sqrt(dot(delta,delta))
            keep=np.all(X*L>=-1.e-18,axis=0)
            dist=np.where(keep,dist,0.)
            iv,jp=np.unravel_index(np.argmax(dist),dist.shape)
            self.aux["inside"]=float(dist[iv,jp])
            gradbody=np.zeros(x.size-self.nh)
            if dist[iv,jp]>gap:
                gap=dist[iv,jp]
                self.aux["gap"]=float(gap)
                self.aux["mark"]=[float(N.v[iv]),float(N.phi[jp])]
                if der:
                    u=delta[:,iv,jp]/gap
                    z=Z[0][:,iv,jp,:]-Z[0][[1,0,2],iv,-1-jp,:]
                    dg=u@z
                    r0=self.waves[0,:,:,jp]-self.waves[0,[1,0,2],:,-1-jp]
                    gradbody=scale*np.outer(N.basis[0][iv],u@r0).ravel()
            if gap<N.cfg["gap"]:
                wg=N.cfg.get("point_pressure",85.)
                r=np.r_[r,wg*(gap-N.cfg["gap"])]
                if der:self.extra=wg*np.r_[np.array(dg),gradbody]
        self.r=r
        self.Y=np.stack(Y)
        if der:self.Z=np.stack(Z)
        return self.Y

    def damping(self,mu):
        H=np.zeros((self.dim,self.dim))
        H[:self.nh,:self.nh]=np.diag(mu*(.006+np.sum(self.Z[1:3]**2,axis=(0,1,2,3))))
        for j,a in enumerate((0.,1.,1.,.000018,.000036,.000018)):
            if a:
                w=self.scale*self.waves[j]
                H[self.nh:,self.nh:]+=mu*a*np.kron(self.N.basis[j].T@self.N.basis[j],np.einsum("kip,kjp->ij",w,w))
        H[:self.nh,:self.nh]+=self.dg.T@self.dg
        H.flat[::self.dim+1]+=1.e-14
        b=np.zeros(self.dim);b[:self.nh]=self.dg.T@self.r[:len(self.dg)]
        if self.extra is not None:
            e=self.extra
            H+=np.outer(e,e)
            b+=e*self.r[-1]
        return H,b
    def jac(self,s,k,h,t,u,jets,i0,i1):
        rr,ids,P=self.blocks[s]
        B=np.zeros((len(u),P[0].shape[1],self.nm))
        for j in range(i0,i1):
            w=self.scale*self.waves[j]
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
        self.saved=[];self.chol=None
        v=0.;leaves=[];G=[]
        c=self.ims[0]
        for o,a in zip(self.ims,self.unpack(x)):
            Y=o.map(a,True)
            if o.center:
                A=Y;H,b=o.damping(mu);bb=b.copy()
            der=self.N.deriv(A,Y,o.end,o.center)
            v+=np.sum(der[0]**2)+o.r@o.r
            node=addlocal(c,o,der,H,b,mu)
            r0,d0,h0=der
            self.saved.append((r0[:3].copy(),d0[:5,1:3].copy(),h0[:5,1:3].copy(),o.scale))
            del r0,d0,h0,der
            if node is None:continue
            U,w,B=node
            G.append(w)
            T=cho_factor(U,lower=True,check_finite=False)[0]
            Z=solve_triangular(T,B.T,lower=True,check_finite=False)
            y=solve_triangular(T,w,lower=True,check_finite=False)
            H-=Z.T@Z
            leaves.append((T,Z,y))

        g=np.concatenate([b,*G])
        for T,Z,y in leaves:b-=Z.T@y
        self.chol=(cho_factor(H,lower=True,check_finite=False),leaves)
        u=-cho_solve(self.chol[0],b,check_finite=False)
        dx=np.concatenate([u,*[-solve_triangular(T,y+Z@u,lower=True,trans="T",check_finite=False) for T,Z,y in leaves]])
        return v,g,dx

def interpolation(size,t):
    # Physical interpolation, with both reflected and unreflected disk
    # derivatives at all Chebyshev-Lobatto controls.
    x=1.-2.*np.atleast_1d(t)
    V=np.polynomial.chebyshev.chebvander(x,size-1)
    k=np.arange(size)
    A=np.cos(np.pi*np.outer(k,k)/(size-1))*2./(size-1)
    A[[0,-1]]*=.5;A[:,[0,-1]]*=.5
    return V@A


def outer(u,v):
    return np.cross(u,v,axis=0)

def ev(Y,Z):
    # Eigenvalues of Z relative to Y and their differential with
    # respect to Z. Return gradients with the cross term doubled.
    a,b,c=Y;l,m,n=Z
    D=a*c-b*b
    u=1./np.sqrt(a);v=-b/np.sqrt(a*D);w=np.sqrt(a/D)
    x=l*u*u;y=u*(l*v+m*w);z=l*v*v+2*m*v*w+n*w*w
    h=.5*(x+z);p=.5*(x-z)
    r=np.sqrt(p*p+y*y+1.e-28)
    def pull(f,g):
        i=.5*(f+g);j=.5*(f-g)/r
        d=i+j*p;e=j*y;k=i-j*p
        return d*u*u+2*e*u*v+k*v*v,2*(e*u*w+k*v*w),k*w*w
    return h+r,h-r,pull

# Joint physical clock using a Cholesky factor of the collocated
# metric equations as a preconditioner for the dense time objective.

import ctypes,subprocess,tempfile
def build_price():
    with tempfile.TemporaryDirectory() as path:
        dst=Path(path)/"work.so"
        src=r"""
#include <cmath>
#include <algorithm>
#include <omp.h>
struct Vec{
 double x,y,z;
};
static inline Vec operator+(Vec x,Vec y){return {x.x+y.x,x.y+y.y,x.z+y.z};}
static inline Vec operator-(Vec x,Vec y){return {x.x-y.x,x.y-y.y,x.z-y.z};}
static inline Vec operator*(double t,Vec x){return {t*x.x,t*x.y,t*x.z};}
static inline double dot(Vec x,Vec y){return x.x*y.x+x.y*y.y+x.z*y.z;}
static inline Vec cross(Vec x,Vec y){return {x.y*y.z-x.z*y.y,x.z*y.x-x.x*y.z,x.x*y.y-x.y*y.x};}
struct Eigen{
 double u,v,w,p,y,r,hi,lo;
 Eigen(Vec Y,Vec Z){
    double D=Y.x*Y.z-Y.y*Y.y;
    u=1./std::sqrt(Y.x);v=-Y.y/std::sqrt(Y.x*D);w=std::sqrt(Y.x/D);
    double x=Z.x*u*u,z=Z.x*v*v+2*Z.y*v*w+Z.z*w*w;
    y=u*(Z.x*v+Z.y*w);
    p=(x-z)*.5;r=std::sqrt(p*p+y*y+1.e-28);
    hi=(x+z)*.5+r;lo=(x+z)*.5-r;
 }
 Vec pull(double f,double g){
    double a=(f+g)*.5,b=(f-g)*.5/r;
    double d=a+b*p,e=b*y,k=a-b*p;
    return {d*u*u+2*e*u*v+k*v*v,2*(e*u*w+k*v*w),k*w*w};
 }
};
static constexpr int size=32;
extern "C" double field(int n,int nt,int power,double R,double threshold,double margin,double fw,
         double ball,const double *F,const double *H,const double *Q,const double *weight,
         const double *radial,double *adj){
    constexpr int M=19;
    double energy=0.;int bad=0;
    #pragma omp parallel for num_threads(4) reduction(+:energy) reduction(|:bad) schedule(static)
    for(int p0=0;p0<n;p0+=size){
        int b=std::min(n-p0,size);
        alignas(64) double A[18][M][size],Z[18][M][size],X[18][size],G[18][size];
        Vec W[size],sum[size];
        for(int i=0;i<18;i++)for(int j=0;j<M;j++){
            int pos=(i*M+j)*n+p0;
            for(int k=0;k<size;k++){A[i][j][k]=(k<b)?F[pos+k]:0.;Z[i][j][k]=0.;}
        }
        for(int k=0;k<b;k++){int q=p0+k;W[k]={Q[q],Q[n+q],Q[2*n+q]};sum[k]={};}
        auto term=[&](double x,double w){
            if(x<=0.)return 0.;
            double d=x*w*1000.,a=1.;
            for(int j=0;j<power-1;j++)a*=d;
            energy+=a*d/power;return a*w*1000.;
        };
        for(int t=0;t<nt;t++){
            for(int i=0;i<18;i++){
                std::fill_n(X[i],size,0.);
                for(int j=0;j<M;j++){
                    double u=H[t*M+j];
                    #pragma omp simd
                    for(int k=0;k<size;k++)X[i][k]+=u*A[i][j][k];
                }
            }
            bool active=false;
            for(int k=0;k<b;k++){
                auto at=[&](int i)->Vec{return {X[i][k],X[i+1][k],X[i+2][k]};};
                Vec pos=at(0),U=at(3),V=at(6),B=at(9),C=at(12),D=at(15);
                Vec P={dot(U,U),dot(U,V),dot(V,V)};
                double ar=std::sqrt(P.x*P.z-P.y*P.y);
                if(!(ar>.0625)){bad=1;continue;}
                Vec N=(1./ar)*cross(V,U);
                Eigen e(W[k],P),f(P,{-R*dot(N,B),-R*dot(N,C),-R*dot(N,D)});
                double h=radial[p0+k];
                double l=term(e.hi-1.-threshold,1.),m=-term(1.-e.lo-threshold,1.);
                double r=term(f.hi-margin,fw),s=-term(-f.lo-margin,fw);
                double up=-term(.062-U.z/h,.43)/h;
                double cyl=(pos.x*N.x+pos.y*N.y-R*(N.x*N.x+N.y*N.y))/(h*h);
                double y=-term(.104-cyl,.21)/(h*h);
                double rad=t==0?std::sqrt(dot(pos,pos)):1.;
                double q=t==0?term(rad-ball,5.)/rad:0.;
                if((l==0.)&&(m==0.)&&(r==0.)&&(s==0.)&&(up==0.)&&(y==0.)&&(q==0.)){
                    for(int i=0;i<18;i++)G[i][k]=0.;
                    continue;
                }
                active=true;
                Vec K=e.pull(l,m)+f.pull(-f.hi*r,-f.lo*s);
                sum[k]=sum[k]+e.pull(-e.hi*l,-e.lo*m);
                Vec T=f.pull(r,s);
                Vec n=-R*(T.x*B+T.y*C+T.z*D)+y*Vec{pos.x-2*R*N.x,pos.y-2*R*N.y,0.};
                Vec u=(1./ar)*(n-dot(n,N)*N);
                auto put=[&](int i,Vec v){G[i][k]=v.x;G[i+1][k]=v.y;G[i+2][k]=v.z;};
                put(0,q*pos+y*Vec{N.x,N.y,0.});
                put(3,2*K.x*U+K.y*V+Vec{0.,0.,up}+cross(u,V));
                put(6,2*K.z*V+K.y*U+cross(U,u));
                put(9,(-R*T.x)*N);put(12,(-R*T.y)*N);put(15,(-R*T.z)*N);
            }
            if(active)for(int i=0;i<18;i++)for(int j=0;j<M;j++){
                double u=H[t*M+j];
                #pragma omp simd
                for(int k=0;k<b;k++)Z[i][j][k]+=u*G[i][k];
            }
        }
        for(int i=0;i<3;i++)for(int j=0;j<M;j++)for(int k=0;k<b;k++){
            Vec S=sum[k];double u=A[i+3][j][k],v=A[i+6][j][k];
            Z[i+3][j][k]+=weight[j]*(2*S.x*u+S.y*v);
            Z[i+6][j][k]+=weight[j]*(2*S.z*v+S.y*u);
        }
        for(int i=0;i<18;i++)for(int j=0;j<M;j++){
            int pos=(i*M+j)*n+p0;
            for(int k=0;k<b;k++)adj[pos+k]=Z[i][j][k];
        }
    }
    return bad?-1.:energy;
}
"""
        subprocess.run(["g++","-O3","-fno-math-errno","-ffp-contract=off","-march=native","-std=c++20","-fopenmp","-fPIC","-shared","-x","c++","-","-o",str(dst)],input=src,text=True,check=True)
        test=ctypes.CDLL(str(dst)).field
    test.argtypes=[ctypes.c_int]*3+[ctypes.c_double]*5+[ctypes.c_void_p]*6
    test.restype=ctypes.c_double
    return test
native_price=build_price()

class Arrow(Joint):
    def build(self,x,st):
        N=self.N
        N.threshold=st["metric"];N.spec=st["spec"]
        N.guard=st["guard"];N.guard_w=st["guard_w"];N.smoothing=.001
        v,g,d=self.linear(x,st["mu"])
        self.saved=[]
        self.origin=x.copy()
        self.pscale=st["scale"]
        n=st["nt"]
        self.times=np.unique(np.r_[.5*(1.-np.cos(np.arange(n+1)*np.pi/(2*n))),st["times"]])
        self.T=interpolation(2*len(self.ims)-1,self.times)
        assert np.max(abs(N.phi+N.phi[::-1]-np.pi/2))<1.e-13
        log("ARROW_FACTOR",x=len(x),nodes=len(self.times),v=float(v),norm=float(np.linalg.norm(d)),np=len(N.phi),nr=len(N.v))
    def direct(self,z):
        from scipy.linalg import solve_triangular
        (L,_),leaves=self.chol
        u=solve_triangular(L,z[:self.pivot],lower=True,trans="T",check_finite=False)
        i=self.pivot;fields=[u]
        for B,J,_ in leaves:
            y=z[i:i+len(B)]-J@u
            fields.append(solve_triangular(B,y,lower=True,trans="T",check_finite=False))
            i+=len(B)
        assert i==len(z)
        return self.origin+self.pscale*np.concatenate(fields)
    def adjoint(self,g):
        from scipy.linalg import solve_triangular
        (L,_),leaves=self.chol
        c=g[:self.pivot].copy();out=[]
        i=self.pivot
        for B,J,_ in leaves:
            h=solve_triangular(B,g[i:i+len(B)],lower=True,check_finite=False)
            c-=J.T@h
            out.append(h);i+=len(B)
        c=solve_triangular(L,c,lower=True,check_finite=False)
        return self.pscale*np.concatenate([c,*out])
    def transpose(self,o,G):
        h=np.einsum('jcrph,jcrp->h',o.Z,G,optimize=True)
        B=np.zeros((o.N.p,o.nm))
        for j in range(6):
            T=sum(G[j,i]@o.waves[j,i].T for i in range(3))
            B+=o.scale*(o.N.basis[j].T@T)
        return np.r_[h,B.ravel()]
    def flip(self,Y):
        Z=Y[:,[1,0,2],:,:,::-1].copy()
        Z[[2,4]]*=-1
        return Z
    def cost_grad(self,z,args,detail=False,native=True):
        x=self.direct(z);parts=list(self.unpack(x));N=self.N
        m=len(self.ims)-1;R=self.cfg["R"]
        power,threshold,margin,fw=args
        unit=.001
        energy=0.
        def term(v,weight):
            nonlocal energy
            P=np.maximum(v*(weight/unit),0.)
            Q=P**(power-1)
            energy+=np.sum(P*Q)/power
            return Q*(weight/unit)
        F=[o.map(q,not detail) for o,q in zip(self.ims,parts)]
        ref=F[0]
        controls=np.stack(F[1:]+F[:1],axis=2)
        fields=np.concatenate([controls,self.flip(controls[:,:,m-1::-1])],axis=2)
        u=self.cfg["fraction"]
        w=np.full(2*m+1,u/(2*m));w[0]*=.5;w[-1]*=.5;w[m]+=1.-u
        # Positive tensor on the same material disk, independent of time.
        G=np.einsum("ikrp,k->irp",gram(fields),w)
        base=fields.reshape(6,3,2*m+1,-1)
        grad=np.zeros_like(fields) if not detail else None
        peak={}
        if not detail and native:
            az=len(N.phi)
            arrays=[np.ascontiguousarray(M,dtype=float) for M in [fields,self.T,G,w,np.repeat(N.radial[:,0],az)]]
            grad=np.zeros_like(arrays[0])
            assert arrays[1].shape==(len(self.times),19) and arrays[0].shape==(6,3,19,len(N.v),az)
            energy=native_price(az*len(N.v),len(self.times),power,R,threshold,margin,fw,self.cfg["outer"],
                *[M.ctypes.data for M in arrays+[grad]])
            if energy<0.:raise ValueError("nonimmersion")
        for i0 in range(0,len(self.T) if detail or not native else 0,10):
            h=self.T[i0:i0+10]
            T=(h@base).reshape(6,3,len(h),len(N.v),len(N.phi))
            X,U,V,B,C,D=T
            a,b,c=dot(U,U),dot(U,V),dot(V,V)
            ar=np.sqrt(np.maximum(a*c-b*b,1.e-16))
            if ar.min()<.0625:raise ValueError("time immersion")
            normal=outer(V,U)/ar
            gh,gl,proj=ev(G,(a,b,c))
            II=[-R*dot(normal,P) for P in (B,C,D)]
            kh,kl,kproj=ev((a,b,c),II)
            cyl=(dot(X[:2],normal[:2])-R*dot(normal[:2],normal[:2]))/N.radial**2
            up=U[2]/N.radial
            if i0==0:rad=np.sqrt(dot(X[:,0],X[:,0]))
            if detail:
                for name,w in [("metric",np.maximum(gh-1.,1.-gl)),("focus",np.maximum(kh,-kl)),
                            ("cylinder",-cyl),("vertical",-up)]+([("radius",rad[None])] if i0==0 else []):
                    i,j,k=np.unravel_index(np.argmax(w),w.shape)
                    if not name in peak or w[i,j,k]>peak[name][0]:
                        peak[name]=[float(w[i,j,k]),float(self.times[i0+i]),float(N.v[j]),float(N.phi[k])]
                continue
            p=term(gh-1.-threshold,1.)
            q=-term(1.-gl-threshold,1.)
            r=term(kh-margin,fw);s=-term(-kl-margin,fw)
            A,E,H=[l+j for l,j in zip(proj(p,q),kproj(-kh*r,-kl*s))]
            dU=2*A*U+E*V;dV=2*H*V+E*U
            f,g,j=kproj(r,s)
            dn=-R*(f*B+g*C+j*D)
            dX=np.zeros_like(X)
            dU[2]-=term(.062-up,.43)/N.radial
            z0=-term(.104-cyl,.21)/N.radial**2
            dX[:2]+=z0*normal[:2]
            dn[:2]+=z0*(X[:2]-2*R*normal[:2])
            if i0==0:dX[:,0]+=term(rad-self.cfg["outer"],5.)*X[:,0]/rad
            dt=(dn-normal*dot(normal,dn))/ar
            dU+=outer(dt,V);dV+=outer(U,dt)
            J=np.stack([dX,dU,dV,-R*f*normal,-R*g*normal,-R*j*normal])
            grad+=(h.T@J.reshape(6,3,len(h),-1)).reshape(grad.shape)
            l,b0,c0=[np.sum(t,axis=0) for t in proj(-gh*p,-gl*q)]
            grad[1]+=w[None,:,None,None]*(2*l*fields[1]+b0*fields[2])
            grad[2]+=w[None,:,None,None]*(2*c0*fields[2]+b0*fields[1])
        if detail:
            return dict(**peak,waist=min(u.aux['turn'][0] for u in self.ims),
                gap=self.ims[1].aux['gap'],mark=self.ims[1].aux['mark'],scale=self.ims[0].scale)
        grad[:,:,:m]+=self.flip(grad[:,:,:m:-1])
        d=[]
        for i,o in enumerate(self.ims):
            j=m if i==0 else i-1
            u=self.transpose(o,grad[:,:,j]);k=len(o.dg)
            if k:
                z0=term(abs(o.r[:k]),.22)*np.sign(o.r[:k])
                u[:o.nh]+=o.dg.T@z0
            if o.extra is not None:
                u+=o.extra*term(-o.r[-1],.22)*(-1.)
            if i:
                d[0][:N.ns]+=u[:N.ns]
                u=u[N.ns:]
            d.append(u)
        val=(power*energy+1.e-45)**(1./power)
        return val,self.adjoint(np.concatenate(d))/(val**(power-1))

def price(cfg,rows,K,x,count):
    from types import SimpleNamespace
    st=cfg["check"]
    obj=Arrow(cfg,st,rows,K)
    obj.times=(1.-np.cos(.5*np.pi*np.arange(count+1)/count))/2
    obj.T=interpolation(19,obj.times)
    obj.direct=lambda v:v
    check=obj.cost_grad(x,(4,.001,.97,.21),True)
    log("ARROW_AUDIT",clocks=len(obj.times),angles=len(obj.N.phi),radii=len(obj.N.v),motion=check)
    return check

def main():
    from scipy.optimize import minimize
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    prev=np.load(source,allow_pickle=False)
    K=float(prev["K"]);saved=prev["rows"]
    assert len(saved)==19
    rows=saved.copy()
    rows[18]=rows[9]
    init=Joint(cfg,cfg["fit"][0],rows,K)
    x=prev['x'].copy()
    assert x.shape==init.x.shape
    start=time.monotonic()
    log("ARROW_INITIAL",n=len(x),shared=x[:init.N.ns].tolist(),disks=init.audit(x))
    first=price(cfg,rows,K,x,cfg["count"])
    assert first["metric"][0]<.00225 and first["focus"][0]<1.025
    for k,st in enumerate(cfg["fit"]):
        control=Arrow(cfg,st,rows,K)
        control.build(x,st)
        z=np.zeros_like(x)
        for steps,*args in st["prices"]:
            def fun(v):
                try:return control.cost_grad(v,args)
                except ValueError:return 1.e6+float(v@v),2*v
            c,g=fun(z);assert c<1.e5
            if args==st["prices"][0][1:]:
                v,h=control.cost_grad(z,args,False,False)
                test=float(np.linalg.norm(g-h)/np.linalg.norm(h))
                log("MATRIX_CHECK",value=abs(v-c),gradient=test)
                assert abs(v-c)<1.e-7*max(abs(v),1.) and test<1.e-6
            u=g/np.linalg.norm(g)
            errors=[]
            for h in [.001,.00003,.000001]:
                diff=(fun(z+h*u)[0]-fun(z-h*u)[0])/(2*h)
                errors.append(float(abs(diff-g@u)/max(1.e-9,abs(g@u))))
            log("ARROW_DERIV",errors=errors,start=float(c))
            assert min(errors)<.003
            seq=[0]
            def callback(v):
                seq[0]+=1
                if seq[0]%35==0:log("ARROW_STEP",index=seq[0],check=control.cost_grad(v,args,True),seconds=time.monotonic()-start)
            result=minimize(fun,z,jac=True,method="L-BFGS-B",callback=callback,options=dict(maxiter=steps,maxcor=56,ftol=1.e-13,gtol=1.e-10,maxls=36))
            z=result.x
            log("ARROW_PASS",steps=result.nit,end=float(result.fun),reason=str(result.message),check=control.cost_grad(z,args,True),seconds=time.monotonic()-start)
        x=control.direct(z)
        # The packed x vector contains every moving first harmonic too.
        dst=out/f"arrow-{k}.npz"
        np.savez_compressed(dst,x=x,rows=rows,K=K)
        check=price(cfg,rows,K,x,cfg["count"])
        log("ARROW_END",index=k,shared=x[:control.N.ns].tolist(),check=check,sha=hashlib.sha256(dst.read_bytes()).hexdigest(),seconds=time.monotonic()-start)
        del control
if __name__=="__main__":main()
