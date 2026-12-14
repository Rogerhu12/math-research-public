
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
            foci.append(w*.9921+wa*(.0075-floor[hit]))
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
            foci.append(w*.9921+wc*(.014-cyl[hit]))
        if i==0:
            grad.append(-.8*self.mark)
            foci.append(np.array([.8*(.896468-(F[0,0,0]-F[1,0,-1]))+w*.9934]))
            radius=np.sqrt(dot(F,F))
            hit=radius>1.49338
            if hit.any():
                grad.append(sum(P[hit.ravel()].multiply((.24*t[hit]/radius[hit])[:,None]) for P,t in zip(maps[0],F)).tocsr())
                foci.append(.24*(radius[hit]-1.493798)+w*.993)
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

def value(t):
    return 4*t*(1-t),4*t*(1-t)*(2*t-1)
def segment(Y,t):
    X,B,U,V=Y
    a,b=value(t)
    return (1.-t)*X+t*B+a*U+b*V
def opening(cfg):
    def source(path,sha):
        file=Path(path)
        assert hashlib.sha256(file.read_bytes()).hexdigest()==sha
        return np.load(file,allow_pickle=False)
    old,aux=[source(x["input"],x["sha"]) for x in cfg["sources"]]
    def grid(w):return dict(angular=w["angular"],knots=sorted(set(cfg["knots"]+w["add"])))
    history=[(grid(w),aux["level"+str(j)]) for j,w in enumerate(cfg["corrections"])]
    mesh=sorted(set(history[-1][0]["knots"]+grid(cfg["extra"])["knots"]))
    design=grid(cfg["grid"])
    sites=sorted(set(mesh+design["knots"]))
    obj=Sheet(cfg,old,design,dict(sites=sites,off=cfg["offsets"],az=cfg["angular"]),history,False)
    obj.N.tail=obj.N.basis=obj.N.seam=None
    test=Dual(obj,design,False)
    test.design=design
    test.whole=whole_penalty(test,cfg["whole"])
    test.failed=np.zeros(0,dtype=int)
    poses=dict(zip(cfg["ids"],obj.base))
    obj.ids=[0]
    bases=[obj.basis(g,False)[0] for g in (history[1][0],history[2][0],grid(cfg["extra"]))]
    delta=lambda i,z:one_apply(bases[i],z,test.shape)
    cfg["mesh"]=mesh
    def repair(n):
        i=[32,41].index(n)
        X=np.array(mesh)[cfg["bumps"][0]["knots"]]
        B=BSpline.basis_element(X,extrapolate=False)
        m=[4,12][i];u=np.pi/480
        C=BSpline.basis_element(u*(m+np.arange(-2,3)),extrapolate=False)
        N=obj.N;L=N.L
        v=np.array(cfg["directions"][i])*cfg["bumps"][0]["amp"][i]
        R=[]
        for a,b in N.pairs:
            W=np.outer(np.nan_to_num(B(N.v,nu=a)),np.nan_to_num(C(N.phi,nu=b)))
            R.append(v[:,None,None]*W/(L**a*(N.radial*N.C)**b))
        return np.array(R)
    def pieces():
        edge=0
        for j,row in sorted(enumerate(cfg["pairs"]),key=lambda e:e[1][0]):
            X,Y=[poses[t] for t in row]
            p=cfg["original"].index(row)
            port=source("port-%d.npz"%p,cfg["arcfiles"][p])
            P,Q=[delta(0,z) for z in np.split(port["x"],2)]
            quarters=source("quarters-%d.npz"%j,cfg["subfiles"][j])["x"]
            if j:shorts=source("short-%d.npz"%j,cfg["shortfiles"][j])["x"]
            start=X
            for part in range(4):
                t=(part+1)/4.
                end=Y if part==3 else segment([X,Y,P,Q],t)+delta(1,quarters[part+1])
                if j:
                    u,v=[delta(1,z) for z in shorts[part][1:]]
                    yield edge,[start,end,u,v]
                    edge+=1
                else:
                    block=source("link-%d.npz"%part,cfg["linkfiles"][part])
                    tau,x=block["t"],block["x"]
                    A0=start+delta(2,x[0])
                    for t,z in zip(tau[1:],x[1:]):
                        A1=(1.-t)*start+t*end+delta(2,z)
                        if edge+1 in (32,41):A1+=repair(edge+1)
                        yield edge,[A0,A1]
                        A0=A1
                        edge+=1
                start=end
        assert edge==71
    XC=Dual(obj,design,False,True)
    XC.design=design
    XC.whole=whole_penalty(XC,cfg["whole"])
    XC.failed=np.zeros(0,dtype=int)
    return test,pieces,XC

