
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
def operators(knots,waves,center,anti=False):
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
                sign=1
                if center:
                    if axis==1:
                        a=0;k=m-k
                        if anti:sign=-1
                    if axis==2:
                        if anti and 2*k==m:continue
                        if anti and 2*k>m:sign=-1
                        k=min(k,m-k)
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+1)*(m+3)+j+1);w.append(sign*v[1]*f[1])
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

def normop(E):
    a,b,c=E
    return .5*(abs(a+c)+np.sqrt((a-c)**2+2.*b*b))

# The real center alone, using the center prefix of each displacement.
def build(cfg,raw,local,grid,st):
    N=Nodes(cfg,dict(st,sites=np.array(st["sites"]),shift=.5),cfg["modes"])
    image=Image(N,18)
    image.pack(raw["rows"][18],float(raw["K"]))
    X=image.map(raw["x"][:image.dim])
    for j,row in enumerate(cfg["past"]):
        g=dict(knots=sorted(set(cfg["knots"]+row["add"])),angular=row['angular'])
        P=maps(N,g,False,False)
        n=P[0][0][2].shape[1]
        X+=one_apply(P,local["level"+str(j)][:n],X.shape[2:])
    assert abs(X[0,0]-X[0,1,:,::-1]).max()<1.e-9
    return N,X
def maps(N,g,anti,sparse):
    m=g['angular'];knots=g['knots']
    H=operators(knots,m,True,anti)
    group=[]
    for a,b in N.pairs:
        U=matrix_basis(knots,N.v,a)*N.L**(-a)/(N.radial*N.C)**b
        V=matrix_basis(np.linspace(0.,np.pi/2,m+1),N.phi,b)
        if sparse:
            mat=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr')
            row=[(mat@p).tocsr() for p in H]
            for P in row:P.eliminate_zeros();P.sort_indices()
            group.append(row)
        else:group.append([(U,V,P) for P in H])
    return group
def extra(N,anti):
    # Isotropic pole height or the mode-two polar quadratic.
    groups=[2] if anti else [0,1]
    T=np.stack(N.tail,axis=1)
    return T[np.array(groups)+1]

class Step:
    def __init__(self,train,check,grid,anti):
        N,X=train
        M,Y=check
        self.large=maps(M,grid,anti,False)
        self.extra=extra(M,anti)
        E=extra(N,anti)
        maps0=maps(N,grid,anti,True)
        self.shape=X.shape[2:]
        self.anti=anti
        self.n0=maps0[0][0].shape[1]
        for i,p in enumerate(maps0):
            for j,G in enumerate(p):
                p[j]=sp.hstack((G,sp.csr_matrix(E[:,i,j].reshape(len(E),-1).T)),format='csr')
        self.n=maps0[0][0].shape[1]
        self.mark=(maps0[0][0][0]-maps0[0][1][len(N.phi)-1]).toarray().ravel()
        self.mult=create(N,X)
        U,V=whiten(X,self.mult)
        a,b,c=self.mult
        def row(r,s):
            p=a*r+b*s;q=c*s
            B=sum(G.multiply(v.ravel()[:,None]) for G,v in zip(maps0[1]+maps0[2],list(p)+list(q))).tocsr()
            B.eliminate_zeros()
            return B
        O=np.zeros_like(U)
        self.B=sp.vstack([row(2*U,O),row(np.sqrt(2.)*V,np.sqrt(2.)*U),row(O,2*V)],format='csr')
        self.H=(self.B.T@self.B).tocsr()
        R=0.
        for c,L in zip([.0005,1.,1.,.00009,.00018,.00009],maps0):
            R=R+c*sum(P.T@P for P in L)
        self.reg=R
        self.dmap=maps0[1:3]
        self.allmaps=maps0
        self.ntrain=N
        self.ncheck=M
        log("JET_SHAPE",anti=anti,n=self.n,memory=memory())
    def large_map(self,x):
        q=one_apply(self.large,x[:self.n0],self.extra.shape[-2:])
        return q+np.einsum("i,icjkl->cjkl",x[self.n0:],self.extra)
    def train(self,x):
        u,v=[np.array([(P@x).reshape(self.shape) for P in row]) for row in self.dmap]
        a,b,c=self.mult
        return a*u,b*u+c*v
    def init(self,mu):
        self.work=factor(self.H+mu*self.reg+sp.eye(self.n,format="csr")*1.e-15)
        if self.anti:
            z=self.work(self.mark)
            self.minval=1./np.sqrt((self.mark@z)*np.prod(self.shape))
            self.z=z/(self.mark@z)
        else:self.minval=0.
    def solve(self,rhs,gap):
        x=self.work(self.B.T@rhs.ravel())
        if self.anti:x+=(gap-self.mark@x)*self.z
        return x
    def fit(self,force,gap,nsteps,ratio):
        x=self.solve(-force,gap)
        z=force+(self.B@x).reshape(force.shape)
        best=float(normop(z).max());keep=x
        cut=best*ratio
        for k in range(nsteps):
            p=project(z,cut)
            x=self.solve(2*p-z-force,gap)
            w=force+(self.B@x).reshape(force.shape)
            z+=1.6*(w-p)
            cost=float(normop(w).max())
            if cost<best:best=cost;keep=x
        return keep,best

