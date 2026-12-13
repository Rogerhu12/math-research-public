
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
        lo=turn<.048;hi=turn>ruler
        r=np.r_[turn[lo]-.048,turn[hi]-ruler]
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

        G[0:np.count_nonzero(lo)]*=37.
        r[0:np.count_nonzero(lo)]*=37.
        # Exclude flat or unbounded pole jets without a hard wall in the search.
        for idx,a0,b0 in [(N.ns-1,-1.15,.96),(N.nh-1,-1.5,1.5)]:
            if z[idx]<a0 or z[idx]>b0:
                e=np.zeros((1,N.nh));e[0,idx]=4.
                G=np.vstack([G,e]);r=np.r_[r,4.*(z[idx]-np.clip(z[idx],a0,b0))]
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



# One closed surface. E(v),G(v) are eliminated by orthogonal projection
# at each meridian sample. The off-diagonal is required to vanish.
import resource
def memory():return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
def project_radial(Y):
    a,b,c=gram(Y)
    d=a.mean(axis=1)[:,None]
    f=c.mean(axis=1)[:,None]
    X=np.stack([a/d-1.,np.sqrt(2.)*b/np.sqrt(d*f),c/f-1.])
    return X,(d,f)
class Controller:
    def __init__(self,cfg,raw,stage):
        self.st=stage
        j=Joint(cfg,dict(stage,shift=.5,load=10.,goals={},rim_guard=.987,rim_mu=.8),raw['rows'],float(raw['K']))
        N=self.N=j.N
        N.guard=stage['cap']
        N.smoothing=.00005
        N.threshold=.001;N.spec=1.
        N.guard_w=stage["weight"]
        self.cfg=cfg
        self.M=I=j.ims[1]
        # Impose the actual opposed half-chords instead of selecting
        # an interior signed orbit in advance.
        I.end=False
        self.x=list(j.unpack(raw["x"]))[1]
        self.samples=len(N.phi)*len(N.v)
        self.tolerance=stage["rms"]
    def header(self,x,der):
        N=self.N;I=self.M
        gap=I.aux['waist']
        target=self.st['gap']
        deficit=min(0.,gap-target)
        w=self.st.get("wp",170.)
        h=np.r_[I.r,w*deficit]
        if not der:return h
        D=np.zeros((len(h),len(x)))
        D[:-1,:I.nh]=I.dg
        if deficit<0.:
            D[-1,:I.nh]=(I.Z[0,0,0,0]-I.Z[0,1,0,-1])*w
        return h,D
    def evaluate(self,x,der=False,report=False):
        I=self.M;N=self.N
        Y=I.map(x,der)
        if der:
            r,grad,_=N.deriv(Y,Y,True,True)
            h,D=self.header(x,True)
        else:
            r=N.residual(Y,Y,True,True)
            h=self.header(x,False)
        X,(p,q)=project_radial(Y)
        Q=X/self.tolerance
        radial=1.+self.st['rimfactor']*np.exp(-N.v[:,None]/.052)
        weights=np.sqrt(radial*(1.+np.sum(Q*Q,axis=0)))
        strain=(X*X*radial).sum()+.5*((X*X).sum(axis=0)**2*radial).sum()/self.tolerance**2
        barrier=(h@h)+(r*r).sum()
        loss=float(strain+barrier)
        if not np.isfinite(loss):raise ValueError('objective')
        if report:
            def peak(w):
                i,j=np.unravel_index(np.argmax(w),w.shape)
                return [float(w[i,j]),float(N.v[i]),float(N.phi[j])]
            u,v,w=X
            price=np.abs(u+w)*.5+np.sqrt(.25*(u-w)**2+.5*v**2)
            info=N.residual(Y,Y,True,True,True)
            info.update(peak=peak(price),rms=float(np.sqrt((price**2).mean())),
                weight=self.tolerance,score=loss,obstacle=float(barrier),opposite=float(I.aux["waist"]),
                terms=[peak(abs(a)) for a in X],scale=I.aux["scale"],seam=I.aux['seamfocal'],turn=I.aux['turn'],pole=[float(x[N.ns-1]),float(x[N.nh-1])])
            return info
        if not der:return loss
        H=D.T@D;g=D.T@h;reg=np.zeros_like(H)
        for rr,ids,B in I.blocks:
            ml=I.nm
            J=np.zeros((*Y[:,:,rr].shape,len(ids)))
            J[...,:I.nh]=I.Z[:,:,rr]
            for v,basis in enumerate(B):
                J[v,...,I.nh:]=(
                    I.scale*np.einsum("si,cjp->cspij",basis,I.waves[v],optimize=True).reshape(3,len(basis),len(N.phi),-1))
            # Differential of the diagonal radial mean at all angles.
            a,b=Y[1:3,:,rr]
            U,V=J[1:3]
            def pair(A,B):return np.einsum("crp,crpk->rpk",A,B)
            E=2.*pair(a,U)/p[rr,:,None]
            G=2.*pair(b,V)/q[rr,:,None]
            B12=np.sqrt(2.)*(pair(a,V)+pair(b,U))/np.sqrt(p[rr,:,None]*q[rr,:,None])
            P=E.mean(axis=1,keepdims=True);Q=G.mean(axis=1,keepdims=True)
            R=np.stack((E-(1.+X[0,rr,:,None])*P,
                B12-.5*X[1,rr,:,None]*(P+Q),G-(1.+X[2,rr,:,None])*Q))
            C=(R*weights[rr,:,None]).reshape(-1,len(ids))
            d=(X[:,rr]*weights[rr]).ravel()
            # The barrier derivative is local. Omit numerically zero rows.
            active=np.nonzero(r[:,rr]>1.e-12)
            ix,ii,jj=active
            if len(ix):
                gradients=grad[ix,:,:,ii+rr.start,jj].reshape(len(ix),-1)
                J0=J[:,:,ii,jj].transpose(2,0,1,3).reshape(len(ix),18,len(ids))
                W=np.einsum("ic,ick->ik",gradients,J0)
                C=np.vstack((C,W));d=np.r_[d,r[:,rr][active]]
            u=np.ix_(ids,ids)
            H[u]+=C.T@C
            g[ids]+=C.T@d
            Breg=J[:3].copy()
            Breg[0]*=.04
            T=Breg.reshape(-1,len(ids))
            reg[u]+=T.T@T
        return loss,H,g,reg

