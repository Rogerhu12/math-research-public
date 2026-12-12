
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
        sites=np.asarray(st["sites"]);self.nseg=len(sites)-1
        self.v=v=(sites[:-1,None]+np.outer(np.diff(sites),st["off"])).ravel()
        self.radial=1.-v[:,None]
        one=(np.arange(st['az']//2)+st.get('shift',.5))/st['az']
        base=np.r_[one,.5,1.-one[::-1]]
        extra=np.r_[0.,np.asarray(st.get("witness",[.031,.082,.145,.197,.251,.345,.402]))]
        self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)
        self.mark_count=1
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
        if getattr(self,'watch',False) and not np.iscomplexobj(Y):
            cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
            m=np.array([max(np.max(hi)-1.,1.-np.min(lo)),max(np.max(kh),-np.min(kl)),
                -np.min(vert),-np.min(cyl),np.max(rad) if initial else 0.])
            self.report=np.maximum(self.report,m)
        def pos(z,h=None):
            if h is None:h=self.smoothing
            d=.5*(z+np.sqrt(z*z+h*h))
            return d
        t=self.threshold;spec=self.spec
        r=[e-1.,f,g-1.,spec*pos(hi-1.-t,.038*t),spec*pos(1.-lo-t,.038*t)] if not center else []
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.057-vert)])
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.000008))
        return np.stack(r)
    def deriv(self,A,Y,initial,center=False):
        r=self.residual(A,Y,initial,center)
        d=np.zeros((len(r),*Y.shape))

        y=Y.astype(complex);a=A.astype(complex)
        for j in range(int(not initial),6):
            for k in range(3):
                y[j,k]+=1.e-21j
                d[:,j,k]=self.residual(A,y,initial,center).imag*1.e21
                y[j,k]=Y[j,k]
        return r,d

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
        if turn.min()<.047 or turn.max()>4.:raise ValueError("waist")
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
        ruler=.976*N.C*scale/N.cfg['R']
        lo=turn<.074;hi=turn>ruler
        r=np.r_[turn[lo]-.074,turn[hi]-ruler]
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
def interpolation(size,t):
    # Physical interpolation, with both reflected and unreflected disk
    # derivatives at all Chebyshev-Lobatto controls.
    x=1.-2.*np.atleast_1d(t)
    V=np.polynomial.chebyshev.chebvander(x,size-1)
    k=np.arange(size)
    A=np.cos(np.pi*np.outer(k,k)/(size-1))*2./(size-1)
    A[[0,-1]]*=.5;A[:,[0,-1]]*=.5
    return V@A



def elevate(old,knots,series,n,new):
    m=len(series)-1
    t=np.r_[[0.]*5,old,[1.]*5]
    z=BSpline(t,np.pad(series.transpose(1,0,2,3),((0,0),(0,0),(0,0),(0,n-series.shape[-1]))),5)
    for v in knots[1:-1]:
        if v not in old:z=z.insert_knot(v)
    assert np.all(z.t==np.r_[[0.]*5,knots,[1.]*5]) and new>=m
    B=z.c.transpose(1,0,2,3)
    Y=reverse_fields(B[-2::-1])
    T=(1.-np.cos(np.pi*np.arange(new+1)/(2*new)))*.5
    V=np.concatenate([B,Y])
    Q=interpolation(2*m+1,T)@V.reshape(2*m+1,-1)
    return Q.reshape(new+1,*B.shape[1:])

def boundary(knots,n):
    # Independent increments are converted to all coefficients. Use
    # the Greville abscissae for the linear one-sided endpoint jets.
    p=len(knots)+4
    K=np.arange(3*n*p).reshape(p,3,n)
    i=[];j=[];v=[];k=0
    def column(*args):
        nonlocal k
        for row,val in args:
            i.append(row);j.append(k);v.append(val)
        k+=1
    for a in range(2):
        for q in range(n):
            column((K[0,a,q],1.),(K[1,a,q],1.))
            column((K[2,a,q],1.))
    r=(knots[1]+knots[2])/knots[1]
    for q in range(n):column((K[1,2,q],1.),(K[2,2,q],r))
    for key in K[3:-3].ravel():column((key,1.))
    # At the pole the planar linear terms are the frequency-one
    # terms, the height has unrestricted constant and quadratic jets.
    r=(2.-knots[-2]-knots[-3])/(1.-knots[-2])
    for a in range(2):column((K[-2,a,0],1.),(K[-3,a,0],r))
    column((K[-1,2,0],1.),(K[-2,2,0],1.),(K[-3,2,0],1.))
    for q in [0,1]:column((K[-3,2,q],1.))
    P=sp.csr_matrix((v,(i,j)),shape=(K.size,k))
    mark=np.zeros(K.size)
    mark[K[0,0]]=1.;mark[K[0,1]]=-(-1.)**np.arange(n)
    return P,P.T@mark

