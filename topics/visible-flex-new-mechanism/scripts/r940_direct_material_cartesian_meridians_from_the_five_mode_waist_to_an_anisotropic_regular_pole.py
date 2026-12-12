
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
        r.extend([self.guard_w*pos(kh-self.guard),self.guard_w*pos(-kl-self.guard),.7*pos(.057-vert)])
        if initial:r.append(9.*pos(rad-self.cfg["outer"],.00006))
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
        if turn.min()<.033 or turn.max()>4.:raise ValueError("waist")
        if abs(z[0])>.27:raise ValueError('scale')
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
        ruler=.981*N.C*scale/N.cfg['R']
        lo=turn<.061;hi=turn>ruler
        r=np.r_[turn[lo]-.061,turn[hi]-ruler]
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

    def damping(self,mu):
        H=np.zeros((self.dim,self.dim))
        H[:self.nh,:self.nh]=np.diag(mu*(.006+np.sum(self.Z[1:3]**2,axis=(0,1,2,3))))
        for j,a in enumerate((0.,1.,1.,.000018,.000036,.000018)):
            if a:
                w=self.scale*self.waves[j]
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
            w=self.waves[j] # Arc.field coefficients are physical increments
            x=h[k,j,:,rr][:,t,u]
            a=np.einsum("cn,cmn->nm",x,w[:,:,u])
            B+=P[j][t,:,None]*a[:,None,:]
        return np.column_stack([jets[k,rr][t,u],B.reshape(len(u),-1)])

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

