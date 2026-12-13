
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
def odd_map(knots,waves):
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
                neg=1
                if axis==1:a=0;k=m-k;neg=-1
                if axis==2:
                    if 2*k==m:continue
                    if 2*k>m:k=m-k;neg=-1
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+1)*(m+3)+j+1);w.append(neg*v[1]*f[1])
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
    def derivative(self,Y):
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
        return v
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
            hit=sign*J>.865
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


def score(M,Y,target,goal,aux=False):
    d=M.price(1,Y)
    u,v=whiten(Y,M.mult)
    e=err(u,v)-target
    q=normop(e)
    rms=float(np.sqrt(np.mean(q**2)))
    peak=float(q.max())
    h=np.maximum(0.,d['focus'][0]-.99735)
    if aux:
        a,b=np.unravel_index(np.argmax(q),q.shape)
        log("GAUGE",rms=rms,peak=peak,err=float(np.sqrt(np.mean(e**2))),
            arg=[float(M.N.v[a]),float(M.N.phi[b])],focus=d['focus'],floor=d['height'][0],support=d['cylinder'][0],
            gap=d['gap'],seconds=time.monotonic()-started,memory=memory())
    if d["height"][0]>-.002 or d["cylinder"][0]>-.012:return np.inf
    return .86*rms+.14*peak+goal*h+goal*6.*max(0.,h-.0017)

def dense_sites(M,Y,target,cfg):
    N=M.N
    q=normop(err(*whiten(Y,M.mult))-target)
    X,U,V,A,B,C=Y
    a,b,c=dot(U,U),dot(U,V),dot(V,V)
    n=cross(V,U)/np.sqrt(a*c-b*b)
    _,_,_,hi,lo=pencil((a,b,c),[-cfg['R']*dot(n,T) for T in (A,B,C)])
    foc=np.maximum(hi,-lo)
    g=M.design
    vv=N.v
    knots=np.asarray(g['knots'])
    def closest(z):
        k=np.clip(np.searchsorted(vv,z),1,len(vv)-1)
        return k-(np.abs(vv[k-1]-z)<np.abs(vv[k]-z)).astype(int)
    def top(a,n):
        return np.argpartition(a.ravel(),-n)[-n:]
    w=M.shape[1]
    ri=closest(np.r_[knots[:-1],.5*(knots[1:]+knots[:-1])])
    sj=np.rint(np.linspace(0,w-1,2*g['angular']+1)).astype(int)
    lattice=(ri[:,None]*w+sj[None,:]).ravel()
    pick=np.unique(np.r_[lattice,top(foc,cfg["nf"]),top(q,cfg["nq"]),M.rand])
    assert pick[0]==0 and pick[1]<w-1
    pick=np.r_[0,w-1,pick[(pick!=0)&(pick!=w-1)]]
    if len(pick)%2:pick=np.r_[pick,pick[-1]]
    return np.divmod(pick.reshape(-1,2),w)

def mixed(P,Q):
    U,V=P;A,B=Q
    return np.stack([dot(U,A),(dot(U,B)+dot(V,A))/np.sqrt(2.),dot(V,B)])


def extend(C,D,X,V,mu,preset=None):
    C.mult=D.mult=create(C.N,X)
    mark=D.mark.toarray().ravel()
    def prepare(T):
        A=T.derivative(X)
        B=sum(Q.T@Q for Q in A)+mu*T.reg+sp.eye(T.n,format="csr")*1.e-14
        if T==D:B=B+.4*D.Hmark
        F=factor(B)
        if T==D:
            d=F(mark);d=d/(mark@d)
        def solve(rhs):
            z=F(-sum(L.T@y.ravel() for L,y in zip(A,rhs)))
            return z if T==C else z-(mark@z)*d
        return solve
    act=[prepare(C),prepare(D)]
    fields=[None,whiten(V,C.mult)]
    cols=[]
    for k in range(2,6):
        rhs=sum(mixed(fields[j],fields[k-j]) for j in range(1,k))
        u=act[k%2](rhs) if k>2 or preset is None else preset
        fields.append(whiten([C,D][k%2].apply(u),C.mult))
        cols.append(u)
    return cols

