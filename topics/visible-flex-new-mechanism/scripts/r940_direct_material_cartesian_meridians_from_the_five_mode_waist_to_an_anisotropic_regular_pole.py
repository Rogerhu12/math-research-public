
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
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),st["off"])).ravel()
        self.radial=1.-v[:,None]
        base=(np.arange(st["az"])+st["shift"])/st["az"]
        extra=np.r_[0.,np.asarray(st.get("witness",[.031,.082,.145,.197,.251,.345,.402]))]
        self.phi=phi=np.r_[extra,base,1.-extra[::-1]]*np.pi/2
        self.mark_count=len(extra)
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
class Sphere:
    def __init__(self,cfg,parent,sample,ident):
        # Half radial Gauss nodes on every interval, angular midpoint
        # rule. Include the two axes as diagnostics of zero weight.
        nr,az=sample
        z,wt=np.polynomial.legendre.leggauss(nr)
        st=dict(az=az,shift=.5,off=(1.+z)*.5,witness=[])
        J=Joint(cfg,st,parent['rows'],float(parent['K']))
        self.N=N=J.N;self.R=cfg["R"]
        wt=np.outer(np.diff(cfg["knots"]),.5*wt).ravel()
        self.xy=N.radial*np.outer(N.L*wt,np.r_[0.,np.ones(az),0.]*(8.*N.C*np.pi/2/az))
        for o,y in zip(J.ims,J.unpack(parent["x"])):
            if o.id in [ident,18]:
                X=o.map(y)
                if o.center:A=X
                if o.id==ident:Y=X
        self.g=g=gram(A);self.inv=inv(g)
        self.sq=np.sqrt(det(g));self.weight=self.xy*self.sq
        n=cross(A[2],A[1])/self.sq
        self.K=det(np.stack([dot(n,u) for u in A[3:]]))/det(g)
        self.ch=np.stack([mv(self.inv,np.stack([dot(j,q) for j in A[1:3]])) for q in A[3:]])
        # u = |Y|^2/2, in the unaltered central connection
        self.start=np.concatenate([np.stack([.5*dot(Y[0],Y[0]),dot(Y[0],Y[1]),dot(Y[0],Y[2])]),
                            gram(Y)+np.stack([dot(Y[0],q) for q in Y[3:]])])
        self.actual=N.residual(A,Y,ident==0,False,True)
        self.support=np.min(dot(cross(Y[2],Y[1]),Y[0])/np.sqrt(det(gram(Y))))
    def worst(self,v):
        i,j=np.unravel_index(np.argmax(v),v.shape)
        return [float(v[i,j]),float(self.N.v[i]),float(self.N.phi[j])]
    def terms(self,U,V,tube=False):
        d=2*U[0];w=U[1:3];H=U[3:]-np.einsum('jiab,iab->jab',self.ch,w)
        g=self.g;z=mv(self.inv,w);p=d-dot(w,z)
        if not np.iscomplexobj(U) and np.min(p)<=0.:raise ValueError('nonradial')
        B=g-H
        curvature=(d/p)**2*(self.K*p-det(B)/self.sq**2)
        alpha=np.sqrt(p/d**3)
        C=(self.inv+outer(z)/p)*(alpha*d)
        v=V[0];e=np.exp(2*v)
        load=np.concatenate([(alpha*(curvature+1.-e))[None],mv(C,V[1:3])])
        if not tube:return load,alpha,C
        radial=outer(w)/d
        M=g-radial
        gg=e*M+radial
        zz=mv(inv(gg),w);pp=d-dot(zz,w)
        de=2*e*V[1:3]
        connection=.5*(sym(de,mv(M,zz))-M*dot(zz,de))+(1.-e)*(H-radial)*dot(zz,w)/d
        b=(gg-H+connection)/np.sqrt(pp)
        *_,hi,lo=pencil(gg,self.R*b)
        support=np.sqrt(pp)
        return dict(peak=self.worst(abs(e-1.)),maximum=self.worst(e-1.),minimum=self.worst(1.-e),
            radius=self.worst(np.sqrt(d)),support=float(np.min(support)),
            angular=self.worst(abs(curvature)),focus=self.worst(np.maximum(hi,-lo)),
            winding=float(np.sum(self.weight*alpha*(curvature+1.))/(4*np.pi)-1.),
            developed=float(np.sum(self.weight*alpha*e)/(4*np.pi)-1.),
            volume=float(np.sum(self.weight*alpha*e*d**1.5)/3.))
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
        # Even reflection at waist. At the pole the quadratics are
        # the constant and cos(2 phi) modes, with a free constant.
        r=[];c=[];idx=0
        def add(*rows):
            nonlocal idx
            for u in rows:r.append(u);c.append(idx)
            idx+=1
        a=np.arange(n*m).reshape(n,m)
        for j in range(m):add(a[0,j],a[1,j])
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