def focal(Y,t,blocks,cfg):
    F,A,B,C,D,E=Y
    a,b,c=dot(A,A),dot(A,B),dot(B,B)
    det=a*c-b*b;R=cfg["R"]
    N=cross(B,A)/np.sqrt(det)
    l,m,n,kh,kl=pencil((a,b,c),[-R*dot(N,t) for t in [C,D,E]])
    foci=[];grad=[]
    w=cfg['focal_weight']
    for sign,J in [(1.,kh),(-1.,kl)]:
        hit=sign*J>.958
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
        jets=[]
        for j,block in enumerate(blocks):
            L=sum(P[hh].multiply((w*sign*t**j*r1)[:,None]) for M,v in zip(block.allmaps[1:],rows) for P,r1 in zip(M,v)).tocsr()
            L.eliminate_zeros()
            jets.append(L)
        grad.append(sp.hstack(jets,format="csr"))
        foci.append(w*(sign*J[hit]-cfg["cap"]))
    return grad,foci

def metric_matrix(H,Y,mult):
    a,b,c=mult
    U,V=whiten(Y,mult)
    def row(R,S):
        D=R*a+S*b;W=S*c
        M=sum(P.multiply(u.ravel()[:,None]) for P,u in zip(H.allmaps[1]+H.allmaps[2],list(D)+list(W))).tocsr()
        M.eliminate_zeros()
        return M
    zero=np.zeros_like(U)
    return sp.vstack([row(2*U,zero),row(np.sqrt(2.)*V,np.sqrt(2.)*U),row(zero,2*V)],format="csr")

def propose(cfg,blocks,F,mu,goal,epochs):
    X,T,A=F
    mult=create(None,X)
    tables=[];targets=[]
    W,L=focal(X,0.,blocks,cfg)
    # At time t the derivative in the central physical field is just
    # the polarization with the difference Y-X. The metric of X moves.
    for t in cfg['sample_times']:
        Z=t*(T+t*A)
        Y=X+Z
        targets.append(err(*whiten(Y,mult)))
        J=sp.hstack([metric_matrix(blocks[0],Z,mult),
              t*metric_matrix(blocks[1],Y,mult),
              t*t*metric_matrix(blocks[2],Y,mult)],format='csr')
        tables.append(J)
        a,b=focal(Y,t,blocks,cfg);W.extend(a);L.extend(b)
    shape=np.asarray(targets).shape
    B=sp.vstack(tables,format="csr");del tables,J
    V=sp.vstack(W,format="csr");del W
    a=np.asarray(targets).ravel();g=np.concatenate(L)
    R=sp.block_diag([cfg['middle_scale']*blocks[0].reg,blocks[1].reg,blocks[2].reg],format="csr")
    H=B.T@B+V.T@V+mu*R+sp.eye(R.shape[0],format="csr")*1.e-16
    K=factor(H);del H,R
    mark=np.concatenate((np.zeros(blocks[0].n),blocks[1].mark,np.zeros(blocks[2].n)))
    z=K(mark);z/=mark@z
    U=a.copy();G=g.copy()
    best=np.inf
    for j in range(epochs):
        M=U.reshape(shape)
        Y=np.asarray([project(P,goal) for P in M]).ravel()
        L=np.minimum(G,0.)
        d=K(B.T@(2*Y-U-a)+V.T@(2*L-G-g))
        d-=z*(mark@d)
        trial=a+B@d;guard=g+V@d
        if j==0 or j%7==6 or j==epochs-1:
            m=max(normop(p).max() for p in trial.reshape(shape))
            cost=m+1.5*max(0.,guard.max())
            if cost<best:best=cost;winner=d.copy()
        U+=1.62*(trial-Y)
        G+=1.62*(guard-L)
    log("POLAR_STEP",feet=B.shape[0],curvature=V.shape[0],columns=B.shape[1],goal=goal,linear=best,memory=memory(),seconds=time.monotonic()-started)
    return np.split(winner,[blocks[0].n,blocks[0].n+blocks[1].n])

