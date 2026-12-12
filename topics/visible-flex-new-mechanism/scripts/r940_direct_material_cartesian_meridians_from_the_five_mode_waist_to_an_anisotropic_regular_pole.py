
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

class Dual:
    def __init__(self,old,grid,training):
        self.N=N=old.N
        self.X=old.base[0]
        self.target=gram(self.X)
        self.initial=old.base[1:]
        self.sizes=old.sizes
        self.n=old.dims[1];self.shape=old.geometry
        self.mult=create(N,self.X)
        if training:
            saved=old.ids;old.ids=[0];self.maps=maps=old.basis(grid,True)[0];old.ids=saved
        else:self.maps=old.maps[1]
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
        w=.026
        for sign,J in [(1.,kh),(-1.,kl)]:
            hit=sign*J>.9905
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
        if i==0:
            radius=np.sqrt(dot(F,F))
            hit=radius>1.49294
            if hit.any():
                grad.append(sum(P[hit.ravel()].multiply((.24*t[hit]/radius[hit])[:,None]) for P,t in zip(maps[0],F)).tocsr())
                foci.append(.24*(radius[hit]-1.493155)+w*.993)
        if grad:
            W=sp.vstack(grad,format='csr')
            k0=np.concatenate(foci)
        else:W=sp.csr_matrix((0,self.n));k0=np.zeros(0)
        return H,v,err(U,V),W,k0,w
    def bound(self,i,q):
        return (q['focus'][0]<self.maxfocus and q['height'][0]<-.009 and q['cylinder'][0]<-.01
            and (i or (q["radius"][0]<1.493198 and q["gap"]>.89651)))
def knots_for(cfg,p):
    return dict(knots=sorted(set(cfg["knots"]+p["add"])),angular=p["angular"])