def simultaneous(C,D,X0,even,odd,center,cfg,report):
    # Unknowns are x, v, w. The actual movie is X+t V+t^2 W/sigma.
    mult=C.mult
    sig=cfg['sigma']
    mark=D.mark.toarray().ravel()
    x=np.zeros(C.n)
    B=D.derivative(X0)
    F=factor(sum(Q.T@Q for Q in B)+cfg['mu']*D.reg+.4*D.Hmark+sp.eye(D.n,format='csr')*1.e-14)
    v=F(mark);v/=v@mark
    del F,B
    V=D.apply(v)
    w=extend(C,D,X0,V,cfg['high'])[0]*sig
    X=X0;W=C.apply(w)
    both=np.r_[x,mark,x]
    sizes=[C.n,C.n+D.n]
    def lift(z):
        a,b,c=np.split(z,sizes)
        return C.apply(a),D.apply(b),C.apply(c)
    def strains(X,V,W):
        a,b,c=[whiten(U,mult) for U in (X,V,W)]
        return [2.*mixed(a,b),2.*mixed(a,c)+sig*mixed(b,b),2.*sig*mixed(b,c),sig*mixed(c,c)]
    def curv(P,Y,Z):
        high=0.
        for t in [0.,1.]:
            F=P+sig*t*(Y+t*Z)
            r=even.price(1,F)
            s=2.*r['radius'][0]
            high=max(high,r['focus'][0],1.+(s-3.146)/.035)
            if r['height'][0]>-.008 or r['cylinder'][0]>-.015:high=99.
        return high
    oldmax=curv(center,odd.apply(v),even.apply(w))
    for it,(cx,cv,power,width) in enumerate(cfg["stages"]):
        if it in cfg["scan"]:report(it,x,v,w/sig)
        C.mult=D.mult=mult
        e=strains(X,V,W)
        m=width/sig
        powers=[1.,m,.89*m*m,.6*m**3]
        cost=np.sqrt(sum((s*normop(z))**2 for s,z in zip(powers,e)))
        scale=np.clip((cost.ravel()/np.sqrt(np.mean(cost**2)))**power,.5,15.)
        R=sp.block_diag([cx*C.reg,cv*D.reg+.48*D.Hmark,cv*C.reg],format="csr")
        H=R+sp.eye(both.size,format="csr")*1.e-14
        b=-cfg['rho']*cv*np.r_[np.zeros(C.n),D.reg@v,C.reg@w]
        zeroC=sp.csr_matrix((cost.size,C.n))
        zeroD=sp.csr_matrix((cost.size,D.n))
        def terms(i):
            if i==0:return C.derivative(V),D.derivative(X),[zeroC]*3
            if i==1:return C.derivative(W),[sig*Q for Q in D.derivative(V)],C.derivative(X)
            if i==2:return [zeroC]*3,[sig*Q for Q in D.derivative(W)],[sig*Q for Q in C.derivative(V)]
            return [zeroC]*3,[zeroD]*3,[sig*Q for Q in C.derivative(W)]
        def build(i):
            r=scale*powers[i]
            for P in zip(*terms(i)):
                yield sp.hstack(P,format='csr').multiply(r[:,None]).tocsr()
        for i in range(4):
            for M,L in zip(build(i),e[i]):
                b-=M.T@(scale*powers[i]*L.ravel())
                H=H+(M.T@M)
        def guard(t):
            real=X+sig*t*(V+t*W)
            _,_,_,A,k,r=C.normal(1,real)
            del _
            _,_,_,B,l,_=D.normal(1,real)
            del _
            assert np.array_equal(k,l)
            return sp.hstack([A,(t*sig)*B,(t*t*sig)*A],format="csr"),k-r*cfg["limitR"]
        L,G=zip(*(guard(t) for t in [0.,1.,-1.]))
        Z=cfg["guard"]*sp.vstack(L,format="csr")
        kb=cfg["guard"]*np.concatenate(G)
        del L,G
        H=H+Z.T@Z
        log("QUADRATIC",step=it,peak=cost.max(),coef=[float(normop(z).max()) for z in e],
            focal=oldmax,n=H.shape[0],nnz=H.nnz,memory=memory())
        S=factor(H)
        del H
        y=S(both);y/=both@y
        def solve(rhs):
            z=S(rhs)
            return z-y*(both@z)
        d=solve(b-Z.T@np.maximum(kb,0.))
        for _ in range(20):d=solve(b-Z.T@np.maximum(kb,-Z@d))
        dx,dv,dw=lift(d)
        rhs=np.zeros_like(b)
        for i,h in enumerate(strains(dx,dv,dw)):
            for M,L in zip(build(i),h):rhs-=M.T@(scale*powers[i]*L.ravel())
        d2=solve(rhs)
        t2,u2,v2=lift(d2)
        def merit(r,G):
            return sum(float(np.linalg.norm(a.reshape(3,-1)*scale)**2)*p**2 for a,p in zip(r,powers))+np.linalg.norm(np.maximum(G,0.))**2
        m0=merit(e,kb)
        mt=m0;best=None
        for t in [1.,.55,.27,.125,.069,.034,.016,.006,.002,.0007]:
            for l in [1.,0.]:
                z=t*d+l*t*t*d2
                XX=X+t*dx+l*t*t*t2
                VV=V+t*dv+l*t*t*u2
                WW=W+t*dw+l*t*t*v2
                mc=merit(strains(XX,VV,WW),kb+Z@z)+.04*z@(R@z)
                if mc<mt:
                    a,g,c=np.split(z,sizes)
                    X1=center+even.apply(x+a)
                    V1=odd.apply(v+g)
                    W1=even.apply(w+c)
                    trial=curv(X1,V1,W1)
                    speed=np.sqrt(normop(mixed(whiten(V1,even.mult),whiten(V1,even.mult)))).max()
                    if speed>4.7 or trial>max(.9975,oldmax+.00016):continue
                    mt=mc;best=t,l,z,XX,VV,WW,trial
            if mt<.84*m0:break
        if best is None:
            log("STALL",step=it,merit=m0,memory=memory())
        else:
            t,l,z,X,V,W,oldmax=best
            a,g,c=np.split(z,sizes)
            x+=a;v+=g;w+=c
            log("FIT",step=it,merit=m0,new=mt,delta=t,curve=l,focal=oldmax,mark=mark@v,seconds=time.monotonic()-started,memory=memory())
        del S,Z,R,dx,dv,dw,d2,t2,u2,v2
    report(len(cfg['stages']),x,v,w/sig)