def curve(C,t):
    return (1.-t)*C[0]+t*C[1] if len(C)==2 else segment(C,t)


def scalar_maps(N,knots,waves):
    h=len(knots)-1;m=waves
    columns={};output=[]
    for axis in range(2):
        rows=[];cols=[];weights=[]
        for i in range(-1,h+2):
            z=eliminate(i,h,axis==0,True)
            if z is None:continue
            for j in range(-1,m+2):
                if axis==1 and j in (0,m):continue
                k=j;sign=1.
                if j<0:k=1;sign=-1. if axis==1 else 1.
                if j>m:k=m-1;sign=-1. if axis==1 else 1.
                c=columns.setdefault((axis,z[0],k),len(columns))
                rows.append((i+1)*(m+3)+j+1);cols.append(c);weights.append(z[1]*sign)
        output.append((weights,rows,cols))
    P=[sp.csr_matrix((np.array(w,dtype=float),(r,c)),shape=((h+3)*(m+3),len(columns))) for w,r,c in output]
    angles=np.linspace(0.,np.pi/2,m+1)
    maps=[]
    for a,b in [(0,0),(1,0),(0,1)]:
        U=sp.csr_matrix(matrix_basis(knots,N.v,a))
        V=sp.csr_matrix(matrix_basis(angles,N.phi,b))
        J=sp.kron(U,V,format='csr')
        maps.append([(J@p).tocsr() for p in P])
    # A conformal material map may have a nonunit radial derivative
    # at the pole. Preserve that degree of freedom with one smooth column.
    v=N.v;rho=1.-v
    P=np.polynomial.Polynomial
    q=P([-.58/.33,1./.33])
    cutoff=10*q**3-15*q**4+6*q**5
    f=P([1.,-1.])*cutoff
    for k,(a,b) in enumerate([(0,0),(1,0),(0,1)]):
        if b:col=np.zeros_like(v)
        else:
            col=f.deriv(a)(v)
            col[v<=.58]=0.
            col[v>=.91]=(rho if a==0 else -np.ones_like(v))[v>=.91]
        z=np.broadcast_to(col[:,None],(len(v),len(N.phi))).ravel()
        maps[k][0]=sp.hstack([maps[k][0],sp.csr_matrix(z[:,None])],format='csr')
        maps[k][1]=sp.hstack([maps[k][1],sp.csr_matrix((len(z),1))],format='csr')
    for row in maps:
        for q in row:q.eliminate_zeros();q.sort_indices()
    return maps

def tangent_differentials(N,F,maps,x):
    L=N.L;C=N.C;rho=N.radial
    a,b=[(P@x).reshape(F.shape[2:]) for P in maps[0]]
    av,bv=[(P@x).reshape(F.shape[2:]) for P in maps[1]]
    ap,bp=[(P@x).reshape(F.shape[2:]) for P in maps[2]]
    d1=L*F[3]*a+C*rho*F[4]*b+F[1]*av+(C*rho/L)*F[2]*bv
    d2=L*F[4]*a+C*rho*F[5]*b+(L/(C*rho))*F[1]*ap+F[2]*bp
    return d1,d2,a,b

def tangent_jacobian(N,F,maps,mult):
    L=N.L;C=N.C;rho=N.radial
    A,B=maps[0];Av,Bv=maps[1];Ap,Bp=maps[2]
    def weighted(M,v):return M.multiply(np.broadcast_to(v,F.shape[2:]).ravel()[:,None])
    D1=[weighted(A,L*F[3,k])+weighted(B,C*rho*F[4,k])+weighted(Av,F[1,k])+weighted(Bv,C*rho/L*F[2,k]) for k in range(3)]
    D2=[weighted(A,L*F[4,k])+weighted(B,C*rho*F[5,k])+weighted(Ap,L/(C*rho)*F[1,k])+weighted(Bp,F[2,k]) for k in range(3)]
    u,v,w=mult;U,V=whiten(F,mult)
    def row(R,S):
        return sum(weighted(P,z) for P,z in zip(D1+D2,list(u*R+v*S)+list(w*S))).tocsr()
    O=np.zeros_like(U)
    J=[row(2*U,O),row(np.sqrt(2.)*V,np.sqrt(2.)*U),row(O,2*V)]
    for P in J:P.eliminate_zeros();P.sort_indices()
    return J

