
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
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

from cvxopt import matrix,spmatrix,cholmod
import resource
def memory():
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
def matrix_basis(points,samples,order,rad=False):
    a=points
    tail=[a[-1]]*5 if rad else 2*a[-1]-a[-2:-7:-1]
    z=np.r_[2*a[0]-a[5:0:-1],a,tail]
    return BSpline(z,np.eye(len(z)-6),5)(samples,order)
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
def normop(E):
    a,b,c=E
    return .5*(abs(a+c)+np.sqrt((a-c)**2+2.*b*b))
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


def revolution(tgrid,angles,cfg):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    from math import cosh,sinh,cos,sin
    rows=cfg["rows"]
    b=cfg["dilation"]
    a,beta=np.array(rows,dtype=float).T
    a=a*b
    phase=np.cumsum(beta/np.abs(a))
    eps=cfg["width"]/b
    widths=np.minimum(eps,.47*np.diff(np.r_[0.,phase]))
    T=phase[-1]+widths[-1]
    def sq(x):return x*abs(x)
    def rate(x,q):
        for j,t in enumerate(phase):
            u=(x-t)/widths[j]
            if u<=-1:return sq(a[j])
            if u<=1:
                v=.5+.5*u
                y=v**4*(35.-84.*v+70.*v*v-20.*v**3)
                return sq(a[j])*(1.-y)+sq(a[j+1] if j+1<len(a) else q)*y
        return q*q
    def shoot(q,returning=False):
        def rhs(x,y):
            f,p,z,S,F,G=y
            k=rate(x,q)
            return [p,f*k,1./(f*f),np.hypot(1.,p)/(f*f),G,F*4.*k]
        sol=solve_ivp(rhs,(0.,T),[1.,0.,0.,0.,1.,0.],rtol=2.e-13,atol=1.e-15,dense_output=returning,method='DOP853',max_step=min(widths)/4.)
        if returning:return sol.sol
        return sol.y[-1,-1]+2.*q*sol.y[-2,-1]
    q=brentq(shoot,*cfg["bracket"],xtol=1.e-13)
    g=shoot(q,True)
    f,fp,Zt,S0,F,G=g(T)
    Ft=F
    aa=(f+fp/q)/2.;bb=(f-fp/q)/2.
    assert aa>0.
    def tail(y,v):
        u=1.-y
        return [np.hypot(u,q*(aa-bb*u*u))/(q*(aa+bb*u*u)**2)]
    r=solve_ivp(tail,(0.,1.),[S0],rtol=2.e-13,atol=2.e-15,dense_output=True,method='DOP853',max_step=.01)
    L=float(r.sol(1.)[0])
    log('TUNED',q=q,defect=G+2*q*F,stations=[float(g(u)[3]/L) for u in phase],starts=[float(g(u-v)[3]/L) for u,v in zip(phase,widths)],ends=[float(g(u+v)[3]/L) for u,v in zip(phase,widths)],height=Zt+1./(2.*q*(aa+bb)*aa))
    def forcing(f,p,k,F,G):
        u=F/(3*f)
        v=(G/3.-p*u)/f
        a=k*F/f-2.*p*v/f
        w=p*u-G/12.
        r=p*v
        l=k*f*v+p*a
        t=2.25*u*u+4*w*w
        tk=4.5*u*v+8*w*r
        tkk=4.5*(v*v+u*a)+8*(r*r+w*l)
        H=f*t/4.
        H1=(p*t+f*tk)/4.
        H2=(k*f*t+2*p*tk+f*tkk)/4.
        dv=f*v;dd=p*v+f*a
        L4=-dv*dv*(p*p+.75)/4.
        L0=L4-dv*dv/8.
        L41=-dv*(dd*(p*p+.75)+dv*p*k*f)/2.
        L01=L41-dv*dd/4.
        M=.5*f*dv*(1.5*u+2*p*w)
        M1=.5*(p*dv+f*dd)*(1.5*u+2*p*w)+.5*f*dv*(1.5*v+2*k*f*w+2*p*r)
        return H,H1,H2,M,M1,L4,L41,L0,L01
    def data(x):
        f,p,_,_,F,G=g(x)
        return f,p,rate(x,q),F,G
    def end(u):
        return aa/u+bb*u,q*(aa/u-bb*u),q*q,Ft*u*u,-2*q*Ft*u*u
    ga,gw=np.polynomial.legendre.leggauss(48)
    ga=(ga+1.)/2.;gw=gw*ga**3/(2.*q)
    def regular(u):
        f,p,k,F,G=end(u*ga)
        H,_,_,M,_,L4,*_=forcing(f,p,k,F,G)
        return -16.*(gw@(k*f*H-L4-q*M))
    def second(x,y):
        f,p,k,F,G=data(x)
        H,H1,_,M,_,L4,_,L0,_=forcing(f,p,k,F,G)
        d,w,d0,w0,h=y
        return w-4*M,16.*(k*(d+f*H)-L4),w0,16.*k*d0,L0-p*H1
    sc=solve_ivp(second,(0.,T),[0.,0.,1.,0.,0.],rtol=4.e-13,atol=5.e-16,method='DOP853',max_step=min(widths)/6,dense_output=True)
    d,w,d0,w0,h=sc.y[:,-1]
    dinit=(regular(1.)-w-4*q*d)/(w0+4*q*d0)
    dtail=d+dinit*d0
    log("FOURTH",D0=dinit,den=w0+4*q*d0,D1=dtail,h1=h)
    def flow(x,y):
        u=np.exp(-q*x)
        f,p,k,F,G=end(u)
        H,H1,_,M,_,_,_,L0,_=forcing(f,p,k,F,G)
        return -4.*q*y[0]+regular(u)-4.*M,L0-p*H1
    ec=solve_ivp(flow,(0.,18./q),[dtail,h],rtol=4.e-13,atol=2.e-20,method='DOP853',dense_output=True,max_step=.05/q)
    assert ec.success and sc.success
    def correction(f,p,k,F,G,t,tail):
        H,H1,H2,M,M1,L4,L41,L0,L01=forcing(f,p,k,F,G)
        if tail:
            D,h=ec.sol(-np.log(t)/q)
            W=regular(t)-4.*q*D
        else:
            d,w,d0,w0,h=sc.sol(t)
            D=d+dinit*d0;W=w+dinit*w0
        D1=W-4*M
        D2=16.*(k*(D+f*H)-L4)-4*M1
        V=D/f;V1=(D1-p*V)/f;V2=(D2-2*p*V1-k*f*V)/f
        J=H+V;J1=H1+V1;J2=H2+V2
        def arc(u,v,w):
            m=f*f/np.hypot(1.,p)
            return u,m*v,m*m*(w+v*(2*p/f-p*k*f/(1+p*p)))
        return [*arc(-H,-H1,-H2),*arc(h,L0-p*H1,L01-k*f*H1-p*H2),
                *arc(J,J1,J2),*arc(-V/4.,-V1/4.,-V2/4.),
                *arc(p*J-W/16.,L4+p*J1,L41+k*f*J1+p*J2)]
    def value(target):
        if target<=S0:
            t=brentq(lambda p:g(p)[3]-target,0.,T,xtol=1.e-15)
            f,fp,Z,S,F,G=g(t)
            k=rate(t,q)
        else:
            y=brentq(lambda p:r.sol(p)[0]-target,0.,1.,xtol=1.e-15)
            u=1.-y
            f=aa/u+bb*u;fp=q*(aa/u-bb*u)
            Z=Zt+(1.-u*u)/(2.*q*(aa+bb)*(aa+bb*u*u))
            k=q*q
            F=Ft*u*u
            G=-2.*q*F
        Fp=G
        G=np.hypot(1.,fp)
        curv=k*(f/G)**3
        a0=F/(3.*f);c0=fp*a0-Fp/12.
        a1=(Fp*f-F*fp)/(3.*G)
        a2=(f*f/G)*(k*f*F/G-a1*fp*k*f/(G*G))
        c1=fp*a1;c2=k*(f**3)*a1/G+fp*a2
        return [1./f,Z,-fp/G,1./G,-curv/G,-curv*fp/G,a0,a1,a2,c0,c1,c2,*correction(f,fp,k,F,Fp,t if target<=S0 else u,target>S0)]
    Ajet=np.asarray([value(s) for s in L*tgrid]).T
    rho,z,a1,b1,a2,b2,U0,U1,U2,W0,W1,W2=Ajet[:12]
    extra=Ajet[12:]
    A=np.array([np.cos(angles),np.sin(angles),np.zeros_like(angles)])[:,None,:]
    B=np.array([-np.sin(angles),np.cos(angles),np.zeros_like(angles)])[:,None,:]
    X=np.array([Y[None,:,None]*U for Y,U in zip([rho,a1,rho,a2,a1,-rho],[A,A,B,A,B,A])])
    X[0,2]=z[:,None];X[1,2]=b1[:,None];X[3,2]=b2[:,None]
    def wave(nrad,ntheta):
        U=[U0,U1,U2][nrad][:,None]
        W=[W0,W1,W2][nrad][:,None]
        def f(j):
            return (j**ntheta)*np.cos(j*angles+ntheta*pi/2)
        def g(j):
            return (j**ntheta)*np.sin(j*angles+ntheta*pi/2)
        return np.array([U*(.75*f(1)+.25*f(3)),U*(-.75*g(1)+.25*g(3)),W*f(2)])
    K=np.array([wave(i,j) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
    e=max(abs(dot(X[1],K[1])).max(),abs(dot(X[1],K[2])+dot(X[2],K[1])).max(),abs(dot(X[2],K[2])).max())
    log("INFINITESIMAL",strain=e,gap=K[0,0,0,0]-K[0,1,0,-1])
    assert e<5.e-11
    def wave2(i,j):
        a,h,u,v,z=extra[i::3,None,:].reshape(5,-1,1)
        def f(k):return k**j*np.cos(k*angles+j*pi/2)
        def g(k):return k**j*np.sin(k*angles+j*pi/2)
        return np.array([a*f(1)+.5*(u+v)*f(5)+.5*(u-v)*f(3),
                 a*g(1)+.5*(u+v)*g(5)-.5*(u-v)*g(3),
                 h*f(0)+z*f(4)])
    V=np.array([wave2(i,j) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
    Q=gram(K)
    e2=max(abs(dot(X[1],V[1])*2+Q[0]).max(),abs(dot(X[1],V[2])+dot(X[2],V[1])+Q[1]).max(),abs(dot(X[2],V[2])*2+Q[2]).max())
    log("QUADRATIC",strain=e2,gap=V[0,0,0,0]-V[0,1,0,-1])
    assert e2<1.e-9
    for u in [.001,.002,.004,.008,.016,.032,.064,.08,.096,.12]:
        Y=X+u*K+u*u*V
        Z=gram(X)
        a,b,c,s,t=pencil(Z,gram(Y)-Z)
        log("RAW_JET",u=u,peak=max(s.max(),-t.min()),gap=Y[0,0,0,0]-Y[0,1,0,-1])
    return X,L,K,V
from types import SimpleNamespace
from math import pi
def prepare(cfg):
    m=cfg["m"];h=cfg["h"];sub=cfg["sub"]
    global target_index,refC,lock
    lock=cfg["freeze"]
    knots=np.linspace(0.,1.,h+1)
    Q=np.linspace(0.,1.,8193)
    cdf=np.cumsum(1.+sum(4.3*np.exp(-((Q-r)/w)**2) for r,w in ((.06735,.043),(.23661,.044),(.51370,.049))))
    knots=np.interp(knots,(cdf-cdf[0])/(cdf[-1]-cdf[0]),Q)
    grid=(knots[:-1,None]+np.outer(np.diff(knots),np.arange(sub)/sub)).ravel()
    aknots=np.linspace(0.,pi/2,m+1)
    aknots=aknots-.015*np.sin(4*aknots)
    angles=np.r_[(aknots[:-1,None]+np.outer(np.diff(aknots),np.arange(sub)/sub)).ravel(),pi/2]
    X,L,mode,V2=revolution(grid,angles,cfg)
    target=0.
    target_index=int(round(target*h*cfg['sub']/keep))*keep
    log("SEED",L=L,probe=float(grid[target_index]),scale=cfg['dilation'],entry=target_index)
    shp=(len(grid),len(angles))
    N=SimpleNamespace(L=L,C=1.,radial=(1.-grid)[:,None],phi=angles,pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
    zjet=polar_rows(N)
    P=operators(knots,m,False)
    maps=[]
    # Cartesian linear horizontal polar variation with independent scale.
    r=np.polynomial.Polynomial([1.,-1.])
    w=np.polynomial.Polynomial([-.58/.33,1./.33])
    poly=10*w**3-15*w**4+6*w**5
    for j,(a,b) in enumerate(N.pairs):
        X[j]/=(N.C*N.radial)**b
        U=matrix_basis(knots,grid,a,True)/(L**a*(N.C*N.radial)**b)
        V=matrix_basis(aknots,angles,b)
        K=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format="csr")
        # Horizontal correction agrees in both Cartesian directions.
        q=(L*r*poly).deriv(a)(grid)
        q[grid<=.58]=0.
        q[grid>=.91]=(L*r).deriv(a)(grid[grid>=.91])
        p=q[:,None]/L**a/(N.C*N.radial)**b
        M=[]
        for d in range(3):
            C=np.zeros((*shp,6))
            C[:,:,5]=V2[j,d]/(N.C*N.radial)**b
            C[:,:,4]=mode[j,d]/(N.C*N.radial)**b
            if d==2:C[:,:,:3]=zjet[j]
            else:C[:,:,3]=p*np.cos(angles+(b-d)*pi/2)
            A=sp.hstack((K@P[d],sp.csr_matrix(C.reshape(-1,6))),format="csr")
            A.eliminate_zeros();M.append(A)
        maps.append(M)
    refC=dot(X[2],X[2])[:,0:1]
    return X,maps,knots,grid,angles,L

def apply(M,x,S):
    return np.array([[(a@x).reshape(S) for a in row] for row in M])

def build(F,R,goal,price,bias):
    global scales,keep
    X,U,V,A,B,C=F
    a,b,c=dot(U,U),dot(U,V),dot(V,V)
    det=a*c-b*b
    if np.min(det)<1.e-8:raise ValueError('immersion')
    N=cross(V,U)/np.sqrt(det)
    A0=np.full((a.shape[0],1),np.mean(a[::keep,::keep]))
    C0=c[:,::keep].mean(axis=1,keepdims=True)
    if lock:
        A0[:]=1.
        C0=refC
    errs=np.array([a/A0-1.,np.sqrt(2.)*b/np.sqrt(A0*C0),c/C0-1.])
    eig=normop(errs)
    r=np.sqrt(dot(X,X))
    support=dot(N,X)
    l,m,n,hi,lo=pencil((a,b,c),[-dot(N,Z) for Z in (A,B,C)])
    radius=float(np.max(r))
    curv=float(max(hi.max(),-lo.min()))
    p,q=np.unravel_index(np.argmax(eig),eig.shape)
    dz=X[2,target_index,0]-X[2,target_index,-1]
    dr=X[0,target_index,0]-X[1,target_index,-1]
    gap=dr
    hp=X[0,target_index,0]*X[1,target_index,-1]
    cp=X[2,target_index,0]*X[2,target_index,-1]
    Ht=X[2,-1,0]
    ratio=.5*gap/radius
    H=np.maximum(hi*R-4.982,0.)
    G=np.maximum(-lo*R-4.982,0.)
    W=np.maximum(r-R,0.)
    Z=np.maximum(-1.25*R-support,0.)
    # Separate linearized last two quantities from the current maximum.
    norm=lambda x:float(np.sum(x*x))
    eq=norm(errs*scales)+len(a[0])*(C0[0,0]-1.)**2
    gg=max(0.,goal*2*R-gap)
    wc,wr,wg,ws=price
    cost=eq+wc**2*(norm(H)+norm(G))+wr**2*norm(W)+wg**2*gg**2+ws**2*norm(Z)
    data=dict(gap=float(gap),dr=dr,dz=dz,hm=hp,cm=cp,hp=Ht,diameter=2.*radius,marked=float(ratio),curvature=curv,
       reachlocal=.5/(curv*radius),support=float(support.min()),peak=float(eig.max()),
       arg=[int(p),int(q)],rms=float(np.sqrt(np.mean(eig**2))),rate=float(np.sqrt(np.mean(errs**2))),
       cost=float(cost),R=float(R),meridian=float(a[:,0].min()),waist=float(np.sqrt(C0[0,0])))
    return data,(a,b,c,det,N,l,m,n,hi,lo,r,support,A0,C0,errs,gap)

def normal(M,F,R,aux,goal,price,Reg,mu):
    wc,wr,wg,ws=price
    X,U,V,A,B,C=F
    a,b,c,det,N,l,m,n,hi,lo,r,support,A0,C0,err,gap=aux
    h,w=a.shape
    nm=M[0][0].shape[1]
    ncol=nm+1+h*2
    E=sp.eye(h,format="csr")
    S=sp.kron(E,np.ones((w,1)),format='csr')
    O=sp.csr_matrix(S.shape)
    def cols(P,Q,T):
        return sp.hstack([P,sp.csr_matrix((P.shape[0],1)),Q,T],format='csr')
    def bilinear(j,k,T):
        return sum(P.multiply(t.ravel()[:,None]) for P,t in zip(M[j],T)).tocsr()
    J0=bilinear(1,0,2*U/A0)
    J2=bilinear(2,0,2*V/C0)
    J1=bilinear(1,0,V*np.sqrt(2./(A0*C0)))+bilinear(2,0,U*np.sqrt(2./(A0*C0)))
    # Independent angle averages are auxiliary variables in the step.
    # The actual costs eliminate them by integration at each line trial.
    SA=sp.csr_matrix((np.ones(h*w),(np.arange(h*w),np.zeros(h*w,dtype=int))),shape=S.shape)
    sub=S.copy();sub.data[:w]=0.
    if lock:SA=O;sub=O
    J=sp.vstack([cols(J0,-SA,O),cols(J1,O,O),cols(J2,O,-sub)],format="csr")
    J=J.multiply(np.tile(scales.ravel(),3)[:,None]).tocsr()
    J.eliminate_zeros()
    e=err.copy()
    e[2,0]+=C0[0,0]-1.
    e*=scales
    scale=F.shape[-1]*F.shape[-2]
    P=sp.block_diag((mu*Reg,sp.diags(np.r_[mu*scale*.005,np.full(2*h,1.e-9)])),format="csr")
    H=J.T@J+P
    b0=-J.T@e.ravel()
    constraints=[];vals=[]
    def attach(T,g,rs,k):
        m=T.shape[0]
        Z=sp.hstack((k*T,sp.csr_matrix(k*np.broadcast_to(rs,(m,))[:,None]),sp.csr_matrix((m,2*h))),format="csr")
        Z.eliminate_zeros()
        constraints.append(Z);vals.append(k*np.broadcast_to(g,(m,)))
    i=target_index
    f=i*w;g=f+w-1
    dz=X[2,i,0]-X[2,i,-1]
    dr=X[0,i,0]-X[1,i,-1]
    if gap<1.e-8:co,si=1.,0.
    else:co,si=dr/gap,dz/gap
    attach(co*(M[0][1][g]-M[0][0][f])+si*(M[0][2][g]-M[0][2][f]),2*R*goal-gap,2*goal,wg)
    mask=r>R-.012
    if mask.any():
        L=sum(P[mask.ravel()].multiply(z[:,None]) for P,z in zip(M[0],X[:,mask]/r[mask]))
        attach(L,r[mask]-R,-1.,wr)
    mask=support< -1.25*R+.05
    if mask.any():
        I=dot(X,U);K=dot(X,V)
        uu=(c*I-b*K)/det;vv=(a*K-b*I)/det
        rows=[-N[:,mask],N[:,mask]*uu[mask],N[:,mask]*vv[mask]]
        L=sum(P[mask.ravel()].multiply(z[:,None]) for mats,T in zip(M,rows) for P,z in zip(mats,T))
        attach(L,-1.25*R-support[mask],-1.25,ws)
    for sign,T in [(1,hi),(-1,lo)]:
        hit=sign*R*T>4.869
        if not hit.any():continue
        theta=.5*np.arctan2(np.sqrt(2.)*m[hit],(l-n)[hit])
        if sign<0:theta+=.5*pi
        aa=a[hit];bb=b[hit];cc=c[hit];dd=det[hit]
        y=np.sin(theta)*np.sqrt(aa/dd)
        x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
        G=x*x*A[:,hit]+2*x*y*B[:,hit]+y*y*C[:,hit]
        u=U[:,hit];v=V[:,hit];normal=N[:,hit]
        I=dot(u,G);K=dot(v,G)
        t=x*u+y*v
        ru=(cc*I-bb*K)/dd*normal-2*x*T[hit]*t
        rv=(aa*K-bb*I)/dd*normal-2*y*T[hit]*t
        Vals=[ru,rv,-x*x*normal,-2*x*y*normal,-y*y*normal]
        L=sum(P[hit.ravel()].multiply((R*sign*z)[:,None]) for mats,W in zip(M[1:],Vals) for P,z in zip(mats,W))
        attach(L,sign*R*T[hit]-4.982,sign*T[hit],wc)
    D=sp.vstack(constraints,format="csr")
    vals=np.concatenate(vals)
    DT=D.T.tocsr()
    work=factor(H+DT@D+sp.eye(ncol,format='csr')*1.e-14)
    # prox of the squared positive parts on the scale of the least squares
    z=vals.copy()
    for it in range(17):
        y=np.minimum(z,.5*z)
        d=work(b0+DT@(2*y-z-vals))
        z+=1.68*(D@d+vals-y)
    dF=apply(M,d[:nm],a.shape)
    aa,bb,cc=gram(dF)
    quad=np.array([aa/A0,np.sqrt(2./(A0*C0))*bb,cc/C0])
    lift=work(-J.T@(quad*scales).ravel())
    return d[:nm],d[nm],lift[:nm],lift[nm]

def costing(grid,angles):
    return 1.+.25*np.sin(angles[None,:]*4)**2+0.*grid[:,None]

def main():
    global keep,scales
    keep=1
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
    started=time.monotonic()
    base,M,knots,grid,angles,L=prepare(cfg)
    scales=costing(grid,angles)
    P=0.
    for c,row in zip(cfg["weights"],M):
        for V in row:P=P+c*(V.T@V)
    shape=base.shape[2:];x=np.zeros(M[0][0].shape[1]);Y=base.copy()
    R=float(np.sqrt(dot(Y[0],Y[0])).max())
    log("START",n=len(x),L=L,initial=build(Y,R,.15,[1.]*4,0)[0],seconds=time.monotonic()-started)
    for j,(goal,w,mu,nsteps) in enumerate(cfg["schedule"]):
        price=[max(.00045,w*.88),max(.085,w*12),w*15.,max(.015,w*4.)]
        for z in range(nsteps):
            d,a=build(Y,R,goal,price,0)
            u,r,v,s=normal(M,Y,R,a,goal,price,P,mu)
            order=max(1.,float(np.sqrt(np.max(dot(apply(M,u,shape)[0],apply(M,u,shape)[0])))/.18))
            best=d["cost"];step=0.
            for t in [1.,.7,.49,.315,.187,.11,.06,.033,.018,.01,.005,.0025,.0012]:
                t=t/order
                trial=x+t*u+t*t*v
                F=base+apply(M,trial,shape)
                rh=R+t*r+t*t*s
                try:q=build(F,rh,goal,price,0)[0]
                except ValueError:continue
                if q["meridian"]<.16:continue
                if q["cost"]<best:
                    best=q["cost"];step=t;record=(trial,rh,F,q)
                    if best<.93*d["cost"]:break
                elif step!=0.:break
            if step:
                x,R,Y,d=record
                mu=max(mu*.64,1.e-11) if step>=.7 else (min(.004,mu*3.) if step<.16 else mu)
            else:mu=min(.004,mu*6.)
            if z%5==0:log("CLIMB",block=j,it=z,goal=goal,step=step,mu=mu,price=w,detail=d,seconds=time.monotonic()-started)
        f=dst/f"position-{j}.npz"
        np.savez_compressed(f,x=x,R=R,knots=knots)
        log('PHYSICAL',j=j,mode=float(x[-2]),secondary=float(x[-1]),goal=goal,detail=d,sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-started,memory=memory())
    del base,M,P
    keep=2
    base,M,knots,grid,angles,L=prepare(dict(cfg,sub=cfg["sub"]*keep))
    scales=costing(grid,angles)
    for j,(goal,w,_,_) in enumerate(cfg["schedule"]):
        fi=dst/f'position-{j}.npz'
        E=np.load(fi)
        X=base+apply(M,E["x"],base.shape[2:])
        price=[max(.00045,w*.88),max(.085,w*12),w*15.,max(.015,w*4.)]
        d,a=build(X,float(E['R']),goal,price,0)
        ii,jj=d['arg']
        log("HOLD",j=j,detail=d,at=[float(grid[ii]),float(angles[jj])],sites=int(np.prod(base.shape[2:])),
            seconds=time.monotonic()-started,memory=memory())
if __name__=="__main__":main()