def direction(H,g,B,mu):
    L=H+mu*B
    d=np.sqrt(np.maximum(np.diag(L),1.e-18));L/=d;L/=d[:,None]
    for extra in [2.e-13,1.e-11,1.e-9,1.e-7]:
        L.flat[::len(g)+1]+=extra
        try:
            v=cho_solve(cho_factor(L,check_finite=False),-g/d,check_finite=False)/d
            if np.isfinite(v).all():return v
        except np.linalg.LinAlgError:pass
    raise ValueError("singular")
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    source=cfg["sources"][0]
    assert hashlib.sha256(Path(source["input"]).read_bytes()).hexdigest()==source["sha"]
    raw=np.load(source["input"],allow_pickle=False)
    probe=Controller(cfg,raw,cfg['independent'])
    init=probe.x.copy()
    x=init.copy()
    clock=time.monotonic()
    log("REVOLUTION_START",size=len(x),report=probe.evaluate(x,report=True))
    for level,st in enumerate(cfg["fitradial"]):
        if st.get("reset",False):x=init.copy()
        sim=Controller(cfg,raw,st)
        start=sim.evaluate(x,report=True)
        log("REVOLUTION_PASS",level=level,report=start)
        mu=st['mu']
        for i in range(st['steps']):
            value,H,g,B=sim.evaluate(x,True)
            if i==0:
                p=direction(H,g,B,max(.001,mu))
                w=min(1.e-4,.000001/(np.max(abs(p))+1.e-12))
                for test in range(40):
                    try:
                        chk=(sim.evaluate(x+w*p)-sim.evaluate(x-w*p))/(2.*w)
                        break
                    except ValueError:w*=.25
                else:chk=0.
                log("REVOLUTION_CHECK",diff=float(chk),analytic=float(2*g@p),step=float(w))
            gain=0.
            for trial in range(6):
                p=direction(H,g,B,mu)
                pred=-2.*g@p-p@H@p
                if pred<=0.:mu*=16.;continue
                for alpha in (1.,.61,.31,.16,.072,.032,.014):
                    try:loss=sim.evaluate(x+alpha*p)
                    except (ValueError,FloatingPointError):continue
                    if loss<value:
                        gain=(value-loss)/value
                        actual=(value-loss)/(-2*alpha*g@p-alpha**2*p@H@p)
                        x+=alpha*p
                        if alpha==1. and actual>.53:mu=max(st['floor'],mu*.42)
                        elif alpha<=.31 or actual<.1:mu*=3.
                        break
                if gain>0.:break
                mu*=11.
            del H,B,g
            if (i+1)%5==0 or i<3 or gain<1.e-10:
                log("REVOLUTION_ITER",level=level,k=i,rho=float(mu),gain=float(gain),
                    report=sim.evaluate(x,report=True),seconds=time.monotonic()-clock,memory=memory())
            if mu>1.e5 or gain<1.e-10 or time.monotonic()-clock>15800:break
        dest=out/f"radial-{level}.npz"
        np.savez_compressed(dest,x=x)
        log("REVOLUTION_END",level=level,report=probe.evaluate(x,report=True),sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-clock)
        if time.monotonic()-clock>15800:break
if __name__=="__main__":main()
