
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):
    if tag!='CLIMB':print(tag,json.dumps(dict(kw,branch=branchid)),flush=True)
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
    # X(-s,t)=Y(s,pi/2-t), Y(-s,t)=X(s,pi/2-t), Z(-s,t)=-Z(s,pi/2-t)
    h=len(knots)-1;m=waves
    index={};traces=[]
    for axis in range(3):
        r=[];c=[];w=[]
        for i in range(-2,h+3):
            if i>=h:continue
            for j in range(-2,m+3):
                if axis==2:
                    f=(abs(j) if j<=m else 2*m-j,1)
                else:f=eliminate(j,m,axis==1)
                if f is None:continue
                k,t=f;a=axis
                if i<0 or i==0 and (a==1 or a==2 and 2*k>m):
                    if a<2:a=1-a
                    else:t=-t
                    k=m-k
                if i==0 and a==2 and 2*k==m:continue
                col=index.setdefault((abs(i),a,k),len(index))
                c.append(col);r.append((i+2)*(m+5)+j+2);w.append(t)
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

import subprocess,os,tempfile
from types import SimpleNamespace
from math import pi
def revolution(tgrid,angles,cfg):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    a,t,b,w,Q=cfg["seeds"][branchid][:5]
    l=branchid==3
    delta=cfg['transition']
    e=t/a
    T=e+w/abs(b)
    cut=T
    if l:T+=cfg['seeds'][branchid][5]/.311
    Lend=T+delta
    def smooth(x):
        s=min(1.,max(0.,.5+x/(2.*delta)))
        return s**4*(35.-84.*s+70.*s*s-20.*s**3)
    def K(x,q):
        out=a*a+(-b*b-a*a)*smooth(x-e)
        if l:return out+(b*b-.311**2)*smooth(x-cut)+(q*q+.311**2)*smooth(x-T)
        return out+(q*q+b*b)*smooth(x-T)
    def step(q):
        def rhs(x,v):
            f,p,z,s,y,d=v
            h=K(x,q)
            return [p,h*f,f**(-2),np.hypot(1.,p)/(f*f),2*d,2*h*y]
        g=solve_ivp(rhs,(0.,Lend),[1.,0.,0.,0.,0.,1.],rtol=3.e-13,atol=2.e-15,dense_output=True,method="DOP853",max_step=min(delta*.33,.012))
        f,p,z,s,y,v=g.sol(Lend)
        return g,v+q*y
    q=brentq(lambda p:step(p)[1],Q*.72,Q*1.28,xtol=1.e-14)
    g,miss=step(q)
    f,fp,Zt,S0,yend,dend=g.sol(Lend)
    aa=(f+fp/q)/2.;bb=(f-fp/q)/2.
    assert aa>0.
    def tail(y,v):
        u=1.-y
        return [np.hypot(u,q*(aa-bb*u*u))/(q*(aa+bb*u*u)**2)]
    r=solve_ivp(tail,(0.,1.),[S0],rtol=2.e-13,atol=2.e-15,dense_output=True,method='DOP853',max_step=.01)
    L=float(r.sol(1.)[0])
    def value(target):
        if target<=S0:
            x=brentq(lambda p:g.sol(p)[3]-target,0.,Lend,xtol=1.e-15)
            f,fp,Z,S,Y,V=g.sol(x)
            k=K(x,q)
        else:
            y=brentq(lambda p:r.sol(p)[0]-target,0.,1.,xtol=1.e-15)
            u=1.-y
            f=aa/u+bb*u;fp=q*(aa/u-bb*u)
            Z=Zt+(1.-u*u)/(2.*q*(aa+bb)*(aa+bb*u*u))
            k=q*q;Y=yend*u*u;V=-q*Y
        G=np.hypot(1.,fp)
        curv=k*(f/G)**3
        A=Y/(3.*f);C=fp*A-V/6.
        return [1./f,Z,-fp/G,1./G,-curv/G,-curv*fp/G,A,C]
    rho,z,a1,b1,a2,b2,U,V=np.asarray([value(s) for s in L*tgrid]).T
    A=np.array([np.cos(angles),np.sin(angles),np.zeros_like(angles)])[:,None,:]
    B=np.array([-np.sin(angles),np.cos(angles),np.zeros_like(angles)])[:,None,:]
    X=np.array([Y[None,:,None]*W for Y,W in zip([rho,a1,rho,a2,a1,-rho],[A,A,B,A,B,A])])
    X[0,2]=z[:,None];X[1,2]=b1[:,None];X[3,2]=b2[:,None]
    j=0
    if branchid==2:
        X[0]=np.array([np.cos(tgrid*pi/2)[:,None]*np.cos(angles),np.cos(tgrid*pi/2)[:,None]*np.sin(angles),.69*np.sin(tgrid*pi/2)[:,None]*np.ones_like(angles)])
        L=pi/2
        X[1]=np.array([-np.sin(tgrid*pi/2)[:,None]*np.cos(angles),-np.sin(tgrid*pi/2)[:,None]*np.sin(angles),.69*np.cos(tgrid*pi/2)[:,None]*np.ones_like(angles)])
        X[2]=np.array([-X[0,1],X[0,0],np.zeros_like(X[0,2])])
        X[3]=-X[0]
        X[4]=np.array([-X[1,1],X[1,0],np.zeros_like(X[0,2])])
        X[5]=np.array([-X[0,0],-X[0,1],np.zeros_like(X[0,2])])
    global station,direction
    station=tgrid[j]
    direction=np.array([0.,0.,-1.])
    log("ORIGIN",oblate=bool(branchid==2),q=q,miss=miss,station=station,L=L,focal=1./(2.*np.hypot(rho,z).max()*np.maximum(abs(a2/b1),1./np.hypot(rho,rho*a1/b1)).max()),gain=np.hypot(U[j],V[j])/np.hypot(rho,z).max(),angular=U[j],height=V[j],switches=[g.sol(e)[3]/L,g.sol(T)[3]/L])
    return X,L
