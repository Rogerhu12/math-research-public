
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

class Profile:
    def __init__(self,cfg,v):
        L=self.L=cfg["length"];C=C0(cfg)
        K0=cfg["start_K"];kp=cfg["pole_curvature"];q=np.pi/(2*L)
        a=1/(q*C)-1
        b=.5*(1-K0/q**2)-a
        d=a-b+(1+a)*(1-kp/q**2)/6
        Z=np.polynomial.Polynomial([0,1])
        F=C*Z*(1+a*(1-Z*Z)+b*(1-Z*Z)*Z**2+d*(1-Z*Z)**2*Z**2)
        c=np.sin(np.pi/2*(1-v));u=-q*np.sin(np.pi*v/2)
        self.B=np.stack([F(c),F.deriv()(c)*u,F.deriv(2)(c)*u*u-F.deriv()(c)*q*q*c])
        P=spline(cfg,"profile_knots",4,5)
        self.D=np.stack([P(v,i)/L**i for i in range(3)])
        self.k0=self.D.shape[-1]
        self.speeds=spline(cfg,"speed_knots",3,3)(v)
        self.k1=self.k0+self.speeds.shape[1]
        self.k=self.k1+3*len(cfg["arclength_modes"])-2
        self.metric_cols=2*cfg["tensor_terms"]*(len(cfg["tensor_knots"])-2)
    def fields(self,x):
        J,Jp,Jpp=self.B+self.D@x[:self.k0]
        if np.min(J)<=0:raise ValueError("radial collapse")
        K=-Jpp/J
        DK=-(self.D[2]+K[:,None]*self.D[0])/J[:,None]
        return J,Jp,K,DK

def weight(A,w):return A.multiply(w[:,None]).tocsr()
def embed(O,n,right):
    Z=sp.csr_matrix((O.shape[0],n))
    return sp.hstack([O,Z] if right else [Z,O],format="csr")

