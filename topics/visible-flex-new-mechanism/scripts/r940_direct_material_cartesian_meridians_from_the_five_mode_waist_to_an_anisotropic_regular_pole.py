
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
    if not np.iscomplexobj(w) and np.min(C/rho)<.011:raise ValueError("waist turn")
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
        sites=st.get("sites",a);self.nseg=len(sites)-1
        self.v=v=(sites[:-1,None]+np.outer(np.diff(sites),st["off"])).ravel()
        self.radial=1.-v[:,None]
        base=(np.arange(st["az"])+st["shift"])/st["az"]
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
        self.rim=np.cos(np.outer(self.freq,np.linspace(0.,np.pi/2,401)))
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
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.042-vert)])
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.000036))
        return np.stack(r)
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
        if turn.min()<.012 or turn.max()>4.:raise ValueError("waist")
        if abs(z[0])>.38:raise ValueError('scale')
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
        ruler=.986*N.C*scale/N.cfg['R']
        lo=turn<.028;hi=turn>ruler
        r=np.r_[turn[lo]-.028,turn[hi]-ruler]
        G=np.zeros((len(r),N.nh))
        G[:,N.ns:N.ns+N.nw]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
        G[np.count_nonzero(lo):,0]=-ruler
        if str(self.id) in N.st.get("goals",{}):
            target=N.st["goals"][str(self.id)]
            U=np.zeros((1,N.nh))
            weight=N.st.get("load",3.)
            U[0,N.ns]=weight
            G=np.vstack([G,U])
            r=np.r_[r,(w[0]-target)*weight]
            self.aux["wanted"]=target
        # Control the second waist entry between the regular spatial sites.
        # Its singular factor C/q is large at a flat part of the oval.
        C=N.C;R=N.cfg["R"]
        P=N.rim
        J=z[1:1+N.nk]@P
        l=(R*C/scale)*J/turn
        self.aux["seamfocal"]=float(np.max(np.abs(l)))
        cutoff=N.st.get("rim_guard",.978)
        for side in [-1.,1.]:
            mask=side*l>cutoff
            if mask.any():
                h0=side*l[mask]
                D=np.zeros((len(h0),N.nh))
                D[:,0]=-h0
                D[:,1:1+N.nk]=(side*R*C/scale)*P[:,mask].T/turn[mask,None]
                D[:,N.ns:N.ns+N.nw]=-(h0/turn[mask])[:,None]*N.turn[:,mask].T
                gm=N.st.get("rim_mu",.14)
                G=np.vstack([G,gm*D])
                r=np.r_[r,gm*(h0-cutoff)]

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

from scipy.linalg import lu_factor,lu_solve,solve
def outer(w):
    x,y=w
    return np.stack([x*x,x*y,y*y])
def sym(v,w):
    x,y=v;a,b=w
    return np.stack([2*x*a,x*b+y*a,2*y*b])
