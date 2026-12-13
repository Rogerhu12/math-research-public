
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
            J=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr')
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
import ctypes,subprocess
def build():
    Path('plane.cc').write_text(r"""#include <cmath>
#include <algorithm>
using namespace std;
extern "C" void center(int h,int w,int l,int steps,double** E,double* B){
 int n=h*w,t=(w+1)/2;
 #pragma omp parallel for num_threads(4) schedule(dynamic,128)
 for(int ix=0;ix<h*t;ix++){
   const int i=ix/t,j=ix-i*t,k=i*w+j,r=i*w+w-1-j;
   double a[32],b[32],d[32],x=0,y=0;
   int m=0;
   for(int g=0;g<l;g++){
      for(int side=0;side<(g+1==l?1:2);side++){
         int u=side?r:k;
         double p=E[g][u],q=E[g][2*n+u];
         a[m]=(p+q)*.5;b[m]=(p-q)*.5;d[m]=(side?-1.:1.)*E[g][n+u]*sqrt(.5);
         x+=b[m];y+=d[m];m++;
      }
   }
   x/=m;y/=m;
   double R=1.e-40;
   for(int u=0;u<m;u++)R=max(R,(x-b[u])*(x-b[u])+(y-d[u])*(y-d[u]));
   double ex=1,ey=1,ez=0,scale=sqrt(R);
   double best=1.e50,bx=0,by=0,bt=0;
   for(int it=0;it<steps;it++){
      if(k==r)y=0.;
      int ip=0,iz=0;double plus=-1.e50,minus=plus,di=0,dj=0;
      for(int u=0;u<m;u++){
         double f=x-b[u],g=y-d[u];
         double D=sqrt(f*f+g*g);
         if(D+a[u]>plus){plus=D+a[u];ip=u;di=D;}
         if(D-a[u]>minus){minus=D-a[u];iz=u;dj=D;}
      }
      if(plus+minus<best){
          best=plus+minus;bx=x;by=y;bt=.5*(plus-minus);
      }
      if(best-(a[ip]-a[iz]+hypot(b[ip]-b[iz],d[ip]-d[iz]))<2.e-15)break;
      di=di>0?1./di:0.;dj=dj>0?1./dj:0.;
      double gx=(x-b[ip])*di+(x-b[iz])*dj;
      double gy=(y-d[ip])*di+(y-d[iz])*dj;
      if(k==r)gy=0.;
      double u=ex*gx+ez*gy,v=ez*gx+ey*gy,L=gx*u+gy*v;
      if(L<1.e-24)break;
      L=1./sqrt(L);
      u*=L;v*=L;
      x-=(scale/3)*u;y-=(scale/3)*v;
      ex=(ex-2./3*u*u)*(4./3);ey=(ey-2./3*v*v)*(4./3);
      ez=(ez-2./3*u*v)*(4./3);
   }
   B[k]=B[r]=bt+bx; B[2*n+k]=B[2*n+r]=bt-bx;
   B[n+k]=by*sqrt(2.); B[n+r]=-B[n+k];
 }
}""")
    subprocess.run(['g++','-march=native','-std=c++17','-O3','-fopenmp','-shared','-fPIC','plane.cc','-o','plane.so'],check=True)
    lib=ctypes.CDLL('./plane.so')
    fn=lib.center
    fn.argtypes=[ctypes.c_int]*4+[ctypes.POINTER(ctypes.c_void_p),ctypes.c_void_p]
    fn.restype=None
    return fn
fast=build()
def center_field(vals,n):
    if not n:return unified(vals)
    data=[np.ascontiguousarray(q,dtype='d') for q in vals]
    _,h,w=data[0].shape
    out=np.empty_like(data[0])
    assert len(data)<17
    a=(ctypes.c_void_p*len(data))(*[y.ctypes.data for y in data])
    fast(h,w,len(data),n,a,out.ctypes.data)
    assert np.isfinite(out).all()
    return out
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
                    lb=float(ratio[u,v]);pair=[i,j,float(D.N.v[u]),float(D.N.phi[v])]
        log("CENTER_EVAL",active=pair,lower=lb,old=old,bound=bound,mean=price(unified(A)),center_shift=float(normop(A[-1]).max()),steps=steps,
            ref=float(normop(c).max()),sites=int(np.prod(c.shape[1:])),good=good,seconds=time.monotonic()-started,memory=memory())
    extra=max(0.,max(q['focus'][0] for q in old)-.99785)
    radius=old[0]['radius'][0]
    if radius>1.49346 or old[0]['gap']<.6*radius+.000052:return np.inf
    if any(a['height'][0]>-.014 or a['cylinder'][0]>-.03 for a in old):return np.inf
    p=np.maximum.reduce([normop(x-c) for x in A])/bound
    return (.76+.24*float((p**48).mean()**(1./48)))*bound+.00027*extra+.013*max(0.,extra-.00114)

