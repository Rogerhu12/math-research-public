
import numpy as np
import copy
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
        self.phi=phi=cfg["batch"]*(np.pi/(2*cfg["resolution"]))
        phi[-1]=np.pi/2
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
                return [float(v[i,j]),float(self.v[i]),float(self.phi[i,j])]
            d=np.maximum(hi-1.,1.-lo)
            cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
            return dict(peak=worst(d),rms=float(np.sqrt(np.mean(d**2))),focus=worst(np.maximum(kh,-kl)),
                height=worst(-vert),cylinder=worst(-cyl),radius=worst(rad),area=float(np.min(np.sqrt(det))))
        def pos(z,h=None):
            if h is None:h=self.smoothing
            d=.5*(z+np.sqrt(z*z+h*h))
            return d
        t=self.threshold;spec=self.spec
        def tail(z):
            y=pos(z,.038*t)
            return (1.+2.*np.exp(-self.v[:,None]/.022))*spec*y*(.09+(y/t)**2)
        r=[e-1.,f,g-1.,tail(hi-1.-t),tail(1.-lo-t)] if not center else []
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.041-vert),.2*pos(.085-(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2)])
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.000002))
        return np.stack(r)
    def deriv(self,A,Y,initial,center=False):
        r=self.residual(A,Y,initial,center)
        d=np.zeros((len(r),*Y.shape))
        h=np.zeros((len(r),*Y.shape))
        y=Y.astype(complex);a=A.astype(complex)
        for j in range(6):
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


from cvxopt import matrix,spmatrix,cholmod
import resource
def memory():
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
def reflected(nodes):
    return np.r_[2*nodes[0]-nodes[3:0:-1],nodes,2*nodes[-1]-nodes[-2:-5:-1]]
def matrix_basis(points,samples,order):
    a=reflected(np.array(points))
    return BSpline(a,np.eye(len(a)-4),3)(samples,order)
def eliminate(x,n,odd,tail=False):
    if tail and x>=n-1:return None
    if x==0 and odd:return None
    if x==n and not tail and not odd:return None
    if x<0:return (1,(-1)**odd)
    if x>n:return (n-1,(-1)**(1-odd))
    return (x,1)
def operators(knots,waves,center):
    h=len(knots)-1;m=waves
    index={};traces=[]
    for axis in range(3):
        r=[];c=[];w=[]
        for i in range(-1,h+2):
            v=eliminate(i,h,axis==2,True)
            if v is None:continue
            for j in range(-1,m+2):
                if axis==2:
                    f=(abs(j) if j<=m else m-1,1)
                else:f=eliminate(j,m,axis==1)
                if f is None:continue
                k=f[0];a=axis
                if center:
                    if axis==1:a=0;k=m-k
                    if axis==2:k=min(k,m-k)
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+1)*(m+3)+j+1);w.append(v[1]*f[1])
        traces.append((w,r,c))
    return [sp.csr_matrix((np.asarray(w,dtype=float),(r,c)),shape=((h+3)*(m+3),len(index))) for w,r,c in traces]
def factor(H):
    A=sp.tril(H,format="coo");n=H.shape[0]
    S=spmatrix(matrix(A.data),matrix(A.row.astype(np.int64),tc="i"),matrix(A.col.astype(np.int64),tc="i"),(n,n))
    C=cholmod.symbolic(S)
    cholmod.numeric(S,C)
    def solve(rhs):
        b=matrix(rhs)
        cholmod.solve(C,b)
        return np.array(b).ravel()
    return solve