def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    def read(s):
        f=Path(s["input"])
        assert hashlib.sha256(f.read_bytes()).hexdigest()==s["sha"]
        return np.load(f,allow_pickle=False)
    parent,cubic=map(read,cfg["sources"])
    history=[(knots_for(cfg,p),cubic["level"+str(i)]) for i,p in enumerate(cfg["past"])]
    grid=history[-1][0]
    st=cfg["arc"];sites=grid['knots']
    fit=Sheet(cfg,parent,grid,dict(st,sites=sites),history,False)
    test=Sheet(cfg,parent,grid,dict(sites=sites,az=cfg["full"],off=cfg["check"]["off"]),history,False)
    train=Dual(fit,grid,True);check=Dual(test,grid,False)
    log("PORT_ATLAS",memory=memory(),sites=int(np.prod(test.geometry)),variables=train.n,gap=float(test.base[1][0,0,0,0]-test.base[1][0,1,0,-1]))
    n=cfg["div"]
    assert train.n==check.n
    from scipy.interpolate import CubicSpline
    nodes=np.linspace(0.,1.,n+1)
    for j,(i,r) in enumerate(cfg["pairs"][:1]):
        index=cfg["original"].index([i,r])
        file=Path(f"port-{index}.npz")
        assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["arcfiles"][index]
        data=np.load(file,allow_pickle=False)
        assert list(data["pair"])==[i,r]
        paths=[]
        for F in [fit,test]:
            ids=F.ids;F.ids=[0]
            A,B=F.jets(data["x"],F.basis(history[1][0],False)*2)
            F.ids=ids
            paths.append([F.base[ids.index(i)],F.base[ids.index(r)],A,B])
        def pose(p,t):
            U,V,A,B=paths[p]
            return (1-t)*U+t*V+4*t*(1-t)*(A+(2*t-1)*B)
        child=Path("quarters-%d.npz"%j)
        assert hashlib.sha256(child.read_bytes()).hexdigest()==cfg["subfiles"][j]
        q=np.load(child,allow_pickle=False)
        assert list(q["pair"])==[i,r]
        coeff=q['x']
        saved=[];totals={}
        def add(mode,l,t,F):
            score=check.price(1,F)
            z=totals.setdefault(mode,{})
            for tag in ["peak","height","cylinder","focus"]:
                x=score[tag]
                if tag not in z or z[tag][0]<x[0]:z[tag]=[x[0],l,t,*x[1:]]
            return score
        left=[pose(u,0.) for u in [0,1]]
        src=Path('short-0.npz')
        assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['former']
        xx=np.load(src,allow_pickle=False)['x']
        fourth=Path("fourth-0.npz")
        assert hashlib.sha256(fourth.read_bytes()).hexdigest()==cfg['replace']
        xx[3,1:]=np.load(fourth,allow_pickle=False)['x']
        for l in range(4):
            right=[pose(u,nodes[l+1])+obj.apply(coeff[l+1]) for u,obj in enumerate((train,check))]
            def position(u,t,C,D):
                return (1.-t)*left[u]+t*right[u]+4*t*(1.-t)*(C+(2*t-1.)*D)
            def samples(P,Q,steps):
                U=check.apply(P);V=check.apply(Q)
                record={}
                for t in np.linspace(0.,1.,steps+1):
                    a=check.price(1,position(1,t,U,V))
                    for key in ["peak","height","cylinder","focus"]:
                        b=a[key]
                        if key not in record or b[0]>record[key][0]:record[key]=[b[0],float(t),*b[1:]]
                return record
            def cost(z):
                return (max(0.,z['focus'][0]-.9963)+60*max(0.,z['peak'][0]-.000136)
                       +max(0.,z['height'][0]+.013)+max(0.,z['cylinder'][0]+.022))
            P,Q=xx[l,1:].copy()
            record=samples(P,Q,36)
            log("FIX_BEFORE",span=l,prices=record,memory=memory(),seconds=time.monotonic()-started)
            if record["focus"][0]>.998:
                for cycle,(mu,goal) in enumerate([(.00026,.996),(.00007,.995),(.00038,.9947),(.000008,.994)]):
                    U=train.apply(P);V=train.apply(Q)
                    blocks=[];rhs=[];reg=[]
                    for z in range(1,24):
                        t=z/24.
                        Y=position(0,t,U,V)
                        H,B,e,W,h,w=train.normal(1,Y)
                        if z in (5,19):
                            reg.append(H+mu*train.reg+sp.eye(train.n,format="csr")*1.e-14)
                        s=4*t*(1.-t)
                        blocks.append(sp.hstack([s*(1.-t)*W,s*t*W],format="csr"))
                        rhs.append(w*goal-h)
                        del H,B,W
                    M=sp.vstack(blocks,format="csr");bound=np.concatenate(rhs)
                    del blocks,rhs
                    H=sp.block_diag(reg,format="csr")+M.T@M
                    solve=factor(H)
                    del H,reg
                    y=np.zeros(len(bound))
                    T=M.T.tocsr()
                    for step in range(94):
                        p=np.minimum(y,bound)
                        d=solve(T@(2*p-y))
                        y+=1.71*(M@d-p)
                    log("FIX_LINEAR",span=l,cycle=cycle,rows=len(y),res=float(np.max(M@d-bound)/w),memory=memory())
                    a,b=np.split(d,2)
                    del M,T,solve
                    merit=cost(record);selected=None
                    for lam in (1.,.68,.39,.16):
                        p=P+.5*lam*(a+b);q=Q+.5*lam*(b-a)
                        result=samples(p,q,24)
                        log("FIX_STEP",span=l,cycle=cycle,scale=lam,prices=result,seconds=time.monotonic()-started)
                        if cost(result)<merit:
                            best=samples(p,q,36)
                            if cost(best)<merit:
                                merit=cost(best);selected=p,q,best
                                if best["focus"][0]<.9984 and best["peak"][0]<.000136:break
                    if selected is not None:
                        P,Q,record=selected
                        if record["focus"][0]<.9984 and record["peak"][0]<.000136:break
            xx[l,1:]=[P,Q]
            log("FIX_END",span=l,prices=record,seconds=time.monotonic()-started)
            left=right
        outname=out/"ports-repaired.npz"
        np.savez_compressed(outname,pair=[i,r],x=xx)
        log("FIX_DATA",sha=hashlib.sha256(outname.read_bytes()).hexdigest(),seconds=time.monotonic()-started)
if __name__=="__main__" and len(sys.argv)==4:
    main()
    sys.exit(0)

# Spatial and temporal proof pass in a fresh Python process.
"""Certify all real affine and cubic time parameters at once on the closed control spheres."""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=184
pi=A.pi()
zero=A(0);one=A(1)
unit=A(0,1)
def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def exact(v):
    a,b=float(v).as_integer_ratio()
    return A(a)/b

def waves(x,n,d,h):
    # Scaled derivative j / j! of cos(m theta), sin(m theta).
    out=[]
    for m in range(n+1):
        u=(m*x).cos();v=(m*x).sin()
        U=[u];V=[v]
        for i in range(1,d+1):
            a=m*h/i
            U.append(-a*V[-1]);V.append(a*U[-2])
        out.append((U,V))
    return out