class Angular:
    def __init__(self,S,m,mm):
        self.S=S;self.V=Space(S,m,S.N.cfg['knots']);self.U=Space(S,mm,S.N.cfg['knots'])
        self.w=S.weight
        # Unfolding into a larger angular space keeps the same radial support
        # and the same three polar degrees of freedom.
        j=np.r_[np.arange(self.V.size-3).reshape(-1,m)[:,:mm].ravel(),np.arange(self.V.size-3,self.V.size)]
        assert len(j)==self.U.size
        self.select=j
    def linear(self,X,V):
        f,a,C=self.S.terms(X,V)
        wt=self.w
        D={(0,0):wt*a*(-2.)*np.exp(2*V[0]),(1,1):C[0]*wt,(2,2):C[2]*wt,(1,2):C[1]*wt,(2,1):C[1]*wt}
        return lu_factor(self.V.assemble(D))
    def apply(self,x):
        S=self.S;s=self.V
        X=S.start+self.U.jets(x)
        v=np.zeros(s.size);V=s.jets(v,3)
        factor=self.linear(X,V)
        for i in range(14):
            F,a,C=S.terms(X,V)
            q=s.pair(self.w*F)
            step=lu_solve(factor,q)
            if max(abs(step))<3.e-14:break
            v-=step;V=s.jets(v,3)
            if np.max(abs(V[0]))>.2:raise ValueError("too large")
        else:raise ValueError("iteration")
        return X,v,V,S.terms(X,V,True)
    def update(self,x,mu,beta,ridge=1.):
        S=self.S;s=self.V
        X,v,V,report=self.apply(x)
        factor=self.linear(X,V)
        D={}
        for j in range(6):
            Y=X.astype(complex);Y[j]+=1.e-18j
            f=S.terms(Y,V)[0].imag*1.e18
            for i in range(3):
                if np.any(f[i]):D[i,j]=self.w*f[i]
        U=self.U
        A=-lu_solve(factor,s.assemble(D,3,6)[:,self.select])
        if ridge==1.:
            q=np.sin(np.arange(len(x))*.391)
            q*=1.e-6/np.max(abs(U.jets(q)))
            a=U.jets(q)
            f=(S.terms(X+a,V)[0]-S.terms(X-a,V)[0])/2
            vtest=-lu_solve(factor,s.pair(f*self.w))
            err=float(np.linalg.norm(vtest-A@q)/np.linalg.norm(vtest))
            log("ANGLE_GRAD",direction=err)
            assert err<.002
        # H^2-like damping applied to the actual scalar increment.
        # Use the material coordinate derivatives in the scaled frame.
        if not hasattr(self,"reg"):
            self.reg=U.assemble({(i,i):self.w*e for i,e in enumerate([.1,1.,1.,1.,2.,1.])},6,6)
        w=self.w*(1.+beta*(V[0]/max(1.e-7,np.max(abs(V[0]))))**4)
        J=s.assemble({(0,0):w},1,1)
        F=A.T@J
        H=F@A+mu**2*self.reg
        b=F@v
        solveM=cho_factor(.5*(H+H.T))
        Q=U.mark()
        d=-cho_solve(solveM,b)
        z=cho_solve(solveM,Q.T)
        d-=z@np.linalg.solve(Q@z,Q@d)
        vals=[]
        trial=None
        def cost(B,L):
            return float(np.sum(w*B[0]**2)+max(0.,L['focus'][0]-.995)**2*.000012
                     +.5*max(L['radius'][0]-S.N.cfg["outer"],0.)**2*(self.ident==0))
        best=cost(V,report)
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            try:
                _,_,Z,p=self.apply(x+alpha*d)
            except ValueError:continue
            now=cost(Z,p)
            vals.append([alpha,now,p["peak"][0],p["focus"][0]])
            if now<best:
                best=now;trial=x+alpha*d
                break
        log("ANGLE_MOVE",id=self.ident,mu=mu,beta=beta,previous=report,
            prices=vals,cost=best,height=float(np.max(abs(U.jets(d)[0]))),
            second=float(np.max(abs(U.jets(d)[3:]))),seconds=time.monotonic()-start)
        return trial
def main():
    global start
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    parent=np.load(source,allow_pickle=False)
    for ident in [18,0,9]:
        S=Sphere(cfg,parent,cfg["scalar"],ident)
        log("SPHERE_IN",id=ident,parent=S.actual,support=S.support)
        fit=Angular(S,cfg["potential"],cfg["modeU"])
        fit.ident=ident
        x=np.zeros(fit.U.size)
        X,v,V,first=fit.apply(x)
        log("ANGLE_START",id=ident,report=first,dim=[fit.V.size,fit.U.size],seconds=time.monotonic()-start)
        if ident==18:continue
        for j,(mu,beta) in enumerate(cfg["move"]):
            y=fit.update(x,mu,beta,1.+j)
            if y is not None:x=y
        X,v,V,report=fit.apply(x)
        log("ANGLE_COARSE",id=ident,report=report,marks=(fit.U.mark()@x).tolist(),seconds=time.monotonic()-start)
        bundle=dict(x=x,v=v)
        history=[]
        for k,(nr,nphi,m) in enumerate(cfg["testScalar"]):
            Q=Sphere(cfg,parent,(nr,nphi),ident)
            check=Angular(Q,m,cfg["modeU"])
            original=check.apply(np.zeros_like(x))[-1]
            X,v,V,r=check.apply(x)
            bundle[f"v{k}"]=v
            history.append([m,original,r])
            log("ANGLE_CHECK",id=ident,m=m,before=original,after=r,seconds=time.monotonic()-start)
        dest=out/f"angle-{ident}.npz"
        np.savez_compressed(dest,**bundle)
        log("ANGLE_END",id=ident,history=history,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),
            seconds=time.monotonic()-start)
if __name__=="__main__":main()