def det(M):return M[0]*M[2]-M[1]**2
def inv(M):return np.stack([M[2],-M[1],M[0]])/det(M)
def mv(M,q):return np.stack([M[0]*q[0]+M[1]*q[1],M[1]*q[0]+M[2]*q[1]])
def flat(F):return F.reshape(F.shape[0],-1)
class Space:
    def __init__(self,S,m,knots,sine=False):
        N=S.N
        t=np.r_[[0.]*5,knots,[1.]*5];n=len(t)-6
        self.m=m;self.n=n
        B=BSpline(t,np.eye(n),5)
        self.P=[]
        self.A=[]
        for i,j in N.pairs:
            self.P.append(B(N.v,i)*N.L**(-i)/(N.C*N.radial)**j)
            f=2*(np.arange(m)+int(sine))
            self.A.append(np.cos(np.outer(f,N.phi)+(j-int(sine))*np.pi/2)*f[:,None]**j)
        self.shape=(n,m)
        # Sine correction has even waist trace, both angular
        # coordinates can have arbitrary second-order polar modes.
        r=[];c=[];idx=0
        def add(*rows):
            nonlocal idx
            for u in rows:r.append(u);c.append(idx)
            idx+=1
        a=np.arange(n*m).reshape(n,m)
        for j in range(m):
            if sine:add(a[0,j],a[1,j])
            else:add(a[1,j])
        for u in a[2:-2].ravel():add(u)
        if not sine:add(a[-1,0],a[-2,0])
        self.T=sp.csr_matrix((np.ones(len(c)),(r,c)),shape=(n*m,idx))
        self.size=idx
        self.blocks=[]
        for j in range(N.nseg):
            sl=slice(j*N.nv,(j+1)*N.nv)
            ids=np.flatnonzero(np.any(self.P[0][sl]!=0,axis=0))
            assert len(ids)==6
            strip=self.T[a[ids].ravel()]
            ix=np.unique(strip.indices)
            self.blocks.append((sl,ids,ix,strip[:,ix]))
    def mark(self):
        z=np.zeros((2,*self.shape))
        z[0,0]=1.;z[1,0]=(-1.)**np.arange(self.m)
        return (self.T.T@z.reshape(2,-1).T).T
    def jets(self,x,h=6):
        C=(self.T@x).reshape(self.shape)
        return np.stack([self.P[i]@C@self.A[i] for i in range(h)])
    def pair(self,F):
        return self.T.T@sum(P.T@v@A.T for P,A,v in zip(self.P,self.A,F)).ravel()
    def assemble(self,D,h=3,k=3):
        M=np.zeros((self.size,self.size))
        for sl,ids,ix,T in self.blocks:
            def phi(i):return np.kron(self.P[i][sl][:,ids],self.A[i].T)
            A=[phi(i) for i in range(max(h,k))]
            L=0.
            for i in range(h):
                F=0.
                for j in range(k):
                    if (i,j) in D:F=F+D[i,j][sl].ravel()[:,None]*A[j]
                if type(F)!=float:L=L+A[i].T@F
            M[np.ix_(ix,ix)]+=T.T@(T.T@L.T).T
        return M

from scipy.interpolate import RectBivariateSpline
from scipy.fft import dct
def sigma(v):return -np.log1p(-v)-.5*v*v+v**3/3
def dsigma(v):return 1./(1.-v)-v+v*v
def integrate(F,S):
    n=F.shape[1]-1
    a=dct(F,type=1,axis=1)/n
    a[:,[0,-1]]*=.5
    # Flux must have angular mean 1. Use a smooth sine primitive
    # to enforce the exact angle values on both axes.
    return a[:,1:]@S,a[:,0]