def slope(x,w,T,d,h,C,center=None):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if center is not None:
        a=[(one if i==0 else zero)+sum(r*center[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d)]
        for i in range(d):
            top=min(i+5,d)
            turn[i]=a[i]+unit*(sum(abs(a[l])*comb(l,i) for l in range(i+1,top))+abs(turn[top])*comb(top,i))
    if not turn[0]>0:raise ValueError("turn enclosure")
    c=[alpha.cos()];s=[alpha.sin()];rho=[C/turn[0]]
    for i in range(1,d+1):
        c.append((-h/i)*sum(turn[k]*s[i-1-k] for k in range(i)))
        s.append((h/i)*sum(turn[k]*c[i-1-k] for k in range(i)))
        rho.append(-sum(turn[k]*rho[i-k] for k in range(1,i+1))/turn[0])
    def product(u,v):return [sum(u[k]*v[i-k] for k in range(i+1)) for i in range(d+1)]
    K=[sum(a*T[4*j][0][i] for j,a in enumerate(waist_k)) for i in range(d+1)]
    J=product(rho,K)
    return [[-C*v for v in s],[C*v for v in c],product(c,J),product(s,J)]

def angles(offset,w,n,number,d,C):
    h=pi/(2*number)
    records=[]
    for i in range(number):
        x=offset+(2*i+1)*h
        T=waves(x,n,d,h)
        S=waves(x+unit*h,n,d,h)
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C,T)
        def osc(m,j):return T[m][j][:d]+S[m][j][d:]
        terms=[g[j][:d]+r[j][d:] for j in (2,3)]+[osc(0,0)]
        terms.extend(osc(m,j) for m in range(1,n+1) for j in range(2))
        # Integrate the tangent polynomial from the center. Its last
        # coefficient is an interval, valid for either integration side.
        curves=[[zero]+[h*(g[j][k] if k<d-1 else r[j][k])/(k+1) for k in range(d)] for j in [0,1]]
        records.append((curves,terms))
    # Half turn gives the initial point without a quadrature constant.
    Z=[-sum(sum(X[j][1::2]) for X,_ in records) for j in range(2)]
    mark=Z.copy()
    for X,terms in records:
        for j in range(2):
            X[j][0]=Z[j]-sum(v*(-1)**k for k,v in enumerate(X[j]) if k)
            Z[j]=sum(X[j])
    return mark,[Matrix(X+terms) for X,terms in records]

def bernstein(cfg,vec,K):
    n=cfg["modes"];r=cfg["odd_terms"]
    f=cfg["top"];L=cfg["L"];k0=cfg["k0"]
    elev=vec[0];ell=vec[1].exp();b=vec[2]
    h=(ell+K/ell)/2;d=(ell-K/ell)/2
    co=(2*b).cos();si=(2*b).sin()
    knots=[A(str(y)) for y in cfg["knots"]];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=cfg['mesh'][i]+(cfg['mesh'][i+1]-cfg['mesh'][i])*u
            k0span=max(j for j,z in enumerate(cfg["knots"]) if z<=cfg['fine'][i])
            assert cfg["knots"][k0span+1]>=cfg['fine'][i+1]
            B={k0span+5:one}
            for k in range(1,6):
                R={}
                for j,val in B.items():
                    den=t[j+k]-t[j]
                    R[j]=R.get(j,zero)+val*(v-t[j])/den
                    R[j-1]=R.get(j-1,zero)+val*(t[j+k]-v)/den
                B=R
            e=lambda y:1-10*y**3+15*y**4-6*y**5
            a=lambda y:y-6*y**3+8*y**4-3*y**5
            g=lambda y:y*y*(1-y)**3/2
            first=B.get(2,zero)*knots[1]*knots[2]/20
            last=B.get(m+3,zero)*(1-knots[-2])*(1-knots[-3])/20
            body.append([e(v),-k0*L**2*first,L*a(1-v),L*a(v),e(1-v),-L**2*last]+[B.get(j+3,zero) for j in range(m)])
        return mat*Matrix(body)
    coeff=[]
    for axis in range(3):
        B=[[zero]*(2*f+5) for i in range(m+6)]
        def trig(j,sin):return 4+2*j-int(not sin)
        if axis<2:
            B[0][axis]=one;B[1][2+axis]=one
            B[2][trig(1,axis==1)]=one
        else:
            B[3][4]=one;B[4][4]=elev
            B[5][4]=h;B[5][trig(2,False)]=d*co;B[5][trig(2,True)]=d*si
        start=3+axis*m*(n+1+r)
        for i in range(m):
            for j in range(n+1):
                freq=2*j+int(axis<2)
                B[i+6][trig(freq,axis==1) if freq else 4]=vec[start+i*(n+1)+j]
            for j in range(r):
                freq=2*j+(1 if axis<2 else 2)
                B[i+6][trig(freq,axis!=1)]=vec[start+m*(n+1)+i*r+j]
        coeff.append(Matrix(B))
    result=[]
    for i in range(len(cfg['mesh'])-1):
        D=segment(i)
        for H in coeff:result.extend((D*H).tolist())
    return Matrix(result)

