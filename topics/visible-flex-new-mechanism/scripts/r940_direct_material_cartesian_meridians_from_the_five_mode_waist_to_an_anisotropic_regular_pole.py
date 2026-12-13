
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
        sites=st.get("sites",a);self.nseg=len(sites)-1
        is_test=st["az"]==cfg["full"]
        nq=5 if is_test else 3
        g,w=np.polynomial.legendre.leggauss(nq)
        base=(sites[:-1,None]+np.outer(np.diff(sites),(g+1)/2)).ravel()
        self.v=v=np.unique(np.r_[sites[:-1],base,([] if is_test else cfg["hot_v"])])
        self.nv=nq+1
        self.wg=np.zeros(len(v))
        self.wg[np.searchsorted(v,base)]=np.outer(np.diff(sites),w/2).ravel()
        self.radial=1.-v[:,None]
        # The union of the angular knot partitions is used on both grids.
        M=240
        edge=sorted(set(k*(M//m) for m in cfg["angular_union"] for k in range(m+1)))
        assert all(M%m==0 for m in cfg['angular_union'])
        words=np.zeros(4*M+1)
        for l,r in zip(edge,edge[1:]):
            left=4*l;right=4*r
            if is_test:
                words[np.linspace(left,right,5,dtype=int)]+=(r-l)*np.array([7.,32.,12.,32.,7.])/(90*M)
            else:
                words[np.linspace(left,right,3,dtype=int)]+=(r-l)*np.array([1.,4.,1.])/(6*M)
        grid=np.arange(4*M+1)*(np.pi/(8*M))
        grid[-1]=np.pi/2
        use=np.flatnonzero(words)
        self.phi=phi=grid[use]
        self.wa=words[use]
        assert abs(self.wg.sum()-1.)<1.e-12 and abs(self.wa.sum()-1.)<1.e-12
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
            if keep:J=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr')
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
        p=[self.N.residual(Y[0],w,i==1,i==0,True) for i,w in enumerate(Y)]
        w=quadrature(self.N)
        a,b,c=gram(Y[0]); ref=np.sqrt(a*c-b*b)
        ls=lengths(self.N,Y[0]); refmean=mc_total(Y[0],self.N)
        for d,M in zip(p,Y):
            d['mc']=mc_total(M,self.N)
            d['md']=d['mc']/refmean-1.
            d['perimeters']=(lengths(self.N,M)/ls-1.).tolist()
            a,b,c=gram(M)
            d["difference"]=float(np.sum(w*(np.sqrt(a*c-b*b)-ref))/np.sum(w*ref))
        return dict(gap=self.gap(Y),sites=int(np.prod(self.geometry)),poses=p)

def quadrature(N):
    return np.outer(N.wg,N.wa)*N.radial

def mc_density(X):
    _,U,V,B,C,D=X
    a,b,c=gram(X)
    q=cross(V,U)
    return -.5*dot(q,c*B-2*b*C+a*D)/(a*c-b*b)
def mc_total(X,N):
    return float(np.sum(quadrature(N)*mc_density(X)))

def mc_gradient(X,reference,N,maps):
    _,U,V,B,C,D=X
    a,b,c=gram(X)
    q=cross(V,U)
    d=a*c-b*b
    P=c*B-2*b*C+a*D
    scale=-.5/d
    val=dot(q,P)*scale
    A=dot(q,D)*scale-c*val/d
    L=-2*dot(q,C)*scale+2*b*val/d
    H=dot(q,B)*scale-a*val/d
    grads=[2*A*U+L*V+scale*cross(P,V),L*U+2*H*V+scale*cross(U,P),c*scale*q,-2*b*scale*q,a*scale*q]
    m=quadrature(N)/reference
    derivative=sum(T.T@(m*u).ravel() for arr,row in zip(maps[1:],grads) for T,u in zip(arr,row))
    return float(np.sum(m*val)-1.),derivative

def mc_quadratic(X,Y,reference,N):
    _,U,V,B,C,D=X
    _,u,v,p,g,r=Y
    a,b,c=gram(X)
    A,L,H=2*dot(U,u),dot(V,u)+dot(U,v),2*dot(V,v)
    a2,b2,c2=gram(Y)
    q=cross(V,U)
    q1=cross(v,U)+cross(V,u)
    q2=cross(v,u)
    T=c*B-2*b*C+a*D
    T1=c*p-2*b*g+a*r+H*B-2*L*C+A*D
    T2=H*p-2*L*g+A*r+c2*B-2*b2*C+a2*D
    d=a*c-b*b
    d1=2*dot(q,q1)
    d2=2*dot(q,q2)+dot(q1,q1)
    val=-.5*dot(q,T)/d
    v1=(-.5*(dot(q,T1)+dot(q1,T))-val*d1)/d
    v2=(-.5*(dot(q,T2)+dot(q1,T1)+dot(q2,T))-v1*d1-val*d2)/d
    return float(np.sum(quadrature(N)*v2)/reference)

def rays(N):
    m=len(N.phi)
    col=m*np.arange(len(N.v))
    return [(1,col,N.wg),(1,col+m-1,N.wg),(2,np.arange(m),N.wa)]

def response(F,t):
    j,idx,g=t
    v=F[j].reshape(3,-1)[:,idx]
    l=np.sqrt(dot(v,v))
    return v,l,float(g@l)

def lengths(N,F):
    return np.array([response(F,t)[2] for t in rays(N)])

def ray_derivative(f,t,ref,charts):
    j,idx,g=t
    v,l,total=response(f,t)
    grad=sum(M[idx].T@(g*u/(ref*l)) for M,u in zip(charts[j],v))
    return total/ref-1.,grad

def ray_quadratic(f,y,t,ref):
    j,idx,g=t
    v,l,_=response(f,t)
    d=y[j].reshape(3,-1)[:,idx]
    return float((.5*g)@((dot(d,d)-(dot(d,v)/l)**2)/l)/ref)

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
            old.ids=[0];self.maps=maps=old.basis(grid,True)[0]
        else:self.maps=old.maps[1]
        if not training:return
        R=0.
        for j,w in enumerate([.0003,1.,1.,.000013,.000024,.000013]):
            for P in maps[j]:R=R+w*(P.T@P)
        self.reg=R
        mark=maps[0][0][0]-maps[0][1][len(N.phi)-1]
        self.mark=mark
        self.Hmark=1.*(mark.T@mark)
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
        w=.0046
        for sign,J in [(1.,kh),(-1.,kl)]:
            hit=sign*J>.951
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
            grad.append(-.8*self.mark)
            foci.append(np.array([.8*(.896205-(F[0,0,0]-F[1,0,-1]))+w*.9934]))
            radius=np.sqrt(dot(F,F))
            hit=radius>1.49324
            if hit.any():
                grad.append(sum(P[hit.ravel()].multiply((.24*t[hit]/radius[hit])[:,None]) for P,t in zip(maps[0],F)).tocsr())
                foci.append(.24*(radius[hit]-1.49335)+w*.993)
        if grad:
            W=sp.vstack(grad,format='csr')
            k0=np.concatenate(foci)
            H+=W.T@W
        else:W=sp.csr_matrix((0,self.n));k0=np.zeros(0)
        return H,v,err(U,V),W,k0,w

class Central:
    def __init__(self,F,grid):
        self.central=Dual(F,grid,False)
        T=self.central
        F.ids=[18]
        T.maps=F.basis(grid,True)[0]
        T.n=F.dims[0]
        self.free=Dual(F,grid,True)
        self.F=F
        self.N=F.N
        self.n=F.count
        self.shape=F.geometry
        A=sp.csr_matrix((T.n,T.n))
        for j,w in enumerate([.0003,1.,1.,.000013,.000024,.000013]):
            for P in T.maps[j]:A=A+w*(P.T@P)
        self.reg=sp.block_diag([A]+[self.free.reg]*(len(F.dims)-1),format='csr')
        self.D=len(F.dims)
        self.s=F.sizes
    def proposal(self,x,st,mu,goal,steps):
        F=self.F
        Y=F.positions(x)
        w=create(self.N,Y[0])
        self.free.mult=self.central.mult=w
        P=[];B=[];K=[];E=[]
        for i,f in enumerate(Y):
            obj=self.free if i else self.central
            H,T,e,W,h,unit=obj.normal(i-1,f)
            B.append(T);P.append(W);K.append(h)
            if i:E.append(e)
            del H
        W=sp.block_diag(P,format="csr")
        limit=np.concatenate(K)
        del P,K
        H=mu*self.reg+W.T@W+sp.eye(F.count,format="csr")*1.e-15
        C=B[0];R=B[1:]
        nb=self.D
        for j in range(3):
            # Schur coupling only through the true central pose.
            cen=C[j]
            L=[r[j] for r in R]
            A=[[None]*nb for i in range(nb)]
            A[0][0]=(nb-1)*(cen.T@cen)
            for i,r in enumerate(L,1):
                A[i][i]=r.T@r
                A[i][0]=-(r.T@cen)
                A[0][i]=A[i][0].T
            H=H+sp.bmat(A,format="csr")
            del A
        log("ALL_COUPLED",n=H.shape[0],nnz=H.nnz,goal=goal,mu=mu,rows=len(limit),memory=memory(),seconds=time.monotonic()-started)
        solve=factor(H)
        del H
        def adj(Y):
            y=np.zeros(self.n)
            for j,c in enumerate(C):
                y[:self.s[1]]-=c.T@np.sum(Y[:,j],axis=0).ravel()
            for i,(r,f) in enumerate(zip(R,Y),1):
                y[self.s[i]:self.s[i+1]]=sum(l.T@u.ravel() for l,u in zip(r,f))
            return y
        def apply(z):
            old=np.array([(P@z[:self.s[1]]).reshape(self.shape) for P in C])
            d=[]
            for i,r in enumerate(R,1):
                v=z[self.s[i]:self.s[i+1]]
                d.append(np.array([(P@v).reshape(self.shape) for P in r])-old)
            return np.array(d)
        def second(z):
            q=[quad(*whiten(T,w)) for T in F.jets(z)]
            return np.array([p-q[0] for p in q[1:]])
        def proj(z):
            return np.array([project(q,goal) for q in z])
        E=np.array(E)
        u=np.random.default_rng(2188).normal(size=self.n)*2.e-7
        tmp=F.positions(x+u)
        check=[quad(*whiten(q,w)) for q in tmp]
        delta=np.array([q-check[0] for q in check[1:]])
        assert np.max(np.abs(delta-E-apply(u)-second(u)))<1.e-11
        assert abs(np.sum(E*apply(u))-np.dot(adj(E),u))<1.e-10
        del check,delta,tmp
        log("ALL_FACTOR",memory=memory(),seconds=time.monotonic()-started)
        # Full total area jet of EVERY pose, normalized by the current central area.
        u,v,t=gram(Y[0])
        W0=quadrature(F.N)*np.sqrt(u*t-v*v)
        W0/=W0.sum()
        gradients=[]
        residual_area=[]
        ref=lengths(F.N,Y[0]);meanref=mc_total(Y[0],F.N)
        blocks=rays(F.N)
        for i,(f,ops) in enumerate(zip(Y,[C]+R)):
            U,V=whiten(f,w)
            a,b,c=dot(U,U),dot(U,V),dot(V,V)
            vol=np.sqrt(a*c-b*b)
            r=np.stack((c,-np.sqrt(2.)*b,a))*(.5*W0/vol)
            partial=sum(P.T@u.ravel() for P,u in zip(ops,r))
            vals=[float(np.sum(W0*(vol-1.)))]
            rows=[partial]
            for t,scale in zip(blocks,ref):
                diff,row=ray_derivative(f,t,scale,(self.free if i else self.central).maps)
                rows.append(row);vals.append(diff)
            dm,grad=mc_gradient(f,meanref,F.N,(self.free if i else self.central).maps)
            rows.append(grad);vals.append(dm)
            gradients.append(np.array(rows))
            residual_area.append(vals)
        count=5*len(R)
        J=np.zeros((count,self.n))
        for i in range(1,len(Y)):
            J[(i-1)*5:i*5,:self.s[1]]=-gradients[0]
            J[(i-1)*5:i*5,self.s[i]:self.s[i+1]]=gradients[i]
        area0=np.subtract(residual_area[1:],residual_area[0]).ravel()
        T=np.stack([solve(r) for r in J],axis=1)
        Z=np.linalg.solve(J@T,T.T).T
        right=float(np.max(np.abs(J@Z-np.eye(count))))
        log("FIVE_JET",rows=count,res=right,per=np.max(abs(area0.reshape(-1,5)),axis=0).tolist(),memory=memory())
        assert right<2.e-7
        def quadratic_area(z):
            q=[]
            for f,jets in zip(Y,F.jets(z)):
                U,V=whiten(f,w);u,v=whiten(jets,w)
                A=cross(U,V);B=cross(U,v)+cross(u,V);D=cross(u,v)
                r=np.sqrt(dot(A,A))
                coef=(dot(A,D)+.5*(dot(B,B)-(dot(A,B)/r)**2))/r
                q.append([float(np.sum(W0*coef))]+[ray_quadratic(f,jets,t,scale) for t,scale in zip(blocks,ref)]+[mc_quadratic(f,jets,meanref,F.N)])
            return np.subtract(q[1:],q[0]).ravel()
        small=np.random.default_rng(68).normal(size=self.n)*3.e-9
        actual=F.positions(x+small)
        def rerun(ff):
            h=[]
            for v in ff:
                a,b,c=gram(v)
                h.append([np.sum(quadrature(F.N)*np.sqrt(a*c-b*b)),*lengths(F.N,v),mc_total(v,F.N)])
            return np.subtract(h[1:],h[0])
        U0,V0,W00=gram(Y[0])
        baseline=np.r_[np.sum(quadrature(F.N)*np.sqrt(U0*W00-V0*V0)),ref,meanref]
        gap=(rerun(actual)/baseline).ravel()-area0-J@small-quadratic_area(small)
        log("FIRST_SECOND",res=float(np.max(abs(gap))))
        assert np.max(abs(gap))<2.e-10
        del actual
        z=E.copy();h=limit.copy()
        choices=[]
        for j in range(steps):
            r=proj(z)
            p=np.minimum(h,st["guard"]*unit)
            d=solve(adj(2*r-z-E)+W.T@(2*p-h-limit))
            d-=Z@(J@d+area0)
            h+=1.7*(limit+W@d-p)
            v=E+apply(d)
            z+=1.7*(v-r)
            if j+1 in (16,steps//2,steps):
                a=solve(-adj(second(d)))
                a-=Z@(J@a+quadratic_area(d))
                choices.append((j+1,d,a))
                log("ALL_LINEAR",j=j+1,per=[float(np.max(np.abs(t))) for t in v],seconds=time.monotonic()-started,memory=memory())
        return choices
def summary(b):
    Z=b["poses"]
    return list(map(float,[max(p['peak'][0] for p in Z),max(p["focus"][0] for p in Z),b["gap"],
         Z[1]["radius"][0],max(p["height"][0] for p in Z),max(p["cylinder"][0] for p in Z),np.mean([p["rms"] for p in Z]),max(abs(p["difference"]) for p in Z),max(abs(u) for p in Z for u in p["perimeters"]),max(abs(p["md"]) for p in Z)]))
def score(p):
    e,f,g,r,h,c,m,area,lines,mean=p
    return max(e,.019*max(0.,f-.994),.46*max(0.,.896225-g),.22*max(0.,r-1.49320),.011*max(0.,h+.017),.004*max(0.,c+.037))+m*.032+.55*area+1.7*lines+1.54*mean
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
        fit=Sheet(cfg,parent,grid,dict(sites=sites,az=st["az"],off=st["off"]),history,False)
        x=np.zeros(fit.count)
        log("PATCH_INPUT",level=j,variables=len(x),train=fit.audit(x),check=test.audit(x),seconds=time.monotonic()-started)
        core=Central(fit,grid)
        p=summary(fit.audit(x));q=summary(test.audit(x))
        def benefit(a,b):
            return max(score(a),score(b))+.24*score(a)
        for it,(mu,ratio,niter) in enumerate(cfg["schedule"]):
            d=core.proposal(x,st,mu,ratio*max(p[0],q[0]),niter)
            base=benefit(p,q)
            candidates=[]
            for num,h,a in d:
                for t in (1.,.75,.49,.27,.12,.044,.014):
                    for lift in (1.,):
                        y=x+t*h+lift*t*t*a
                        r=summary(fit.audit(y))
                        if 1.24*score(r)<base*1.014 and r[1]<.99951 and r[2]>.89610 and r[3]<1.49342 and r[4]<-.014 and r[5]<-.027:
                            candidates.append((score(r),num,t,lift,r,y))
            selected=None;best=base
            for merit,num,t,lift,r,y in sorted(candidates,key=lambda t:t[0])[:7]:
                a=summary(test.audit(y))
                value=benefit(r,a)
                log("ALL_TEST",cycle=it,merit=value,alpha=t,lift=lift,j=num,train=r,check=a)
                if value<best and max(r[0],a[0])<max(1.04*max(p[0],q[0]),.0000765) and a[2]>.89610 and a[3]<1.49342 and a[1]<max(.99968,q[1]+1.e-6) and a[4]<-.014 and a[5]<-.027:
                    selected=y,r,a
                    best=value
                    if value<.96*base:break
            if selected is None:
                log("ALL_REFUSE",cycle=it,train=p,check=q)
                continue
            x,p,q=selected
            log("ALL_ACCEPT",cycle=it,train=p,check=q,center=float(np.linalg.norm(x[:fit.sizes[1]])),seconds=time.monotonic()-started,memory=memory())
        history.append((grid,x))
        dst=out/f"local-{j}.npz"
        np.savez_compressed(dst,**{f"level{k}":b for k,(g,b) in enumerate(history)})
        log("PATCH_END",level=j,train=fit.audit(x),check=test.audit(x),sha=hashlib.sha256(dst.read_bytes()).hexdigest(),
            seconds=time.monotonic()-started,memory=memory())
if __name__=="__main__":main()