class Sheet:
    def __init__(self,cfg,parent,grid,st,history,keep=True):
        self.cfg=cfg;self.ids=cfg["ids"]
        st=dict(st,sites=np.array(st["sites"]),shift=.5)
        obj=Joint(cfg,st,parent["rows"],float(parent["K"]))
        self.N=N=obj.N
        self.base=[o.map(z) for o,z in zip(obj.ims,obj.unpack(parent["x"]))]
        self.geometry=self.base[0].shape[2:]
        for g,x in history:
            moved=self.jets(x,self.basis(g,False))
            for y,v in zip(self.base,moved):y+=v
            del moved
        self.maps=self.basis(grid,keep)
        self.dims=[(a[0][0] if keep else a[0][0][2]).shape[1] for a in self.maps]
        self.sizes=np.r_[0,np.cumsum(self.dims)]
        self.count=sum(self.dims)
        self.keep=keep
        self.locked=cfg.get('frozen',False)
        if not keep:return
        self.reg=[]
        for B in self.maps:
            Z=0.
            for j,a in enumerate([.001,1.,1.,.000004,.000008,.000004]):
                for D in B[j]:Z=Z+a*(D.T@D)
            self.reg.append(Z)
        self.regular=sp.block_diag(self.reg,format="csr")
        self.reg=[]
        self.mark=self.maps[1][0][0][0]-self.maps[1][0][1][len(N.phi)-1]
        self.mark=sp.hstack([sp.csr_matrix((1,self.sizes[1])),self.mark,
            sp.csr_matrix((1,self.count-self.sizes[2]))],format='csr')
    def basis(self,g,keep):
        N=self.N;m=g['angular']
        knots=g['knots'];angles=np.linspace(0.,np.pi/2,m+1)
        H=[operators(knots,m,d==18) for d in self.ids]
        maps=[[] for _ in self.ids]
        for a,b in N.pairs:
            U=matrix_basis(knots,N.v,a)*N.L**(-a)/(N.radial*N.C)**b
            V=matrix_basis(angles,N.phi,b)
            J=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr') if keep else None
            for i,blocks in enumerate(H):
                maps[i].append([J@q if keep else (U,V,q) for q in blocks])
        if keep:
            for A in maps:
                for jets in A:
                    for q in jets:q.eliminate_zeros();q.sort_indices()
        return maps
    def jets(self,x,maps=None):
        if maps is None:maps=self.maps
        r=[];off=0
        for M in maps:
            sparse=sp.issparse(M[0][0])
            n=(M[0][0] if sparse else M[0][0][2]).shape[1]
            y=x[off:off+n];off+=n
            if sparse:A=[[(P@y).reshape(self.geometry) for P in W] for W in M]
            else:A=[[U@(P@y).reshape(U.shape[1],V.shape[1])@V.T for U,V,P in W] for W in M]
            r.append(np.asarray(A))
        assert off==len(x)
        return r
    def positions(self,x):
        V=self.jets(x)
        for G,B in zip(V,self.base):G+=B
        return V
    def gap(self,Y):return float(Y[1][0,0,0,0]-Y[1][0,1,0,-1])
    def audit(self,x):
        Y=self.positions(x)
        return dict(gap=self.gap(Y),sites=int(np.prod(self.geometry)),poses=[
            self.N.residual(Y[0],w,i==1,i==0,True) for i,w in enumerate(Y)])

# R940 scalewise splitting on a fixed middle surface.
def whiten(Y,w):
    a,b,c=w
    R,S=Y[1],Y[2]
    return a*R,b*R+c*S

def err(U,V):
    return np.stack((dot(U,U)-1.,np.sqrt(2.)*dot(U,V),dot(V,V)-1.))
def quad(U,V):
    return np.stack((dot(U,U),np.sqrt(2.)*dot(U,V),dot(V,V)))

def project(E,goal):
    a,y,c=E
    m=.5*(a+c);x=a-m
    r=np.sqrt(x*x+.5*y*y+1.e-32)
    h=np.clip(m+r,-goal,goal);l=np.clip(m-r,-goal,goal)
    p=(h-l)*.5/r
    b=(h+l)*.5
    return np.stack([b+x*p,p*y,b-x*p])

def create(N,X):
    A,B,C=gram(X)
    d=A*C-B**2
    return 1./np.sqrt(A),-B/np.sqrt(A*d),np.sqrt(A/d)

