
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
        if self.id==9:self.h=self.h[self.h!=N.ns]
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

def polar_rows(N):
    # Three true additional pole controls. They have identically zero
    # two-jet on v<=.58, and are quadratic polynomials in local Cartesian
    # pole coordinates for v>=.91.
    r=np.polynomial.Polynomial([1.,-1.]);v=1.-N.radial[:,0]
    L=N.L
    w=np.polynomial.Polynomial([-.58/.33,1./.33])
    J=10*w**3-15*w**4+6*w**5
    out=[]
    for a,b in N.pairs:
        cols=[]
        for power,k in [(0,0),(2,0),(2,2)]:
            p=(r*L)**power/(2. if power else 1.)
            d=(p*J).deriv(a)(v)
            d[v<=.58]=0.
            d[v>=.91]=p.deriv(a)(v[v>=.91])
            z=(k**b)*np.cos(k*N.phi+b*np.pi/2.)
            cols.append(((d/L**a)[:,None]*z)/(N.radial*N.C)**b)
        out.append(np.stack(cols,axis=-1))
    return np.asarray(out)
class Dual:
    def __init__(self,old,grid,training,center=False):
        self.N=N=old.N
        self.X=old.base[0]
        self.target=gram(self.X)
        self.initial=old.base[1:]
        self.sizes=old.sizes
        self.np=2 if center else 3
        self.n=old.dims[int(not center)]+self.np;self.shape=old.geometry
        self.pol=polar_rows(N)[:,:,:,:self.np].copy()
        self.mult=create(N,self.X)
        if training:
            old.ids=[18 if center else 0];self.maps=maps=old.basis(grid,True)[0]
        else:self.maps=old.maps[int(not center)]
        if not training:return
        R=0.
        for j,w in enumerate([.0003,1.,1.,.000102,.000204,.000102]):
            for P in maps[j]:R=R+w*(P.T@P)
        self.reg=R
        mark=maps[0][0][0]-maps[0][1][len(N.phi)-1]
        self.mark=mark
        self.Hmark=1.*(mark.T@mark)
    def apply(self,x):
        if sp.issparse(self.maps[0][0]):return one_apply(self.maps,x,self.shape)
        G=one_apply(self.maps,x[:-self.np],self.shape)
        G[:,2]+=self.pol@x[-self.np:]
        return G
    def price(self,i,F):
        d=self.N.residual(self.X,F,i==0,False,True)
        d['gap']=float(F[0,0,0,0]-F[0,1,0,-1])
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
                H+=.002*(D.T@D)
        F,A,B,C,D,E=Y
        a,b,c=dot(A,A),dot(A,B),dot(B,B)
        det=a*c-b*b;R=self.N.cfg["R"]
        N=cross(B,A)/np.sqrt(det)
        l,m,n,kh,kl=pencil((a,b,c),[-R*dot(N,t) for t in [C,D,E]])
        foci=[];grad=[]
        w=.00148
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
        radial=np.broadcast_to(self.N.radial,a.shape)
        floor=A[2]/radial
        hit=floor<.065
        if hit.any():
            wa=.00069
            grad.append(maps[1][2][hit.ravel()].multiply((-wa/radial[hit])[:,None]).tocsr())
            foci.append(w*.9921+wa*(.0305-floor[hit]))
        cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/radial**2
        hit=cyl<.105
        if hit.any():
            wc=.00053
            h=hit.ravel();r2=radial[hit]**2
            Z=F[:,hit]-2*R*N[:,hit];Z[2]=0.
            I=dot(Z,A[:,hit]);J=dot(Z,B[:,hit])
            x=(c[hit]*I-b[hit]*J)/det[hit];y=(a[hit]*J-b[hit]*I)/det[hit]
            nn=N[:,hit];t=nn.copy();t[2]=0.
            vals=[t,-x*nn,-y*nn]
            grad.append(sum(P[h].multiply((-wc*u/r2)[:,None]) for row,matrix in zip(vals,maps[:3]) for u,P in zip(row,matrix)).tocsr())
            foci.append(w*.9921+wc*(.060-cyl[hit]))
        if i==0:
            grad.append(-.8*self.mark)
            foci.append(np.array([.8*(.89650-(F[0,0,0]-F[1,0,-1]))+w*.9934]))
            radius=np.sqrt(dot(F,F))
            hit=radius>1.493056
            if hit.any():
                grad.append(sum(P[hit.ravel()].multiply((.24*t[hit]/radius[hit])[:,None]) for P,t in zip(maps[0],F)).tocsr())
                foci.append(.24*(radius[hit]-1.49331)+w*.993)
        if grad:
            W=sp.vstack(grad,format='csr')
            k0=np.concatenate(foci)
            H+=W.T@W
        else:W=sp.csr_matrix((0,self.n));k0=np.zeros(0)
        return H,v,err(U,V),W,k0,w
    def bound(self,i,q):
        return (q['focus'][0]<.99961 and q['height'][0]<-.016 and q['cylinder'][0]<-.036
            and (i or (q["radius"][0]<1.49346 and q["gap"]>.6*q['radius'][0]+.000052)))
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
    # At fixed deviatoric center, balance the two supporting scalar
    # directions exactly. Invariant under the material exchange.
    m=(best[0]+best[2])*.5
    A=-np.inf;B=-np.inf
    for v in vals:
        d=v-best
        r=np.sqrt((.5*(d[0]-d[2]))**2+.5*d[1]**2)
        t=.5*(d[0]+d[2])
        A=np.maximum(A,r+t);B=np.maximum(B,r-t)
    a=np.maximum(A,A[:,::-1]);b=np.maximum(B,B[:,::-1])
    best[0]+=.5*(a-b);best[2]+=.5*(a-b)
    return best
