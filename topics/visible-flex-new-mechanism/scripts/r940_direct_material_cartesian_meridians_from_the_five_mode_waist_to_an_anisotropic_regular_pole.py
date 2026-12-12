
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
    if not np.iscomplexobj(w) and np.min(C/rho)<.04:raise ValueError("waist turn")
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
        sites=np.asarray(st["sites"]);self.nseg=len(sites)-1
        self.v=v=(sites[:-1,None]+np.outer(np.diff(sites),st["off"])).ravel()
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
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.000004))
        return np.stack(r)
    def deriv(self,A,Y,initial,center=False):
        r=self.residual(A,Y,initial,center)
        d=np.zeros((len(r),*Y.shape))

        y=Y.astype(complex);a=A.astype(complex)
        for j in range(int(not initial),6):
            for k in range(3):
                y[j,k]+=1.e-21j
                d[:,j,k]=self.residual(A,y,initial,center).imag*1.e21
                y[j,k]=Y[j,k]
        return r,d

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
        if turn.min()<.022 or turn.max()>4.:raise ValueError("waist")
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
        lo=turn<.047;hi=turn>ruler
        r=np.r_[turn[lo]-.047,turn[hi]-ruler]
        G=np.zeros((len(r),N.nh))
        G[:,N.ns:N.ns+N.nw]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
        G[np.count_nonzero(lo):,0]=-ruler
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

def insert(B,old,knots,n):
    # Nested correction spaces only. Neither the input spline nor the
    # reference uses a new knot or a new boundary function.
    if B is None:return np.zeros((len(knots)-2,3,n))
    h=np.r_[[0.]*5,old,[1.]*5]
    z=BSpline(h,np.pad(B,((3,3),(0,0),(0,n-B.shape[-1]))),5)
    for v in knots[1:-1]:
        if v not in old:z=z.insert_knot(v)
    assert np.all(z.t==np.r_[[0.]*5,knots,[1.]*5])
    assert np.all(z.c[:3]==0.) and np.all(z.c[-3:]==0.)
    return z.c[3:-3].copy()