class Frame:
    def __init__(self,cfg,parent,st,fit):
        a=np.array(cfg["knots"])
        q,g=np.polynomial.legendre.leggauss(st["order"])
        sites=np.sort(np.r_[a,np.asarray(st["insert"])])
        off=(1.+q)*.5
        if not fit:
            off=np.linspace(0.,1.,st["fine"],endpoint=False)
        n=st["az"] if fit else st["full"]
        J=Joint(cfg,dict(az=n,off=off,sites=sites,shift=.5),parent["rows"],float(parent["K"]))
        self.N=N=J.N
        self.S=Space(J,st["waves"],sites)
        self.D=Space(J,st["waves"]-1,sites,True)
        self.shapes={o.id:o.map(z) for o,z in zip(J.ims,J.unpack(parent['x']))}
        self.v=N.v[:,None]
        self.ph=N.phi[None,:]
        self.B=dsigma(self.v)/N.L
        self.mean=sigma(self.v)
        self.waves=2*np.arange(1,n+1)
        self.table=np.sin(np.outer(self.waves,N.phi))/self.waves[:,None]
        if fit:
            w=np.ones(n+1);w[[0,-1]]=.5
            self.w=np.outer((np.diff(sites)[:,None]*g[None]*.5).ravel(),w*(np.pi/2/n))
    def solve(self,id):
        N=self.N;S=self.S;F=self.shapes[id]
        M=gram(F);sq=np.sqrt(det(M))
        C=inv(M)*(sq*N.L*N.C*N.radial*self.w)
        D={(1,1):C[0],(1,2):C[1],(2,1):C[1],(2,2):C[2]}
        A=S.assemble(D)
        b=S.pair(np.stack([np.zeros_like(self.w),N.L*self.w-C[0]*self.B,-C[1]*self.B]))
        x=cho_solve(cho_factor(A,overwrite_a=True),b)
        del A
        T=self.D
        A=T.assemble(D)
        invR=1./(N.C*N.radial)
        b=T.pair(np.stack([np.zeros_like(self.w),-C[1]*invR,-C[2]*invR]))
        return np.r_[x,cho_solve(cho_factor(A,overwrite_a=True),b)]
    def angular(self,id,x):
        N=self.N;S=self.S
        F=self.shapes[id]
        A=gram(F);a,b,c=A
        sq=np.sqrt(det(A))
        W,s,t,h,i,j=S.jets(x[:S.size])
        angle,rad,ang=self.D.jets(x[S.size:],3)
        U=W+self.mean
        u=s+self.B
        tr=N.radial
        Q=N.C*tr*(c*u-b*t)/sq
        _,mean=integrate(Q,self.table)
        phi=self.ph+angle
        expected=-N.L*(a*t-b*u)/sq
        tp=N.L*rad
        scale=1./np.cosh(U)
        grad=(c*u*u-2*b*u*t+a*t*t)/sq**2
        logw=-np.log(scale)-.5*np.log(grad)
        L1=u*scale;L2=t*scale;T1=tp/N.L*scale;T2=(ang+1./(N.C*tr))*scale
        vol=L1*T2-L2*T1
        # G in common conformal coordinates (sech(U)dU,sech(U)dtheta)
        out=np.stack([a*T2*T2-2*b*T2*T1+c*T1*T1,
                       -a*T2*L2+b*(T1*L2+T2*L1)-c*T1*L1,
                        a*L2*L2-2*b*L2*L1+c*L1*L1])/vol**2
        rel=out*np.exp(-2*logw)
        anis=np.abs((rel[0]+rel[2])*.5-1.)+np.hypot((rel[0]-rel[2])*.5,rel[1])
        stats=dict(id=id,mean=float(np.max(abs(mean-1.))),
                   defect=float(np.max(abs((tp-expected)*scale))),
                   jac=float(np.min(vol)),transverse=float(np.min(L1)),anis=self.where(anis))
        return np.stack([W,angle,logw,*out]),stats
    def where(self,V):
        i,j=np.unravel_index(np.argmax(V),V.shape)
        return [float(V[i,j]),float(self.N.v[i]),float(self.N.phi[j])]

    def inverse_map(self,A,C):
        U,theta=A[:2]
        u,h=[RectBivariateSpline(self.N.v,self.N.phi,w,kx=5,ky=5) for w in C[:2]]
        r,p=np.broadcast_arrays(self.v[:-3],self.ph)
        n=r.shape
        r,p=r.ravel().copy(),p.ravel().copy()
        W=U[:-3].ravel()+sigma(r);H=theta[:-3].ravel()+p
        u0,h0=[RectBivariateSpline(self.N.v,self.N.phi,w,kx=5,ky=5) for w in A[:2]]
        a0=dsigma(r)+u0.ev(r,p,dx=1);b0=u0.ev(r,p,dy=1)
        c0=h0.ev(r,p,dx=1);d0=1+h0.ev(r,p,dy=1)
        for _ in range(4):
            e=sigma(r)+u.ev(r,p)-W;f=p+h.ev(r,p)-H
            a=dsigma(r)+u.ev(r,p,dx=1);b=u.ev(r,p,dy=1)
            c=h.ev(r,p,dx=1);d=1+h.ev(r,p,dy=1)
            z=a*d-b*c
            if np.min(z)<=0:raise ValueError("direction fold")
            if _!=3:
                r=np.clip(r-(d*e-b*f)/z,0.,self.N.v[-1]);p=np.clip(p-(-c*e+a*f)/z,0.,np.pi/2)
        assert max(np.max(abs(e)),np.max(abs(f)))<1.e-9
        return [s.reshape(n) for s in (r,p,(d*a0-b*c0)/z,(d*b0-b*d0)/z,(a*c0-c*a0)/z,(a*d0-c*b0)/z)]
    def intervals(self,A,C,id,mixes):
        N=self.N
        r,p,a,b,c,d=self.inverse_map(A,C)
        G=[RectBivariateSpline(N.v,N.phi,w,kx=5,ky=5) for w in gram(self.shapes[id])]
        Z=gram(self.shapes[18])[:,:-3]
        out=[]
        v=self.v[:-3];phi=self.ph
        for w in mixes:
            y=v+w*(r-v);h=phi+w*(p-phi)
            u=1.+w*(a-1.)
            l=w*b*N.L/(N.C*(1.-v))
            t=w*c*(1.-y)*N.C/N.L
            q=(1.+w*(d-1.))*(1.-y)/(1.-v)
            assert np.min(u*q-l*t)>.9 and np.min(y)>-1.e-9 and np.max(y)<1.
            e,f,g=[B.ev(y,h) for B in G]
            M=np.stack([e*u*u+2*f*u*t+g*t*t,e*u*l+f*(u*q+t*l)+g*t*q,e*l*l+2*f*l*q+g*q*q])
            E,F,H,hi,lo=pencil(Z,M)
            # Both pose and quarter counterpart occur at each central label.
            top=np.log(np.maximum(hi,hi[:,::-1]))
            bot=np.log(np.minimum(lo,lo[:,::-1]))
            out.append(M)
        return out