def perturbation(F,d1,d2,mult):
    u,v,w=mult
    U,V=whiten(F,mult);A=u*d1;B=v*d1+w*d2
    return np.stack([2*dot(U,A),np.sqrt(2.)*(dot(U,B)+dot(V,A)),2*dot(V,B)]),quad(A,B)

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    M,pieces,XC=opening(cfg)
    N=M.N;rho=N.radial;shape=M.shape
    gr=gram(M.X)
    area=np.sqrt(gr[0]*gr[2]-gr[1]**2)*N.L*N.C*rho
    w=np.sqrt(np.gradient(N.v)[:,None]*np.gradient(N.phi)[None,:]*area).ravel()
    knots=cfg['mesh']
    stations=[(j,t) for j in range(71) for t in cfg['material_times']]
    for level,(ang,split) in enumerate(cfg['material_levels']):
        refined=np.unique(np.concatenate([np.linspace(a,b,split+1) for a,b in zip(knots[:-1],knots[1:])]))
        maps=scalar_maps(N,refined,ang);n=maps[0][0].shape[1]
        J=tangent_jacobian(N,M.X,maps,M.mult)
        probe=np.random.default_rng(782).normal(size=n)*1.e-9
        d1,d2,_,_=tangent_differentials(N,M.X,maps,probe)
        pred,quadratic=perturbation(M.X,d1,d2,M.mult)
        direct=np.stack([(P@probe).reshape(shape) for P in J])
        assert abs(pred-direct).max()<1.e-14
        T=[((J[0]-J[2])/np.sqrt(2.)).multiply(w[:,None]).tocsr(),J[1].multiply(w[:,None]).tocsr()]
        H=sum(P.T@P for P in T)
        # A small H1 penalty selects stable positive maps in the finite span.
        for row in maps[1:]:
            for P in row:
                Q=P.multiply(w[:,None]);H+=cfg['material_regularization']*(Q.T@Q)
        H+=sp.eye(n,format='csr')*1.e-16
        solve=factor(H)
        log('CONFORMAL_OPERATOR',level=level,angular=ang,n=n,check=float(abs(pred-direct).max()),sites=int(np.prod(shape)),seconds=time.monotonic()-started,memory=memory())
        del H
        peak=np.zeros(10);where=[None]*10
        bottom=np.full(shape,np.inf);top=np.full(shape,-np.inf)
        values=[]
        for j,C0s in pieces():
            for t in cfg['material_times']:
                F=curve(C0s,t);E=err(*whiten(F,M.mult))
                r=[((E[0]-E[2])/np.sqrt(2.)).ravel()*w,E[1].ravel()*w]
                x=solve(-sum(P.T@q for P,q in zip(T,r)))
                linear=E+np.stack([(P@x).reshape(shape) for P in J])
                d1,d2,aa,bb=tangent_differentials(N,F,maps,x)
                actual,quadratic=perturbation(F,d1,d2,M.mult)
                first=E+actual
                mean=.5*(linear[0]+linear[2])
                anis=np.sqrt((.5*(linear[0]-linear[2]))**2+.5*linear[1]**2)
                # Exchange of the physical axes gives the second half.
                bottom=np.minimum(bottom,np.minimum(mean,mean[:,::-1]))
                top=np.maximum(top,np.maximum(mean,mean[:,::-1]))
                row=[float(normop(E).max()),float(normop(linear).max()),float(abs(mean).max()),float(anis.max()),
                     float(normop(first).max()),float(normop(actual-(linear-E)).max()),float(normop(quadratic).max()),
                     float(abs(aa).max()),float(abs(bb).max()),float(np.linalg.norm(x))]
                for k,q in enumerate(row):
                    if q>peak[k]:peak[k]=q;where[k]=[j,t]
                values.append(x)
            if j%14==0:log('CONFORMAL_STAGE',level=level,piece=j,peaks=peak.tolist(),seconds=time.monotonic()-started,memory=memory())
        window=.5*(top-bottom)
        idx=np.unravel_index(np.argmax(window),shape)
        log('CONFORMAL_DIAGNOSTIC',level=level,angular=ang,peaks=peak.tolist(),where=where,scalar_window=float(window.max()),at=[float(N.v[idx[0]]),float(N.phi[idx[1]])],seconds=time.monotonic()-started,memory=memory())
        path=out/('material-%d.npz'%level)
        np.savez_compressed(path,x=np.array(values),times=np.array(stations),bottom=bottom,top=top)
        log('CONFORMAL_SAVED',level=level,sha=hashlib.sha256(path.read_bytes()).hexdigest())
        del maps,J,T,solve,values
if __name__=='__main__':main()