def prepare(cfg):
    m=cfg["m"];h=cfg["h"];sub=cfg["sub"]
    knots=np.linspace(0.,1.,h+1)
    grid=(knots[:-1,None]+np.outer(np.diff(knots),np.arange(sub)/sub)).ravel()
    b=np.linspace(0.,pi/2,m+1)
    aknots=b-.142*np.sin(4*b)-.016*np.sin(8*b)
    assert np.max(abs(aknots+aknots[::-1]-pi/2))<1.e-14
    angles=np.r_[(aknots[:-1,None]+np.outer(np.diff(aknots),np.arange(sub)/sub)).ravel(),pi/2]
    assert np.max(abs(angles+angles[::-1]-pi/2))<1.e-14
    X,L=revolution(grid,angles,cfg)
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
            C=np.zeros((*shp,4))
            if d==2:C[:,:,:3]=zjet[j]
            else:C[:,:,3]=p*np.cos(angles+(b-d)*pi/2)
            A=sp.hstack((K@P[d],sp.csr_matrix(C.reshape(-1,4))),format="csr")
            A.eliminate_zeros();M.append(A)
        maps.append(M)
    assert np.max(abs(X[0,:,0,0]-np.array([1.,0.,0.])))<2.e-4
    return X,maps,knots,grid,angles,L

def apply(M,x,S):
    return np.array([[(a@x).reshape(S) for a in row] for row in M])

def cap(ijk):
    return klimit+(2.75-klimit)*np.minimum(1.,current_grid[:,None]/kwidth)**2+0*ijk
def labels(X):
    v,w=X.shape[1:]
    i=int(np.argmin(abs(current_grid-station)))
    j=int(round(azimuth*(w-1)))
    g=X[:,i,j]-X[[1,0,2],i,w-1-j]
    if np.linalg.norm(g)<1.e-9:return i,j,direction*1.e-11,1.e-11
    return i,j,g,np.linalg.norm(g)