def summary(cfg,M,F,times,info):
    X,T,A=F
    peak=focus=0.
    for t in times:
        Y=X+t*(T+t*A)
        R=M.residual(X,Y,False,False,True)
        if R["peak"][0]>=peak:peak=R["peak"][0];wp=[float(t),*R['peak'][1:]]
        if R["focus"][0]>=focus:focus=R["focus"][0];wf=[float(t),*R["focus"][1:]]
    if info:
        a,b=whiten(X,create(M,X))
        y=[(a,b),whiten(T,create(M,X)),whiten(A,create(M,X))]
        co=[]
        for i in range(1,5):
            c=np.zeros((3,*a.shape[1:]))
            for j in range(3):
                if i-j<0 or i-j>2:continue
                u,v=y[j];p,q=y[i-j]
                c+=np.stack([dot(u,p),np.sqrt(2.)*dot(u,q),dot(v,q)])
            co.append(float(normop(c).max()))
        gap=float(T[0,0,0,0]-T[0,1,0,-1])
        log('POLAR_EVAL',gap=gap,peak=peak,worst=wp,focus=focus,focal=wf,coeff=co,seconds=time.monotonic()-started,memory=memory())
    return peak+cfg["penalty"]*max(0.,focus-.997)+.012*max(0.,focus-1.),peak,focus
def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    files=[]
    for item in cfg["sources"]:
        p=Path(item["input"])
        assert hashlib.sha256(p.read_bytes()).hexdigest()==item["sha"]
        files.append(np.load(p,allow_pickle=False))
    raw,local=files
    for l,g in enumerate(cfg["grids"]):
        grid=dict(angular=g["angular"],knots=sorted(set(cfg["knots"]+g["add"])))
        sites=sorted(set(grid["knots"]+sum([r["add"] for r in cfg["past"]],[])))
        train=build(cfg,raw,local,grid,dict(sites=sites,az=g["angular"]*2,off=cfg["train"]))
        check=build(cfg,raw,local,grid,dict(sites=sites,az=cfg["az"],off=cfg["check"]["off"]))
        N,X=train;M,Y=check
        H=Step(train,check,grid,False)
        U=Step(train,check,grid,True)
        blocks=[H,U,H]
        U.init(cfg["start_mu"])
        Z=[np.zeros(H.n),U.z.copy(),np.zeros(H.n)]
        def make(vec,dense):
            F=[]
            for b,z in zip(blocks,vec):
                v=b.large_map(z) if dense else one_apply(b.allmaps,z,X.shape[2:])
                F.append(v)
            F[0]+=Y if dense else X
            return F
        log("POLAR_START",level=l,n=H.n+U.n+H.n,sites=int(np.prod(X.shape[2:])),memory=memory())
        span=1.
        for j,stage in enumerate(cfg["schedule"]):
            h=stage["gap"]
            Z[1]*=h/span;Z[2]*=(h/span)**2;span=h
            label=f"turn-{l}-{j}.npz"
            times=cfg["search_times"]
            Q=make(Z,True)
            cost,hi,fc=summary(cfg,M,Q,times,True)
            for cycle,(mu,ratio,epochs) in enumerate(stage['steps']):
                goal=max(cfg["minimum"],ratio*hi)
                D=propose(cfg,blocks,make(Z,False),mu,goal,epochs)
                delta=make(D,True)
                delta[0]-=Y
                win=None
                for r in [1.,.7,.44,.25,.13,.065,.032,.014,.005]:
                    S=[u+r*v for u,v in zip(Q,delta)]
                    price,peak,foc=summary(cfg,M,S,times,False)
                    if price<cost:
                        cost,hi,fc=price,peak,foc
                        win=r,S
                        if r==1.:break
                    elif win is not None:break
                if win is not None:
                    rate,Q=win
                    Z=[a+rate*b for a,b in zip(Z,D)]
                log("POLAR_ITER",level=l,gap=h,cycle=cycle,alpha=win[0] if win else 0.,cost=cost,peak=hi,focus=fc,
                      seconds=time.monotonic()-started,memory=memory())
                del S,delta,win
            summary(cfg,M,make(Z,True),np.linspace(0.,1.,cfg["audit_times"]),True)
            dst=out/label
            np.savez_compressed(dst,x=Z[0],u=Z[1],a=Z[2])
            log("POLAR_DONE",level=l,index=j,span=h,sha=hashlib.sha256(dst.read_bytes()).hexdigest(),
                seconds=time.monotonic()-started,memory=memory())
        del H,U,blocks,train,check,N,M,Q,X,Y
if __name__=="__main__":main()