def grad(v,h):return [(b-a)*((len(v)-1)/h) for a,b in zip(v,v[1:])]
def down(v,dv):
    # v as Bernstein of degree d with value zero at the right end.
    # Divide by 1-y on a final span of length dv.
    n=len(v)-1
    return [u*(n/((n-j)*dv)) for j,u in enumerate(v[:-1])]
def elevate(v):
    n=len(v)
    return [v[0]]+[(v[i]*(n-i)+v[i-1]*i)*(one/n) for i in range(1,n)]+[v[-1]]
def mulh(v,a,b):
    n=len(v)
    return [v[0]*a]+[(v[i]*(a*(n-i))+v[i-1]*(b*i))*(one/n) for i in range(1,n)]+[v[-1]*b]
def times(p,q):
    a=len(p)-1;b=len(q)-1
    return [sum((p[i]*q[j-i])*(comb(a,i)*comb(b,j-i)) for i in range(max(0,j-b),min(j,a)+1))*(one/comb(a+b,j)) for j in range(a+b+1)]
def zipadd(a,b):return [u+v for u,v in zip(a,b)]
def zipsub(a,b):return [u-v for u,v in zip(a,b)]
def dots(X,Y):
    t=[times(x,y) for x,y in zip(X,Y)]
    return zipadd(zipadd(*t[:2]),t[2])
def make_field(M,k,cfg,last,compute=True):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    dv=a-b;h=cfg["h"];L=cfg["L"];C=cfg["C"]
    F=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
    dphi=lambda X:[p.derivative()*(one/h) for p in X]
    out=[]
    for x in F:
        u=grad(x,dv)
        v=dphi(x);p=grad(u,dv)
        q=zipadd(mulh(grad(v,dv),a,b),v)
        z=zipsub(dphi(v),mulh(u,a,b))
        # Remove the angular connection terms before the polar
        # factors. These identities use the exact prescribed polar jet.
        if last:
            v=down(v,dv)
            q=down(down(q,dv),dv)
            z=down(down(z,dv),dv)
        out.append([x,[w*(one/L) for w in u],[w*(one/C) for w in v],[w*(one/L**2) for w in p],
                    [w*(one/(L*C)) for w in q],[w*(one/C**2) for w in z]])
    X,U,V,P,Q,D=[list(z) for z in zip(*out)]
    g=[dots(U,U),dots(U,V),dots(V,V)] if compute else None
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

