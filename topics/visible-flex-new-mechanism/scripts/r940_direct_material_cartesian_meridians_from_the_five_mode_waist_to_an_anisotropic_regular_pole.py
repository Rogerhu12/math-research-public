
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

base_quad=np.polynomial.legendre.leggauss(66)
def oval_points(cfg,t,p):
    q,w=base_quad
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
        self.ns=self.nk+1
        self.nh=self.ns+10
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
        self.turn=np.cos(np.outer(2*np.arange(1,9),np.linspace(0.,np.pi/2,401)))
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
        S=z[:self.ns];w=z[self.ns:self.ns+8];H,b=z[self.ns+8:self.nh]
        c=dict(self.cfg,arclength_modes=w)
        O,W=waist_angles(c,0.,self.phi,np.zeros(8,dtype=z.dtype))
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
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.084-vert)])
        if initial:r.append(20.*pos(rad-self.cfg["outer"],.00011))
        return np.stack(r)
    def deriv(self,A,Y,initial,center=False):
        r=self.residual(A,Y,initial,center)
        d=np.zeros((len(r),*Y.shape))
        h=np.zeros((len(r),*Y.shape))
        y=Y.astype(complex);a=A.astype(complex)
        for j in range(int(not initial),6):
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
        self.h=np.r_[np.arange(N.ns),N.ns+np.array([1,3,5,7,8])] if self.center else np.arange(N.nh)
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
        D=row[11:].reshape(3,-1)
        assert row[10]==0. and not D[:,N.p*M:].any()
        X,Y,Z=D[:,:N.p*M].reshape(3,N.p,M)
        if self.center:
            assert np.max(abs(X-Y*(-1.)**np.arange(M)))<1.e-11 and np.max(abs(Z[:,1::2]))<1.e-11
            assert np.max(abs(row[0:8:2]))<1.e-11
            U=np.column_stack([X,Z[:,::2]])
        else:U=np.column_stack([X,Y,Z])
        self.init=np.r_[N.cfg['start_K'],np.zeros(N.nk-1),.5*np.log(K),row[:9],row[9]-.5*np.log(K)]
        if self.center:self.init[-1]=0.
        return np.r_[self.init[self.h],U.ravel()]
    def header(self,x):
        z=self.init.copy()
        z[self.h]=x[:self.nh]
        return z
    def map(self,x,der=False):
        N=self.N;z=self.header(x)
        if abs(z[-1])>4. or abs(z[N.ns-1])>3.:raise ValueError("pole")
        w=z[N.ns:N.ns+8]
        turn=1.+w@N.turn
        if turn.min()<.047 or turn.max()>4.:raise ValueError("waist")
        J,T,gap=N.seamjet(z)
        dJ=[];dT=[];dg=[]
        if der:
            for j in self.h:
                v=z.astype(complex);v[j]+=1.e-22j
                a,b,c=N.seamjet(v)
                dJ.append(a.imag*1.e22);dT.append(b.imag*1.e22);dg.append(c.imag*1.e22)
            dJ=np.stack(dJ);dT=np.stack(dT)
        body=x[self.nh:].reshape(N.p,-1)
        Y=[];Z=[]
        for j,(_,order) in enumerate(N.pairs):
            a=np.einsum("sr,scp->crp",N.seam[j],J[:,order])
            a+=np.einsum("i,icrp->crp",T,N.tail[j])
            for axis in range(3):a[axis]+=N.basis[j]@body@self.waves[j,axis]
            Y.append(a)
            if der:
                b=np.einsum("sr,hscp->crph",N.seam[j],dJ[:,:,order])
                b+=np.einsum("hi,icrp->crph",dT,N.tail[j])
                Z.append(b)
        self.aux=dict(gap=float(gap),waist=float(gap),mark=[0.,0.],turn=[float(turn.min()),float(turn.max())],w=w.tolist())
        lo=turn<.089;hi=turn>3.42
        r=np.r_[turn[lo]-.089,turn[hi]-3.42]
        G=np.zeros((len(r),N.nh))
        G[:,N.ns:N.ns+8]=np.column_stack([N.turn[:,lo],N.turn[:,hi]]).T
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
                    gradbody=np.outer(N.basis[0][iv],u@r0).ravel()
            if gap<N.cfg["gap"]:
                wg=N.cfg.get("point_pressure",85.)
                r=np.r_[r,wg*(gap-N.cfg["gap"])]
                if der:self.extra=wg*np.r_[np.array(dg),gradbody]
        self.r=r
        self.Y=np.stack(Y)
        if der:self.Z=np.stack(Z)
        return self.Y

    def damping(self,mu):
        H=np.zeros((self.dim,self.dim))
        H[:self.nh,:self.nh]=np.diag(mu*(.006+np.sum(self.Z[1:3]**2,axis=(0,1,2,3))))
        for j,a in enumerate((0.,1.,1.,.000018,.000036,.000018)):
            if a:
                w=self.waves[j]
                H[self.nh:,self.nh:]+=mu*a*np.kron(self.N.basis[j].T@self.N.basis[j],np.einsum("kip,kjp->ij",w,w))
        H[:self.nh,:self.nh]+=self.dg.T@self.dg
        H.flat[::self.dim+1]+=1.e-14
        b=np.zeros(self.dim);b[:self.nh]=self.dg.T@self.r[:len(self.dg)]
        if self.extra is not None:
            e=self.extra
            H+=np.outer(e,e)
            b+=e*self.r[-1]
        return H,b
    def jac(self,s,k,h,t,u,jets,i0,i1):
        rr,ids,P=self.blocks[s]
        B=np.zeros((len(u),P[0].shape[1],self.nm))
        for j in range(i0,i1):
            w=self.waves[j]
            x=h[k,j,:,rr][:,t,u]
            a=np.einsum("cn,cmn->nm",x,w[:,:,u])
            B+=P[j][t,:,None]*a[:,None,:]
        return np.column_stack([jets[k,rr][t,u],B.reshape(len(u),-1)])