def one_apply(maps,x,shape):
    if sp.issparse(maps[0][0]):return np.asarray([[(P@x).reshape(shape) for P in W] for W in maps])
    return np.asarray([[U@(P@x).reshape(U.shape[1],V.shape[1])@V.T for U,V,P in W] for W in maps])

class Dual:
    def __init__(self,old,grid,training,center=False):
        self.N=N=old.N
        self.X=old.base[0]
        self.target=gram(self.X)
        self.initial=old.base[1:]
        self.sizes=old.sizes
        self.n=old.dims[int(not center)];self.shape=old.geometry
        self.mult=create(N,self.X)
        if training:
            old.ids=[18 if center else 0];self.maps=maps=old.basis(grid,True)[0]
        else:self.maps=old.maps[int(not center)]
        if not training:return
        R=0.
        for j,w in enumerate([.0003,1.,1.,.000013,.000024,.000013]):
            for P in maps[j]:R=R+w*(P.T@P)
        self.reg=R
        mark=maps[0][0][0]-maps[0][1][len(N.phi)-1]
        self.Hmark=100*(mark.T@mark)
    def apply(self,x):return one_apply(self.maps,x,self.shape)
    def price(self,i,F):
        d=self.N.residual(self.X,F,i==0,False,True)
        d['gap']=float(F[0,0,0,0]-F[0,1,0,1])
        return d
    def normal(self,i,Y):
        a,b,c=self.mult
        U,V=whiten(Y,self.mult)
        maps=self.maps
        def row(R,S):
            D=R*a+S*b;W=S*c
            B=sum(P.multiply(u.ravel()[:,None]) for P,u in zip(maps[1]+maps[2],list(D)+list(W))).tocsr()
            B.eliminate_zeros()
            return B
        O=np.zeros_like(U)
        v=[row(2*U,O),row(np.sqrt(2.)*V,np.sqrt(2.)*U),row(O,2*V)]
        H=sum(B.T@B for B in v)
        if i==0:
            H+=self.Hmark
            hit=dot(Y[0],Y[0])>1.4926**2
            if hit.any():
                D=sum(P[hit.ravel()].multiply(u[hit,None]) for P,u in zip(maps[0],Y[0]))
                H+=.007*(D.T@D)
        F,A,B,C,D,E=Y
        a,b,c=dot(A,A),dot(A,B),dot(B,B)
        det=a*c-b*b;R=self.N.cfg["R"]
        N=cross(B,A)/np.sqrt(det)
        l,m,n,kh,kl=pencil((a,b,c),[-R*dot(N,t) for t in [C,D,E]])
        foci=[];grad=[]
        w=.000276
        for sign,J in [(1.,kh),(-1.,kl)]:
            hit=sign*J>.966
            if not hit.any():continue
            hh=hit.ravel()
            theta=.5*np.arctan2(np.sqrt(2.)*m[hit],(l-n)[hit])
            if sign<0:theta+=.5*np.pi
            aa=a[hit];bb=b[hit];cc=c[hit];dd=det[hit]
            y=np.sin(theta)*np.sqrt(aa/dd)
            x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
            T=x*x*C[:,hit]+(2*x*y)*D[:,hit]+y*y*E[:,hit]
            u=A[:,hit];r=B[:,hit];normal=N[:,hit]
            tang=x*u+y*r
            ta=dot(u,T);tb=dot(r,T)
            d1=(cc*ta-bb*tb)/dd
            d2=(-bb*ta+aa*tb)/dd
            V1=R*d1*normal-2.*(x*J[hit])*tang
            V2=R*d2*normal-2.*(y*J[hit])*tang
            rows=[V1,V2,-(R*x*x)*normal,-(2*R*x*y)*normal,-(R*y*y)*normal]
            mat=sum(P[hh].multiply((w*sign*t)[:,None]) for arr,row in zip(maps[1:],rows) for P,t in zip(arr,row)).tocsr()
            mat.eliminate_zeros()
            foci.append(w*sign*J[hit])
            grad.append(mat)
        if grad:
            W=sp.vstack(grad,format='csr')
            k0=np.concatenate(foci)
            H+=W.T@W
        else:W=sp.csr_matrix((0,self.n));k0=np.zeros(0)
        return H,v,err(U,V),W,k0,w
    def bound(self,i,q):
        return (q['focus'][0]<.99945 and q['height'][0]<-.029 and q['cylinder'][0]<-.061
            and (i or (q["radius"][0]<1.493145 and q["gap"]>.89633)))