class Surface:
    def __init__(self,cfg,v,phi,t):
        self.cfg=cfg;self.v=v;self.phi=phi;self.t=t
        C=C0(cfg);L=cfg["length"];K=cfg["start_K"]
        self.V=np.repeat(v,len(phi));self.nodes=len(self.V)
        self.q=Profile(cfg,v)
        P=np.polynomial.Polynomial
        e=P([1,0,0,-10,15,-6]);f=P([0,1,0,-6,8,-3]);g=P([0,0,.5,-1.5,1.5,-.5])
        spl_t=np.r_[[0.]*5,cfg["knots"],[1.]*5]
        bs=BSpline(spl_t,np.eye(len(spl_t)-6)[:,[2,-3]],5)
        def short_left(i):return (bs(v,i)[:,0]/L**i)*(cfg["knots"][1]*cfg["knots"][2]/20)
        def short_right(i):return (bs(v,i)[:,1]/L**i)*((1.-cfg["knots"][-2])*(1.-cfg["knots"][-3])/20)
        self.sigma=np.sqrt(cfg["pole_curvature"])
        spl=spline(cfg,"knots",3,3)
        n=cfg["modes"];self.d=spl.c.shape[1]*(n+1)
        self.p=3*self.d+2
        self.bases=[];self.operators=[];self.pole=[]
        # Exact angular derivatives of the prescribed waist, the moving normal
        # acceleration and the smooth tangent plane with a free polar Hessian.
        a,rho,rp,rpp=waist(cfg,t,phi)
        N=np.array([np.cos(a),np.sin(a)]);T=np.array([-np.sin(a),np.cos(a)])
        circle=np.array([np.cos(phi),np.sin(phi)])
        point=oval_points(cfg,t,phi)[:,:2].T
        O=[point,C*T,-C*C*N/rho]
        jet=[rho*N,rp*N+C*T,(rpp-C*C/rho)*N+C*rp/rho*T]
        self.inputs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        freq=2*np.arange(n+1)
        for i,j in self.inputs:
            ops=[];base=[]
            # V and W use a fixed auxiliary angular scale C(1-v).
            def tensor(b,A):return np.outer(b,A).ravel()
            def left(p):return p.deriv(i)(v)/L**i
            def right(p):return (-1)**i*p.deriv(i)(1-v)/L**i
            scale=(C*(1-self.V))**(-j)
            for axis in range(3):
                odd=int(axis<2)
                w=freq+odd
                M=np.cos(np.outer(phi,w)+(j-int(axis==1))*np.pi/2)*w**j
                op=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(M),format="csr")
                if axis<2:
                    E=tensor(left(e),O[j][axis])-K*L*L*tensor(short_left(i),jet[j][axis])
                    E+=L*tensor(right(f),np.cos(phi+(j-axis)*np.pi/2))
                else:
                    E=L*tensor(left(f),np.full(len(phi),float(j==0)))
                base.append(E*scale);ops.append(weight(op,scale))
            self.bases.append(np.stack(base))
            self.operators.append(ops)
            C2=2**j*np.cos(2*phi+j*np.pi/2)
            unit=np.full(len(phi),float(j==0))
            self.pole.append(np.stack([scale*tensor(right(e),unit),
                -scale*L**2*tensor(short_right(i),unit),-scale*L**2*tensor(short_right(i),C2)]))
        self.pole=np.stack(self.pole)
        self.bases=np.stack(self.bases)
        self.orig=waist_angles(cfg,t,phi,np.zeros(len(cfg["arclength_modes"])))
        self.active=[]
        r=P([0.,0.,0.,10.,-15.,6.])
        for i,j in self.inputs:
            # Quintic Hermite data at the waist. Use powers of the distance
            # to the pole and scale angular derivatives before contraction.
            d=(C*(1-v))**(-j)*(-1.)**i/L**i
            self.active.append(np.stack([r.deriv(i)(1-v)*d,-K*L*L*short_left(i)*(C*(1-v))**(-j)]))
        # Add the missing parity of the three Cartesian coordinates.
        # These are physical fields in the moving longitude. The comparison
        # tensor, in contrast, is stationary in material longitude.
        self.npre=self.d
        rr=cfg["odd_terms"]
        self.d+=spl.c.shape[1]*rr
        self.p=3*self.d+3
        self.phase=phi
        self.k=self.q.k+3*self.q.metric_cols
        G=spline(cfg,"tensor_knots",3,3)(v)
        A0=np.outer(self.phase,2*np.arange(1,cfg["tensor_terms"]+1))
        self.target=sp.kron(sp.csr_matrix(G),sp.csr_matrix(np.column_stack([np.cos(A0),np.sin(A0)])),format="csr")
        self.mixed=[]
        for r,(i,j) in enumerate(self.inputs):
            scale=(C*(1-self.V))**(-j)
            for col in range(3):
                shift=1 if col<2 else 2
                freq=2*np.arange(rr)+shift
                b=np.cos(np.outer(phi,freq)+(j-int(col!=1))*np.pi/2)*freq**j
                extra=sp.kron(sp.csr_matrix(spl(v,i)/L**i),sp.csr_matrix(b),format="csr")
                self.operators[r][col]=sp.hstack([self.operators[r][col],weight(extra,scale)],format="csr")
            h=short_right(i)
            self.mixed.append(-scale*L**2*np.outer(h,2**j*np.sin(2*phi+j*np.pi/2)).ravel())
        self.mixed=np.stack(self.mixed)
    def correction(self,w,jac):
        def angles(z):return waist_angles(self.cfg,self.t,self.phi,z)
        b=angles(w)-self.orig
        a=np.stack([np.einsum("iv,ica->cva",l,b[:,j]).reshape(2,-1) for l,(_,j) in zip(self.active,self.inputs)])
        if jac:
            u=jacobian(angles,w)
            self.angle_der=np.stack([np.einsum("iv,icad->cvad",l,u[:,j]).reshape(2,-1,len(w)) for l,(_,j) in zip(self.active,self.inputs)])
        return a
    def direct(self,x,w,jac):
        # x=(K,height,log principal value, angle, Cartesian fields).
        eta=x[2];K=x[0]
        if abs(eta)>4 or abs(K)>18:raise ValueError("polar range")
        l=np.exp(eta);r=K/l
        h=.5*(l+r);d=.5*(l-r)
        angle=2*x[3];p=np.cos(angle);q=np.sin(angle)
        z=self.bases+np.stack([np.stack([a@b for a,b in zip(row,x[4:].reshape(3,-1))]) for row in self.operators])
        z[:,:2]+=self.correction(w,jac)
        rotated=self.pole[:,2]*p+self.mixed*q
        z[:,2]+=self.pole[:,0]*x[1]+self.pole[:,1]*h+rotated*d
        if jac:self.tail=np.stack([.5*(self.pole[:,1]-rotated)/l,self.pole[:,0],d*self.pole[:,1]+h*rotated,
            2*d*(self.mixed*p-self.pole[:,2]*q)],axis=-1)
        return z