def series(check,raw,cfg,seq):
    vectors=[whiten(P,check.mult) for P in raw]
    d=len(raw)-1
    def pairs(k,a,b):
        return range(max(0,k-b),min(k,a)+1)
    length=2*float(np.sqrt(dot(raw[0][0],raw[0][0])).max())
    E=[];A=[]
    for k in range(2*d+1):
        f=sum(mixed(vectors[j],vectors[k-j]) for j in pairs(k,d,d))
        if k==0:f[0]-=1.;f[2]-=1.
        E.append(normop(f))
        A.append(sum(cross(vectors[j][1],vectors[k-j][0]) for j in pairs(k,d,d)))
    q,r,s=check.mult
    H=[]
    for k in range(3*d+1):
        a,b,c=[sum(dot(A[j],raw[k-j][i]) for j in pairs(k,2*d,d)) for i in (3,4,5)]
        H.append(cfg["R"]*normop([a*q*q,np.sqrt(2.)*q*(a*r+b*s),a*r*r+2*b*r*s+c*s*s]))
    def bound(z,L):
        t=L[-1]
        for c in reversed(L[:-1]):t=c+z*t
        return float(t.max())
    def valid(z):
        price=bound(z,E)
        return price<=1.e-6 and bound(z,H)<(1.-price)**2
    low=0.;high=.25
    for _ in range(36):
        m=.5*(low+high)
        if valid(m):low=m
        else:high=m
    q0=raw[0][0,0,0,0]-raw[0][0,1,0,-1]
    sample=[]
    for clock in [.5*low,low,.001,.005,.01,.02,.04,.08]:
        for z in [-clock,clock]:
            T=raw[-1]
            for X in reversed(raw[:-1]):T=X+T*z
            try:b=check.price(1,T)
            except ValueError:continue
            sample.append(dict(t=z,peak=b['peak'][0],focus=b['focus'][0],gap=b['gap']))
    X=raw[-1]
    for T in reversed(raw[:-1]):X=T-low*X
    D=2*float(np.sqrt(dot(X[0],X[0])).max())
    log("JET_FIT",seq=seq,order=d,limits=low,ratio=low/D,D=D,centerD=length,
        flip=2.*low/D,initial=q0,mark=float(raw[1][0,0,0,0]-raw[1][0,1,0,-1]),
        gram=bound(low,E),focal=bound(low,H),first=float(E[1].max()),second=float(E[2].max()),third=float(E[3].max()),
        speed=float(np.sqrt(normop(mixed(vectors[1],vectors[1])).max())),sites=int(np.prod(check.shape)),
        seconds=time.monotonic()-started,memory=memory())
    return dict(sample=sample,hi=low,metric=[float(p.max()) for p in E],focal=[float(p.max()) for p in H])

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
        log("PATCH_INPUT",level=j,variables=test.count,check=test.audit(np.zeros(test.count)),seconds=time.monotonic()-started)
        test.N.tail=test.N.basis=test.N.seam=None

        even=Dual(test,grid,False,True)
        odd=Dual(test,grid,False,False)
        par=odd_map(grid["knots"],grid["angular"])
        odd.maps=[[(u,v,par[k]) for k,(u,v,m) in enumerate(row)] for row in odd.maps]
        odd.np=1;odd.pol=odd.pol[:,:,:,2:].copy()
        odd.n=par[0].shape[1]+1
        center=even.X
        del test
        for check in [even,odd]:
            check.initial=[]
            check.design=grid
            check.whole=whole_penalty(check,cfg['whole'])
        rng=np.random.default_rng(9241787)
        odd.rand=rng.choice(np.prod(odd.shape),cfg["nr"],replace=False)
        e=err(*whiten(center,even.mult))
        I,J=dense_sites(odd,center,e,cfg)
        D,T=sampled(odd,[center],I,J)
        C,_=sampled(even,[],I,J)
        record=[]
        def report(it,x,v,w):
            X=center+even.apply(x)
            V=odd.apply(v)
            odd.X=X;odd.mult=create(odd.N,X)
            c=odd.price(1,X)
            g=2.*mixed(whiten(X,odd.mult),whiten(V,odd.mult))
            p=normop(g)
            a,b=np.unravel_index(np.argmax(p),p.shape)
            name="step-%d-%d"%(j,it)
            log('SHAPE',label=name,level=j,it=it,rms=float(np.sqrt(np.mean(p**2))),peak=float(p.max()),focus=c["focus"],
                height=c["height"],support=c["cylinder"],arg=[float(odd.N.v[a]),float(odd.N.phi[b])],
                speed=float(np.sqrt(dot(V[0],V[0])).max()),move=float(np.sqrt(dot(X[0]-center[0],X[0]-center[0])).max()),
                mark=float(V[0,0,0,0]-V[0,1,0,-1]),seconds=time.monotonic()-started,memory=memory())
            fields=[X,V,even.apply(w)]
            coeff=[x,v,w]
            for m,a in enumerate(extend(C,D,T[0]+C.apply(x),D.apply(v),cfg["high"],w)):
                if m==0:continue
                fields.append([even,odd][m%2].apply(a))
                coeff.append(a)
            f=out/(name+".npz")
            np.savez_compressed(f,**{"term%d"%i:w for i,w in enumerate(coeff)})
            for deg in [2,5]:
                record.append(series(odd,fields[:deg+1],cfg,name))
            log("DYNAMIC",seq=name,sha=hashlib.sha256(f.read_bytes()).hexdigest())
        simultaneous(C,D,T[0],even,odd,center,cfg,report)
        f=out/("velocity-%d.json"%j)
        f.write_text(json.dumps(record,sort_keys=True))
        log("DYNAMIC_END",level=j,sha=hashlib.sha256(f.read_bytes()).hexdigest())
        del C,D,T,even,odd,check
if __name__=="__main__":main()