def cycles(L):
    A=L.copy();d=-np.inf
    for q in range(1,len(L)+1):
        d=max(d,float(np.max(np.diag(A)))/q)
        A=np.max(A[:,:,None]+L[None,:,:],axis=1)
    b=np.zeros(len(L))
    for _ in range(len(L)):
        b=np.maximum(b,np.max(L+b[:,None]-d,axis=0))
    b-=b[1]
    assert np.max(L+b[:,None]-b[None,:])<=d+1.e-13
    return d,b


def quarter(M):
    B=M[:,:,::-1].copy();B[1]*=-1.
    return B
def pairs(ori):
    mats=[(G,quarter(G)) for G in ori]
    T=np.zeros((len(ori),len(ori)))
    for i,A in enumerate(ori):
        # All mirrored comparisons follow by the change phi -> pi/2-phi.
        for j in range(i+1):
            for B in mats[j]:
                E=pencil(B,A)
                T[i,j]=max(T[i,j],np.log(np.max(E[-2])))
                T[j,i]=max(T[j,i],-np.log(np.min(E[-1])))
    return T
def four(frame,F):
    # Five actual metrics, already carrying the physical scales.
    A=F[0]
    p=np.stack([pencil(A,W)[-2:] for W in F])
    a=np.max(p[:,0],axis=0);b=np.min(p[:,1],axis=0)
    upper=np.max(a/b)
    lo=1.;tight=None;idx=[]
    for i,P in enumerate(F):
        for j,Q in enumerate(F):
            if i==j:continue
            z=pencil(Q,P)[-2]
            if np.max(z)>lo:
                lo=np.max(z);tight=[i,j,*frame.where(z)]
            if i<j:idx.append((i,j))
    # Only cells whose central rescaling upper bound can still exceed
    # the global lower bound need the same-side tests.
    mask=a/b>lo-3.e-13
    M=np.stack([P[:,mask] for P in F])
    assert M.shape[2]>0
    neg={(i,j):np.minimum(0.,det(M[i]-M[j])) for i,j in idx}
    def test(q):
        W=[[det(q*B-A) for B in M] for A in M]
        for i,j in idx:
            for k,l in idx:
                r=W[i][k]*W[j][l];s=W[i][l]*W[j][k]
                u=q*q*neg[i,j]*neg[k,l]-r-s
                bad=(u>0)&(u*u>4*r*s)
                if np.any(bad):
                    h=np.argmax(bad)
                    v,w=np.nonzero(mask)
                    return [i,j,k,l,float(frame.N.v[v[h]]),float(frame.N.phi[w[h]])]
        return None
    qlo=lo+5.e-13
    qhi=max(upper+1.e-12,qlo)
    bad=test(qlo)
    witness=bad
    if bad is not None:
        assert test(qhi) is None
        while qhi-qlo>3.e-12:
            m=(qlo+qhi)*.5
            w=test(m)
            if w is None:qhi=m
            else:qlo=m;witness=w
    else:qhi=qlo
    def err(q):return float((q-1)/(q+1))
    return dict(pair=err(lo),tensor=err(qhi),central=err(upper),tight=tight,
           four=witness,count=int(np.sum(mask)),all=int(mask.size))