def bycontrol(cfg,raw):
    a=raw["x"][1:]
    p=len(cfg["knots"])-2
    M=cfg["modes"]+1
    m=cfg.get("waist",8)
    assert m%2==0
    k=cfg["seam_order"]+1
    shared=[exact(x) for x in a[:k]]
    u=exact(a[k]);K=(2*u).exp()
    key=k+1
    nr=M+(M+1)//2
    w=np.zeros(m)
    w[1::2]=a[key:key+m//2];key+=m//2
    H=a[key];key+=1
    B=a[key:key+nr*p].reshape(p,nr);key+=nr*p
    X=B[:,:M];Y=X*(-1.)**np.arange(M)
    Z=np.zeros((p,M));Z[:,::2]=B[:,M:]
    def form(w,H,b,D):
        return [exact(z) for z in w]+[exact(H),u+exact(b),zero]+[exact(z) for z in D.transpose(1,0,2).ravel()]
    center=form(w,H,0.,np.stack([X,Y,Z],axis=1))
    def read(at):
        if at!=9:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    assert cfg["ids"][:3]==[18,0,9]
    forms=[]
    for k in cfg["ids"][1:]:
        f,key=read(k)
        forms.append(f)
    assert key==len(a)
    return forms+[center],shared,K,m


from scipy import sparse as sp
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

def basis3(v,t,i):
    # Local cubic weights for either a radial point or a whole angle
    # panel with affine polynomial coordinate v.
    B={i+3:one}
    for k in range(1,4):
        G={}
        for j,u in B.items():
            d=one/(t[j+k]-t[j])
            G[j]=G.get(j,zero)+u*(v-t[j])*d
            G[j-1]=G.get(j-1,zero)+u*(-v+t[j+k])*d
        B=G
    return B
def local_coefficients(cfg,scale,extra=False):
    item=cfg["sources"][1];file=Path(item['input'])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha']
    u=np.load(file,allow_pickle=False)
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)
    layers=[]
    for j,st in enumerate(cfg["corrections"]):
        if extra and j!=extra:continue
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        if extra:
            L=[]
            def read(file,sha):
                path=Path(file)
                assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
                d=np.load(path,allow_pickle=False)
                if 'pair' in d:assert list(d['pair'])==row
                return d['x']
            for l in range(cfg["first"],cfg["last"]):
                row=cfg['pairs'][l]
                a=cfg["original"].index(row)
                if extra==1:
                    x=read("port-%d.npz"%a,cfg["arcfiles"][a])
                    L.extend(np.split(x,2))
                else:
                    z=read("quarters-%d.npz"%l,cfg["subfiles"][l])
                    assert l==0
                    data=read("reports/ports-repaired.npz",cfg["shortfiles"][l])
                    assert len(z)==5 and not z[0].any() and not z[4].any()
                    assert len(data)==4
                    if not l and "replace" in cfg:
                        data[3,1:]=read("fourth-0.npz",cfg["replace"])
                    L.extend(z[1:4])
                    for vector in data:
                        L.extend(vector[1:])
            v=np.concatenate(L)
        else:
            v=u['level'+str(j)]
            if j>=2:assert not v[:operators(knots,m,True)[0].shape[1]].any()
        R=weights(knots)
        p=0;objects=[]
        for disk in ([0]*len(L) if extra else cfg['ids']):
            C=operators(knots,m,disk==18)
            size=C[0].shape[1]
            coords=[]
            for B in C:
                # Each row selects at most one signed binary64 entry.
                assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
                M=(B@v[p:p+size]).reshape(len(knots)+2,m+3)
                coords.append((R*Matrix([[exact(a)/scale for a in row] for row in M])).tolist())
            p+=size
            flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
            objects.append([Matrix([row[q:q+4] for row in flat]) for q in range(m)])
        assert len(v)==p
        if extra:return m,objects
        layers.append((m,objects[1:]+objects[:1]))
    return layers
def full_panel(p,j):
    B=(coeff[p]*models[p][1][j]).tolist()
    nt=cfg['quadrant']
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    for m,C in layers:
        q=j*m//nt
        t=[A(k)/m for k in range(-3,m+4)]
        W=basis3(v,t,q)
        H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
        D=C[p][q]*H
        for b,e in zip(B,D.tolist()):
            for i,z in enumerate(e):b[i]+=z
    return B
def axis_increment(p,s):
    x=zero
    nt=cfg['quadrant']
    for m,C in layers:
        k=s*(m-1)
        v=A(s)
        t=[A(q)/m for q in range(-3,m+4)]
        W=basis3(v,t,k)
        x+=sum(W[k+q]*C[p][k][6*s,q] for q in range(4))
    return x