class Arc:
    def __init__(self,cfg,st,x,rows,K):
        obj=Joint(cfg,st,rows,K)
        self.N=N=obj.N
        self.data={}
        for o,u in zip(obj.ims,obj.unpack(x)):
            M=N.M+1
            header=o.header(u)
            B=u[o.nh:].reshape(N.p,o.nm)
            if o.center:
                X=B[:,:M];Y=X*(-1.)**np.arange(M)
                Z=np.zeros_like(X);Z[:,::2]=B[:,M:]
                B=np.column_stack([X,Y,Z])
            self.data[o.id]=(o.map(u),np.r_[header,B.ravel()])
        self.ref=self.data[18][0]
        self.ids=sorted(self.data)
        self.trial=Image(N,8)
        self.trial.pack(rows[8],K)
        self.ns=N.ns
    def edge(self,j):
        self.X,self.a=self.data[self.ids[j]]
        self.Y,self.b=self.data[self.ids[j+1]]
        self.mid=.5*(self.X+self.Y)
        self.gap=self.Y-self.X

        N=self.N;o=self.trial
        center=.5*(self.a+self.b)
        self.base=o.map(center)
        scale=o.scale
        a0=N.ns;b0=N.ns+N.nw
        w=center[a0:b0];y=.5*(self.b-self.a)[a0:b0]
        f=np.arange(1,len(w)+1)*2
        # Odd cubic tangent. Use the analytic small-angle value at zero.
        def corr(phi):
            L=np.outer(phi,f)
            t=phi+np.sin(L)@(w/f)
            d=np.sin(L)@(y/f)
            g=1.+np.cos(L)@w
            dg=np.cos(L)@y
            z=np.tan(d/2)**2
            beta=np.sin(d)*z*.5
            bp=(2*np.sin(d/2)**2-.5*np.cos(d)*z)*dg
            norm=np.stack([np.cos(t),np.sin(t)])
            tau=np.stack([-np.sin(t),np.cos(t)])
            return -N.C*beta*norm,-N.C*(bp*norm+(beta*g)*tau)
        p=N.phi
        from scipy.special import roots_legendre
        t,W=roots_legendre(112)
        P=p[:,None]*(1.+t)/2.
        d1,d2=corr(p)
        prim=(corr(P.ravel())[0].reshape(2,len(p),-1)@W)*(p/2)
        prim[0]-=prim[0,-1]
        prim[1,0]=0.
        seam=np.zeros((3,3,3,len(p)))
        seam[0,:,:2]=[prim,d1,d2]
        # Second radial jet in the odd term: symmetric fit at two
        # interior points, using the underlying positive turn law.
        def jet(v):
            return N.seamjet((center+v*.5*(self.b-self.a))[:N.nh])[0][2]
        s=1./np.sqrt(3.)
        seam[2]=((jet(s)-jet(-s))/(2*s)-(jet(1.)-jet(-1.))*.5)/(1.-s*s)
        self.odd=scale*np.stack([np.einsum("sr,scp->crp",N.seam[i],seam[:,j])
                                    for i,(_,j) in enumerate(N.pairs)])
        self.mode_size=3+N.p*o.nm
        return np.zeros(2*self.mode_size)
    def field(self,c):
        N=self.N;o=self.trial
        Y=c[3:].reshape(N.p,o.nm)
        return np.stack([np.einsum("i,icrp->crp",c[:3],N.tail[j][1:])+
            np.stack([N.basis[j]@Y@o.waves[j,i] for i in range(3)]) for j in range(6)])
    def fields(self,x):
        m=self.mode_size
        return self.base+self.field(x[:m]),self.odd+self.field(x[m:])
    def value(self,x,deriv=False):
        o=self.trial;N=self.N;m=self.mode_size
        M,B=self.fields(x)
        f=0.
        if deriv:
            H=np.zeros((2*m,2*m));b=np.zeros(2*m)
            for j,reg in enumerate([0.,1.,1.,.000017,.000034,.000017]):
                if not reg:continue
                R=self.mu*reg*np.kron(N.basis[j].T@N.basis[j],np.einsum('kip,kjp->ij',o.waves[j],o.waves[j]))
                H[3:m,3:m]+=R;H[m+3:,m+3:]+=.18*R
            H.flat[::2*m+1]+=self.mu*.008
            headwaves=np.stack([T[1:].transpose(1,2,3,0) for T in N.tail])
        for u,weight in self.times:
            theta=1.-u*u
            G=self.mid+(.5*u)*self.gap+theta*(M-self.mid+u*B)
            if not deriv:
                R=N.residual(self.ref,G,False)
                f+=weight*np.sum(R*R)
                continue
            R,g=N.deriv(self.ref,G,False)
            f+=weight*np.sum(R*R)
            head=np.einsum("ijkrp,jkrpa->irpa",g,headwaves,optimize=True)
            for s,(rr,ix,P) in enumerate(o.blocks):
                ix=np.r_[np.arange(3),ix[o.nh:]-o.nh+3]
                D=np.zeros((len(ix),len(ix)));e=np.zeros(len(ix))
                for j,row in enumerate(R):
                    mask=np.ones_like(row[rr],bool) if j<3 else row[rr]>1.e-9
                    if not mask.any():continue
                    l,v=np.nonzero(mask)
                    A=o.jac(s,j,g,l,v,head,1,3 if j<5 else 6)
                    D+=A.T@A;e+=A.T@row[rr][mask]
                D*=weight*theta**2
                H[np.ix_(ix,ix)]+=D
                H[np.ix_(ix+m,ix)]+=u*D
                H[np.ix_(ix+m,ix+m)]+=u*u*D
                b[ix]+=weight*theta*e;b[ix+m]+=weight*theta*u*e
        if not deriv:return f
        d=-cho_solve(cho_factor(H,lower=True,overwrite_a=True,check_finite=False),b,check_finite=False)
        return f,b,d
    def audit(self,x,count):
        M,B=self.fields(x)
        A=M-self.mid
        def peak(Y):return self.N.residual(self.ref,Y,False,False,True)
        best={}
        for t in np.linspace(0.,1.,count+1):
            G=self.mid+(t-.5)*self.gap+4.*t*(1.-t)*(A+(2.*t-1.)*B)
            for k,row in peak(G).items():
                if k not in ("peak","focus","height","cylinder"):continue
                if k not in best or row[0]>best[k][0]:best[k]=[row[0],float(t),*row[1:]]
        a,b,c=gram(self.ref)
        def norm(Z):
            p=pencil((a,b,c),gram(Z))
            return float(np.sqrt(np.max(p[-2])))
        def pairing(F,G):
            _,U,V=F[:3];_,W,Z=G[:3]
            return np.stack([2*dot(U,W),dot(U,Z)+dot(V,W),2*dot(V,Z)])
        def size(Q):
            s=pencil((a,b,c),Q)
            return float(np.max(np.maximum(abs(s[-2]),abs(s[-1]))))
        D=self.gap*.5
        return dict(mid=peak(M),all=best,norms=[norm(P) for P in [D,A,B,M-self.X,self.Y-M]],
            even=size(pairing(D,B)-gram(A)),odd=size(pairing(D,A)+pairing(M,B)),
            fifth=size(pairing(A,B)),sixth=norm(B)**2)
    def solve(self,x,st):
        N=self.N
        for j,rule in enumerate(st["schedule"]):
            self.times=rule["times"]
            N.threshold=rule["limit"];N.spec=rule["spec"]
            N.guard=rule["guard"];N.guard_w=rule["focus"]
            N.smoothing=.00085
            self.mu=rule["mu"]
            for k in range(rule["steps"]):
                try:v,g,d=self.value(x,True)
                except np.linalg.LinAlgError:
                    self.mu*=10.;continue
                if k==0:
                    u=g/np.linalg.norm(g);err=[]
                    for h in [1.e-6,1.e-7,1.e-8,1.e-9,1.e-10,1.e-11]:
                        diff=(self.value(x+h*u)-self.value(x-h*u))/(4*h)
                        err.append(float(abs(diff-g@u)/max(abs(g@u),1.e-11)))
                    log("ARC_GRAD",errors=err)
                    assert min(err)<.0005
                alpha=1.
                for _ in range(18):
                    try:w=self.value(x+alpha*d)
                    except ValueError:w=np.inf
                    if w<v+.04*alpha*(g@d):break
                    alpha*=.5
                else:
                    self.mu*=4.;continue
                x=x+alpha*d
                ratio=(v-w)/(-alpha*g@d)
                if alpha<.91 or ratio<.45:self.mu=min(30.,self.mu*3.7)
                elif ratio>.82:self.mu=max(.00042,self.mu*.45)
                if k%3==0:log("ARC_STEP",group=j,index=k,cost=w,alpha=alpha,mu=self.mu,seconds=time.monotonic()-started)
        return x