class Movie:
    def __init__(self,cfg,x,rows,K,st,knots,n,ticks):
        self.st=st;self.knots=knots;self.ticks=ticks
        self.n=n;self.block=b=3*n
        sites=st.get("sites",knots)
        raw=Joint(cfg,dict(st,sites=sites),rows,K)
        self.N=N=raw.N
        maps=[o.map(u) for o,u in zip(raw.ims,raw.unpack(x))]
        self.A=maps[0]
        half=np.stack(maps[1:]+maps[:1],axis=0)
        flip=half[-2::-1][:,:,[1,0,2],:,::-1].copy()
        flip[:,[2,4]]*=-1.
        self.field=np.concatenate([half,flip]).reshape(19,-1)
        self.P,self.mark=boundary(knots,n)
        t=np.r_[[0.]*5,knots,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.rad=[];self.wave=[]
        for i,j in N.pairs:
            scale=N.L**(-i)*(N.C*N.radial)**(-j)
            self.rad.append(B(N.v,i)*scale)
            arr=[]
            for axis in range(3):
                f=2*np.arange(n)+int(axis!=2)
                arr.append(np.cos(np.outer(f,N.phi)+(j-int(axis==1))*np.pi/2)*f[:,None]**j)
            self.wave.append(np.stack(arr))
        self.span=[]
        self.band=0
        for s in range(len(sites)-1):
            a=s*N.nv;rr=slice(a,a+N.nv)
            z=np.flatnonzero(np.any(self.rad[0][rr]!=0.,axis=0))
            assert len(z)<=6 and np.all(np.diff(z)==1)
            strip=self.P[b*z[0]:b*(z[-1]+1)]
            ix=np.unique(strip.indices)
            self.band=max(self.band,ix[-1]-ix[0]+1)
            self.span.append((rr,ix,[a[rr][:,z] for a in self.rad],strip[:,ix]))
        self.gramW=[sp.block_diag([t@t.T for t in w]).toarray() for w in self.wave]
    def shift(self,U):
        return np.stack([np.stack([W@U[:,i,:]@M[i] for i in range(3)]) for W,M in zip(self.rad,self.wave)])
    def base(self,j):
        if j==self.ticks:return self.A
        t=.5*(1.-np.cos(.5*np.pi*j/self.ticks))
        return (interpolation(19,t)@self.field).reshape(self.A.shape)

    def precondition(self,idx,B,mu):
        from scipy.linalg import cholesky_banded
        size=self.P.shape[1]
        U=np.zeros((self.band,size),order="F");h=np.zeros(size)
        reg=[.0,1.,1.,.000009,.000018,.000009]
        Q=self.shift(B)

        Y=self.base(idx)+Q
        f,g=self.N.deriv(Y,Y,idx==0,False)
        samples=[(1.,1.,Y,f,g)]
        for rr,ix,P,strip in self.span:
            L=strip.shape[0]
            D=np.zeros((L,L));d=np.zeros(L)
            for e,z,u in zip(reg,self.gramW,P):
                if e:D+=mu*e*np.kron(u.T@u,z)
            for s,c,Y,f,g in samples:
                for j,r in enumerate(f):
                    mask=np.ones_like(r[rr],bool) if j<3 else r[rr]>1.e-10
                    if not mask.any():continue
                    i,k=np.nonzero(mask)
                    rows=range(1,3) if j<5 else ([1] if j==7 else ([0] if j==8 else range(1,6)))
                    A=0.
                    for l in rows:
                        v=g[j,l,:,rr][:,i,k].T
                        Y0=(self.wave[l][:,:,k].transpose(2,0,1)*v[:,:,None]).reshape(len(k),-1)
                        A=A+P[l][i,:,None]*Y0[:,None,:]
                    A=A.reshape(len(k),L)
                    D+=c*s*s*(A.T@A)
                    d+=c*s*(r[rr][mask]@A)
            h[ix]+=strip.T@d
            D=strip.T@(strip.T@D).T
            for j,t in enumerate(ix):U[ix[j:]-t,t]+=D[j:,j]
        U[0]+=1.e-13
        Z=cholesky_banded(U,overwrite_ab=True,lower=True,check_finite=False)

        return Z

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
def build_price(count):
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
        src=src.replace("constexpr int M=19;",f"constexpr int M={count};")
        subprocess.run(["g++","-O3","-fno-math-errno","-ffp-contract=off","-march=native","-std=c++20","-fopenmp","-fPIC","-shared","-x","c++","-","-o",str(dst)],input=src,text=True,check=True)
        test=ctypes.CDLL(str(dst)).field
    test.argtypes=[ctypes.c_int]*3+[ctypes.c_double]*5+[ctypes.c_void_p]*6
    test.restype=ctypes.c_double
    return test



from scipy.linalg.blas import dtbsv
def reverse_fields(B):
    M=B[:,:,[1,0,2]].copy()
    M*=(-1.)**np.arange(B.shape[-1])
    return M
def flip(Y):
    Z=Y[:,[1,0,2],:,:,::-1].copy()
    Z[[2,4]]*=-1
    return Z

class Global(Movie):
    def start(self,U,test=False):
        st=self.st;T=self.ticks;N=self.N
        F=self.field.reshape(19,*self.A.shape).transpose(1,2,0,3,4)
        w=np.full(19,N.cfg["fraction"]/18)
        w[0]*=.5;w[-1]*=.5;w[9]+=1.-N.cfg["fraction"]
        self.reference=np.ascontiguousarray(np.einsum("ikrp,k->irp",gram(F),w))
        self.initial=F[:,:,0]
        Y=interpolation(19,.5*(1.-np.cos(.5*np.pi*np.arange(T+1)/T)))@self.field
        self.colloc=Y.reshape(T+1,*self.A.shape)
        self.offset=U
        self.pscale=.001
        self.shape=(T+1,self.P.shape[1])
        assert np.max(abs(U[-1:]-reverse_fields(U[-1:])))<1.e-10
        if test:
            n=N.cfg["count"]
            self.times=.5*(1.-np.cos(.5*np.pi*np.arange(n+1)/n))
        else:
            n=st["nt"]
            self.times=np.unique(np.r_[.5*(1.-np.cos(.5*np.pi*np.arange(n+1)/n)),st["times"]])
            N.guard=st['guard'];N.guard_w=st['guard_w'];N.smoothing=.00042
            N.spec=0.;N.threshold=.0004
            self.factors=[self.precondition(i,U[i],st["mu"]) for i in range(T+1)]
            self.markdir=self.invert(0,self.mark,0)
            self.markdir/=np.linalg.norm(self.markdir)
            self.native=build_price(2*T+1)
            log("VOLUME_FACTOR",degrees=[T*2,len(self.knots),self.n],
                clock=len(self.times),variables=int(np.prod(self.shape)),seconds=time.monotonic()-started)
        self.T=np.ascontiguousarray(interpolation(2*T+1,self.times))
        self.w=np.zeros(2*T+1)
        self.axis=np.repeat(N.radial[:,0],len(N.phi))
    def invert(self,i,v,trans):
        A=self.factors[i]
        return dtbsv(self.band-1,A,v,lower=1,trans=trans,diag=0)
    def project(self,x):
        return x-self.markdir*(self.markdir@x)
    def expand(self,z):
        B=self.offset.copy()
        for i,y in enumerate(z.reshape(self.shape)):
            if i==0:y=self.project(y)
            Y=self.P@self.invert(i,y,1)
            B[i]+=self.pscale*Y.reshape(B[i].shape)
        B[-1:]=(B[-1:]+reverse_fields(B[-1:]))*.5
        return B
    def gather(self,Q):
        T=self.ticks
        Q[:,:,:T]+=flip(Q[:,:,:T:-1])
        g=np.zeros(self.shape)
        for i in range(T+1):
            V=np.zeros_like(self.offset[i])
            for j in range(6):
                for k in range(3):V[:,k]+=self.rad[j].T@Q[j,k,i]@self.wave[j][k].T
            if i==T:V=(V+reverse_fields(V[None])[0])*.5
            w=self.invert(i,self.P.T@V.ravel(),0)
            g[i]=self.project(w) if i==0 else w
        return self.pscale*g.ravel()
    def evaluate(self,U):
        m=self.ticks
        N=self.N
        F=np.empty((6,3,2*m+1,len(N.v),len(N.phi)))
        for i,y in enumerate(U):
            X=self.colloc[i]+self.shift(y)
            F[:,:,i]=X
            if i<m:F[:,:,2*m-i]=flip(X[:,:,None])[:,:,0]
        return F
    def exposure(self,U,args):
        power,threshold,margin,fw=args
        F=self.evaluate(U)
        g=np.empty_like(F)
        items=[F,self.T,self.reference,self.w,self.axis,g]
        N=self.N
        E=self.native(len(self.axis),len(self.T),power,N.cfg['R'],threshold,margin,fw,N.cfg['outer'],
            *[p.ctypes.data for p in items])
        if E<0.:return -1.,None
        return E,self.gather(g)
    def cost(self,z,args):
        U=self.expand(z)
        power=args[0]
        E,g=self.exposure(U,args)
        E2,g2=self.rim.exposure(U,args)
        E3,g3=self.polar.exposure(U,args)
        if min(E,E2,E3)<0.:return 1.e6+float(z@z),2*z
        v=(power*(E+E2+E3)+1.e-45)**(1./power)
        return v,(g+g2+g3)/(v**(power-1))
    def attach(self,cfg,x,rows,K,knots,n,m,U):
        # Additional independent angle/time rows on the scaled first meridian span.
        st=dict(sites=[v for v in knots if v<=cfg['knots'][1]],az=cfg["edge_az"],off=cfg["edge"])
        self.rim=Z=Global(dict(cfg,count=cfg['edge_nt']),x,rows,K,st,knots,n,m)
        Z.start(U,True)
        for key in ['band','factors','native','markdir']:
            setattr(Z,key,getattr(self,key))
        pst=dict(sites=[v for v in knots if v>=.948],az=cfg["cap_az"],off=cfg["cap_v"])
        self.polar=P=Global(dict(cfg,count=cfg['cap_nt']),x,rows,K,pst,knots,n,m)
        P.start(U,True)
        for key in ['band','factors','native','markdir']:
            setattr(P,key,getattr(self,key))
        log("POLAR",sites=len(P.axis),clock=len(P.T),angular=pst["az"],top=P.inspect(U))
        log("EXPOSURE",sites=len(Z.axis),clock=len(Z.T),angular=st['az'],top=Z.inspect(U))

    def inspect(self,U):
        m=self.ticks
        Y=self.evaluate(U)
        fields=Y.reshape(6,3,2*m+1,-1)
        N=self.N;R=N.cfg["R"]
        peak={}
        for i in range(0,len(self.T),6):
            h=self.T[i:i+6]
            T=(h@fields).reshape(6,3,len(h),len(N.v),len(N.phi))
            X,A,B,C,D,E=T
            a,b,c=dot(A,A),dot(A,B),dot(B,B)
            n=outer(B,A)/np.sqrt(a*c-b*b)
            gh,gl,_=ev(self.reference,(a,b,c))
            kh,kl,_=ev((a,b,c),[-R*dot(n,t) for t in (C,D,E)])
            cyl=(dot(X[:2],n[:2])-R*dot(n[:2],n[:2]))/N.radial**2
            items=[('metric',np.maximum(gh-1.,1.-gl)),('focal',np.maximum(kh,-kl)),('height',-A[2]/N.radial),('cylinder',-cyl)]
            if i==0:
                items.append(('radius',np.sqrt(dot(X[:,:1],X[:,:1]))))
                gap=float(X[0,0,0,0]-X[1,0,0,-1])
            for key,V in items:
                j,k,l=np.unravel_index(np.argmax(V),V.shape)
                if key not in peak or V[j,k,l]>peak[key][0]:
                    peak[key]=[float(V[j,k,l]),float(self.times[i+j]),float(N.v[k]),float(N.phi[l])]
        return dict(gap=gap,**peak)
    def solve(self):
        from scipy.optimize import minimize
        z=np.zeros(int(np.prod(self.shape)))
        for count,*args in self.st["prices"]:
            def fun(x):return self.cost(x,args)
            v,g=fun(z)
            rng=np.random.default_rng(551)
            for d in [g,rng.normal(size=len(g))]:
                u=d/np.linalg.norm(d)
                errors=[]
                for h in [.002,.00007,1.e-6,4.e-8]:
                    delta=(fun(z+h*u)[0]-fun(z-h*u)[0])/(2*h)
                    errors.append(float(abs(delta-g@u)/max(1.e-9,abs(g@u))))
                log("VOLUME_CHECK",diff=errors)
                assert min(errors)<.005
            seq=[0]
            def callback(x):
                seq[0]+=1
                if seq[0]%75==0:log("VOLUME_STEP",count=seq[0],work=self.inspect(self.expand(x)),seconds=time.monotonic()-started)
            res=minimize(fun,z,jac=True,method="L-BFGS-B",callback=callback,options=dict(maxiter=count,maxcor=45,ftol=1.e-14,gtol=1.e-10,maxls=42))
            z=res.x
            log("VOLUME_PASS",reason=str(res.message),cost=res.fun,steps=res.nit,work=self.inspect(self.expand(z)),seconds=time.monotonic()-started)
        B=self.expand(z)
        assert abs(self.markdir@self.project(z.reshape(self.shape)[0]))<1.e-10
        return B
def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    raw=np.load(source,allow_pickle=False)
    x=raw['x'];rows=raw['rows'].copy();K=float(raw['K']);rows[18]=rows[9]
    old=raw["knots"].tolist()
    U=raw["U"]
    assert U.shape==(23,len(old)+4,3,26)
    def close(B,K):
        U=B.copy()
        U[:,1,:2]=U[:,0,:2]
        U[:,0,2]=0.
        U[:,2,2]=U[:,1,2]*((K[1]+K[2])/K[1])
        U[:,-1,:2]=0.
        U[:,-2,:2,1:]=0.
        U[:,-3,:2]=U[:,-2,:2]*((2.-K[-2]-K[-3])/(1.-K[-2]))
        U[:,-1,2,1:]=0.
        U[:,-2,2]=U[:,-1,2]
        U[:,-3,2,2:]=0.
        U[-1:]=(U[-1:]+reverse_fields(U[-1:]))*.5
        log("DEPENDENT",change=float(np.max(abs(U-B))))
        return U
    U=close(U,old)
    sites=sorted(old+sum([st["add"] for st in cfg["fit"]],[]))
    cfg['check']['sites']=sites
    for j,st in enumerate(cfg["fit"]):
        knots=sorted(old+st['add']);n=st['waves'];m=st['ticks']
        U=close(elevate(old,knots,U,n,m),knots)
        test=Global(cfg,x,rows,K,cfg['check'],knots,n,m)
        test.start(U,True)
        orig=test.inspect(U)
        assert orig["gap"]>.8961 and orig["metric"][0]<.0022
        if j>0:
            for key in ['metric','focal','radius','gap']:
                assert np.max(np.abs(np.asarray(orig[key]).flat[0]-np.asarray(new[key]).flat[0]))<1.e-7
        log("VOLUME_BEFORE",level=j,check=orig,seconds=time.monotonic()-started)
        fit=Global(cfg,x,rows,K,st,knots,n,m)
        fit.start(U)
        fit.attach(cfg,x,rows,K,knots,n,m,U)
        U=close(fit.solve(),knots)
        log('EXPOSED_END',end=fit.rim.inspect(U),polar=fit.polar.inspect(U))
        new=test.inspect(U)
        assert abs(new['gap']-orig['gap'])<1.e-9
        dst=out/f"degree-{j}.npz"
        np.savez_compressed(dst,x=x,rows=rows,K=K,U=U,knots=knots)
        log("VOLUME_END",level=j,check=new,sha=hashlib.sha256(dst.read_bytes()).hexdigest(),seconds=time.monotonic()-started)
        old=knots
        del fit.rim,fit.polar
        del test,fit
if __name__=="__main__":main()