csrc=r'''
#include <cmath>
#include <algorithm>
#include <cassert>
#include <limits>
using std::min;
using std::max;
static_assert(std::numeric_limits<double>::is_iec559);
struct I{
 double l,h;
 I():l(0),h(0){} I(double x):l(x),h(x){} I(double a,double b):l(a),h(b){}
};
inline I expand(double a,double b){
 // The constants are exactly representable. With -ffp-contract=off and
 // gradual underflow the real rounding error is below this padding.
 double t=max(std::abs(a),std::abs(b));
 assert(std::isfinite(t)&&t<1e150);
 double pad=t*0x1p-49+0x1p-1000;
 return {a-pad,b+pad};
}
inline I unite(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
inline I operator+(I a,I b){return expand(a.l+b.l,a.h+b.h);}
inline I operator-(I a,I b){return expand(a.l-b.h,a.h-b.l);}
inline I operator*(I a,I b){
 double x=a.l*b.l,y=a.h*b.h,z=a.h*b.l,w=a.l*b.h;
 return expand(min(min(x,y),min(z,w)),max(max(x,y),max(z,w)));
}
inline I reciprocal(I x){assert(x.l>0);return expand(1./x.h,1./x.l);}
inline I rt(I x){return expand(std::sqrt(x.l),std::sqrt(x.h));}
inline bool pos(I a,I b,I c){return a.l>0&&c.l>0&&(a*c-b*b).l>0;}
struct V{I x,y,z;};
inline V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline I dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
constexpr int ncol=22, maxrow=4*ncol+24;
struct T{
 I f[4*ncol],g[7*3];
};
struct D{
 I w[3];
 I R,eps,edge;
 int last;
};
int check(const D& d,const T& t){
 I a[3]={t.g[(0)*3+(0)],t.g[(0)*3+(1)],t.g[(0)*3+(2)]};
 for(int j=0;j<7;j++){
   for(int k=0;k<3;k++)a[k]=unite(a[k],t.g[(j)*3+(k)]);
   for(double s:{-1.,1.})if(!pos(d.eps*d.w[0]+s*t.g[(j)*3+(0)],d.eps*d.w[1]+s*t.g[(j)*3+(1)],d.eps*d.w[2]+s*t.g[(j)*3+(2)]))return 1;
 }
 for(int k=0;k<3;k++)a[k]=a[k]+d.w[k];
 I det=a[0]*a[2]-a[1]*a[1];
 if(det.l<=0)return 2;
 I area=rt(det);
 I B[ncol];
 for(int j=0;j<ncol;j++)B[j]=unite(unite(t.f[(0)*ncol+(j)],t.f[(1)*ncol+(j)]),unite(t.f[(2)*ncol+(j)],t.f[(3)*ncol+(j)]));
 V U{B[3],B[4],B[5]},W{B[6],B[7],B[8]};
 V N=cross(W,U);
 I x=B[0],y=B[1],l=N.x,m=N.y,z=U.z;
 if(d.last){
  x=B[18];y=B[19];z=B[20];
  l=W.y*z-B[21]*U.y;m=B[21]*U.x-W.x*z;
 }
 if(z.l<=0)return 3;
 if((area*(x*l+y*m)-d.R*(l*l+m*m)).l<=0)return 4;
 I p=dot(N,{B[9],B[10],B[11]})*d.R;
 I q=dot(N,{B[12],B[13],B[14]})*d.R;
 if(!d.last)q=q*reciprocal(d.edge);
 I r=dot(N,{B[15],B[16],B[17]})*d.R;
 for(double s:{-1.,1.})if(!pos(area*a[0]+s*p,area*a[1]+s*q,area*a[2]+s*r))return 5;
 return 0;
}
void divide(const I* p,I* l,I* r,int n,int s){
 I y[11];
 for(int i=0;i<n;i++)y[i]=p[s*i];
 for(int j=0;j<n;j++){
  l[s*j]=y[0];r[s*(n-1-j)]=y[n-j-1];
  for(int k=0;k<n-j-1;k++)y[k]=(y[k]+y[k+1])*.5;
 }
}
int inTime(const D& d,const T& t,int depth,long long* count){
 int f=check(d,t);
 if(!f){++count[0];count[1]=max(count[1],(long long)depth);return 0;}
 if(depth>=10)return f;
 T b,c;
 for(int j=0;j<ncol;j++)divide(&t.f[(0)*ncol+(j)],&b.f[j],&c.f[j],4,ncol);
 for(int j=0;j<3;j++)divide(&t.g[(0)*3+(j)],&b.g[j],&c.g[j],7,3);
 int m=inTime(d,b,depth+1,count);
 return m?m:inTime(d,c,depth+1,count);
}
int radial(const int* sizes,int last,const I* data,I lo,I hi,I eps,I R,int depth,int stop,long long* count){
 T t; D d;
 d.last=last;d.edge=unite(lo,hi);d.R=R;d.eps=eps;
 const I* p=data;
 for(int j=0;j<maxrow;j++){
   int n=sizes[j];I u=p[0];
   for(int k=1;k<n;k++)u=unite(u,p[k]);
   p+=n;
   if(j<4*ncol)t.f[(j/ncol)*ncol+(j%ncol)]=u;
   else if(j<4*ncol+3)d.w[j-4*ncol]=u;
   else t.g[((j-4*ncol-3)/3)*3+((j-4*ncol-3)%3)]=u;
 }
 long long local[2]={0,0};
 int f=inTime(d,t,0,local);
 if(!f){count[0]+=local[0];count[1]=max(count[1],local[1]);count[2]=max(count[2],(long long)depth);return 0;}
 if(depth>=stop)return f;
 I left[maxrow*11],right[maxrow*11];
 int k=0;
 for(int j=0;j<maxrow;j++){
   divide(data+k,left+k,right+k,sizes[j],1);
   k+=sizes[j];
 }
 I mid=(lo+hi)*.5;
 int w=radial(sizes,last,left,lo,mid,eps,R,depth+1,stop,count);
 return w?w:radial(sizes,last,right,mid,hi,eps,R,depth+1,stop,count);
}
extern "C" int enclose(int* sizes,int last,I* data,I* aux,int stop,long long* count){
 for(int i=0;i<maxrow;i++)assert(sizes[i]>=1&&sizes[i]<=11);
 return radial(sizes,last,data,aux[0],aux[1],aux[2],aux[3],0,stop,count);
}

'''
import subprocess,ctypes
def kernel():
    Path("guard.cpp").write_text(csrc)
    subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-fno-fast-math","-ffp-contract=off","guard.cpp","-o","guard.so"],check=True)
    f=ctypes.CDLL("./guard.so").enclose
    ptr=ctypes.c_void_p
    f.argtypes=[ptr,ctypes.c_int,ptr,ptr,ctypes.c_int,ptr]
    f.restype=ctypes.c_int
    return f