def flip_e(E):
    W=E[:,:,::-1].copy()
    W[1]*=-1.
    return W
def normop(E):
    a,b,c=E
    return .5*(abs(a+c)+np.sqrt((a-c)**2+2.*b*b))
def unified(vals):
    B=sum(vals[:-1])+.5*vals[-1]
    return (B+flip_e(B))/(2*len(vals)-1)
def center_field(vals,n):
    c=unified(vals)
    best=c.copy()
    bound=np.maximum.reduce([normop(w-c) for w in vals])
    bound=np.maximum(bound,bound[:,::-1])
    for j in range(n):
        diff=[w-c for w in vals]
        v=np.maximum.reduce([normop(q) for q in diff])
        v=np.maximum(v,v[:,::-1])
        use=v<bound
        np.copyto(best,c,where=use)
        bound=np.minimum(bound,v)
        threshold=(.74+.235*(1.-.703**j))*v
        q=[z-project(z,threshold) for z in diff]
        w=[(normop(d)>threshold).astype(float) for d in diff]
        d=unified(q)
        weight=sum(w[:-1])+.5*w[-1]
        weight=(weight+weight[:,::-1])/(2*len(vals)-1)
        c+=.92*d/np.maximum(weight,1.e-14)
    return best
def evaluate(D,Y,steps=8,log_info=False):
    old=[D.price(i,v) for i,v in enumerate(Y)]
    A=[err(*whiten(v,D.mult)) for v in Y]
    c=center_field(A,steps)
    def price(c):return max(float(normop(x-c).max()) for x in A)/(1.-float(normop(c).max()))
    bound=price(c)
    good=all(D.bound(i,q) for i,q in enumerate(old))
    if log_info:
        group=A+[flip_e(x) for x in A[:-1]]
        lb=0.
        for j in range(1,len(group)):
            for i in range(j):
                ratio=normop(group[i]-group[j])/(2.+normop(group[i]+group[j]))
                if ratio.max()>lb:
                    u,v=np.unravel_index(np.argmax(ratio),ratio.shape)
                    lb=float(ratio[u,v]);pair=[i,j,float(D.N.v[u]),float(D.N.phi[u,v])]
        log("CENTER_EVAL",active=pair,lower=lb,old=old,bound=bound,mean=price(unified(A)),center_shift=float(normop(A[-1]).max()),steps=steps,
            ref=float(normop(c).max()),sites=int(np.prod(c.shape[1:])),good=good,seconds=time.monotonic()-started,memory=memory())
    # allow isolated missed feet to become active in the next resolve
    extra=max(max(0.,q['focus'][0]-.99675) for q in old)
    if old[0]['radius'][0]>=1.49320 or old[0]['gap']<.89625:return np.inf
    if any(q['height'][0]>=-.016 or q['cylinder'][0]>=-.032 for q in old):return np.inf
    if extra>.036:return np.inf
    p=np.maximum.reduce([normop(x-c) for x in A])/bound
    return (.75+.25*float((p**58).mean()**(1/58)))*bound+.000083*extra+.000231*max(0.,extra-.0021)

