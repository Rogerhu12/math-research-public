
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
    def __init__(self,S,m,knots):
        N=S.N
        t=np.r_[[0.]*5,knots,[1.]*5];n=len(t)-6
        self.m=m;self.n=n
        B=BSpline(t,np.eye(n),5)
        self.P=[]
        self.A=[]
        for i,j in N.pairs:
            self.P.append(B(N.v,i)*N.L**(-i)/(N.C*N.radial)**j)
            f=2*np.arange(m)
            self.A.append(np.cos(np.outer(f,N.phi)+j*np.pi/2)*f[:,None]**j)
        self.shape=(n,m)
        # Zero value on the equator, natural regularity in the weak solve. At the pole the quadratics are
        # the constant and cos(2 phi) modes, with a free constant.
        r=[];c=[];idx=0
        def add(*rows):
            nonlocal idx
            for u in rows:r.append(u);c.append(idx)
            idx+=1
        a=np.arange(n*m).reshape(n,m)
        for j in range(m):add(a[1,j])
        for u in a[2:-3].ravel():add(u)
        add(a[-1,0],a[-2,0],a[-3,0])
        add(a[-3,0]);add(a[-3,1])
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
        return cho_solve(cho_factor(A,overwrite_a=True),b)
    def angular(self,id,x):
        N=self.N;S=self.S
        F=self.shapes[id]
        A=gram(F);a,b,c=A
        sq=np.sqrt(det(A))
        W,s,t,h,i,j=S.jets(x)
        U=W+self.mean
        u=s+self.B
        tr=N.radial
        Q=N.C*tr*(c*u-b*t)/sq
        angle,mean=integrate(Q,self.table)
        phi=self.ph+angle
        expected=-N.L*(a*t-b*u)/sq
        # Differentiate Q with respect to the material radial
        # coordinate using actual metric derivatives, with fixed phi.
        Y=N.L*F[3];Z=N.L*F[4]+F[2]/tr
        da=2*dot(Y,F[1]);db=dot(Y,F[2])+dot(Z,F[1]);dc=2*dot(Z,F[2])
        der=.5*(c*da+a*dc-2*b*db)/sq**2
        du=N.L*h+(1./tr**2-1.+2.*self.v)/N.L
        dt=N.L*i+t/tr
        dQ=N.C*tr*(dc*u+c*du-db*t-b*dt)/sq-Q*(der+1./tr)
        tp,dermean=integrate(dQ,self.table)
        scale=1./np.cosh(U)
        grad=(c*u*u-2*b*u*t+a*t*t)/sq**2
        logw=-np.log(scale)-.5*np.log(grad)
        L1=u*scale;L2=t*scale;T1=tp/N.L*scale;T2=(Q-mean[:,None]+1.)*scale/(N.C*tr)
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
    def reidentify(self,A,C):
        U,theta=A[:2]
        B=[RectBivariateSpline(self.N.v,self.N.phi,w,kx=5,ky=5) for w in C]
        # Leave the last original radial span's final two quadrature
        # lines out of the correspondence to avoid extrapolation.
        stop=-2
        r,p=np.broadcast_arrays(self.v[:stop],self.ph)
        r,p=r.ravel().copy(),p.ravel().copy()
        W=U[:stop].ravel()+sigma(r);H=theta[:stop].ravel()+p
        for _ in range(5):
            u,h=B[:2]
            e=sigma(r)+u.ev(r,p)-W;f=p+h.ev(r,p)-H
            a=dsigma(r)+u.ev(r,p,dx=1);b=u.ev(r,p,dy=1)
            c=h.ev(r,p,dx=1);d=1+h.ev(r,p,dy=1)
            z=a*d-b*c
            if np.min(z)<=0:raise ValueError("direction fold")
            r=np.clip(r-(d*e-b*f)/z,0.,self.N.v[-1]);p=np.clip(p-(-c*e+a*f)/z,0.,np.pi/2)
        discrepancy=max(np.max(abs(sigma(r)+u.ev(r,p)-W)),np.max(abs(p+h.ev(r,p)-H)))
        shape=A[0,:stop].shape
        return np.stack([w.ev(r,p).reshape(shape) for w in B[2:]]),float(discrepancy)

def main():
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    parent=np.load(source,allow_pickle=False)
    for j,st in enumerate(cfg["poisson"]):
        fit=Frame(cfg,parent,st,True);test=Frame(cfg,parent,st,False)
        output={};scalars=[];rows=[];safety=[]
        for id in cfg["ids"]:
            x=fit.solve(id)
            output[f"pole{id}"]=x
            C,r=test.angular(id,x);safety.append(r)
            log("UNIFORM_TENSOR",stage=j,**r,seconds=time.monotonic()-start)
            if id==18:
                A=C;V=A[2:,:-2];G=gram(test.shapes[18])
                base=A[2,:-2]
                scalars.append(base)
                continue
            p,q,d,y,z=pencil(G,gram(test.shapes[id]))
            before=test.where(np.maximum(y-1.,1.-z))
            new,err=test.reidentify(A,C)
            wf=new[0];scalars.extend([wf,wf[:,::-1]])
            p,q,d,y,z=pencil(V[1:],new[1:])
            row=dict(id=id,initial=before,alignment=err,
                    Gram=test.where(np.maximum(y-1.,1.-z)),
                    scalar=test.where(abs(np.exp(2*(wf-base))-1.)),
                    mean=float(np.mean(abs(np.exp(2*(wf-base))-1.))))
            rows.append(row);log("UNIFORM_PAIR",stage=j,**row,seconds=time.monotonic()-start)
        spread=np.ptp(np.stack(scalars),axis=0)
        peaks=np.array([[np.max(a-b) for b in scalars] for a in scalars])
        P=peaks.copy();maxima=[]
        for k in range(1,len(scalars)+1):
            maxima.append(float(np.max(np.diag(P)))/k)
            P=np.max(P[:,:,None]+peaks[None,:,:],axis=1)
        output["peaks"]=peaks
        target=out/f"poisson-{j}.npz"
        np.savez_compressed(target,**output)
        log("UNIFORM_END",stage=j,waves=st["waves"],dim=fit.S.size,
            cost=test.where(np.tanh(spread)),areaFree=float(np.tanh(max(maxima))),
            rawPeak=max(p['initial'][0] for p in rows),tensor=max(p["Gram"][0] for p in rows),
            meanDefect=max(p["mean"] for p in safety),anis=max(p['anis'][0] for p in safety),
            sha=hashlib.sha256(target.read_bytes()).hexdigest(),seconds=time.monotonic()-start)
        del fit,test
if __name__=="__main__":main()