def select(frame,values,time):
    A=gram(frame.shapes[18])[:,:-3]
    T=pairs([A]+sum(values,[]))
    n=len(time)
    plans=[]
    for i,a in enumerate(time):
        for j,b in enumerate(time):
            ix=[0,i+1,j+1+n];L=T[np.ix_(ix,ix)]
            d,y=cycles(L)
            plans.append((float(np.tanh(d*.5)),i,j,y.tolist()))
    best=np.inf;reports=[];winner=None
    first=[(i,j,[0.,0.,0.]) for i,j in [(0,0),(n-1,n-1)]]
    first+=[(i,j,y) for cost,i,j,y in plans if i==j and i in (0,n-1)]
    for i,j,w in first:
        F=[A]+[x for P in [values[0][i],values[1][j]] for x in (P,quarter(P))]
        F=[P*np.exp(u) for P,u in zip(F,[w[0],w[1],w[1],w[2],w[2]])]
        reports.append(dict(blend=[time[i],time[j]],logscale=[u/2 for u in w],**four(frame,F)))
    tested=[]
    for price,i,j,w in sorted(plans):
        if price>=best:break
        assert np.max(np.abs(w))<.00015
        F=[A]+[x for P in [values[0][i],values[1][j]] for x in (P,quarter(P))]
        F=[P*np.exp(u) for P,u in zip(F,[w[0],w[1],w[1],w[2],w[2]])]
        z=four(frame,F)
        tested.append([i,j,price,z['tensor']])
        if z['tensor']<best:
            best=z['tensor']
            winner=dict(blend=[time[i],time[j]],logscale=[u/2 for u in w],**z)
    return dict(pair_floor=min(p[0] for p in plans),chosen=winner,reference=reports,trials=len(tested)),T

def main():
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    parent=np.load(source,allow_pickle=False)
    for j,st in enumerate(cfg["poisson"]):
        fit=Frame(cfg,parent,st,True)
        solutions={id:fit.solve(id) for id in cfg['ids']}
        del fit
        test=Frame(cfg,parent,st,False)
        A,_=test.angular(18,solutions[18])
        data=[]
        for id in cfg["ids"][1:]:
            C,badge=test.angular(id,solutions[id])
            data.append(test.intervals(A,C,id,cfg["blends"]))
            log("TENSOR_ALIGNMENT",id=id,level=j,anis=badge["anis"],seconds=time.monotonic()-start)
        result,table=select(test,data,cfg["blends"])
        dst=out/f"window-{j}.npz"
        np.savez_compressed(dst,table=table,**{f"harmonic{v}":x for v,x in solutions.items()})
        log("TENSOR_END",stage=j,report=result,sha=hashlib.sha256(dst.read_bytes()).hexdigest(),seconds=time.monotonic()-start)
        del data,test
if __name__=="__main__":main()