def addlocal(c,o,der,H,b,mu):
    # Variable order for each joint solve is central position and
    # moving position with just the shared scalars removed from the latter.
    N=c.N;ns=N.ns
    v,d,h=der
    core=o.center
    if not core:
        U,w=o.damping(mu)
        B=np.zeros((c.dim,o.dim))
        j0=np.einsum("ijkrp,jkrpa->irpa",h[:5],c.Z)
    j1=np.einsum("ijkrp,jkrpa->irpa",d,o.Z)
    for s,(rr,ind,_) in enumerate(o.blocks):
        ic=c.blocks[s][1]
        cols=len(ind)+(0 if core else len(ic))
        D=np.zeros((cols,cols));e=np.zeros(cols)
        for j,x in enumerate(v):
            metric=not core and j<5
            mask=np.ones_like(x[rr],dtype=bool) if metric and j<3 else x[rr]>1.e-9
            if not mask.any():continue
            t,u=np.nonzero(mask)
            J=o.jac(s,j,d,t,u,j1,int(metric or not o.end),3 if metric else 6)
            if metric:
                Q=c.jac(s,j,h,t,u,j0,1,3)
                J=np.column_stack([J,Q])
            D[:J.shape[1],:J.shape[1]]+=J.T@J
            e[:J.shape[1]]+=J.T@x[rr][mask]
        l=len(ind)
        if core:H[np.ix_(ind,ind)]+=D;b[ind]+=e
        else:
            U[np.ix_(ind,ind)]+=D[:l,:l];w[ind]+=e[:l]
            H[np.ix_(ic,ic)]+=D[l:,l:];b[ic]+=e[l:]
            B[np.ix_(ic,ind)]+=D[l:,:l]
    if core:return
    H[:ns,:ns]+=U[:ns,:ns]
    H[:,:ns]+=B[:,:ns]
    H[:ns,:]+=B[:,:ns].T
    b[:ns]+=w[:ns]
    B[:ns,ns:]+=U[:ns,ns:]
    return U[ns:,ns:],w[ns:],B[:,ns:]