def build(F,R,goal,price,bias):
    global scales,keep
    X,U,V,A,B,C=F
    a,b,c=dot(U,U),dot(U,V),dot(V,V)
    det=a*c-b*b
    if np.min(det)<1.e-8:raise ValueError('immersion')
    N=cross(V,U)/np.sqrt(det)
    A0=a[:,::keep].mean(axis=1,keepdims=True)
    C0=c[:,::keep].mean(axis=1,keepdims=True)
    errs=np.array([a/A0-1.,np.sqrt(2.)*b/np.sqrt(A0*C0),c/C0-1.])
    eig=normop(errs)
    r=np.sqrt(dot(X,X))
    support=dot(N,X)
    l,m,n,hi,lo=pencil((a,b,c),[-dot(N,Z) for Z in (A,B,C)])
    radius=float(np.max(r))
    curv=float(max(hi.max(),-lo.min()))
    p,q=np.unravel_index(np.argmax(eig),eig.shape)
    ii,jj,delta,gap=labels(X)
    ratio=.5*gap/radius
    H=np.maximum(hi*R-4.982,0.)
    G=np.maximum(-lo*R-4.982,0.)
    W=np.maximum(r-R,0.)
    Z=np.maximum((-.22)*R-support,0.)
    # Separate linearized last two quantities from the current maximum.
    norm=lambda x:float(np.sum(x*x))
    eq=norm(errs*scales)+len(a[0])*(C0[0,0]-1.)**2
    gg=max(0.,goal*2*R-gap)
    wc,wr,wg,ws=price
    gauss=hi*lo
    crest=np.maximum(-gauss-cap(gauss),0.)*(current_grid[:,None]<.24)
    cost=eq+kw**2*norm(crest)+wc**2*(norm(H)+norm(G))+wr**2*norm(W)+wg**2*gg**2+ws**2*norm(Z)
    cost+=cfg_gauge**2*(norm(np.maximum(.37-a,0.))+norm(np.maximum(a-1.85,0.)))
    sel=current_grid<.22
    prices=np.sqrt(dot(X-X[[1,0,2],:,::-1],X-X[[1,0,2],:,::-1]))
    H=X[2]*X[2,:,::-1]
    hh=dot(X[:2],X[[1,0],:,::-1])
    prices[(hh+2*H<0.)|(hh<0.)]=0.
    # Improper rotations must simultaneously fit the waist and a near-polar exchange orbit.
    r0=X[0,0,0]
    b0=r0*r0+2*X[2,0,0]**2
    z0=H[-1,0]
    imp=np.sqrt(4*b0*max(0.,z0)/(b0+2*max(0.,z0)))
    ai,aj=np.unravel_index(prices.argmax(),r.shape)
    data=dict(low=min(imp,float(prices.max()))/(2*radius),barrier=imp/(2*radius),waistr=float(r0),waistz=float(X[2,0,0]),polar=float(z0),sign=float(X[2,ii,jj]*X[2,ii,w-1-jj]) if (w:=X.shape[-1]) else 0.,markedAt=[station,azimuth],best=float(prices.max()/(2*radius)),
       witness=[float(current_grid[ai]),float(aj/(prices.shape[1]-1))],
       horizontal=float(delta[0]),vertical=float(delta[2]),
       xy=float(delta[1]),waistgap=float(X[0,0,0]-X[1,0,-1]),leastK=float(gauss[sel].min()),waistKm=float(gauss[0].min()),waistKp=float(gauss[0].max()),whereK=float(current_grid[np.argmin(gauss[sel].min(axis=1))]),gap=float(gap),diameter=2.*radius,marked=float(ratio),curvature=curv,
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
    sub=S.copy();sub.data[:w]=0.
    J=sp.vstack([cols(J0,-S,O),cols(J1,O,O),cols(J2,O,-sub)],format="csr")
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
    ii,jj,delt,den=labels(X)
    row=sum((M[0][b][w*ii+w-1-jj]-M[0][k][w*ii+jj])*(delt[k]/den) for k,b in enumerate([1,0,2]))
    attach(row,2*R*goal-gap,2*goal,wg)
    # The two-sided soft meridian speed cost, differentiated in actual
    # position coordinates. Use every meridian and azimuth in the train set.
    for sg,cut in [(1.,1.85),(-1.,.37)]:
        fast=sg*(a-cut)>-.09
        if fast.any():
            row=sum(P[fast.ravel()].multiply((sg*2*z)[:,None]) for z,P in zip(U[:,fast],M[1]))
            attach(row,sg*(a[fast]-cut),0.,cfg_gauge)
    mask=r>R-.012
    if mask.any():
        L=sum(P[mask.ravel()].multiply(z[:,None]) for P,z in zip(M[0],X[:,mask]/r[mask]))
        attach(L,r[mask]-R,-1.,wr)
    mask=support<(-.22)*R+.05
    if mask.any():
        I=dot(X,U);K=dot(X,V)
        uu=(c*I-b*K)/det;vv=(a*K-b*I)/det
        rows=[-N[:,mask],N[:,mask]*uu[mask],N[:,mask]*vv[mask]]
        L=sum(P[mask.ravel()].multiply(z[:,None]) for mats,T in zip(M,rows) for P,z in zip(mats,T))
        attach(L,(-.22)*R-support[mask],-.22,ws)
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
    # At a coincident eigenvalue the sum of the two cofactors is intrinsic.
    hit=(-(hi*lo)>cap(hi)-.13)&(current_grid[:,None]<.24)
    if hit.any() and kw>0:
        aa=a[hit];bb=b[hit];cc=c[hit];dd=det[hit]
        normal=N[:,hit];u=U[:,hit];v=V[:,hit];G=hi[hit]*lo[hit]
        da=-dot(normal,A[:,hit]);db=-dot(normal,B[:,hit]);dc=-dot(normal,C[:,hit])
        T=(dc*A[:,hit]-2*db*B[:,hit]+da*C[:,hit])/dd
        I=dot(T,u);K=dot(T,v)
        ru=(cc*I-bb*K)/dd*normal-2*G*(cc*u-bb*v)/dd
        rv=(aa*K-bb*I)/dd*normal-2*G*(aa*v-bb*u)/dd
        Vals=[ru,rv,-dc*normal/dd,2*db*normal/dd,-da*normal/dd]
        D1=sum(P[hit.ravel()].multiply(-z[:,None]) for mats,W in zip(M[1:],Vals) for P,z in zip(mats,W))
        attach(D1,-G-cap(hi)[hit],0.,kw)
    D=sp.vstack(constraints,format="csr")
    vals=np.concatenate(vals)
    DT=D.T.tocsr()
    work=factor(H+DT@D+sp.eye(ncol,format='csr')*1.e-14)
    # prox of the squared positive parts on the scale of the least squares
    z=vals.copy()
    for it in range(29):
        y=np.minimum(z,.5*z)
        d=work(b0+DT@(2*y-z-vals))
        z+=1.68*(D@d+vals-y)
    dF=apply(M,d[:nm],a.shape)
    aa,bb,cc=gram(dF)
    quad=np.array([aa/A0,np.sqrt(2./(A0*C0))*bb,cc/C0])
    lift=work(-J.T@(quad*scales).ravel())
    return d[:nm],d[nm],lift[:nm],lift[nm]

def costing(grid,angles):
    a=np.exp(-grid[:,None]/.021)
    b=np.exp(-np.minimum(angles[None,:],pi/2-angles[None,:])/.132)
    return 1.+.25*a+.3*b

def main(index):
    global keep,scales,current_grid,kw,kwidth,klimit,cfg_gauge,azimuth,station,branchid
    branchid=index
    keep=1
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
    station,azimuth=.25,0.
    cfg_gauge=cfg['soft']
    started=time.monotonic()
    base,M,knots,grid,angles,L=prepare(cfg)
    current_grid=grid
    kw,kwidth,klimit=0.,.04,2.13
    scales=costing(grid,angles)
    P=0.
    for c,row in zip(cfg["weights"],M):
        for V in row:P=P+c*(V.T@V)
    shape=base.shape[2:];x=np.zeros(M[0][0].shape[1]);Y=base.copy()
    R=float(np.sqrt(dot(Y[0],Y[0])).max())
    log("START",n=len(x),L=L,initial=build(Y,R,.15,[1.]*4,0)[0],seconds=time.monotonic()-started)
    for j,(goal,w,mu,nsteps) in enumerate(cfg["schedule"]):
        # increase damping if this phase has almost stopped
        stagnant=0
        kw,kwidth,klimit=cfg['cap'][j]
        price=[max(.027,w*2.4),max(.1,w*9),w*24.,max(.015,w*4.)]
        for z in range(nsteps):
            d,a=build(Y,R,goal,price,0)
            u,r,v,s=normal(M,Y,R,a,goal,price,P,mu)
            order=max(1.,float(np.sqrt(np.max(dot(apply(M,u,shape)[0],apply(M,u,shape)[0])))/.05))
            best=d["cost"];step=0.
            for t in [1.,.7,.49,.315,.187,.11,.06,.033,.018,.01,.005,.0025,.0012]:
                t=t/order
                trial=x+t*u+t*t*v
                F=base+apply(M,trial,shape)
                rh=R+t*r+t*t*s
                try:q=build(F,rh,goal,price,0)[0]
                except ValueError:continue
                if q["meridian"]<.035:continue
                if q["cost"]<best:
                    best=q["cost"];step=t;record=(trial,rh,F,q)
                    if best<.93*d["cost"]:break
                elif step!=0.:break
            if step:
                x,R,Y,d=record
                mu=max(mu*.64,1.e-11) if step>=.7 else (min(.004,mu*3.) if step<.16 else mu)
            else:mu=min(.004,mu*6.)
            stagnant=stagnant+1 if step==0 else 0
            if stagnant>=6:break
            if z%5==0:log("CLIMB",block=j,it=z,goal=goal,step=step,mu=mu,price=w,detail=d,seconds=time.monotonic()-started)
        f=dst/f"position-{index}-{j}.npz"
        np.savez_compressed(f,x=x,R=R,knots=knots)
        log('PHYSICAL',j=j,goal=goal,detail=d,sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-started,memory=memory())
    del base,M,P
    keep=2
    base,M,knots,grid,angles,L=prepare(dict(cfg,sub=cfg["sub"]*keep))
    current_grid=grid
    kw,kwidth,klimit=0.,.04,2.13
    scales=costing(grid,angles)
    for j,(goal,w,_,_) in enumerate(cfg["schedule"]):
        fi=dst/f'position-{index}-{j}.npz'
        E=np.load(fi)
        X=base+apply(M,E["x"],base.shape[2:])
        kw,kwidth,klimit=cfg['cap'][j]
        price=[max(.027,w*2.4),max(.1,w*9),w*24.,max(.015,w*4.)]
        d,a=build(X,float(E['R']),goal,price,0)
        ii,jj=d['arg']
        log("HOLD",j=j,detail=d,at=[float(grid[ii]),float(angles[jj])],sites=int(np.prod(base.shape[2:])),
            seconds=time.monotonic()-started,memory=memory())
if __name__=="__main__":
    import concurrent.futures
    with concurrent.futures.ProcessPoolExecutor(3) as pool:
        list(pool.map(main,range(4)))