def native_data(values):
    # Check both binary endpoints directly against the actual ball.
    buf=[]
    for a in values:
        m=float(a.mid())
        r=abs(float(a.rad()))*1.000000001+abs(m)*2.e-15+1.e-295
        l=m-r;v=m+r
        assert A(l)<a and A(v)>a
        buf.extend((l,v))
    return np.asarray(buf,dtype=np.float64)
def capsule(F,W,H,a,b,last,stats):
    empty=[Poly([zero])]
    rows=[r for f in F for r in f+[empty]*(22-len(f))]+W+H
    n=np.asarray([len(q) for q in rows],dtype=np.int32)
    assert len(n)==112 and 1<=min(n) and max(n)<=11
    aux=native_data([a,b,cfg["eps"],cfg["R1"]])
    def test(left,right,depth):
        interval=left.union(right)
        values=native_data(p(interval) for row in rows for p in row)
        c=np.zeros(3,dtype=np.int64)
        why=enclose(n.ctypes.data,int(last),values.ctypes.data,aux.ctypes.data,min(16,6+depth),c.ctypes.data)
        if why==0:
            stats["ok"]+=int(c[0]);stats["time_depth"]=max(stats["time_depth"],int(c[1]))
            stats["depth"]=max(stats["depth"],int(c[2]));stats["resolution"]=max(stats["resolution"],depth)
            return []
        if depth>=13:
            fail=["","spectrum","area","height","inner","focal"][why]
            stats[fail]+=1
            return [float(left),float(right),fail]
        mid=(left+right)/2
        return test(left,mid,depth+1) or test(mid,right,depth+1)
    return test(zero-one,one,0)
def controls(X,Y,U,V):
    def curve(f,g,a,b,sgn):
        return [[(2*p+q+4*(w+sgn*z))*(one/3) for p,q,w,z in zip(r,s,u,v)] for r,s,u,v in zip(f,g,a,b)]
    return [X,curve(X,Y,U,V,-1),curve(Y,X,U,V,1),Y]
def bridgegram(F,W,g0,g1):
    # Interpolate the degree-six polynomial exactly on seven distinct
    # time arguments. Subtract the reference in the spatial basis.
    def difference(P):return [zipsub(x,w) for x,w in zip(P,W)]
    samples=[difference(g0)]
    for weights in evaluation:
        UV=[[sum(F[j][k][m]*weights[j] for j in range(4)) for m in range(len(F[0][k]))] for k in range(3,9)]
        U=UV[:3];V=UV[3:]
        samples.append(difference([dots(U,U),dots(U,V),dots(V,V)]))
    samples.append(difference(g1))
    out=samples[0][:]
    for row in inverse[1:6]:
        for k in range(3):out.append([sum(samples[j][k][m]*row[j] for j in range(7)) for m in range(len(W[k]))])
    return out+samples[6]
def prepare():
    global enclose,inverse,evaluation
    enclose=kernel()
    def B(x,n):return [comb(n,j)*x**j*(one-x)**(n-j) for j in range(n+1)]
    inverse=Matrix([B(A(j)/6,6) if 0<j<6 else [A(int(j==k)) for k in range(7)] for j in range(7)]).inv().tolist()
    evaluation=[B(A(j)/6,3) for j in range(1,6)]
def split(row):
    left=[];right=[]
    while row:
        left.append(row[0]);right.append(row[-1])
        row=[(u+v)/2 for u,v in zip(row,row[1:])]
    return left,right[::-1]
def radius(F,k,stats):
    lim=cfg["radius"]**2
    p=dots(F[:3],F[:3])
    def test(row,level):
        if all(q<lim for q in row):return True
        if level==14:return False
        a,b=split(row)
        return test(a,level+1) and test(b,level+1)
    def cover(l,r,depth):
        if test([v(l.union(r)) for v in p],0):return True
        if depth==12:return False
        m=(l+r)/2
        return cover(l,m,depth+1) and cover(m,r,depth+1)
    assert cover(-one,one,0)
    stats["radius"]+=1