class Correction:
    def __init__(self,cfg,x,rows,K,st,knots,n):
        self.st=st;self.knots=knots
        self.n=n;self.p=p=len(knots)-2;self.block=b=3*n
        raw=Joint(cfg,dict(st,sites=st.get("sites",knots)),rows,K)
        self.N=N=raw.N
        self.maps={o.id:o.map(u) for o,u in zip(raw.ims,raw.unpack(x))}
        self.A=self.maps[18]
        t=np.r_[[0.]*5,knots,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.rad=[];self.wave=[]
        for i,j in N.pairs:
            scale=N.L**(-i)*(N.C*N.radial)**(-j)
            self.rad.append(B(N.v,i)[:,3:-3]*scale)
            arr=[]
            for axis in range(3):
                f=2*np.arange(n)+int(axis!=2)
                arr.append(np.cos(np.outer(f,N.phi)+(j-int(axis==1))*np.pi/2)*f[:,None]**j)
            self.wave.append(np.stack(arr))
        self.span=[]
        for s in range(len(st.get('sites',knots))-1):
            u=s*N.nv;rr=slice(u,u+N.nv)
            z=np.flatnonzero(np.any(self.rad[0][rr]!=0.,axis=0))
            assert len(z)<=6 and np.all(np.diff(z)==1)
            ix=np.arange(b*z[0],b*(z[-1]+1))
            self.span.append((rr,ix,[a[rr][:,z] for a in self.rad]))
    def shift(self,U):
        return np.stack([np.stack([W@U[:,i,:]@M[i] for i in range(3)]) for W,M in zip(self.rad,self.wave)])
    def value(self,idx,B,detail=False):
        F=self.maps[idx]+self.shift(B)
        v=self.N.residual(self.A,F,idx==0,False,detail)
        if detail:return v
        return np.sum(v*v)
    def step(self,idx,B,mu):
        from scipy.linalg import cholesky_banded,cho_solve_banded
        Y=self.maps[idx]+self.shift(B)
        f,g=self.N.deriv(self.A,Y,idx==0,False)
        m=6*self.block;size=B.size
        U=np.zeros((m,size),order="F");h=np.zeros(size)
        reg=[.0,1.,1.,.000004,.000008,.000004]
        W=[sp.block_diag([t@t.T for t in w]).toarray() for w in self.wave]
        for rr,ix,P in self.span:
            L=len(ix)
            D=np.zeros((L,L))
            for c,z,u in zip(reg,W,P):
                if c:D+=mu*c*np.kron(u.T@u,z)
            d=np.zeros(L)
            for j,r in enumerate(f):
                mask=np.ones_like(r[rr],bool) if j<3 else r[rr]>1.e-10
                if not mask.any():continue
                i,k=np.nonzero(mask)
                rows=range(1,3) if j<5 else ([1] if j==7 else ([0] if j==8 else range(1,6)))
                A=0.
                for l in rows:
                    v=g[j,l,:,rr][:,i,k].T
                    Y0=(self.wave[l][:,:,k].transpose(2,0,1)*v[:,:,None]).reshape(len(k),-1)
                    A=A+P[l][i,:,None]*Y0[:,None,:]
                A=A.reshape(len(k),L)
                D+=A.T@A
                d+=r[rr][mask]@A
            h[ix]+=d
            # Lower symmetric band in LAPACK storage.
            for j,t in enumerate(ix):
                U[:L-j,t]+=D[j:,j]
        U[0]+=1.e-17
        Z=cholesky_banded(U,overwrite_ab=True,lower=True,check_finite=False)
        def fit(u):
            return cho_solve_banded((Z,True),-u,check_finite=False).reshape(B.shape)
        d=fit(h)
        # D(F)^T D(F) has an exact quadratic defect along this step.
        # A second solve eliminates its component in the tangent image,
        # including the directional spectral price at the frozen frame.
        e,c,l,hi,lo=pencil(gram(self.A),gram(Y))
        x,y,z,*_=pencil(gram(self.A),gram(self.shift(d)))
        m=.5*(e+l);r=(hi-lo)*.5
        t=.5*(x+z);q=((m-e)*(t-x)+.5*c*y)/r
        def slope(v):
            return self.N.spec*.5*(1+v/np.sqrt(v*v+(.038*self.N.threshold)**2))
        defect=np.stack([x,y,z,(t+q)*slope(hi-1.-self.N.threshold),
                               (q-t)*slope(1.-lo-self.N.threshold)])
        w=np.zeros_like(d)
        for l in [1,2]:
            v=np.einsum('mcrs,mrs->crs',g[:5,l],defect)
            for j in range(3):
                w[:,j]+=self.rad[l].T@v[j]@self.wave[l][j].T
        a=fit(w.ravel())
        return float(np.sum(f*f)),h,d,a
    def solve(self,idx,B,st):
        N=self.N
        for i,(steps,mu,limit,spec) in enumerate(st["prices"]):
            N.threshold=limit;N.spec=spec
            N.guard=st["guard"];N.guard_w=st["weight"];N.smoothing=limit*.4
            for j in range(steps):
                try:val,g,d,a=self.step(idx,B,mu)
                except np.linalg.LinAlgError:
                    mu*=8.;continue
                if j==0:
                    u=g/np.linalg.norm(g)
                    err=[]
                    for e in [1.e-7,1.e-8,1.e-9,1.e-10,1.e-11,1.e-12]:
                        h=e*u.reshape(B.shape)
                        a=(self.value(idx,B+h)-self.value(idx,B-h))/(4*e)
                        err.append(float(abs(a-g@u)/max(abs(g@u),1.e-15)))
                    log("FIXED_GRAD",id=idx,errors=err)
                    assert min(err)<.001
                q=-g@d.ravel()
                alpha=1.
                for _ in range(15):
                    trial=B+alpha*d
                    try:v=self.value(idx,trial)
                    except ValueError:v=np.inf
                    try:va=self.value(idx,trial+alpha**2*a)
                    except ValueError:va=np.inf
                    curved=va<v
                    if curved:v=va;trial+=alpha**2*a
                    if v<val-.05*alpha*q:break
                    alpha*=.5
                else:
                    mu*=20.
                    if mu>.1:break
                    continue
                B=trial
                ratio=(val-v)/(alpha*q)
                if j%5==0 or j+1==steps:
                    log("FIXED_STEP",id=idx,index=j,alpha=alpha,curved=bool(curved),cost=v,ratio=ratio,mu=mu,elapsed=time.monotonic()-started,physical=self.value(idx,B,True))
                if alpha<.85 or ratio<.41:mu*=2.
                elif ratio>.79:mu=max(1.e-13,mu*.33)
        return B

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    a=cfg["sources"][0];p=Path(a["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==a["sha"]
    saved=np.load(p,allow_pickle=False);x=saved["input"];rows=saved["rows"];K=saved["K"].item()
    old=saved["knots"].tolist()
    B={0:saved["first"],9:saved["inner"]}
    allknots=sorted(old+sum([st["add"] for st in cfg["fit"]],[]))
    for j,st in enumerate(cfg["fit"]):
        knots=sorted(old+st["add"]);n=st["waves"]
        test=Correction(cfg,x,rows,K,dict(cfg["check"],sites=allknots),knots,n)
        solver=Correction(cfg,x,rows,K,st,knots,n)
        for i in B:
            B[i]=insert(B[i],old,knots,n)
            log("FIXED_IN",stage=j,id=i,n=B[i].size,physical=test.value(i,B[i],True))
            B[i]=solver.solve(i,B[i],st)
        file=out/f"fixed-{j}.npz"
        np.savez_compressed(file,knots=knots,input=x,rows=rows,K=K,first=B[0],inner=B[9])
        log("FIXED_END",stage=j,parameters=B[0].size,check=[test.value(i,B[i],True) for i in B],
            work=[solver.value(i,B[i],True) for i in B],sha=hashlib.sha256(file.read_bytes()).hexdigest(),
            seconds=time.monotonic()-started)
        old=knots
if __name__=="__main__":main()