def main():
    global started
    started=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg["sources"][0];p=Path(item["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==item["sha"]
    u=np.load(p,allow_pickle=False)
    v=u["parents"];rows=u["rows"];K=u["K"].item()
    test=Arc(cfg,cfg["check"],v,rows,K)
    jobs=[Arc(cfg,st,v,rows,K) for st in cfg["fit"]]
    for j in cfg["order"]:
        left=test.ids[j];right=test.ids[j+1]
        test.edge(j)
        f=Path(cfg["sources"][j]["input"])
        assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["sources"][j]["sha"]
        arc=np.load(f,allow_pickle=False)
        assert np.array_equal(arc["parents"],v)
        x=arc["x"].copy()
        log("ARC_START",ids=[left,right],initial=test.audit(x,6))
        for q,(job,st) in enumerate(zip(jobs,cfg["fit"])):
            job.edge(j)
            x=job.solve(x,st)
            log("ARC_FITTED",index=j,stage=q,physical=job.audit(x,10))
        dst=out/f"arc-{j}.npz"
        np.savez_compressed(dst,x=x,parents=v,rows=rows,K=K)
        log("ARC_END",index=j,ids=[left,right],physical=test.audit(x,cfg["samples"]),sha=hashlib.sha256(dst.read_bytes()).hexdigest(),seconds=time.monotonic()-started)
if __name__=="__main__":main()
