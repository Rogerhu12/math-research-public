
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
    assert np.all(z.t==np.r_[[0.]*5,knots,[1.]*5]) and new%m==0
    B=z.c.transpose(1,0,2,3)
    idx=np.arange(new+1)*m/new
    a=np.minimum(idx.astype(int),m-1);f=(idx-a)[:,None,None,None]
    return (1.-f)*B[a]+f*B[a+1]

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
    def neighbors(self,idx,B,off):
        # Exact current map at all times touching this one coefficient.
        row=[(self.base(idx),1.,1.,idx==0)]
        for side in [-1,1]:
            j=idx+side
            if 0<=j<=self.ticks:
                q=self.shift(B[j])
                for v,c in off:
                    row.append((self.base(idx+side*v)+v*q,1.-v,c,False))
        self.row=row
    def value(self,B,check=False,anchor=False):
        N=self.N
        N.report=np.full(5,-np.inf);N.watch=check
        Q=self.shift(B)
        try:y=sum(c*np.sum(N.residual(self.A,F+s*Q,first)**2) for F,s,c,first in self.row)
        finally:N.watch=False
        if anchor:
            self.cap=np.maximum(N.report+1.e-13,np.array([N.threshold*1.018,.993,-.033,-.055,N.cfg["outer"]]))
        if check and np.any(N.report>self.cap):return np.inf
        return y
    def step(self,idx,B,mu):
        from scipy.linalg import cholesky_banded,cho_solve_banded
        size=self.P.shape[1]
        U=np.zeros((self.band,size),order="F");h=np.zeros(size)
        reg=[.0,1.,1.,.000009,.000018,.000009]
        Q=self.shift(B)
        samples=[];val=0.
        for F,s,c,first in self.row:
            Y=F+s*Q
            f,g=self.N.deriv(self.A,Y,first,False)
            samples.append((s,c,Y,f,g))
            val+=c*np.sum(f*f)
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
        def fit(u):
            return cho_solve_banded((Z,True),-u,check_finite=False)
        if idx==0:zmark=fit(self.mark)
        def project(u):
            b=fit(u)
            if idx==0:b-=zmark*((self.mark@b)/(self.mark@zmark))
            return b,(self.P@b).reshape(B.shape)
        b,d=project(h)
        shift=self.shift(d)
        w=np.zeros_like(d)
        for s,c,Y,f,g in samples:
            e,y,l,hi,lo=pencil(gram(self.A),gram(Y))
            x,q,z,*_=pencil(gram(self.A),gram(s*shift))
            m=.5*(e+l);r=(hi-lo)*.5
            t=.5*(x+z);p=((m-e)*(t-x)+.5*y*q)/r
            def slope(v):return self.N.spec*.5*(1+v/np.sqrt(v*v+(.038*self.N.threshold)**2))
            defect=np.stack([x,q,z,(t+p)*slope(hi-1.-self.N.threshold),
                                   (p-t)*slope(1.-lo-self.N.threshold)])
            for l in [1,2]:
                v=c*s*np.einsum('mcrs,mrs->crs',g[:5,l],defect)
                for j in range(3):w[:,j]+=self.rad[l].T@v[j]@self.wave[l][j].T
        _,a=project(self.P.T@w.ravel())
        return float(val),h,d,a,float(-h@b)
    def solve(self,B):
        N=self.N;st=self.st;M=self.ticks
        for num,(sweeps,steps,mu0,limit,spec,off) in enumerate(st['prices']):
            N.threshold=limit;N.spec=spec
            N.guard=st['guard'];N.guard_w=st['weight'];N.smoothing=limit*.26
            for sweep in range(sweeps):
                summary=[0.,0.,0,0]
                for i0 in range(M):
                    idx=M-1-i0 if (sweep+num)%2 else i0
                    self.neighbors(idx,B,off)
                    mu=mu0
                    for j in range(steps):
                        try:val,g,d,a,pred=self.step(idx,B[idx],mu)
                        except np.linalg.LinAlgError:
                            mu*=12.;continue
                        if j==0 and idx in (0,M//2):
                            u=g/np.linalg.norm(g)
                            err=[]
                            for e in [1.e-7,1.e-8,1.e-9,1.e-10,1.e-11]:
                                h=(self.P@(e*u)).reshape(d.shape)
                                diff=(self.value(B[idx]+h)-self.value(B[idx]-h))/(4*e)
                                err.append(float(abs(diff-g@u)/max(abs(g@u),1.e-15)))
                            log("PEAK_GRAD",id=idx,errors=err)
                            assert min(err)<.001
                        self.value(B[idx],True,True)
                        alpha=1.
                        for _ in range(12):
                            trial=B[idx]+alpha*d
                            try:v=self.value(trial,True)
                            except ValueError:v=np.inf
                            try:va=self.value(trial+alpha**2*a,True)
                            except ValueError:va=np.inf
                            curved=va<v
                            if curved:v=va;trial+=alpha**2*a
                            if v<val-.05*alpha*pred:break
                            alpha*=.5
                        else:
                            mu*=12.;continue
                        B[idx]=trial
                        summary[0]+=val;summary[1]+=v;summary[2]+=1;summary[3]+=int(curved)
                        ratio=(val-v)/max(1.e-22,alpha*pred)
                        if alpha<.85 or ratio<.41:mu*=2.45
                        elif ratio>.79:mu=max(.000065,mu*.44)
                    if i0%6==0 or i0==M-1:
                        log("PEAK_SWEEP",block=num,sweep=sweep,id=idx,progress=summary,seconds=time.monotonic()-started)
        return B
    def check(self,B,unit):
        G=gram(self.A);M=self.ticks
        N=self.N
        top={};nodes={};change=[];price=[];root=[];fifth=[];discrep=[]
        _,w=np.polynomial.legendre.leggauss(self.st["gauss"])
        wt=np.r_[np.outer(np.diff(self.st["sites"]),np.r_[0.,w*.5]).ravel()]
        w2=np.ones(len(N.phi));w2[[0,-1]]=.5
        weight=8*N.L*N.C*N.radial*np.outer(wt,w2)*(np.pi/2/self.st["az"])
        def pair(T,H):
            return float(np.sum(weight*(T[0]*H[0]+2*T[1]*H[1]+T[2]*H[2])))
        def norm(T):
            a,b,c=G;x,y,z=T
            r=x*a+2*y*b+z*c
            return float(np.sum(weight*np.sqrt(np.maximum(r*r,r*r-4*(a*c-b*b)*(x*z-y*y)))))
        def stress(Y,U=None):
            _,V,W,*B2=Y
            n=cross(W,V);a=dot(n,n)
            def cof(u,b):
                return np.stack([-dot(u,b[2]),dot(u,b[1]),-dot(u,b[0])])/a
            S=cof(n,B2)
            if U is None:return S
            m=cross(U[2],V)+cross(W,U[1])
            return cof(m,B2)+cof(n,U[3:])-2.*(dot(n,m)/a)*S
        def polar(Y,U):
            a,b=Y[1:3];u,v=U[1:3]
            return np.stack([2*dot(a,u),dot(a,v)+dot(b,u),2*dot(b,v)])
        for j in range(unit*M+1):
            k=min(M-1,j//unit);s=j/unit-k
            Z=self.base(j/unit)+self.shift((1.-s)*B[k]+s*B[k+1])
            detail=N.residual(self.A,Z,j==0,False,True)
            for out in ([top,nodes] if j%unit==0 else [top]):
                for key in ['peak','focus','height','cylinder']:
                    val=detail[key]
                    if key not in out or out[key][0]<val[0]:
                        out[key]=[val[0],.5*(1.-np.cos(.5*np.pi*j/(M*unit))),*val[1:]]
            if j==0:
                first=detail['radius']
                gap=float(Z[0,0,0,0]-Z[0,1,0,-1])
            if j%unit:continue
            S=stress(Z);m=pair(S,gram(Z));change.append([m,.5*(m+pair(S,G))])
            if j:
                Y=.5*(Z+prev);U=.5*(Z-prev)
                T=stress(Y,U);D=polar(Y,U)
                W=self.base(j/unit-.5)+self.shift(.5*(B[k]+B[k+1]))-Y
                forcing=pair(T,gram(U))
                a=pair(T,G-gram(Y))
                b=pair(stress(Y,W),D)
                c=pair(T,polar(Y,W))
                den=max(1.e-20,norm(T))
                price.append([forcing/den,a/den,(a-b)/den])
                root.append([a,b,c,den])
                fifth.append(abs(change[-1][0]-change[-2][0]-2.*forcing/3))
                discrep.append(abs(b-c))
            prev=Z
        amps=np.ptp(np.asarray(change),axis=0)
        return dict(maximum=top,nodes=nodes,radius=first,gap=gap,integrals=amps.tolist(),
                    stress=np.max(abs(np.asarray(price)),axis=0).tolist(),duality=max(discrep),
                    remainder=max(fifth),clock_sites=2*unit*M+1),dict(trace=change,stress=root)

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    saved=np.load(source,allow_pickle=False)
    x=saved['x'];rows=saved['rows'].copy();K=float(saved['K']);rows[18]=rows[9]
    old=cfg['knots'];B=np.zeros((2,len(old)+4,3,1))
    allknots=sorted(old+sum([st["add"] for st in cfg["fit"]],[]))
    c=cfg["check"]
    c['sites']=allknots
    c['off']=np.r_[0.,.5+.5*np.polynomial.legendre.leggauss(c["gauss"])[0]].tolist()
    for j,st in enumerate(cfg["fit"]):
        knots=sorted(old+st["add"]);n=st["waves"];ticks=st["ticks"]
        B=elevate(old,knots,B,n,ticks)
        test=Movie(cfg,x,rows,K,c,knots,n,ticks)
        fit=Movie(cfg,x,rows,K,st,knots,n,ticks)
        assert cfg["checks"]%ticks==0
        unit=cfg["checks"]//ticks
        physical,_=test.check(B,unit)
        log("PEAK_BEFORE",stage=j,ticks=ticks,dimension=fit.P.shape[1],physical=physical)
        fit.solve(B)
        physical,q=test.check(B,unit)
        file=out/f"nest-{j}.npz"
        np.savez_compressed(file,B=B,knots=knots,x=x,rows=rows,K=K,**q)
        log("PEAK_END",stage=j,ticks=ticks,dimension=fit.P.shape[1],physical=physical,
            sha=hashlib.sha256(file.read_bytes()).hexdigest(),seconds=time.monotonic()-started)
        old=knots
        del fit,test
if __name__=="__main__":main()