class Local:
    def __init__(self,D,i,Y,mu):
        self.shape=D.shape
        H,self.B,e,self.W,k,w=D.normal(i,Y)
        self.work=factor(H+mu*D.reg+sp.eye(D.n,format="csr")*1.e-16)
        self.e=e
        self.k=k
        self.WT=self.W.T.tocsr()
        self.z=e.copy();self.h=k.copy()
        self.w=w
    def adj(self,q):return sum(P.T@a.ravel() for P,a in zip(self.B,q))
    def step(self,r,g,relax):
        p=np.minimum(self.h,self.w*g)
        d=self.work(self.adj(2*r-self.z-self.e)+self.WT@(2*p-self.h-self.k))
        self.h+=relax*(self.k+self.W@d-p)
        z=self.e+np.asarray([(P@d).reshape(self.shape) for P in self.B])
        self.z+=relax*(z-r)
        self.d=d
    def lift(self,D):
        a,b=whiten(D.apply(self.d),D.mult)
        return self.work(-self.adj(quad(a,b)))

def propose(train,central,Y,mu,goal,cycles,guard):
    bases=[train]*(len(Y)-1)+[central]
    rows=[Local(D,i,F,mu) for i,(D,F) in enumerate(zip(bases,Y))]
    y=center_field([r.e for r in rows],10)
    vals=[y.copy() for q in rows]
    gamma=1.62
    for z in range(cycles):
        move=[]
        for j,row in enumerate(rows):
            d=row.z-vals[j]
            shift=.5*(d-project(d,goal))
            move.append(vals[j]+shift)
            row.step(row.z-shift,guard,gamma)
        r=[2*a-b for a,b in zip(move,vals)]
        c=unified(r)
        for v,m in zip(vals,move):v+=gamma*(c-m)
        if z in [0,cycles-1]:
            log("CONSENSUS",at=z,goal=goal,maxdual=max(float(abs(p.z).max()) for p in rows),
                norm=float(normop(c).max()),memory=memory(),seconds=time.monotonic()-started)
    return [row.d for row in rows],[row.lift(D) for row,D in zip(rows,bases)]

def compact(P):
    ind=np.argsort(-np.abs(P),axis=1)[:,:4]
    wt=np.take_along_axis(P,ind,axis=1)
    assert abs(np.sum(P*P)-np.sum(wt*wt))<2.e-12*(1+np.sum(P*P))
    return ind,wt


