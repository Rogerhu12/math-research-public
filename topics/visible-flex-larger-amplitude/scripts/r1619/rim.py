"""True dihedral annulus x in [0,4], q-frame with three angles and a measured elliptic cap rim."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['CAP_JET'])
B,L,e=.5704,.2415,.332
K=np.array([1.4375,.546,.502,.565,1.])
def pot(x):
    t=np.tanh(x);w=t*t
    def b(c):
        n=len(c)-1
        return sum(math.comb(n,j)*a*w**j*(1-w)**(n-j) for j,a in enumerate(c))
    P=B*t*w*b(K)
    Q=B*(1-w)*(1.5*w*b(K)+w*w*b(4*np.diff(K)))-P*P
    return P,Q
def rhs(x,y):
    P,Q=pot(x)
    return (y[1],-Q*y[0],-2*P,L/y[0]**2)
ode=solve_ivp(rhs,[0,55],[1.,0.,0.,0.],method='DOP853',rtol=5.e-14,atol=5.e-15,dense_output=True)
assert ode.success


import zipfile,io
with zipfile.ZipFile('cap.zip') as fp:
    name,=[z for z in fp.namelist() if z.endswith('disk_to_normal.json')]
    raw=fp.read(name)
    print("CAP_INPUT",name,len(raw),hashlib.sha256(raw).hexdigest())
    cap=json.loads(raw)
assert cap['X']==4
caprows=cap["stages"][-1]["rows"]

def shape(x):
    x=np.asarray(x);g,gp,lh=ode.sol(x.ravel())[:3].reshape((3,)+x.shape)
    P,Q=pot(x);r=1/g;u=gp/g;h=np.exp(lh)
    l=L*r*r;rp=-r*u;ap=-r*h*(u+2*P);eta=ap/l
    b=h*(u+P/2)/L;bp=-eta*rp
    return r,rp,l,h,r*h,ap,b,bp

def base(x,q,amp,f=None):
    r,rp,zp,h,a,ap,b,bp=shape(x) if f is None else f
    C=np.cos(2*q);S=np.sin(2*q)
    T=np.arctan(1.5*amp*h*S)
    speed=np.sqrt(r*r+e*e*S*S*(2.25*a*a+4*b*b))
    psi=np.arcsin(-2*amp*b*S/speed)
    u=rp+amp*ap*C;v=-.5*amp*ap*S;w=zp+amp*bp*C
    H=u*np.cos(T)+v*np.sin(T);K=w*np.cos(psi)-(v*np.cos(T)-u*np.sin(T))*np.sin(psi)
    assert np.min(K.real)>0
    return np.stack((T,psi,np.arctan(H/K)),axis=-1)
def known(x,q):
    r,rp,zp,h,a,ap,b,bp=shape(x)
    C=np.cos(2*q);S=np.sin(2*q)
    def vec(*xs):return np.stack(np.broadcast_arrays(*xs),axis=-1)
    U=vec(rp+e*ap*C,-e*.5*ap*S,zp+e*bp*C)
    V=vec(-e*1.5*a*S,r,-e*2*b*S)
    R=vec(-e*1.5*ap*S,rp,-e*2*bp*S)
    Q=vec(-r-3*e*a*C,-e*1.5*a*S,-4*e*b*C)
    dot=lambda f,g:np.sum(f*g,axis=-1)
    gxx=dot(U,U);gxq=dot(U,V);Q2=dot(V,V)
    A=np.sqrt(Q2);Ac=dot(V,Q)/A;Ax=dot(V,R)/A
    H=gxq/A;Hq=(dot(U,Q)+dot(R,V)-H*Ac)/A
    D=np.sqrt(gxx-H*H);Dq=(dot(U,R)-H*Hq)/D
    return A,H,D,Ax,Hq,Dq
def field(x,q,amp):
    x=np.asarray(x);xx=x[:,None]
    U=base(xx,q,amp);Uq=base(xx,q+1.e-18j,amp).imag*1.e18
    r,rp,zp,h,a,ap,b,bp=shape(x)
    P,Q=pot(x);g=-rp/r
    up=-Q-g*g;hp=-2*P*h
    w=g+P/2;wp=P*P-g*g
    hx=-(g+2*P)*a
    app=a*((g+2*P)**2-up-4*(Q+P*P))
    bpp=hp/L*(-g*(g+2*P))-h/L*(up*(g+2*P)+g*(up+4*(Q+P*P)))
    ff=shape(x)
    df=(rp,r*(g*g-up),-2*g*zp,hp,hx,app,bp,bpp)
    Ux=base(xx,q,amp,[(u+1.e-18j*v)[:,None] for u,v in zip(ff,df)]).imag*1.e18
    Uq[...,0]+=1
    return np.concatenate((U,Ux,Uq),axis=-1)

def end_target(amp):
    q=np.arange(1024)*np.pi/1024
    row,=[z for z in caprows if abs(z['alpha']-amp)<1.e-10]
    co=np.array(row['Neumann'])[:,0]
    N=co[0]+2*np.cos(np.outer(q,np.arange(1,len(co))))@co[1:]
    A,H,D,Ax,Hq,Dq=known(4.,q)
    W=field([4.],q,amp)[0]
    p=W[:,1];cp=np.cos(p)
    b=-np.arccos(-N/cp)
    Tq=(W[:,7]*np.cos(b)+(Ax-Hq)/D)/(cp*np.sin(b))
    diff=Tq-W[:,6]
    z=2*np.fft.rfft(diff).real[1:49]/len(q)
    j=2*np.arange(1,len(z)+1)
    if amp==0:z[::2]=0.
    if amp==e:
        assert max(abs(z))<1.e-5
        z[:]=0
    return j,z/j,float(np.mean(diff))


from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, vstack, eye, diags
from scipy.sparse.linalg import spsolve
def dot(a,b):return np.sum(a*b,-1)
def vec(*x):return np.stack(np.broadcast_arrays(*x),axis=-1)
def src(x,q,m):
    r,rp,zp,h,a,ap,b,bp=shape(x);P,Q=pot(x)
    z=ode.sol(x.ravel())[3].reshape(x.shape)
    u=-rp/r;up=-Q-u*u;t=2*(Q+P*P)
    rpp=r*(u*u-up);app=a*((u+2*P)**2-up-2*t)
    bpp=h/L*(2*P*u*(u+2*P)-up*(u+2*P)-u*(up+2*t))
    C=np.cos(2*q);S=np.sin(2*q)
    def V(r,a,z,b):return vec(r+m*a*C,-.5*m*a*S,z+m*b*C)
    def W(r,a,b):return vec(-1.5*m*a*S,r,-2*m*b*S)
    return np.stack((V(r,a,z,b),V(rp,ap,zp,bp),W(r,a,b),
        V(rpp,app,-2*u*zp,bpp),W(rp,ap,bp),vec(-r-3*m*a*C,-1.5*m*a*S,-4*m*b*C)))
def phase(v,j=1):
    n=len(v);k=2*np.fft.fftfreq(n,1/n)
    h=np.fft.ifft(np.fft.fft(v[:,0]+1j*v[:,1])*(1j*(k+1))**j)
    m=1j*k
    if j<0:m[0]=1.
    w=np.fft.fft(v[:,2])*m**j
    if j<0:w[0]=0
    return vec(h.real,h.imag,np.fft.ifft(w).real)
def polar(amp):
    n=1024;q=np.arange(n)*np.pi/n
    row,=[z for z in caprows if abs(z['alpha']-amp)<1.e-10]
    co=np.array(row['Neumann'])[:,0]
    N=co[0]+2*np.cos(np.outer(q,np.arange(1,len(co))))@co[1:]
    A,H,D,*_=known(4.,q);b0=field([4.],q,amp)[0]
    j,coeff,drift=end_target(amp)
    theta=b0[:,0]+np.sin(np.outer(q,j))@coeff
    p=b0[:,1];cp=np.cos(p);sp=np.sin(p)
    b=-np.arccos(-N/cp)
    S,C=np.sin(theta),np.cos(theta)
    T=vec(-cp*S,cp*C,sp)
    U=np.sin(b)[:,None]*vec(C,S,0)+np.cos(b)[:,None]*vec(sp*S,-sp*C,cp)
    X=A[:,None]*T
    Y=phase(X,-1)
    R=H[:,None]*T+D[:,None]*U
    V=phase(R);W=phase(X)
    J=src(np.array([[4.]]),q,e)[:,0]
    G=src(np.array([[4.]]),q,amp)[:,0]
    h0=np.cross(J[2],J[1])/(A*D)[:,None]
    nrm=np.cross(T,U)
    Jg=dot(h0,J[3])*dot(h0,J[5])-dot(h0,J[4])**2
    nqq=dot(nrm,W)
    assert np.max(nqq)<-.01
    nxx=(Jg+dot(nrm,V)**2)/nqq
    T0=J[2]/A[:,None];U0=(J[1]-H[:,None]*T0)/D[:,None]
    S2=dot(T0,J[3])[:,None]*T+dot(U0,J[3])[:,None]*U+nxx[:,None]*nrm
    Y[:,2]+=G[0,:,2].mean()
    delta=np.stack((Y-G[0],R-G[1],S2-G[3]))
    mismatch=np.max(abs(delta),axis=(1,2))
    print("EDGE",amp,drift,mismatch.tolist(),flush=True)
    if amp==e:
        assert mismatch[0]<1.e-6 and mismatch[1]<3.e-5 and mismatch[2]<.005
        delta*=0.
    k=2*np.arange(85)
    # explicitly project onto actual terminal mirrors.
    data=np.fft.rfft(delta,axis=1)[:,:len(k)]/n
    if amp==0:data[:,1::2]=0.
    data[:,1:]*=2
    return k,data
def project(x,q,amp):
    k,coefficients=polar(amp)
    def radial(i):
        c=np.exp(1j*np.outer(q,k))
        z=coefficients[i]
        R=z[:,0]+1j*z[:,1]
        W=z[:,0]-1j*z[:,1]
        def sample(n):
            h=.5*(c@(R*(1j*(k+1))**n)+np.conj(c)@(W.conj()*(1j*(1-k))**n))
            return vec(h.real,h.imag,(c@(z[:,2]*(1j*k)**n)).real)
        return [sample(j) for j in range(3)]
    # x^4 times Taylor coefficients of the inverse factor at x=4
    v=x/4;h=x-4
    g=[v**4,v**3,.75*v**2]
    T=[(1-h+.625*h*h,-1+1.25*h,1.25+0*h),
       (h-h*h,1-2*h,-2+0*h),(.5*h*h,h,1+0*h)]
    S=src(x[:,None],q,amp)
    for i in range(3):
        a,b,c=radial(i)
        t,u,w=T[i]
        t0=g[0]*t;t1=g[1]*t+g[0]*u;t2=g[2]*t+2*g[1]*u+g[0]*w
        for z,f,k1 in zip(S,[a,a,b,a,b,c],[t0,t1,t0,t2,t1,t0]):z+=k1[:,None,None]*f
    return S
from scipy.sparse import kron,hstack
def axes(q,J,amp):
    k=np.arange(0,J+1,2 if amp==0 else 1)*2
    s=np.sin(q[:,None]*k);c=np.cos(q[:,None]*k);z=np.zeros_like(s)
    a=np.stack((c,z,z),2);b=np.stack((z,s,z),2);h=np.stack((z,z,c),2)
    def build(r,t,z,R,W,Z):
        y=np.stack((r,t,z),axis=2);dy=np.stack((R-t,W+r,Z),axis=2)
        ddy=-y*(k*k)[None,:,None]+np.stack((-2*W-r,2*R-t,0*z),axis=2)
        return np.stack((y,dy,ddy))
    return k,[build(c,z,z,-s*k,z,z),build(z,s,z,z,c*k,z),build(z,z,c,z,z,-s*k)]
def spl(x,k0):
    knots=np.r_[[0.]*5,np.linspace(0.,4,k0+1),[4.]*5]
    nc=len(knots)-6
    p=BSpline(knots,np.eye(nc),5)
    B=np.eye(nc)[:,3:-3]
    A=np.eye(nc)[:,0:1];A[:3]=1.
    H=np.eye(nc)[:,-1:];H[-3:]=1.
    return np.stack([p(x,i)@np.hstack((A,B,H)) for i in range(3)])
def basis(x,q,n,J,amp):
    B=spl(x,n);k,z=axes(q,J,amp)
    tags=[];ops=[[] for _ in range(6)]
    for a in range(3):
        js=np.arange(len(k))[int(a==1):]
        rs=np.arange(B.shape[2])[int(a==2):-1]
        for j in js:
            jj=np.r_[rs,B.shape[2]-1] if a==2 and j==0 else rs
            tags.extend((a,int(k[j]),int(l)) for l in jj)
            for i,(dx,dq) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
                ops[i].append(kron(csr_matrix(B[dx][:,jj]),csr_matrix(z[a][dq,:,j,:].reshape(-1,1)),format='csr'))
    return tags,[hstack(cols,format='csr') for cols in ops]
def contraction(v):
    n=len(v)
    return csr_matrix((v.ravel(),np.arange(3*n),np.arange(0,3*n+1,3)),shape=(n,3*n))
def a(x):return x[:,None]
class Join:
    def __init__(self,amp,n,J,m,audit=False):
        self.amp=amp
        self.x=x=4*np.linspace(0,1,(4 if audit else 2)*n+9)
        self.q=q=(np.arange((7 if audit else 3)*J+15)+(.2417 if audit else 0.))*np.pi/((7 if audit else 3)*J+15)
        self.base=project(x,q,amp).reshape(6,-1,3)
        self.tags,self.ops=basis(x,q,n,J,amp)
        A,H,D,*_=known(x[:,None],q)
        self.a,self.b,self.c=(1/D).ravel(),(-H/(A*D)).ravel(),(1/A).ravel()
        self.wc=[.018,.055,.006][m]
        self.ws=.3
    def ev(self,y,jac=False,audit=False):
        X,U,V,S,P,Q=[x+(t@y).reshape(-1,3) for t,x in zip(self.ops,self.base)]
        A,B,C=self.a,self.b,self.c
        u=a(A)*U+a(B)*V;v=a(C)*V
        g0=dot(u,u)-1;g1=dot(u,v);g2=dot(v,v)-1
        G=.5*abs(g0+g2)+np.hypot(.5*(g0-g2),g1)
        E,F,H=dot(U,U),dot(U,V),dot(V,V);det=E*H-F*F
        N=np.cross(V,U)/a(np.sqrt(det))
        l,m,n=dot(N,S),dot(N,P),dot(N,Q)
        t=np.sqrt(H/det);r=-F*t/H;s=1/np.sqrt(H)
        hxx=l*t*t+2*m*t*r+n*r*r;hxq=s*(m*t+n*r);hqq=n*s*s
        avg=.5*(hxx+hqq)
        angle=.5*np.arctan2(2*hxq,hxx-hqq)+np.where(avg<0,np.pi/2,0)
        R=t*np.cos(angle);T=r*np.cos(angle)+s*np.sin(angle)
        curvature=l*R**2+2*m*R*T+n*T*T
        beta=np.array([1.,1.,.12])
        supp=dot(X*beta,N)/dot(N*beta,N)
        if audit:
            Z=G.reshape(len(self.x),-1)
            i,j=np.unravel_index(G.argmax(),Z.shape)
            p=dot(X,X).reshape(len(self.x),-1)
            return dict(gram=G.max(),x=self.x[i],q=self.q[j],seam=Z[-1].max(),waist=Z[0].max(),
                C=abs(curvature).max(),supmin=supp.min(),w0=p[0].min()**.5,w1=p[0].max()**.5,
                mean=np.mean(X.reshape(len(self.x),-1,3)[-1,:,2]))
        hot=abs(curvature)>3.005
        cold=supp<.342
        val=np.r_[g0,np.sqrt(2.)*g1,g2,self.wc*(abs(curvature[hot])-3.005),self.ws*(supp[cold]-.342)]
        if not jac:return val
        I,dx,dq,dxx,dxq,dqq=self.ops
        rows=[contraction(2*a(A)*u)@dx+contraction(2*a(B)*u)@dq,
              np.sqrt(2.)*(contraction(a(A)*v)@dx+contraction(a(B)*v+a(C)*u)@dq),
              contraction(2*a(C)*v)@dq]
        def count(Z):
            return (H*dot(U,Z)-F*dot(V,Z))/det,(E*dot(V,Z)-F*dot(U,Z))/det
        def sub(t,h):
            return t[np.flatnonzero(np.repeat(h,3))]
        if hot.any():
            tt,ss=count(a(R*R)*S+a(2*R*T)*P+a(T*T)*Q)
            Z=a(2*curvature)*(a(R)*U+a(T)*V)
            def sp(v,t):return contraction(v[hot])@sub(t,hot)
            M=sp(a(R**2)*N,dxx)+sp(a(2*R*T)*N,dxq)+sp(a(T*T)*N,dqq)
            M-=sp(a(tt)*N+a(R)*Z,dx)+sp(a(ss)*N+a(T)*Z,dq)
            rows.append(diags(self.wc*np.sign(curvature[hot]))@M)
        if cold.any():
            den=dot(N*beta,N)
            tu,tv=count((X-2*a(supp)*N)*beta/a(den))
            def sc(v,t):return contraction(v[cold])@sub(t,cold)
            rows.append(self.ws*(sc(N*beta/a(den),I)-sc(a(tu)*N,dx)-sc(a(tv)*N,dq)))
        return val,vstack(rows,format='csr')
def transfer(y,f,g):
    from scipy.linalg import lstsq
    a0=np.linspace(0.,4.,220)
    x=spl(a0,f.n)[0];z=spl(a0,g.n)[0]
    w=np.zeros(len(g.tags))
    for a,k in set((a,k) for a,k,l in f.tags):
        i=[j for j,b in enumerate(f.tags) if b[:2]==(a,k)]
        r=[j for j,b in enumerate(g.tags) if b[:2]==(a,k)]
        if r:w[r]=lstsq(z[:,[g.tags[j][2] for j in r]],x[:,[f.tags[j][2] for j in i]]@y[i])[0]
    return w

rows=[];states={}
orders=[[(9,4),(17,7),(26,10)],[(10,5),(17,8),(24,10)],[(11,5),(18,8),(27,10)]][word]
amps=[[.332,.331,.32,.28,.24,.16,.08,0.],[0.,.08,.16,.24,.28,.32,.331],[0.,.16,.28]][word]
rng=np.random.default_rng(619)
for ia,m0 in enumerate(amps):
    old=None
    for j,(n,m) in enumerate(orders):
        f=Join(m0,n,m,word);f.n=n
        if old is None:y=np.zeros(len(f.tags))
        else:y=transfer(y,old,f)
        if not rows:
            v,J=f.ev(y,True)
            g=rng.normal(size=len(y));g/=np.linalg.norm(g)
            err=max(abs((f.ev(y+g*1.e-7)-f.ev(y-g*1.e-7))/(2.e-7)-J@g))
            print('CAL',err,max(abs(v)),flush=True)
            assert err<1.e-5
            if m0==e:assert max(abs(v))<1.e-9
        if m0!=e:
            mu=4.e-6
            for it in range([21,16,12][j]):
                r,A=f.ev(y,True)
                g=A.T@r;M=(A.T@A).tocsc();s=r@r
                d=M.diagonal().clip(1.e-6)
                for trial in range(13):
                    p=spsolve(M+diags(mu*d,format='csc'),-g)
                    v=f.ev(y+p)
                    if v@v<s:
                        y+=p;mu=max(mu*.28,1.e-10);break
                    mu*=7.
                else:break
                if s-v@v<1.e-9*s:break
        old=f;states["p%d_%d"%(ia,j)]=y
        score=Join(m0,n,m,word,True).ev(y,audit=True)
        v=dict(amp=m0,n=n,J=m,**score)
        print('JOIN',json.dumps(v),flush=True)
        rows.append(v)
        Path('join.json').write_text(json.dumps(rows))
        np.savez_compressed('join.npz',**states)
for name in ('join.json','join.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