class Clock:
    def __init__(self,cfg,st,rows,K):
        self.cfg=cfg
        N=self.N=Nodes(cfg,st,cfg["modes"])
        c=self.center=Image(N,18)
        o=self.pose=Image(N,0)
        ns=N.ns
        p=self.base=c.pack(rows[18],K)
        n=self.n=cfg["half"]
        self.h=H=c.dim
        self.d=D=o.dim-ns
        self.T=T=st["counts"]
        assert n*T>1 and len(rows)==37
        data=np.stack([o.pack(row,K)[ns:] for row in rows])
        # The central umbilic log anisotropy is identically zero.
        data[18,9]=0.
        # Use the actual products of the known reflections at the center.
        # Fit the base spline only on the first half and its quarter-turn mate.
        mate=data[:18][::-1].copy()
        mate[:,:8]*=(-1.)**np.arange(1,9)
        mate[:,9]*=-1.
        A=mate[:,10:].reshape(18,N.p,3,N.M+1)
        A[:,:,0:2]=A[:,:,1::-1].copy()*(-1.)**np.arange(N.M+1)
        A[:,:,2]*=(-1.)**np.arange(N.M+1)
        data[19:]=mate
        sample=CubicSpline(np.arange(37),data,axis=0)
        self.path=sample(np.linspace(0.,18.,n*T+1))
        # E expands the symmetric disk to the ordinary Cartesian layout.
        # Row k of E is either zero or one signed coordinate of the center.
        self.take=take=np.full(D,-1,dtype=int)
        self.sign=sign=np.ones(D)
        take[[1,3,5,7,8]]=ns+np.arange(5)
        m=N.M+1
        target=take[10:].reshape(N.p,3,m)
        flip=sign[10:].reshape(N.p,3,m)
        offsets=c.nh+np.arange(N.p)*c.nm
        target[:,0]=target[:,1]=offsets[:,None]+np.arange(m)
        flip[:,1]=(-1.)**np.arange(m)
        target[:,2,::2]=offsets[:,None]+m+np.arange((m+1)//2)
        sign[take<0]=0.
        take[take<0]=0
        self.shifts=[]
        for axis in range(3):
            left=np.arange(D,dtype=int)[10:].reshape(N.p,3,m)[:,axis].ravel()
            if not axis:left=np.r_[[1,3,5,7,8],left]
            left=left[sign[left]!=0]
            self.shifts.append((left,take[left],sign[left]))
        assert np.max(abs(self.path[-1]-sign*p[take]))<1.e-10
        self.path[-1]=sign*p[take]
        self.x=np.r_[p,self.path[:-1:T].ravel()]
    def unpack(self,x):
        h=self.h;ns=self.N.ns
        yield 0.,self.center,x[:h]
        v=x[h:].reshape(self.n,-1)-self.path[:-1:self.T]
        v=np.vstack([v,self.sign*(x[self.take]-self.base[self.take])])
        for j,r in enumerate(self.path[:-1]):
            i,k=divmod(j,self.T);a=k/self.T
            self.pose.end=(j==0)
            yield i+a,self.pose,np.r_[x[:ns],r+v[i]*(1.-a)+v[i+1]*a]
    def audit(self,x,summary=False):
        result=[]
        for u,o,v in self.unpack(x):
            Y=o.map(v)
            if o.center:A=Y
            z=self.N.residual(A,Y,o.end,o.center,True)
            result.append(dict(id=self.n if o.center else u,**o.aux,**z))
        if not summary:return result
        def peak(k):
            z=max(result,key=lambda r:r[k][0])
            return z[k]+[z["id"]/(2*self.n)]
        return dict(peak=peak("peak"),focus=peak("focus"),cyl=peak("cylinder"),vert=peak("height"),
                rad=result[1]["radius"],gap=result[1]["gap"],mark=result[1]["mark"],waist=result[1]["waist"],area=min(z["area"] for z in result),
                minturn=min(z["turn"][0] for z in result),maxt=max(z["turn"][1] for z in result),times=2*(len(result)-1)+1)
    def cost(self,x):
        v=0.
        for u,o,b in self.unpack(x):
            Y=o.map(b)
            if o.center:A=Y
            v+=np.sum(self.N.residual(A,Y,o.end,o.center)**2)+o.r@o.r
        return v
    def linear(self,x,mu):
        from scipy.linalg import solve_triangular
        d=self.d;h=self.h;n=self.n
        diag=[np.zeros((d,d)) for j in range(n)]
        off=[np.zeros((d,d)) for j in range(n-1)]
        cross=[np.zeros((h,d)) for j in range(n)]
        rhs=[np.zeros(d) for j in range(n)]
        cost=0.;c=self.center
        for u,o,a in self.unpack(x):
            Y=o.map(a,True)
            if o.center:
                A=Y;H,b=o.damping(mu)
            der=self.N.deriv(A,Y,o.end,o.center)
            cost+=np.sum(der[0]**2)+o.r@o.r
            node=addlocal(c,o,der,H,b,mu)
            del der
            if node is None:continue
            del o.Z
            U,w,B=node
            i=int(u);s=u-i;t=1.-s
            diag[i]+=t*t*U
            cross[i]+=t*B
            rhs[i]+=t*w
            if s and i+1<n:
                off[i]+=s*t*U
                cross[i+1]+=s*B
                diag[i+1]+=s*s*U
                rhs[i+1]+=s*w
            if s and i+1==n:
                # Pull back the second endpoint through E.
                for r,k,sg in self.shifts:
                    a=sg*s
                    H[:,k]+=B[:,r]*a[None,:]
                    H[k,:]+=B[:,r].T*a[:,None]
                    b[k]+=a*w[r]
                    cross[i][k,:]+=(s*t*sg)[:,None]*U[r,:]
                    for l,j,p in self.shifts:
                        H[np.ix_(k,j)]+=a[:,None]*U[np.ix_(r,l)]*(s*p)[None,:]
        gradient=np.concatenate([b]+rhs)
        # Eliminate one interval at a time keeping the full shared disk.
        for i in range(n):
            D=cho_factor(diag[i],lower=True,overwrite_a=True,check_finite=False)[0]
            diag[i]=D
            def solve(m):return solve_triangular(D,m,lower=True,check_finite=False)
            P=cross[i]=solve(cross[i].T)
            y=rhs[i]=solve(rhs[i])
            H-=P.T@P;b-=P.T@y
            if i+1<n:
                Q=off[i]=solve(off[i])
                diag[i+1]-=Q.T@Q
                cross[i+1]-=P.T@Q
                rhs[i+1]-=Q.T@y
        u=-cho_solve(cho_factor(H,lower=True,check_finite=False),b,check_finite=False)
        v=[None]*n
        for i in range(n-1,-1,-1):
            z=-rhs[i]-cross[i]@u
            if i+1<n:z-=off[i]@v[i+1]
            v[i]=solve_triangular(diag[i],z,lower=True,trans="T",check_finite=False)
        return cost,gradient,np.concatenate([u]+v)
    def solve(self,x,stage):
        start=time.monotonic()
        for order,(steps,mu,t,spec,guard,gw,sm) in enumerate(stage['prices']):
            self.N.threshold=t;self.N.spec=spec;self.N.guard=guard;self.N.guard_w=gw;self.N.smoothing=sm
            for j in range(steps):
                try:v,g,dx=self.linear(x,mu)
                except np.linalg.LinAlgError:
                    mu*=12.
                    if mu>.2:raise
                    continue
                if j==0:
                    b=g/np.linalg.norm(g);errors=[]
                    for u in [1.e-6,1.e-7,1.e-8,1.e-9,1.e-10,1.e-11]:
                        f=(self.cost(x+u*b)-self.cost(x-u*b))/(4*u)
                        errors.append(float(abs(f-g@b)/max(1.e-14,abs(g@b))))
                    log("CLOCK_DERIV",errors=errors)
                    if min(errors)>.0005:raise ValueError("gradient")
                alpha=1.
                for q in range(13):
                    try:w=self.cost(x+alpha*dx)
                    except ValueError:w=np.inf
                    if w<v:break
                    alpha*=.5
                else:
                    mu*=6.
                    if mu>.1:break
                    continue
                x=x+alpha*dx
                ratio=(v-w)/(-alpha*g@dx)
                if j%5==0 or j==steps-1:
                    a=self.audit(x)
                    log("CLOCK_STEP",stage=order,index=j,alpha=alpha,cost=w,mu=mu,ratio=ratio,elapsed=time.monotonic()-start,
                        peak=[p["peak"][0] for p in a],focus=max(p["focus"][0] for p in a),radius=a[1]["radius"][0],gap=a[1]["gap"])
                if alpha<.9 or ratio<.4:mu=min(.05,mu*1.84)
                elif ratio>.81:mu=max(2.e-12,mu*.52)
                else:mu=max(2.e-12,mu*.92)
        return x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];source=Path(item["input"])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==item["sha"]
    prev=np.load(source,allow_pickle=False)
    K=float(prev["K"]);rows=prev["rows"]
    assert len(rows)==37
    test=Clock(cfg,cfg["check"],rows,K)
    x=prev["x"].copy()
    old=int(cfg["old_half"]);new=cfg["half"]
    if old!=new:
        factor,rem=divmod(new,old)
        assert factor>0 and rem==0
        obs=Clock(dict(cfg,half=old),dict(cfg["check"],counts=factor),rows,K)
        u=[v for t,o,v in obs.unpack(x)]
        base=x.copy()
        x=np.concatenate([u[0]]+[r[obs.N.ns:] for r in u[1:]])
        assert len(x)==len(test.x)
        obs=Clock(dict(cfg,half=old),dict(cfg["check"],counts=factor*7),rows,K)
        fine=Clock(cfg,dict(cfg["check"],counts=7),rows,K)
        err=max(float(np.max(abs(a-b))) for (_,_,a),(_,_,b) in zip(obs.unpack(base),fine.unpack(x),strict=True))
        log("CLOCK_LIFT",old=old,new=new,dim=[len(base),len(x)],defect=err)
        assert err<2.e-12
        del obs,fine
    log("CLOCK_START",n=len(x),positions=test.audit(x,True),shared=x[:test.N.ns].tolist())
    start=time.monotonic()
    for j,st in enumerate(cfg["fit"]):
        control=Clock(cfg,st,rows,K)
        x=control.solve(x,st)
        file=out/f"clock-{j}.npz"
        np.savez_compressed(file,x=x,rows=rows,K=K)
        log("CLOCK_END",stage=j,work=control.audit(x,True),check=test.audit(x,True),shared=x[:test.N.ns].tolist(),
            seconds=time.monotonic()-start,sha=hashlib.sha256(file.read_bytes()).hexdigest())
if __name__=="__main__":main()