def trust_table(D,grid):
    def bases(t):
        y=reflected(np.asarray(t))
        n=len(y)-4;out=[]
        B=sp.eye(n,format='csr')
        for p in (3,2,1):
            out.append((B,sum(y[k:k+n] for k in range(1,p+1))/p))
            h=p/(y[p+1:n+p]-y[1:n])
            step=sp.diags((-h,h),(0,1),shape=(n-1,n),format='csr')
            B=step@B;y=y[1:-1];n-=1
        return out
    X=bases(grid["knots"])
    Y=bases(np.linspace(0.,np.pi/2,grid["angular"]+1))
    parts=[];weights=[]
    # Reflected spline coefficients at derivative orders (2,0), (1,1)
    # and (0,2), plus both first derivatives. Evaluate reciprocal radius
    # at clipped Greville sites here only as a trust region metric.
    for (i,j),cost,r in zip(D.N.pairs[1:],[.00125,.00125,.000064,.000092,.000064],[.0044,.0044,.164,.132,.164]):
        U,x=X[i];V,_=Y[j]
        scale=D.N.L**(-i)*(D.N.C*np.maximum(.058,1.-x))**(-j)
        B=sp.kron(sp.diags(scale)@U,V,format='csr')
        for _,_,P in D.maps[0]:
            Q=(cost*B@P).tocsr();Q.eliminate_zeros()
            Q=Q[np.diff(Q.indptr)>0]
            parts.append(Q)
            weights.append(np.full(Q.shape[0],cost*r))
    W=sp.vstack(parts,format='csr')
    W=sp.hstack([W,sp.csr_matrix((W.shape[0],D.np))],format="csr")
    log("TRUST_TABLE",columns=W.shape[1],rows=W.shape[0],nnz=W.nnz,memory=memory())
    return W,W.T.tocsr(),1.26*np.concatenate(weights),(W.T@W).tocsr()

class Local:
    def __init__(self,D,i,Y,mu):
        self.shape=D.shape
        H,self.B,e,self.W,k,w=D.normal(i,Y)
        self.U,self.UT,self.bounds,G=D.trust
        self.bx=np.zeros_like(self.bounds)
        self.work=factor(H+G+mu*D.reg+sp.eye(D.n,format="csr")*1.e-16)
        self.e=e
        self.k=k
        self.WT=self.W.T.tocsr()
        self.z=e.copy();self.h=k.copy()
        self.w=w
    def adj(self,q):return sum(P.T@a.ravel() for P,a in zip(self.B,q))
    def step(self,r,g,relax):
        p=np.minimum(self.h,self.w*g)
        q=np.clip(self.bx,-self.bounds,self.bounds)
        d=self.work(self.UT@(2*q-self.bx)+self.adj(2*r-self.z-self.e)+self.WT@(2*p-self.h-self.k))
        self.bx+=relax*(self.U@d-q)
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
    y=center_field([r.e for r in rows],36)
    vals=[y.copy() for q in rows]
    gamma=1.74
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
            log('STEP_BOX',z=z,relative=max(float((abs(row.U@row.d)/row.bounds).max()) for row in rows))
            log("CONSENSUS",at=z,goal=goal,maxdual=max(float(abs(p.z).max()) for p in rows),
                norm=float(normop(c).max()),memory=memory(),seconds=time.monotonic()-started)
    return [row.d for row in rows],[row.lift(D) for row,D in zip(rows,bases)]

def marks(check,Y,cfg,clock):
    # One pair comprises azimuth j and its exchanged material azimuth.
    v,w=check.shape
    vals=[err(*whiten(p,check.mult)) for p in Y]
    center=center_field(vals,44)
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

