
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
        if not np.iscomplexobj(Y) and (np.min(det)<.01 or np.min(A[1,0].real)<.2 or np.min(A[2,1].real)<.2):raise ValueError("immersion")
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
            y=pos(z,.11*t)
            return (1.+2.*np.exp(-self.v[:,None]/.022))*spec*y*(.65+.017*(y/t)**2)
        r=[e-1.,f,g-1.,tail(hi-1.-t),tail(1.-lo-t)] if not center else []
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.041-vert),.2*pos(.085-(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2)])
        if initial:r.append(75.*pos(rad-self.cfg["outer"],.000002))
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
def matrix_basis(points,samples,order,tail=False):
    p=np.array(points)
    a=np.r_[2*p[0]-p[5:0:-1],p,[p[-1]]*5 if tail else 2*p[-1]-p[-2:-7:-1]]
    return BSpline(a,np.eye(len(a)-6),5)(samples,order)
def eliminate(x,n,odd,tail=False):
    if tail and x>=n:return None
    if x==0 and odd:return None
    if x==n and not tail and not odd:return None
    if x<0:return (-x,(-1)**odd)
    if x>n:return (2*n-x,(-1)**(1-odd))
    return (x,1)
def operators(knots,waves,center):
    h=len(knots)-1;m=waves
    index={};traces=[]
    for axis in range(3):
        r=[];c=[];w=[]
        for i in range(-2,h+3):
            v=eliminate(i,h,axis==2,True)
            if v is None:continue
            for j in range(-2,m+3):
                if axis==2:
                    f=(abs(j) if j<=m else 2*m-j,1)
                else:f=eliminate(j,m,axis==1)
                if f is None:continue
                k=f[0];a=axis
                if center:
                    if axis==1:a=0;k=m-k
                    if axis==2:k=min(k,m-k)
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+2)*(m+5)+j+2);w.append(v[1]*f[1])
        traces.append((w,r,c))
    return [sp.csr_matrix((np.asarray(w,dtype=float),(r,c)),shape=((h+5)*(m+5),len(index))) for w,r,c in traces]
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
            U=matrix_basis(knots,N.v,a,True)*N.L**(-a)/(N.radial*N.C)**b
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
    def weights(self,Y):
        return 0.
    def cost(self,x):
        Y=self.positions(x)
        return self.weights(Y)**2+sum(np.sum(self.N.residual(Y[0],w,i==1,i==0)**2) for i,w in enumerate(Y))

    def chain(self,i,u,kind,rows):
        # The full spectral and tube derivatives, including the center.
        out=None
        for j in kind:
            for l in range(3):
                g=u[j,l].ravel()[rows]
                if not np.any(g):continue
                P=self.maps[i][j][l][rows].multiply(g[:,None]).tocsr()
                out=P if out is None else out+P
        if out is None:return sp.csr_matrix((len(rows),self.dims[i]))
        out.eliminate_zeros()
        return out
    def assemble(self,Y):
        A=Y[0]
        h=np.zeros(self.count)
        H=0.
        value=0.
        gap=self.weights(Y)
        if gap>0.:
            value+=gap*gap
            h-=80.*gap*self.mark.toarray().ravel()
            H=6400.*(self.mark.T@self.mark)
        for i,V in enumerate(Y):
            if i==0:continue
            f,g,d=self.N.deriv(A,V,i==1,i==0)
            value+=np.sum(f*f)
            if self.locked and i==0:continue
            for j,row in enumerate(f):
                met=i!=0 and j<5
                r=row.ravel()
                rows=np.arange(r.size) if met and j<3 else np.flatnonzero(r>2.e-10)
                if not len(rows):continue
                U=self.chain(i,g[j],(1,2) if met else range(6),rows)
                if i:
                    P=self.chain(0,d[j],(1,2),rows) if met and not self.locked else sp.csr_matrix((len(rows),self.dims[0]))
                    U=sp.hstack([P,sp.csr_matrix((len(rows),self.sizes[i]-self.dims[0])),U],format='csr')
                if i+1<len(self.ids):
                    U=sp.hstack([U,sp.csr_matrix((len(rows),self.count-self.sizes[i+1]))],format="csr")
                h+=U.T@r[rows]
                H=H+U.T@U
            del f,g,d
        return H,h,value


    def curve(self,Y,d):
        # Eliminate the projected quadratic Gram error along this step.
        # The row derivatives for a relative tensor use a fixed frame.
        N=self.N;V=self.jets(d)
        rhs=np.zeros_like(d)
        A=Y[0];G=gram(A);base=gram(V[0])
        for i,U in enumerate(Y[1:],1):
            P=gram(U)
            e,y,l,hi,lo=pencil(G,P)
            E,F,H,_,_=pencil(G,gram(V[i])-base)
            m=.5*(e+l);r=(hi-lo)*.5
            t=.5*(E+H);p=((m-e)*(t-E)+.5*y*F)/r
            def slope(z):
                root=np.sqrt(z*z+(.11*N.threshold)**2)
                y=.5*(z+root)
                return (1.+2.*np.exp(-N.v[:,None]/.022))*N.spec*.5*(1.+z/root)*(.65+.051*(y/N.threshold)**2)
            u=slope(hi-1.-N.threshold)**2*(t+p)
            v=slope(1.-lo-N.threshold)**2*(t-p)
            a=E+.5*(u+v)+.5*(e-m)*(u-v)/r
            b=F+.5*y*(u-v)/r
            c=H+.5*(u+v)-.5*(e-m)*(u-v)/r
            J,K,L=G
            D=J*L-K*K
            x=1./np.sqrt(J);y0=-K/np.sqrt(J*D);z=np.sqrt(J/D)
            xx=a*x*x+np.sqrt(2.)*b*x*y0+c*y0*y0
            xy=np.sqrt(2.)*b*x*z+2*c*y0*z
            yy=c*z*z
            for a,sgn in [(i,1.),(0,-1.)]:
                if not a and self.locked:continue
                l0,l1=self.sizes[a:a+2]
                M=self.maps[a]
                R,S=Y[a][1:3]
                for j in range(3):
                    rhs[l0:l1]+=sgn*(M[1][j].T@(2*xx*R[j]+xy*S[j]).ravel()+M[2][j].T@(2*yy*S[j]+xy*R[j]).ravel())
        return rhs

    def solve(self,x,st,check):
        N=self.N
        for group,(steps,mu,goal,spec,guard,weight) in enumerate(st["schedule"]):
            N.threshold=goal;N.spec=spec;N.guard=guard;N.guard_w=weight;N.smoothing=min(1.e-5,.001*goal)
            for k in range(steps):
                Y=self.positions(x)
                H,h,f=self.assemble(Y)
                if k==0:
                    assert abs(f-self.cost(x))<2.e-11*max(1.,f)
                    u=h/max(np.linalg.norm(h),1.e-30)
                    err=[]
                    for r in [1.e-6,1.e-8,1.e-10,1.e-12,1.e-13]:
                        try:d=(self.cost(x+r*u)-self.cost(x-r*u))/(4*r)
                        except ValueError:continue
                        err.append(abs((d-h@u)/max(np.linalg.norm(h),1.e-16)))
                    log("PATCH_ASSEMBLY",n=self.count,elements=int(H.nnz),grad=err,memory=memory(),seconds=time.monotonic()-started)
                    assert min(err)<.0009
                success=False
                for rep in range(5):
                    try:
                        L=factor(H+mu*self.regular+sp.eye(self.count,format='csr')*1.e-17)
                    except (ArithmeticError,ValueError) as e:
                        log("REGULAR",issue=str(e),mu=mu)
                        mu*=8.;continue
                    mark=self.mark.toarray().ravel()
                    n=L(mark)
                    n/=mark@n
                    def tangent(z):return z-(mark@z)*n
                    d=tangent(L(-h))
                    a=tangent(L(-self.curve(Y,d)))
                    del L
                    q=-h@d
                    alpha=1.
                    for cut in range(16):
                        try:v=self.cost(x+alpha*d)
                        except ValueError:v=np.inf
                        try:w=self.cost(x+alpha*d+(alpha*alpha)*a)
                        except ValueError:w=np.inf
                        curved=w<v
                        if curved:v=w
                        if v<f-.045*alpha*q:
                            success=True;break
                        alpha*=.5
                    if success:break
                    mu*=8.
                del H,Y
                if not success:break
                x=x+alpha*d
                if curved:x+=alpha*alpha*a
                ratio=(f-v)/max(alpha*q,1.e-30)
                if k%4==0 or k+1==steps:
                    log("PATCH_CHANGE",group=group,step=k,curved=bool(curved),energy=v,mu=mu,alpha=alpha,ratio=ratio,
                        check=check.audit(x),seconds=time.monotonic()-started,memory=memory())
                if alpha<.85 or ratio<.56:mu=min(.01,mu*3.)
                elif ratio>.75:mu=max(1.e-13,mu*.43)
        return x