def marks(check,Y,cfg,clock):
    # One pair comprises azimuth j and its exchanged material azimuth.
    v,w=check.shape
    vals=[err(*whiten(p,check.mult)) for p in Y]
    center=check.goal
    value=np.maximum.reduce([normop(v-center) for v in vals])
    pressure=np.zeros_like(value)
    for P in Y:
        _,A,B,C,D,E=P
        a,b,c=dot(A,A),dot(A,B),dot(B,B)
        N=cross(B,A)/np.sqrt(a*c-b*b)
        _,_,_,hi,lo=pencil((a,b,c),[-cfg["R"]*dot(N,t) for t in (C,D,E)])
        pressure=np.maximum(pressure,np.maximum(hi,-lo))
    half=(w+1)//2
    def pair(p):return np.maximum(p,p[:,::-1])[:,:half].ravel()
    V=pair(value);F=pair(pressure)
    def top(z,n):return np.argpartition(z,-n)[-n:]
    select=cfg['select']
    rng=np.random.default_rng(1221+clock)
    # The correction has cubic support on the NEW mesh. Always impose
    # the tensor product of actual knots and their material midpoints.
    # Supplement with pairs at staggered thirds, pressure and recent misses.
    g=check.design
    vv=check.N.v
    knots=np.asarray(g['knots'])
    def closest(z):
        k=np.clip(np.searchsorted(vv,z),1,len(vv)-1)
        return k-(np.abs(vv[k-1]-z)<np.abs(vv[k]-z)).astype(int)
    ri=closest(np.r_[knots,.5*(knots[1:]+knots[:-1])])
    w1=2*g['angular']
    sj=np.rint(np.arange(w1//2+1)*(w-1)/w1).astype(int)
    lattice=(ri[:,None]*half+sj[None,:]).ravel()
    # Staggered checks in the complementary cells.
    size=cfg["strata"]
    spread=((np.arange(size)+rng.random(size))*len(V)/size).astype(np.int64)
    indices=np.unique(np.r_[0,lattice,spread,top(F,select//2),top(V,select),check.failed])
    a,b=np.divmod(indices,half)
    i=np.stack((a,a),axis=1);j=np.stack((b,w-1-b),axis=1)
    log("ENRICH",cycle=clock,sites=int(i.size),maximal=float(V.max()),focus=float(F.max()),seconds=time.monotonic()-started)
    return i,j

def compact(P):
    ind=np.argsort(-np.abs(P),axis=1)[:,:4]
    wt=np.take_along_axis(P,ind,axis=1)
    assert abs(np.sum(P*P)-np.sum(wt*wt))<2.e-12*(1+np.sum(P*P))
    return ind,wt

def whole_penalty(d,weights):
    R=0.
    for a,coeff in enumerate(weights):
        U,V,_=d.maps[a][0]
        # Every Cartesian component has the same pair of derivative tables.
        T=sp.kron(sp.csr_matrix(U.T@U),sp.csr_matrix(V.T@V),format='csr')
        for u,v,P in d.maps[a]:
            assert np.array_equal(U,u) and np.array_equal(V,v)
            R=R+coeff*((P.T@T)@P)
        del T
    # Extra polar columns are separated only in the regularizer, with
    # the exact mixed penalty retained in the residual at sampled points.
    extra=sum(c*(M.reshape(-1,d.np).T@M.reshape(-1,d.np)) for M,c in zip(d.pol,weights))
    R=sp.block_diag([R,sp.csr_matrix(extra)],format="csr")
    probe=np.random.default_rng(1537).normal(size=d.n)*1.e-6
    probe[-d.np:]=0.
    predicted=float(probe@(R@probe))
    true=sum(c*float(np.sum(v*v)) for c,v in zip(weights,d.apply(probe)))
    assert abs(predicted-true)<2.e-10*max(1.,true)
    log("ENTIRE_PENALTY",n=d.n,predicted=predicted,direct=true,memory=memory())
    return R/np.prod(d.shape)

def sampled(check,Y,i,j):
    import copy
    z=copy.copy(check)
    z.N=copy.copy(check.N)
    z.N.radial=check.N.radial[i,0]
    z.shape=i.shape
    assert z.N.radial.shape==i.shape and j[0,0]==0 and j[0,1]==check.shape[1]-1 and i[0,0]==0
    z.maps=[]
    for jets in check.maps:
        U,V,_=jets[0]
        si,x=compact(U);sj,y=compact(V)
        u=i.ravel();v=j.ravel();N=len(u)
        index=(si[u,:,None]*V.shape[1]+sj[v,None,:]).reshape(-1)
        val=(x[u,:,None]*y[v,None,:]).reshape(-1)
        B=sp.csr_matrix((val,index,np.arange(0,16*N+1,16)),shape=(N,U.shape[1]*V.shape[1]))
        B.eliminate_zeros()
        maps=[]
        for _,_,M in jets:
            F=(B@M).tocsr();F.eliminate_zeros();F.sort_indices();maps.append(F)
        tail=check.pol[len(z.maps),i,j].reshape(N,z.np)
        z.maps.append([sp.hstack([P,sp.csr_matrix(tail) if a==2 else sp.csr_matrix((N,z.np))],format="csr") for a,P in enumerate(maps)])
    z.mult=tuple(f[i,j] for f in check.mult)
    R=0.
    for a,c in enumerate([.0003,1.,1.,.000102,.000204,.000102]):
        for M in z.maps[a]:R=R+c*(M.T@M)
    z.reg=.067*R+i.size*check.whole
    P=z.maps[0]
    mark=P[0][0]-P[1][1]
    z.mark=mark
    z.Hmark=mark.T@mark
    T=[F[:,:,i,j] for F in Y]
    v0=np.random.default_rng(54).normal(size=check.n)*1.e-7
    diff=float(np.max(np.abs(z.apply(v0)-check.apply(v0)[:,:,i,j])))
    assert diff<1.e-10 and abs((mark@v0)[0]-(z.apply(v0)[0,0,0,0]-z.apply(v0)[0,1,0,1]))<1.e-14
    log("MAP_TEST",error=diff,memory=memory(),seconds=time.monotonic()-started)
    return z,T


def bend(T):
    # Reverse longitude and exchange physical axes, including one angular derivative.
    W=T[:,[1,0,2],:,::-1].copy()
    W[[2,4]]*=-1.
    return W

def axis_gap(T):return float(T[0,0,0,0]-T[0,1,0,-1])
def origin(Y,f):
    A,B,H=Y
    b=axis_gap(B)/axis_gap(A)
    assert .3<b<.86
    z=.5*b if f==0 else .5*(1.+b)
    t=[1.,b,0.,-b,-1.]
    w=np.array([np.prod([(z-x)/(y-x) for x in t if x!=y]) for y in t])
    Q=w[0]*A+w[1]*B+w[2]*H+w[3]*bend(B)+w[4]*bend(A)
    g=axis_gap(Q)
    assert abs(g-z*axis_gap(A))<5.e-9
    log('INSERT',id=f,b=b,z=z,gap=g,weights=w.tolist())
    return Q,g
def merit(check,Y,target,alpha,logdata=False):
    e=err(*whiten(Y,check.mult))-check.goal
    op=normop(e)
    try:r=check.price(1,Y)
    except ValueError:return float('inf')
    rms=float(np.sqrt(np.mean(op**2)));peak=float(op.max())
    focal=max(0.,r['focus'][0]-.9964)
    bad=max(0.,r['height'][0]+.015,r['cylinder'][0]+.033)
    gap=abs(target-axis_gap(Y))
    fitness=(1.-alpha)*rms+alpha*peak+.00028*focal+.0037*max(0.,focal-.006)+.009*bad+.0015*gap
    if logdata:
        i,j=np.unravel_index(np.argmax(op),op.shape)
        return dict(peak=peak,rms=rms,merit=fitness,at=[float(check.N.v[i]),float(check.N.phi[j])],gap_error=gap,**{k:r[k] for k in ('focus','height','cylinder','gap')})
    return fitness
def propose(D,Y,target,goal,mu,iters,first,ratio):
    H,B,e,W,k,w=D.normal(0 if first else 1,Y)
    H=H+48.*(W.T@W)
    W=W*7.;k=k*7.;w=w*7.
    e-=goal
    wg=.01 if first else .000001
    delta=target-axis_gap(Y)
    H=H+wg*D.Hmark+mu*D.reg+sp.eye(D.n,format="csr")*2.e-16
    F=factor(H)
    def adj(E):return sum(P.T@a.ravel() for P,a in zip(B,E))
    right=wg*D.mark.T.toarray().ravel()*delta
    g=w*.99782
    WT=W.T.tocsr()
    d=F(right-adj(e)-WT@np.maximum(0.,k-g))
    def error(d):return e+np.array([(P@d).reshape(D.shape) for P in B])
    if iters:
        z=error(d);u=k+W@d
        value=float(normop(e).max())
        tol=ratio*value
        for j in range(iters):
            p=project(z,tol)
            q=np.minimum(u,g)
            d=F(right+adj(2*p-z-e)+WT@(2*q-u-k))
            z+=1.61*(error(d)-p)
            u+=1.61*(W@d+k-q)
    a,b=whiten(D.apply(d),D.mult)
    return d,F(-adj(quad(a,b)))
def diagnostic(M,Y,cut):
    from scipy.spatial import cKDTree
    U,V=whiten(Y,M.mult)
    a,b,c=err(U,V)
    d=.5*np.sqrt((a-c)**2+2.*b*b)
    plus=.5*(a+c)+d
    minus=-.5*(a+c)+d
    hi=max(float(plus.max()),float(minus.max()))
    f=np.arctan2(np.sqrt(2.)*b,a-c)*.5
    def slots(w,angle):
        i,j=np.nonzero(w>=cut*hi)
        A=Y[0][:,i,j].T
        z=angle[i,j]
        T=np.cos(z)[:,None]*U[:,i,j].T+np.sin(z)[:,None]*V[:,i,j].T
        T/=np.linalg.norm(T,axis=1)[:,None]
        return A,T,w[i,j]
    I,T,aa=slots(plus,f)
    J,Q,bb=slots(minus,f+np.pi/2)
    def pairs(X,Z,other=False):
        A,L,wa=X;B,N,wb=Z
        if len(A)==0 or len(B)==0:return {}
        d,j=cKDTree(B).query(A,k=min(64,len(B)))
        d=d.reshape(len(A),-1);j=j.reshape(len(A),-1)
        v=abs((L[:,None,:]*N[j]).sum(axis=2))
        if not other:v=np.sqrt(np.maximum(0.,1.-v*v))
        r=[]
        for m in [.0005,.001,.002,.005,.01,.025,.06]:
            h=d<=m
            r.append(float(np.max(v[h])) if h.any() else None)
        return dict(near=float(np.min(d)),trans=r)
    z=I,T,aa;w=J,Q,bb
    return dict(cut=cut,peak=hi,num=[len(I),len(J)],opposite=pairs(z,w,True),upper=pairs(z,z),lower=pairs(w,w))
def price_fixed(M,Y,mode,first,detail=False):
    G=M.price(1,Y)
    value=normop(err(*whiten(Y,M.mult)))
    b=float(value.max());p=float(np.mean((value/b)**mode)**(1./mode))
    g=G['gap']
    f=max(0.,G['focus'][0]-.9985)
    s=b*(.76+.24*p)+.00066*f+.045*max(0.,f-.00063)
    if first:s+=.02*max(0.,G['radius'][0]-1.49335,.6*G['radius'][0]+.000128-g)
    s+=.003*max(0.,G['height'][0]+.016,G['cylinder'][0]+.035)
    if detail:
        i,j=np.unravel_index(np.argmax(value),value.shape)
        return dict(peak=b,loss=s,focal=G['focus'][0],focusAt=G['focus'][1:],D=2.*G['radius'][0],gap=g,ratio=g/(2.*G['radius'][0]),height=G['height'][0],wall=G['cylinder'][0],at=[float(M.N.v[i]),float(M.N.phi[j])])
    return s


def polar_price(M,now,old,threshold):
    # Both differentials in the same oriented orthonormal material frame.
    U,V=whiten(now,M.mult);I,J=whiten(old,M.mult)
    a,b,c=err(U,V)
    plus=.5*(a+c+np.sqrt((a-c)**2+2.*b*b))
    peak=normop((a,b,c)).max()
    i,j=np.nonzero(plus>=threshold*peak)
    if not len(i):return dict(count=0)
    theta=.5*np.arctan2(np.sqrt(2.)*b[i,j],a[i,j]-c[i,j])
    v=np.stack([np.cos(theta),np.sin(theta)],axis=-1)
    A=np.stack([U[:,i,j].T,V[:,i,j].T],axis=-1)
    B=np.stack([I[:,i,j].T,J[:,i,j].T],axis=-1)
    R,s,W=np.linalg.svd(B,full_matrices=False)
    Q=R@W
    def apply(T):return np.squeeze(T@v[...,None],axis=-1)
    def d(p,q):return np.sum(p*q,axis=-1)
    x,y,z=apply(A),apply(B),apply(Q)
    speed=np.sqrt(d(x,x))
    inherited=d(y,z)
    loss=np.maximum(0.,speed-d(z,x))
    reserve=speed-inherited
    excess=reserve-loss
    # Compare normal transport with the raw rotation cost.
    n=np.cross(A[:,:,0],A[:,:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    m=np.cross(B[:,:,0],B[:,:,1]);m/=np.linalg.norm(m,axis=1)[:,None]
    tilt=d(m,n)
    assert tilt.min()>.75
    t=z-(m+n)*(d(z,n)/(1.+tilt))[:,None]
    cost=np.maximum(0.,speed-d(t,x))
    worst=np.argmin(excess)
    return dict(count=len(i),negative=int((excess<0.).sum()),loss=float(loss.max()),transport=float(cost.max()),min=float(excess.min()),
        at=[float(M.N.v[i[worst]]),float(M.N.phi[j[worst]])],reserve=float(reserve[worst]),angular=float(loss[worst]),
        maxposition=float(np.sqrt(dot(now[0]-old[0],now[0]-old[0])).max()))

def run():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    def read(it):
        f=Path(it['input'])
        assert hashlib.sha256(f.read_bytes()).hexdigest()==it['sha']
        return np.load(f,allow_pickle=False)
    parent,old=map(read,cfg['sources'])
    history=[]
    def layout(g):return dict(angular=g['angular'],knots=sorted(set(cfg["knots"]+g["add"])))
    for j,w in enumerate(cfg["past"]):history.append((layout(w),old["level"+str(j)]))
    sites=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["past"]+cfg["prior"]+cfg["extra"]+cfg["tight"]+cfg["patch"]],[])))
    grids=[layout(s) for s in cfg["patch"]]
    test=Sheet(cfg,parent,grids[0],dict(sites=sites,az=cfg['full'],off=cfg["check"]["off"]),history,False)
    R0=polar_rows(test.N)
    off=0
    for i,body in enumerate(test.base):
        n=3 if i else 2
        body[:,2]+=R0[:,:,:,:n]@old["pole"][off:off+n]
        off+=n
    assert off==len(old["pole"])
    del R0
    bodies={v:test.base[cfg['ids'].index(v)] for v in cfg["trials"]}
    test.N.basis=test.N.tail=test.N.seam=None
    for j,st in enumerate(cfg['prior']):
        g=layout(st)
        test.maps=test.basis(g,False)
        test.dims=[q[0][0][2].shape[1] for q in test.maps]
        D=Dual(test,g,False)
        for v,Y in bodies.items():
            p=Path("annulus")/("fixed-%d-2.npz"%v)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg['saved'][str(v)]
            old=np.load(p,allow_pickle=False)
            Y+=D.apply(old["x"+str(j)])
        del D,old
    for j,st in enumerate(cfg['extra']):
        g=layout(st)
        test.maps=test.basis(g,False)
        test.dims=[q[0][0][2].shape[1] for q in test.maps]
        D=Dual(test,g,False)
        for v,Y in bodies.items():
            p=Path("annulus")/("polar-%d-1.npz"%v)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg['sha2'][str(v)]
            old=np.load(p,allow_pickle=False)
            Y+=D.apply(old["x"+str(j)])
        del D,old
    f=Path('tight-2-2.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["prev"]
    src=np.load(f,allow_pickle=False)
    for j,st in enumerate(cfg["tight"]):
        g=layout(st)
        test.maps=test.basis(g,False)
        test.dims=[q[0][0][2].shape[1] for q in test.maps]
        D=Dual(test,g,False)
        bodies[2]+=D.apply(src["x"+str(j)])
        del D
    log("SOURCE",sites=int(np.prod(test.geometry)))
    coeff={i:{} for i in bodies}
    for level,grid in enumerate(grids):
        test.maps=test.basis(grid,False)
        test.dims=[q[0][0][2].shape[1] for q in test.maps]
        M=Dual(test,grid,False)
        M.whole=whole_penalty(M,cfg['whole'])
        M.design=grid
        M.goal=np.zeros((3,*M.shape))
        for v,start in bodies.items():
            M.failed=np.zeros(0,dtype=np.int64)
            x=np.zeros(M.n);Y=start
            if not level:
                for cut in [.8,.94]:
                    log("SLOTS",label=v,level=-1,**diagnostic(M,Y,cut))
            for k,(mu,iters,ratio,mode) in enumerate(cfg["cycles"][level]):
                a=price_fixed(M,Y,mode,v==0,True)
                log("RESOLVE",level=level,label=v,step=k,**a,memory=memory(),seconds=time.monotonic()-started)
                I,J=marks(M,[Y],cfg,k)
                D,Z=sampled(M,[Y],I,J)
                d,dd=propose(D,Z[0],axis_gap(start),M.goal[:,I,J],mu,iters,v==0,ratio)
                del D,Z
                best=a["loss"];take=None
                for t in [1.,.68,.412,.237,.123,.063,.026,.01,.0035]:
                    for h in [1.,0.]:
                        z=x+t*d+t*t*h*dd
                        F=start+M.apply(z)
                        price=price_fixed(M,F,mode,v==0,True)
                        if price['focal']>max(.99918,a['focal']) or price['peak']>a['peak']*(1.021 if a['focal']>.99924 else 1.) or price['height']>-.012 or price['wall']>-.022:continue
                        score=price['loss']
                        if score<best:best=score;take=z,F,t,h
                    if take and (best<a["loss"]*.94 or t<.42):break
                if take:
                    x,Y,t,h=take
                    log("NEXT",t=t,lift=h,loss=best)
                else:log("REJECT",level=level,step=k,label=v)
            for th in [.9,.975,.999]:
                log("POLAR",label=v,level=level,cut=th,**polar_price(M,Y,start,th))
            bodies[v]=Y
            coeff[v]["x%d"%level]=x
            f=out/("focal-%d-%d.npz"%(v,level))
            np.savez_compressed(f,**coeff[v])
            for cut in [.8,.94]:
                log("SLOTS",label=v,level=level,**diagnostic(M,Y,cut))
            log("FIXED",level=level,label=v,sha=hashlib.sha256(f.read_bytes()).hexdigest(),
                **price_fixed(M,Y,58,v==0,True),memory=memory(),seconds=time.monotonic()-started)
if __name__=="__main__":run()