def catch_rejected(check,Y,cfg,cycle):
    vals=[err(*whiten(p,check.mult)) for p in Y]
    center=center_field(vals,36)
    qty=np.maximum.reduce([normop(x-center) for x in vals])
    del vals,center
    f=np.zeros_like(qty)
    for X,U,V,A,B,C in Y:
        a,b,c=dot(U,U),dot(U,V),dot(V,V)
        N=cross(V,U)/np.sqrt(a*c-b*b)
        _,_,_,hi,lo=pencil((a,b,c),[-cfg['R']*dot(N,T) for T in (A,B,C)])
        f=np.maximum(f,np.maximum(hi,-lo))
    n=cfg['excursion']
    def top(z,n):
        paired=np.maximum(z,z[:,::-1])[:,:(z.shape[1]+1)//2].ravel()
        return np.argpartition(paired,-n)[-n:]
    old=getattr(check,'failed',np.array([],dtype=np.int64))
    add=np.unique(np.r_[top(qty,n//2),top(f,n-n//2)])
    check.failed=np.unique(np.r_[add,getattr(check,'recent',np.array([],dtype=int))])
    check.recent=add
    log("EXCURSION",cycle=cycle,spectral=float(qty.max()),focal=float(f.max()),points=len(check.failed),
        retained=len(np.intersect1d(old,check.failed)),seconds=time.monotonic()-started,memory=memory())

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

def value(t):
    return 4*t*(1-t),4*t*(1-t)*(2*t-1)
def segment(Y,t):
    X,B,U,V=Y
    a,b=value(t)
    return (1.-t)*X+t*B+a*U+b*V
def assess(D,Y,target,n,alpha,beta,broad=False):
    best=0.;where=None
    focal=-1.;slope=10.;wall=10.;rms=0.
    for j in range(1,n):
        t=j/n
        X=segment(Y,t)
        errT=normop(err(*whiten(X,D.mult))-target)
        rms+=np.mean(errT**2)
        mj=float(errT.max())
        if mj>best:
            best=mj
            i,u=np.unravel_index(np.argmax(errT),errT.shape)
            where=[t,float(D.N.v[i]),float(D.N.phi[u])]
        try:q=D.price(1,X)
        except ValueError:
            if broad:raise
            return np.inf
        focal=max(focal,q["focus"][0]);slope=min(slope,-q["height"][0]);wall=min(wall,-q["cylinder"][0])
    rms=np.sqrt(rms/(n-1))
    score=(1.-alpha)*rms+alpha*best+beta*(.1*max(0.,focal-.9979)+.4*max(0.,focal-.99961)+max(0.,.009-slope,.02-wall))
    if broad:return dict(peak=best,at=where,rms=rms,focal=focal,slope=slope,wall=wall,loss=score,n=n)
    return score
def midpropose(D,Y,target,goal,mu,iters):
    H,B,e,W,k,w=D.normal(1,Y)
    e-=goal
    wg=.0005
    delta=target-markval(Y)
    H+=9.*(W.T@W)
    W=W*np.sqrt(10.);k=k*np.sqrt(10.);w=w*np.sqrt(10.)
    H=H+wg*D.Hmark+mu*D.reg+sp.eye(D.n,format="csr")*2.e-16
    F=factor(H)
    def adj(E):return sum(P.T@a.ravel() for P,a in zip(B,E))
    right=wg*D.mark.T.toarray().ravel()*delta
    g=w*.9958
    WT=W.T.tocsr()
    d=F(right-adj(e)-WT@np.maximum(0.,k-g))
    def error(d):return e+np.array([(P@d).reshape(D.shape) for P in B])
    if iters:
        z=error(d);u=k+W@d
        value=float(normop(e).max())
        tol=max(3.325e-5,.79*value)
        for j in range(iters):
            p=project(z,tol)
            q=np.minimum(u,g)
            d=F(right+adj(2*p-z-e)+WT@(2*q-u-k))
            z+=1.61*(error(d)-p)
            u+=1.61*(W@d+k-q)
    a,b=whiten(D.apply(d),D.mult)
    return d,F(-adj(quad(a,b)))

def update_arc(D,Y,target,mu,ratio,guard,cycles):
    n=D.n
    data=[];P=[];K=[]
    H=mu*sp.block_diag([D.reg,.29*D.reg],format='csr')+sp.eye(2*n,format='csr')*2.e-15
    for t in [.091,.261,.5,.739,.909]:
        F=segment(Y,t)
        a,b=value(t)
        _,B,e,W,h,w=D.normal(1,F)
        del _
        T=e-target
        P.append(guard*sp.hstack([a*W,b*W],format='csr'))
        K.append(guard*(h-.99705*w))
        L=sum(M.T@M for M in B)
        H+=sp.bmat([[a*a*L,a*b*L],[a*b*L,b*b*L]],format='csr')
        data.append((a,b,T,B))
    W=sp.vstack(P,format='csr')
    del P
    k=np.concatenate(K);WT=W.T.tocsr()
    H=H+WT@W
    F=factor(H)
    del H,L
    def adj(E):
        Q=np.zeros(2*n)
        for (a,b,T,B),r in zip(data,E):
            v=sum(M.T@z.ravel() for M,z in zip(B,r))
            Q+=np.r_[a*v,b*v]
        return Q
    Z=np.array([T for a,b,T,B in data])
    goal=max(3.34e-5,ratio*max(float(normop(T).max()) for T in Z))
    m=k.copy()
    right=-adj(Z)
    for step in range(cycles):
        p=np.asarray([project(T,goal) for T in Z])
        if step==0:p*=.4
        h=np.minimum(0.,m)
        d=F(right+adj(2*p-Z)+WT@(2*h-m-k))
        m+=1.64*(W@d+k-h)
        u,v=np.split(d,2)
        for j,(a,b,T,B) in enumerate(data):
            e=a*u+b*v
            Z[j]+=1.64*(T+np.stack([(M@e).reshape(D.shape) for M in B])-p[j])
    U,V=D.apply(u),D.apply(v)
    return d,F(-adj([quad(*whiten(a*U+b*V,D.mult)) for a,b,T,B in data]))
def markval(Y):return float(Y[0,0,0,0]-Y[0,1,0,-1])
def midcost(D,Y,target,alpha,show=False):
    try:q=D.price(1,Y)
    except ValueError:return np.inf
    e=normop(err(*whiten(Y,D.mult))-target)
    f=q['focus'][0]
    p=np.max(e);r=np.sqrt(np.mean(e**2))
    score=alpha*p+(1-alpha)*r+.002*max(0.,f-.9972)+.013*max(0.,f-.999)+.05*max(0.,q['height'][0]+.012,q['cylinder'][0]+.022)
    if show:return dict(loss=score,peak=p,rms=r,focal=f,gap=markval(Y),height=q['height'][0],wall=q['cylinder'][0])
    return score
def focus_marks(check,Y,target,cfg,k):
    v,w=check.shape;half=(w+1)//2
    p=np.maximum.reduce([normop(err(*whiten(T,check.mult))-target) for T in Y])
    peak=np.maximum(p,p[:,::-1])[:,:half].ravel()
    check.failed=np.argpartition(peak,-cfg["select"])[-cfg["select"]:]
    return marks(check,Y+[check.X],cfg,k)
def new_pose(D,S,target,cfg,n):
    x=np.zeros(D.n);T=S
    for k,(mu,steps,alpha) in enumerate(cfg["mid"]):
        e=midcost(D,T,target,alpha,True)
        I,J=focus_marks(D,[T],target,cfg,k)
        Q,fields=sampled(D,[T],I,J)
        d,h=midpropose(Q,fields[0],markval(S),target[:,I,J],mu,steps)
        del Q,fields
        best=e["loss"];win=None
        for a in [1.,.66,.38,.19,.08,.035,.012,.004,.001]:
            for u in [1.,0.]:
                y=x+a*(d+a*u*h)
                Y=S+D.apply(y)
                loss=midcost(D,Y,target,alpha)
                if loss<best:best=loss;win=(Y,y,a,u)
            if win and (a<.5 or best<.9*e["loss"]):break
        if win:
            T,x,a,u=win
            log("BEND",n=n,k=k,frac=a,second=u,best=best,seconds=time.monotonic()-started)
        else:log("REJECT",n=n,k=k)
    log("NEWPOSE",n=n,**midcost(D,T,target,.65,True),seconds=time.monotonic()-started)
    return T,x
def tensor_bound(D,Y,target):
    A,B,U,V=Y
    C=[A,A+(B-A+4.*(U-V))/3.,B+(A-B+4.*(U+V))/3.,B]
    C=[whiten(t,D.mult) for t in C]
    rows=[]
    for j in range(7):
        Z=np.zeros_like(target)
        for l in range(max(0,j-3),min(3,j)+1):
            W,X=C[l];Q,R=C[j-l]
            Z+=(comb(3,l)*comb(3,j-l)/comb(6,j))*np.stack([dot(W,Q),np.sqrt(2.)*dot(W,R),dot(X,R)])
        Z[0]-=1.;Z[2]-=1.
        rows.append(Z-target)
    # All time by Bernstein elevation and nodewise convexity.
    def high():
        return float(max(np.max(normop(r)) for r in rows)/(1.-np.max(normop(target))))
    result=[high()+0.]
    for i in range(6,24):
        rows=[rows[0]]+[(j*rows[j-1]+(i+1-j)*rows[j])/(i+1) for j in range(1,i+1)]+[rows[-1]]
        if i in (11,23):result.append(high())
    return result
def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    parent=np.load(source,allow_pickle=False)
    history=[]
    si=cfg["sources"][1];p1=Path(si["input"])
    assert hashlib.sha256(p1.read_bytes()).hexdigest()==si["sha"]
    parent2=np.load(p1,allow_pickle=False)
    for j,w in enumerate(cfg["past"]):
        history.append((dict(knots=sorted(set(cfg["knots"]+w["add"])),angular=w["angular"]),parent2["level"+str(j)]))
    for j,st in enumerate(cfg["patch"]):
        knots=sorted(set(cfg["knots"]+st['add']))
        grid=dict(knots=knots,angular=st["angular"])
        sites=sorted(set(knots+[v for gg,_ in history for v in gg['knots']]))
        test=Sheet(cfg,parent,grid,dict(sites=sites,az=cfg['full'],off=cfg["check"]["off"]),history,False)
        ancient=parent2['pole'];off=0
        R0=polar_rows(test.N)
        for k0,body in enumerate(test.base):
            r0=2 if k0==0 else 3
            body[:,2]+=R0[:,:,:,:r0]@ancient[off:off+r0]
            off+=r0
        assert off==len(ancient)
        del R0
        log("PATCH_INPUT",level=j,variables=test.count,check=test.audit(np.zeros(test.count)),seconds=time.monotonic()-started)
        test.N.tail=test.N.basis=test.N.seam=None
        check=Dual(test,grid,False)
        V=test.base[1:]+test.base[:1]
        E=[err(*whiten(q,check.mult)) for q in V]
        target=center_field(E,86)
        log("SOURCE",bound=max(float(normop(a-target).max()) for a in E)/(1.-float(normop(target).max())),sites=int(np.prod(check.shape)))
        del E
        check.design=grid
        check.failed=np.array([],dtype=int)
        check.whole=whole_penalty(check,cfg["whole"])
        for num,(left,right) in enumerate(cfg['trials']):
            A,B=[test.base[cfg['ids'].index(i)] for i in (left,right)]
            prev=Path("annulus")/("joint-%d-%d.npz"%(left,right))
            assert hashlib.sha256(prev.read_bytes()).hexdigest()==cfg["oldhash"][num]
            U,V=np.split(np.load(prev,allow_pickle=False)["x"],2)
            old_motion=[A,B,check.apply(U),check.apply(V)]
            cuts=cfg["cuts"]
            poses=[A];table={}
            for u in range(1,cuts):
                seed=segment(old_motion,u/cuts)
                body,change=new_pose(check,seed,target,cfg,u)
                poses.append(body);table["mid"+str(u)]=change
            poses.append(B)
            for u,(X,Z) in enumerate(zip(poses[:-1],poses[1:])):
                def position(x):
                    return [X,Z]+[check.apply(v) for v in np.split(x,2)]
                x=np.r_[(U+3.*((2.*u+1)/cuts-1.)*V)/(cuts*cuts),V/(cuts**3)]
                for step,(mu,ratio,guard,cycles,alpha,beta) in enumerate(cfg["schedule"]):
                    Y=position(x)
                    a=assess(check,Y,target,8,alpha,beta,True)
                    log("CURRENT",left=left,right=right,u=u,step=step,**a,seconds=time.monotonic()-started)
                    I,J=focus_marks(check,[segment(Y,v) for v in [.2,.5,.8]],target,cfg,step)
                    D,Ys=sampled(check,Y,I,J)
                    v,w=update_arc(D,Ys,target[:,I,J],mu,ratio,guard,cycles)
                    del D,Ys
                    best=a["loss"];pick=None
                    for r in [1.,.62,.315,.151,.058,.019,.006,.0015]:
                        for h in [1.,0.]:
                            trial=x+r*v+h*r*r*w
                            score=assess(check,position(trial),target,8,alpha,beta)
                            if score<best:best=score;pick=trial,r,h
                        if pick and (best<.94*a["loss"] or r<.4):break
                    if pick is None:log("STALL",step=step)
                    else:
                        x,r,h=pick
                        log("GO",step=step,scale=r,lift=h,best=best)
                Y=position(x)
                table["arc"+str(u)]=x
                log("FINAL_ARC",left=left,right=right,u=u,
                    times=tensor_bound(check,Y,target),**assess(check,Y,target,40,.45,.08,True),memory=memory(),seconds=time.monotonic()-started)
            f=out/("short-%d-%d.npz"%(left,right))
            np.savez_compressed(f,**table)
            log("ASSEMBLED",left=left,right=right,sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-started)
if __name__=="__main__":main()