class Spin(Sheet):
    def __init__(self,cfg,parent,grid,st,history,keep=True):
        self.cfg=cfg
        st=dict(st,sites=np.array(st["sites"]),shift=.5)
        obj=Joint(cfg,st,parent["rows"],float(parent["K"]))
        self.N=N=obj.N
        X=list(obj.unpack(parent["x"]))
        F=obj.ims[1].map(X[1])
        self.geometry=F.shape[2:]
        self.ids=[-1,0];self.locked=False
        ref=np.zeros_like(F)
        scale=np.exp(parent['x'][0])
        ref[1,0]=scale
        ref[2,1]=scale*N.L/N.C
        self.base=[ref,F]
        self.keep=keep
        for G,x in history:
            maps=self.spin_basis(G,False)
            for a,b in zip(self.base,self.jets(x,maps)):a+=b
        self.maps=self.spin_basis(grid,keep)
        self.dims=[2*self.B.shape[1],(self.maps[1][0][0] if keep else self.maps[1][0][0][2]).shape[1]+(0 if keep else 3)]
        self.sizes=np.r_[0,np.cumsum(self.dims)]
        self.count=sum(self.dims)
        if not keep:return
        Z=0.
        for j,a in enumerate([.001,1.,1.,.000025,.00005,.000025]):
            for D in self.maps[1][j]:Z=Z+a*(D.T@D)
        QB=sp.csr_matrix(len(N.phi)*(self.B.T@self.B))
        self.regular=sp.block_diag([QB,QB,Z],format="csr")
        self.mark=self.maps[1][0][0][0]-self.maps[1][0][1][len(N.phi)-1]
        self.mark=sp.hstack([sp.csr_matrix((1,self.dims[0])),self.mark],format="csr")
    def spin_basis(self,grid,keep):
        N=self.N;knots=grid['knots']
        self.ids=[0]
        maps=self.basis(grid,keep)[0]
        self.ids=[-1,0]
        p=np.array(knots)
        a=np.r_[[0.]*5,p,[1.]*5]
        B=BSpline(a,np.eye(len(a)-6)[:,:-2],5)(N.v)
        B[:,0]+=B[:,1]
        self.B=B=np.delete(B,1,axis=1)
        if not keep:return [B,maps]
        W=sp.csr_matrix(np.repeat(B,len(N.phi),axis=0))
        W0=sp.csr_matrix(W.shape)
        O=sp.hstack([W0,W0],format="csr")
        r=[[O,O,O] for j in range(6)]
        r[1][0]=sp.hstack([W,W0],format="csr")
        r[2][1]=sp.hstack([W0,W],format="csr")
        for j in range(6):
            for l in range(3):
                cols=N.tail[j][1:,l].reshape(3,-1).T
                maps[j][l]=sp.hstack([maps[j][l],sp.csr_matrix(cols)],format="csr")
        return [r,maps]
    def jets(self,x,maps=None):
        if maps is None:maps=self.maps
        if isinstance(maps[0],list):return super().jets(x,maps)
        B=maps[0];q=B.shape[1]
        A=np.zeros_like(self.base[0])
        A[1,0]=(B@x[:q])[:,None]
        A[2,1]=(B@x[q:2*q])[:,None]
        u=super().jets(x[2*q:-3],[maps[1]])[0]
        for j in range(6):u[j]+=np.einsum('a,airp->irp',x[-3:],self.N.tail[j][1:])
        return [A,u]
    def start(self):
        x=np.zeros(self.count)
        a,b,c=gram(self.base[1]);U=self.base[0];q=self.B.shape[1]
        for k,t in enumerate([a,c]):
            rhs=np.sqrt(t.mean(axis=1))-U[k+1,k,:,0]
            x[k*q:(k+1)*q]=np.linalg.lstsq(self.B,rhs,rcond=None)[0]
        mark=self.mark.toarray().ravel()
        g=factor(self.regular+sp.eye(self.count,format="csr")*1.e-12)(mark)
        x+=g*((self.cfg["gap"]-self.gap(self.base)-x@mark)/(g@mark))
        return x
    def cost(self,x):
        A,V=self.positions(x)
        return self.weights([A,V])**2+np.sum(self.N.residual(A,V,True,False)**2)
    def audit(self,x):
        A,Y=self.positions(x)
        d=self.N.residual(A,Y,True,False,True)
        e,b,c=gram(Y)
        u,v=e.mean(axis=1)[:,None],c.mean(axis=1)[:,None]
        _,_,_,hi,lo=pencil((u,np.zeros_like(u),v),(e,b,c))
        p=Y[0,0,0,0];q=Y[0,1,0,-1]
        return dict(sites=int(np.prod(self.geometry)),gap=float(p-q),axes=[float(p),float(q)],
            radial=d,average=float(max(np.max(hi)-1.,1.-np.min(lo))),
            min_speed=float(min(A[1,0].min(),A[2,1].min())),pole_increments=x[-3:].tolist())

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    parent=np.load(source,allow_pickle=False)
    history=[]
    item=cfg["sources"][1];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    previous=np.load(source,allow_pickle=False)
    for j,st in enumerate(cfg['past']):
        knots=sorted(set(cfg["knots"]+st['add']))
        history.append((dict(knots=knots,angular=st["angular"]),previous["level"+str(j)]))
    for j,st in enumerate(cfg["patch"]):
        knots=sorted(set(cfg["knots"]+st['add']))
        grid=dict(knots=knots,angular=st["angular"])
        sites=sorted(set(knots+[v for gg,_ in history for v in gg['knots']]))
        test=Spin(cfg,parent,grid,dict(sites=sites,az=cfg['full'],off=cfg["check"]["off"]),history,False)
        fit=Spin(cfg,parent,grid,dict(sites=sites,az=st["az"],off=st['off']),history,True)
        x=fit.start()
        log("PATCH_INPUT",level=j,variables=len(x),train=fit.audit(x),check=test.audit(x),seconds=time.monotonic()-started)
        assert abs(test.audit(x)['gap']-cfg['gap'])<1.e-10
        x=fit.solve(x,st,test)
        assert abs(test.audit(x)['gap']-cfg['gap'])<1.e-10
        if cfg.get("frozen",False):assert np.all(x[:fit.sizes[1]]==0.)
        history.append((grid,x))
        dst=out/f"local-{j}.npz"
        np.savez_compressed(dst,**{f"level{k}":b for k,(g,b) in enumerate(history)})
        log("PATCH_END",level=j,train=fit.audit(x),check=test.audit(x),sha=hashlib.sha256(dst.read_bytes()).hexdigest(),
            seconds=time.monotonic()-started,memory=memory())
        del fit,test
if __name__=="__main__":main()