"""A northern disk with a nonplanar geodesic, antipodal C2 return
and an actual fixed full tensor.  Uses the hyperbolic collar's jets
only, not an assertion of equality in the open collar.
"""
import numpy as np
from pathlib import Path
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
import sys,json,hashlib,time
def log(name,**kw):
    print(name,json.dumps(kw),flush=True)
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
class Jets:
    # order 0..7 arclength, 8..14 b_3 .. b_15, H, eta, pole X,
    # and y-rotation of the waist frame relative to the pole.
    def __init__(self,cfg,n,jump,shift):
        self.C=cfg['perimeter_scale']
        self.n=n
        self.size=M=2*n*jump
        self.idx=np.arange(n+1)*jump
        self.idx[1:-1]+=shift
        self.idx[n//2]=n*jump//2
        self.angle=x=np.arange(M)*2*np.pi/M
        self.phi=x[self.idx]
        self.l=2*np.arange(1,9)
        self.r=2*np.arange(1,8)+1
        self.alpha=np.sin(np.outer(self.l,x))/self.l[:,None]
        self.speed=np.cos(np.outer(self.l,x))
        self.b=np.cos(np.outer(self.r,x))
        self.bp=-np.sin(np.outer(self.r,x))*self.r[:,None]
        # p b has only odd frequencies, hence a unique odd primitive.
        i=np.r_[0,self.l][:,None];j=self.r[None,:]
        def primitive(m):return np.sin(m[...,None]*x)/m[...,None]
        self.h=.5*(primitive(i+j)+primitive(i-j))
        self.ik=1j*np.arange(1+M//2)
    def frame(self,Q):
        E=Q[:,:8];G=Q[:,8:15]
        a=self.angle+E@self.alpha;p=1.+E@self.speed
        b=G@self.b;db=G@self.bp
        H=np.column_stack([np.ones(len(Q)),E])
        h=(H[:,:,None]*G[:,None,:]).reshape(len(Q),-1)@self.h.reshape(63,-1)
        c=1./np.cosh(h);d=np.tanh(h)
        u=np.sqrt(1.+b*b)
        if p.real.min()<.056 or p.real.max()>4.5:raise ValueError("turn")
        r=p*u*c/self.C
        tau=(db/(u*u)+p*d)/self.C
        k=(.25-tau*tau)/r
        t=np.sin(a);z=np.cos(a)
        T=np.stack([-c*t,c*z,d],axis=1)
        B=np.stack([d*t+b*z,-d*z+b*t,c],axis=1)/u[:,None]
        N=np.stack([z-b*d*t,t+b*d*z,-b*c],axis=1)/u[:,None]
        J=np.stack([self.C*T,B,k[:,None]*N],axis=1)
        theta=Q[:,18,None,None]
        l,m=np.cos(theta),np.sin(theta)
        X,Y,Z=J[:,:,0],J[:,:,1],J[:,:,2]
        Y0=np.stack([l*X+m*Z,Y,l*Z-m*X],axis=2)
        return Y0,(p[0].real.min(),p[0].real.max(),np.max(abs(tau[0])),np.max(abs(d[0])),np.max(abs(b[0])),np.max(abs(db[0])))
    def data(self,Q,der):
        if der:
            D=np.repeat(Q[None,:].astype(complex),20,axis=0)
            D[1:]+=1.e-23j*np.eye(19)
        else:D=Q[None,:]
        Y,aux=self.frame(D)
        if der:Y=np.concatenate([Y[:1].real,Y[1:].imag*1.e23])
        Z=np.fft.rfft(Y,axis=-1)
        # Integrate the tangent only. The zero constant is imposed
        # by the antipodal condition on the true boundary position.
        Z[:,0,:,0]=0
        Z[:,0,:,1:]/=self.ik[None,None,1:]
        def inverse(A):
            return np.fft.irfft(A,axis=-1)[...,self.idx]
        P=np.stack([inverse(Z),inverse(Z*self.ik),inverse(Z*self.ik**2)],axis=1)
        return P,aux

class Disk:
    def __init__(self,cfg,stage,K,center,initial):
        self.cfg=cfg;self.stage=stage;self.K=K
        self.boundary=J=Jets(cfg,stage["az"],stage["jump"],stage["shift"])
        C=cfg["perimeter_scale"];L=cfg["length"]
        x=J.phi;self.phi=x;self.na=len(x)
        a=np.array(cfg["knots"]);self.nseg=len(a)-1
        off=stage["off"];self.nv=len(off)
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),off)).ravel()
        self.radial=1.-v[:,None]
        t=np.r_[[0.]*5,a,[1.]*5]
        B=BSpline(t,np.eye(len(t)-6),5)
        self.p=len(t)-12
        self.m=M=stage["modes"]
        self.axis=np.r_[np.zeros(M+1,int),np.ones(M,int),np.full(M+1,2,int)]
        self.freq=np.r_[0:M+1,1:M+1,0:M+1]
        self.nm=len(self.axis);self.length=self.nm*self.p
        q=np.polynomial.Polynomial
        e=q([1.,0.,0.,-10.,15.,-6.]);f=q([0.,1.,0.,-6.,8.,-3.])
        self.basis=[];self.waves=[];self.seam=[];self.tail=[]
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        for i,j in self.pairs:
            scale=L**(-i)*(C*(1.-v))**(-j)
            bs=B(v,i)
            self.basis.append(scale[:,None]*bs[:,3:-3])
            W=np.outer(self.freq,x)+(j-(self.axis==1).astype(int)[:,None])*np.pi/2
            self.waves.append(np.cos(W)*self.freq[:,None]**j)
            self.seam.append(np.stack([e.deriv(i)(v),L*f.deriv(i)(v),
                L*L*bs[:,2]*a[1]*a[2]/20])*scale)
            c0=(-1)**i*e.deriv(i)(1.-v)*scale
            c1=(-1)**i*L*f.deriv(i)(1.-v)*scale
            c2=-L*L*bs[:,-3]*(1.-a[-2])*(1.-a[-3])*scale/20.
            poles=np.zeros((5,3,len(v),self.na))
            poles[0,0]=c1[:,None]*np.cos(x+j*np.pi/2)
            poles[0,1]=c1[:,None]*np.sin(x+j*np.pi/2)
            poles[1,2]=c0[:,None]*int(j==0)
            poles[2,2]=c2[:,None]*int(j==0)
            poles[3,2]=c2[:,None]*(2**j)*np.cos(2*x+j*np.pi/2)
            poles[4,0]=c0[:,None]*int(j==0)
            self.tail.append(poles)
        self.tail=np.stack(self.tail)
        self.index=[self.axis==j for j in range(3)]
        def expand(row):
            y=np.zeros((self.p,self.nm))
            D=row[11:].reshape(3,-1)
            m=cfg["modes"]+1
            assert row[10]==0 and not D[:,self.p*m:].any() and M>=2*m-1
            for i in range(3):
                ids=np.where((self.axis==i)&(self.freq%2==int(i<2))&(self.freq<=2*m-1))[0]
                y[:,ids]=D[i,:self.p*m].reshape(self.p,m)
            return np.r_[row[:8],np.zeros(7),row[8:10],0.,0.,y.ravel()]
        self.ref=expand(center);self.initial=expand(initial)
        self.G=gram(self.map(self.ref,False)[0])
        self.speed=np.cos(np.outer(2*np.arange(1,9),np.arange(513)*np.pi/1024))
    def map(self,x,der):
        Q=x[:19];body=x[19:].reshape(self.p,-1)
        Z,aux=self.boundary.data(Q,der)
        H,eta,shift=Q[15:18]
        if abs(eta)>5:raise ValueError("pole")
        a=np.exp(eta);b=self.K/a;m=(a+b)/2;d=(a-b)/2
        Y=[];G=[]
        for j,(_,order) in enumerate(self.pairs):
            A=np.einsum('sr,bsck->bcrk',self.seam[j],Z[:,order])
            A[0]+=np.einsum('i,icrk->crk',[1.,H,m,d,shift],self.tail[j])
            if der:
                A[16]+=self.tail[j,1]
                A[17]+=d*self.tail[j,2]+m*self.tail[j,3]
                A[18]+=self.tail[j,4]
                G.append(A[1:])
            for k,mask in enumerate(self.index):
                A[0,k]+=self.basis[j]@body[:,mask]@self.waves[j][mask]
            Y.append(A[0])
        P=Z[0,0,0]
        self.info0=dict(turn=list(map(float,aux)),radii=[float(np.linalg.norm(P[:,0])),float(np.linalg.norm(P[:,self.na//2]))],
            vertical_waist=float(np.max(abs(P[2]))),shift=float(shift),angle=float(Q[18]))
        return np.stack(Y),np.stack(G) if der else None
    def residual(self,Y,detail=False):
        F,V,W,A,B,D=Y
        a,b,c=dot(V,V),dot(V,W),dot(W,W)
        det=a*c-b*b
        if not np.iscomplexobj(Y) and np.min(det)<.01:raise ValueError("immersion")
        N=cross(W,V)/np.sqrt(det)
        R=self.cfg['R']
        L=[-R*dot(N,S) for S in [A,B,D]]
        e,f,g,hi,lo=pencil(self.G,(a,b,c))
        _,_,_,kh,kl=pencil((a,b,c),L)
        vert=V[2]/self.radial
        rad=np.sqrt(dot(F,F))
        if detail:
            def worst(v):
                i,j=np.unravel_index(np.argmax(v),v.shape)
                return [float(v[i,j]),float(self.v[i]),float(self.phi[j])]
            d=np.maximum(hi-1.,1.-lo)
            Q=F[:2].copy();Q[0]-=self.info0["shift"]
            cyl=(dot(Q,N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
            return dict(peak=worst(d),rms=float(np.sqrt(np.mean(d**2))),focus=worst(np.maximum(kh,-kl)),
                height=worst(-vert),shifted_cylinder=worst(-cyl),radius=worst(rad),area=float(np.min(np.sqrt(det))),**self.info0)
        t=self.thresh
        def pos(z,r):return .5*(z+np.sqrt(z*z+r*r))
        spec=self.stage["spec"]
        return np.stack([e-1.,f,g-1.,spec*pos(hi-1.-t,.045*t),spec*pos(1.-lo-t,.045*t),
            .16*pos(kh-self.stage["guard"],.000012),.16*pos(-kl-self.stage["guard"],.000012),
            .22*pos(.051-vert,.000012)])
    def guards(self,x):
        p=1.+x[:8]@self.speed
        d=x[8:15]
        lower=np.flatnonzero(p<.094)
        upper=np.flatnonzero(p>3.397)
        r=np.r_[p[lower]-.094,p[upper]-3.397,d*self.stage['slope']]
        J=np.zeros((len(r),19))
        J[:-7,:8]=self.speed[:,np.r_[lower,upper]].T
        J[-7:,8:15]=np.eye(7)*self.stage['slope']
        return r,J
    def objective(self,x):
        Y,_=self.map(x,False)
        v=self.residual(Y)
        u,_=self.guards(x)
        return (v*v).sum()+u@u
    def check(self,x):
        Y,_=self.map(x,False)
        return self.residual(Y,True)
    def full(self,x,damp):
        Y,Z=self.map(x,True)
        R=self.residual(Y)
        g=np.zeros(len(x));A=np.zeros((len(x),len(x)))
        r,J=self.guards(x);A[:19,:19]=J.T@J;g[:19]=J.T@r
        val=(R*R).sum()+r@r
        V=Y.astype(complex)
        G=np.zeros((len(R),*Y.shape))
        for j in range(1,6):
            for a in range(3):
                V[j,a]+=1.e-22j
                G[:,j,a]=self.residual(V).imag*1.e22
                V[j,a]=Y[j,a]
        q=np.einsum("tjarp,jharp->trph",G,Z)
        A[:19,:19]+=np.diag(damp*np.sum(Z[1:3]*Z[1:3],axis=(0,2,3,4))+damp*.01)
        for k in range(self.nseg):
            rows=slice(k*self.nv,(k+1)*self.nv)
            active=np.flatnonzero(np.any(self.basis[0][rows]!=0.,axis=0))
            ids=np.r_[np.arange(19),19+(active[:,None]*self.nm+np.arange(self.nm)).ravel()]
            def mat(i):
                return self.basis[i][rows][:,active]
            # Normal matrix of the local Cartesian two-jet.  Form only
            # the six active radial blocks and the scalar columns.
            D=np.zeros((len(ids),len(ids)))
            u=np.zeros(len(ids))
            for j,h in enumerate(R):
                mask=np.ones(h[rows].shape,dtype=bool) if j<5 else h[rows]>1.e-9
                if not mask.any():continue
                v,p=np.nonzero(mask)
                B=np.zeros((len(p),len(active),self.nm))
                for i in range(1,3 if j<5 else 6):
                    X=G[j,i,:,rows][:,v,p].T[:,self.axis]
                    B+=mat(i)[v,:,None]*(X*self.waves[i][:,p].T)[:,None,:]
                C=np.column_stack([q[j,rows][mask],B.reshape(len(p),-1)])
                D+=C.T@C
                u+=C.T@h[rows][mask]
            A[np.ix_(ids,ids)]+=D;g[ids]+=u
        # Use a positive Sobolev damping on the Cartesian part.
        for j,scale in enumerate((0.,1.,1.,.000019,.000038,.000019)):
            if not scale:continue
            D=self.basis[j].T@self.basis[j]
            for i in range(3):
                s=self.index[i];wave=self.waves[j][s]
                ids=19+(np.arange(self.p)[:,None]*self.nm+np.flatnonzero(s)).ravel()
                A[np.ix_(ids,ids)]+=damp*scale*np.kron(D,wave@wave.T)
        A.flat[::len(x)+1]+=1.e-12
        return val,A,g
    def solve(self,x,free,steps,mu,derivative):
        start=time.monotonic()
        mu0=mu
        for j in range(steps):
            val,A,g=self.full(x,mu)
            if derivative and not j:
                unit=np.zeros_like(x);unit[free]=g[free]/np.linalg.norm(g[free])
                err=[]
                for step in [1.e-6,1.e-7,1.e-8,1.e-9,1.e-10]:
                    diff=(self.objective(x+step*unit)-self.objective(x-step*unit))/(4*step)
                    err.append(float(abs(diff-g@unit)/max(1.e-10,abs(g@unit))))
                log("BEND_DERIVATIVE",errors=err)
                if min(err)>.001:raise ValueError("gradient")
            H=cho_factor(A[np.ix_(free,free)],lower=True,check_finite=False)
            step=np.zeros_like(x)
            step[free]=-cho_solve(H,g[free],check_finite=False)
            del H,A
            alpha=1.
            for j0 in range(12):
                try:f=self.objective(x+alpha*step)
                except ValueError:f=np.inf
                if f<val:break
                alpha*=.5
            else:
                mu*=7.
                if mu>.1:break
                continue
            x=x+alpha*step
            if j%4==0 or j==steps-1:
                log("BEND_STEP",index=j,seconds=time.monotonic()-start,cost=f,before=val,alpha=alpha,damping=mu,
                    peak=self.check(x)["peak"])
            if alpha<1:mu*=2.4
            elif (val-f)/(-step@g)>.77:mu=max(mu0*.00001,mu*.35)
            else:mu=max(mu0*.00001,mu*.93)
        return x
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    item=cfg['sources'][0]
    path=Path(item['input']);assert hashlib.sha256(path.read_bytes()).hexdigest()==item['sha']
    prev=np.load(path,allow_pickle=False)
    rows=prev["rows"];center=rows[len(rows)//2];K=float(prev["K"])
    assert len(rows)==37 and abs(cfg['start_K']+.25)<1.e-14
    def audit_grid(i):
        nodes=cfg["training"][i]
        test=dict(cfg["check"],modes=nodes["modes"])
        return test
    start=time.monotonic()
    for number,site in enumerate(cfg["positions"]):
        row=rows[site["index"]]
        prevx=None
        for k,phase in enumerate(site["fit"]):
            s=phase["phase"]
            st=cfg["training"][s]
            ob=Disk(cfg,st,K,center,row)
            test=Disk(cfg,audit_grid(s),K,center,row)
            if prevx is None:
                v=ob.v[::10];phi=ob.phi[::4]
                ref=Surface(cfg,v,phi,0.)
                def old(r):
                    return ref.direct(np.r_[K,r[8:]],r[:8]-np.array(cfg["arclength_modes"]),False)
                errors=[]
                for x0,basis in [(ob.ref,center),(ob.initial,row)]:
                    Y=ob.map(x0,False)[0][:,:,::10,::4].reshape(6,3,-1)
                    errors.append(float(np.max(abs(Y-old(basis)))))
                log("BEND_INPUT",position=number,transfer=errors,reference=test.check(test.ref),input=test.check(test.initial))
                if max(errors)>1.e-5:raise ValueError("transfer")
                prevx=ob.initial.copy()
            x=prevx.copy();x[8]=phase["third"]
            mask=np.ones(len(x),dtype=bool)
            mask[8]=False
            if site["freeze"]=="w":mask[:8]=False
            if site["freeze"]=="first":mask[0]=False
            if not phase["others"]:mask[9:15]=False
            if phase.get("planar",False):
                mask[17:19]=False
                mask[19:]=np.tile((ob.freq%2==np.where(ob.axis<2,1,0)),ob.p)
            ob.thresh=phase["threshold"]
            free=np.flatnonzero(mask)
            log("BEND_ENTER",count=len(free),stage=k,sample=ob.check(x))
            try:x=ob.solve(x,free,phase["steps"],phase["mu"],k<2)
            except np.linalg.LinAlgError as err:
                log("BEND_DAMP",error=str(err))
                x=ob.solve(x,free,phase["steps"],phase["mu"]*50,True)
            first=ob.check(x);last=test.check(x)
            dest=out/f"cap-{number}-{k}.npz"
            np.savez_compressed(dest,position=number,phase=k,parameters=x,center=center,K=K)
            log("BEND_RESULT",position=number,stage=k,work=first,test=last,seconds=time.monotonic()-start,
                modes=x[:15].tolist(),sha=hashlib.sha256(dest.read_bytes()).hexdigest())
            prevx=x
            del ob,test
if __name__=="__main__":main()