def panels(j,p,which,n):
    m,C=which
    nt=cfg['quadrant'];q=j*m//nt
    t=[A(k)/m for k in range(-3,m+4)]
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    W=basis3(v,t,q)
    H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
    return [(C[i][q]*H).tolist() for i in range(n*p,n*p+n)]
def combine(X,Y,A0,B0,D,t):
    U=4*t*(1-t);V=U*(2*t-1)
    return [[(1-t)*x+t*y+U*a+V*b+d for x,y,a,b,d in zip(r,s,g,h,w)]
            for r,s,g,h,w in zip(X,Y,A0,B0,D)]
def process(section,angles_left,angles_right):
    stats=Counter();fails=[]
    d=cfg["mesh"]
    ids=cfg["ids"][1:]+[18]
    active=list(range(cfg["first"],cfg["last"]))
    needed=set([18]+sum([cfg['pairs'][i] for i in active],[]))
    for j in range(section,cfg["quadrant"],4):
        def fields(M,compute=True):
            return [make_field(M,k,cfg,k+2==len(d),compute) for k in range(len(d)-1)]
        posed={i:fields(full_panel(p,j)) for p,i in enumerate(ids) if i in needed}
        if 0 in posed:
            for k,(X,w) in enumerate(posed[0]):radius(X,k,stats)
        for key,p in enumerate(active):
            i,r=cfg["pairs"][p]
            U,V=[fields(M,False) for M in panels(j,key,ports,2)]
            aux=[fields(M,False) for M in panels(j,key,shorts,11)]
            for k in range(len(d)-1):
                X,g=posed[i][k];Y,h=posed[r][k];W=posed[18][k][1]
                A0=U[k][0];B0=V[k][0]
                start,mat=X,g
                for w in range(4):
                    if w==3:finish,tensor=Y,h
                    else:
                        finish=combine(X,Y,A0,B0,aux[w][k][0],A(w+1)/4)
                        P=finish[3:6];Q=finish[6:9]
                        tensor=[dots(P,P),dots(P,Q),dots(Q,Q)]
                    F=controls(start,finish,aux[3+2*w][k][0],aux[4+2*w][k][0])
                    H=bridgegram(F,W,mat,tensor)
                    why=capsule(F,W,H,one-d[k],one-d[k+1],k+2==len(d),stats)
                    if why:
                        fails.append([j,p,k,w]+why)
                        if len(fails)<=2:log("FIRST_FAILURE",example=fails[-1])
                    start,mat=finish,tensor
        stats["angles"]+=1
        if j%16==section:log("SWEEP",j=j,counter=stats,seconds=time.monotonic()-begin)
        if len(fails)>cfg["stop_after"]:break
    jobs_out.put((section,stats,fails))
def watched(*args):
    try:process(*args)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((args[0],None,None))
        raise
def main():
    global cfg,coeff,models,waist_k,jobs_out,begin,layers,ports,shorts
    prepare()
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text())["rigorous"];out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    repair=out/"ports-repaired.npz"
    cfg["shortfiles"][0]=hashlib.sha256(repair.read_bytes()).hexdigest()
    cfg.pop("replace")
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["corrections"]],[])))
    cfg["mesh"]=[A(str(z)) for z in cfg["fine"]]
    cfg["k0"]=one
    scale=exact(raw["x"][0]).exp()
    cfg["R1"]=A(str(cfg["R"]))/scale
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))/scale
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["odd_terms"]==0
    assert all(row[n]>cfg["R1"] for row in V)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    dx=models[0][0][0]
    dy=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    layers=local_coefficients(cfg,scale)
    ports=local_coefficients(cfg,scale,1)
    shorts=local_coefficients(cfg,scale,2)
    dx+=axis_increment(0,0);dy+=axis_increment(0,1)
    log("PATCH_WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)
    assert dx-dy>cfg["radius"]*3/5
    assert nt%4==0
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=watched,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    stats=Counter();fails=[];seen=set()
    for _ in children:
        k,badges,why=jobs_out.get(timeout=18200)
        if badges is None:
            for p in children:p.terminate()
            raise AssertionError(k)
        assert k not in seen
        seen.add(k)
        stats["time_depth"]=max(stats["time_depth"],badges.pop("time_depth",0))
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(first=cfg["first"],last=cfg["last"],stats=dict(stats),bad=sorted(fails),quadrant=nt,limit=cfg["limit"])
    dest=out/"disks.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ENTIRE_CUBIC",**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k,w) for j,p,k,w,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