# Each check point includes the reflection of its material azimuth.
# Two extremizers are retained per material panel, plus a fine stratum.
def select_points(cfg,base,history,grid,round_number,keep):
    m=cfg['resolution'];width=m//grid["angular"]
    assert m%grid["angular"]==0 and grid["angular"]%2==0
    cuts=sorted(set(grid["knots"]+sum([w["knots"] for w,v in history],[])))
    off=cfg["scan"][round_number%len(cfg["scan"])]
    table=dict(sites=cuts,az=504,off=off)
    rng=np.random.default_rng(217+round_number)
    records=[];peaks=[];npoints=0
    # Tensor knots of all the incoming and new physical splines.
    js=np.unique(np.concatenate([np.arange(0,m+1,m//b['angular']) for b in [w for w,v in history]+[grid]]))
    assert all(m%b['angular']==0 for b in [w for w,v in history]+[grid])
    midjs=np.unique(np.r_[js,(js[:-1]+js[1:]+round_number%2)//2])
    extra=int(np.argmin(abs(np.array(off)-.5)))
    ids=[0,9,18,36,27]
    for lo in range(0,m//2,9*width):
        hi=min(m//2,lo+9*width)
        r=np.arange(lo,hi+int(hi==m//2))
        cfg["batch"]=q=np.unique(np.r_[0,r,m-r,m])
        test=Sheet(cfg,base,grid,table,history,False)
        X=test.base[0];fields=test.base[1:]+[X]
        W=create(test.N,X);E=[];focal=None
        v=test.N.v
        pair=np.zeros(test.geometry)
        for i,Y in enumerate(fields):
            _,U,V,P,Q,D=Y
            a,b,c=gram(Y)
            N=cross(V,U)/np.sqrt(a*c-b*b)
            _,_,_,kh,kl=pencil((a,b,c),[-cfg['R']*dot(N,t) for t in (P,Q,D)])
            focus=np.maximum(kh,-kl)
            if i==0:focal=focus
            else:focal=np.maximum(focal,focus)
            E.append(err(*whiten(Y,W)))
        group=E+[flip_e(x) for x in E[:-1]]
        for i in range(5):
            for j in range(i):
                ratio=normop(group[i]-group[j])/(2.+normop(group[i]+group[j]))
                pair=np.maximum(pair,ratio)
        cx=center_field(E,3)
        Vmax=np.maximum.reduce([normop(w-cx) for w in E])
        a=np.searchsorted(q,r)
        def both(p):return np.maximum(p,p[:,::-1])[:,a]
        A=both(Vmax);B=both(focal);P=both(pair)
        npoints+=2*P.size
        def peak(p):
            i,j=np.unravel_index(np.argmax(p),p.shape)
            return [float(p[i,j]),float(v[i]),int(r[j])]
        peaks.append([peak(A),peak(B),peak(P)])
        if not keep:continue
        def values(rows,cols):
            js=a[cols]
            I=np.stack([rows,rows],axis=1)
            J=np.stack([js,len(q)-1-js],axis=1)
            Z=np.concatenate([f[:,:,I,J].transpose(2,3,0,1).reshape(len(rows),-1) for f in fields],axis=1)
            return np.column_stack([v[rows],r[cols],B[rows,cols],A[rows,cols],P[rows,cols],Z])
        def table_entries(p,mode):
            # A uniform panel here is one radial span by one new angular interval.
            n=(hi-lo)//width
            u=p[:,:n*width].reshape(len(cuts)-1,len(off),n,width).transpose(0,2,1,3).reshape(-1,len(off)*width)
            if mode<3:ind=np.argmax(u,axis=1)
            else:ind=rng.integers(0,u.shape[1],size=len(u))
            i,j=np.divmod(np.arange(len(ind)),n)
            rows=i*len(off)+ind//width;cols=j*width+ind%width
            return values(rows,cols)
        records.extend([table_entries(p,i) for i,p in enumerate([P,A,B])])
        for J,offset in [(midjs,0),(js,extra)]:
            cols=np.flatnonzero(np.isin(r,J))
            if not len(cols):continue
            rows=np.arange(offset,len(v),len(off))
            records.append(values(np.repeat(rows,len(cols)),np.tile(cols,len(rows))))
        if hi==m//2 or lo==0:
            j=-1 if hi==m//2 else 0
            if j==-1:
                special1=values(np.arange(len(v)),np.full(len(v),j))
            else:special0=values(np.arange(len(v)),np.full(len(v),j))
        del test,fields,group,W,X,Y,E,N
    del cfg['batch']
    high=[max(x[j] for x in peaks) for j in range(3)]
    log("DENSE",cycle=round_number,count=npoints,center=high[0],focus=high[1],pair=high[2],memory=memory(),seconds=time.monotonic()-started)
    if not keep:return
    u=np.concatenate([*records,special0,special1]);del records
    unique,ix=np.unique(u[:,:2],axis=0,return_index=True)
    u=u[ix]
    assert u[0,0]==0. and u[0,1]==0.
    return u

def compressed_basis(cfg,grid,N):
    m=grid["angular"]
    v,ii=np.unique(N.v,return_inverse=True)
    ii=np.repeat(ii,2)
    phi,jj=np.unique(N.phi.ravel(),return_inverse=True)
    x=grid["knots"];y=np.linspace(0.,np.pi/2,m+1)
    row=np.arange(0,len(jj)*16+1,16)
    Bs=[]
    for a,b in N.pairs:
        U=matrix_basis(x,v,a)*cfg["length"]**(-a)/(cfg["perimeter_scale"]*(1.-v[:,None]))**b
        V=matrix_basis(y,phi,b)
        si,X=compact(U);sj,Y=compact(V)
        indices=(si[ii,:,None]*V.shape[1]+sj[jj,None,:]).reshape(-1)
        value=(X[ii,:,None]*Y[jj,None,:]).reshape(-1)
        P=sp.csr_matrix((value,indices,row),shape=(len(jj),U.shape[1]*V.shape[1]))
        P.eliminate_zeros();P.sort_indices()
        Bs.append(P)
    return Bs

def setup(cfg,grid,u):
    j=u[:,1]
    N=object.__new__(Nodes)
    N.v=u[:,0];N.cfg=cfg;N.radial=1.-N.v[:,None]
    N.phi=np.stack([j,cfg["resolution"]-j],axis=1)*(np.pi/(2*cfg["resolution"]))
    N.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    Y=u[:,5:].reshape(len(u),3,2,6,3).transpose(1,3,4,0,2)
    Y=[np.ascontiguousarray(a) for a in Y]
    X=Y[-1];n=grid["angular"]
    D=object.__new__(Dual)
    D.N=N;D.X=X;D.mult=create(N,X);D.shape=N.phi.shape
    D.Bs=compressed_basis(cfg,grid,N)
    D.P=operators(grid["knots"],n,False)
    D.n=D.P[0].shape[1]
    A=copy.copy(D);A.P=operators(grid["knots"],n,True)
    A.n=A.P[0].shape[1]
    log("COMPRESSED",n=D.n,mid=A.n,samples=2*len(u),memory=memory(),seconds=time.monotonic()-started)
    return D,A,Y

def sparse_move(d,v):
    x=np.column_stack([M@v for M in d.P])
    return np.array([(B@x).T.reshape(3,*d.shape) for B in d.Bs])
def top(x,n):
    if n>=len(x):return np.arange(len(x))
    return np.argpartition(x,-n)[-n:]
def criteria(D,Y):
    v=[err(*whiten(f,D.mult)) for f in Y]
    c=center_field(v,6)
    a=np.maximum.reduce([normop(z-c) for z in v])
    b=np.zeros_like(a)
    for F in Y:
        _,U,V,S,T,W=F
        r,s,t=gram(F)
        N=cross(V,U)/np.sqrt(r*t-s*s)
        _,_,_,kh,kl=pencil((r,s,t),[-D.N.cfg['R']*dot(N,z) for z in (S,T,W)])
        b=np.maximum(b,np.maximum(kh,-kl))
    return a.max(axis=1),b.max(axis=1)
def restrict(D,train,hot,cfg,maximum):
    # Build a compact piece of the full spline by the actual supports at
    # the current worst sites.  Include every check foot it acts on.
    pick=np.ravel(np.column_stack([2*train,2*train+1]))
    rows=D.Bs[0]
    dom=rows.shape[1]
    signals=np.zeros(dom)
    for j in (0,1,2,3,5):
        M=D.Bs[j]
        J=M.copy()
        J.data.fill(1.)
        signals+=J.T@np.repeat(hot,2)
        del J
    coeff=sum(abs(P).T@signals for P in D.P)
    active=top(coeff,maximum)
    active=np.sort(active[coeff[active]>0.])
    maps=[P[:,active].tocsr() for P in D.P]
    z=copy.copy(D);z.shape=(len(train),2)
    z.maps=[];z.n=len(active);z.mult=tuple(u[train] for u in D.mult)
    z.reg=0.
    for i,(c,B) in enumerate(zip([.00035,1.,1.,.000012,.000023,.000012],D.Bs)):
        values=[]
        for P in maps:
            F=(B@P).tocsr();F.eliminate_zeros();F.sort_indices()
            z.reg=z.reg+c*((F.T@F).tocsr())
            values.append(F[pick])
            del F
        z.maps.append(values)
    P=z.maps[0];mark=P[0][0]-P[1][1]
    z.Hmark=100.*(mark.T@mark)
    z.reg*=len(train)/len(hot)
    return z,active

def solve(cfg,u,grid,idx):
    D,A,T=setup(cfg,grid,u)
    gap0=np.zeros(D.n);X=[gap0.copy(),gap0.copy(),np.zeros(A.n)]
    Z=[D,D,A]
    hi=evaluate(D,T,11,True)
    assert np.isfinite(hi)
    fo,fx=criteria(D,T)
    trace=np.zeros_like(fx)
    for j,(mu,ratio,epochs) in enumerate(cfg["sparse_steps"]):
        rng=np.random.default_rng(10351+idx*113+j)
        m=cfg["samples"]
        w=np.maximum(fo/1.e-6,.79+129.*(fx-.9966))
        rank=np.maximum(w,trace)
        marks=np.unique(np.r_[0,top(rank,m),top(fx,m//2),top(fo,m//2),rng.integers(0,len(w),m)])
        coupling=np.clip((rank-.72)*5.,0.,1.7)**3
        coupling[top(rank,m//4)]+=.2
        P,p=restrict(D,marks,coupling,cfg,cfg["maxvars"])
        Q,q=restrict(A,marks,coupling,cfg,cfg["maxvars"]//2)
        Y=[F[:,:,marks] for F in T]
        goal=max(.000000764,min(hi,.00000120)*ratio)
        log("SPARSE_STEP",round=idx,j=j,n=len(p),ncentral=len(q),feet=2*len(marks),
            goal=goal,memory=memory(),seconds=time.monotonic()-started)
        a,b=propose(P,Q,Y,mu,goal,epochs,cfg["guard"])
        del P,Q,Y
        def expand(h):
            y=[]
            for d,c,z in zip(Z,[p,p,q],h):
                f=np.zeros(d.n);f[c]=z;y.append(f)
            return y
        a,b=expand(a),expand(b)
        best=hi;win=None
        trace*=.82
        for r in [1.,.58,.32,.176,.09,.033,.015,.005,.0015]:
            delta=[r*v+r*r*t for v,t in zip(a,b)]
            S=[F+sparse_move(d,h) for d,F,h in zip(Z,T,delta)]
            cost=evaluate(D,S,11)
            if r==1. and cost>=hi:
                t,g=criteria(D,S)
                trace=np.maximum(trace,np.maximum(t*1.e6,.8+110*(g-.996)))
            if cost<best:
                best=cost
                win=delta,S,r
                if r==1. or cost<hi*.89:break
            elif win is not None:break
        if win is not None:
            delta,T,alpha=win
            X=[x+y for x,y in zip(X,delta)]
            hi=evaluate(D,T,11,True)
            fo,fx=criteria(D,T)
            log("SPARSE_ACCEPT",round=idx,j=j,alpha=alpha,price=hi,seconds=time.monotonic()-started)
        else:log("SPARSE_REJECT",round=idx,j=j,price=hi,seconds=time.monotonic()-started)
    evaluate(D,T,36,True)
    return np.concatenate(X[2:]+X[:2])

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    def read(item):
        path=Path(item['input'])
        assert hashlib.sha256(path.read_bytes()).hexdigest()==item["sha"]
        return np.load(path,allow_pickle=False)
    base,prior=map(read,cfg["sources"])
    def grid(s):
        return dict(knots=sorted(set(cfg["knots"]+s["add"])),angular=s["angular"])
    history=[(grid(st),prior["level"+str(i)]) for i,st in enumerate(cfg["past"])]
    import gc
    for j,st in enumerate(cfg["patch"]):
        g=grid(st)
        u=select_points(cfg,base,history,g,j,True)
        log("SITES",round=j,saved=len(u),memory=memory(),seconds=time.monotonic()-started)
        gc.collect()
        y=solve(cfg,u,g,j)
        del u;gc.collect()
        history.append((g,y))
        dst=out/f"local-{j}.npz"
        np.savez_compressed(dst,**{f"level{k}":b for k,(gg,b) in enumerate(history)})
        log("COUPLED_END",level=j,sha=hashlib.sha256(dst.read_bytes()).hexdigest(),seconds=time.monotonic()-started,memory=memory())
    select_points(cfg,base,history,g,len(cfg["patch"]),False)
if __name__=="__main__":main()
