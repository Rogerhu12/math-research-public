# Position series from a fixed twelve-ramp sphere, floating-point exploration
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy.linalg import lu_factor,lu_solve,block_diag
from scipy.optimize import root
import sys,hashlib,json,time
def log(tag,**kw):
    print(tag,json.dumps(kw),flush=True)
def weights(n):
    x=-np.cos(np.pi*np.arange(n+1)/n)
    v=cheb.chebvander(x,n)
    f=cheb.chebint(np.linalg.inv(v),axis=0)
    y=cheb.chebvander(x,n+1)@f
    return .5*(x+1.),.5*(y-y[:1])
def integrate(blocks):
    W=block_diag(*blocks)
    z=0
    for M in blocks:
        z+=len(M)
        W[z:,z-len(M):z]=M[-1,:]
    return W
def profile(x,n,width,base):
    b,q=x[-2:]
    jobs=np.array(base)
    for (i,j),v in zip(cfg['free'],x[:-2]):jobs[i,j]=v
    rates=np.r_[jobs[:,0]*b,q]
    phases=jobs[:,1]
    lengths=phases/np.abs(rates[:-1])
    u,J=weights(n)
    ramps=(u**4*(35.-84.*u+70.*u*u-20.*u**3)).clip(0.,1.)
    vals=rates*abs(rates)
    w=width/b
    matrices=[];B=[]
    for j in range(len(phases)):
        L=lengths[j]-w*(1 if j==0 else 2)
        assert L>0.
        B.extend([vals[j]*np.ones_like(u),vals[j]+(vals[j+1]-vals[j])*ramps])
        matrices.extend([J*L,J*(2*w)])
    W=integrate(matrices)
    B=np.concatenate(B)
    I=np.eye(len(B));ones=I[:,0]*0.+1.
    L=W@(W*B)
    f=np.linalg.solve(I-L,ones)
    p=W@(B*f)
    return f,p,W,B,I,L,q
def poly(a,b):
    return np.convolve(a,b)[:len(a)]
def jets(x,n,width,base,N=13,all_fields=False):
    f,p,W,B,I,L,q=profile(x,n,width,base)
    R=2*N+3
    def end(*d):
        v=np.zeros(R);v[:len(d)]=d;return v
    def shift(a):return np.r_[a[1:],0.]
    alpha,beta=.5*(f[-1]+p[-1]/q),.5*(f[-1]-p[-1]/q)
    assert alpha>0.
    v0=1+p*p
    fp=f*p
    Yg=end((q*alpha)**2,1.-2*q*q*alpha*beta,(q*beta)**2)
    Yfp=end(q*alpha**2,0.,-q*beta**2)
    info={};T={}
    for k in range(1,(N if all_fields else (N+1)//2)+1):
        l=2*k
        factor=lu_factor(I-l*l*L)
        F=lu_solve(factor,np.ones(len(f)))
        G=l*(W@(B*F))
        T[k]=(factor,F,G)
    test=[];gap=[];waist=[]
    for d in range(1,N+1):
        for k in range(d%2,(d if all_fields else min(d,N+1-d))+1,2):
            H=f*0.;Z=end();M=f*0.;P=end()
            for j in range(1,d):
                for i in range(-j,j+1,2):
                    m=k-i
                    if abs(m)>d-j:continue
                    a,b,_,c,g,_=info[j,abs(i)]
                    r,s,h,t,w,u=info[d-j,abs(m)]
                    z=np.sign(i*m)
                    H+=B*a*r-z*b*s
                    Z+=q*q*poly(c,t)-z*poly(g,w)
                    if d-j>1:
                        M+=a*h;P+=poly(c,u)
            H-=v0*M;Z-=shift(poly(Yg,P))
            Z[:2]=0.
            l=2*k
            A=-fp*H;E=-l*v0*H
            AT=-shift(poly(Yfp,Z));ET=-l*shift(poly(Yg,Z))
            w=end();z=end()
            j=np.arange(1,R)
            w[1:]=-(ET[1:]+q*AT[1:])/(q*(2*j+l))
            j=j[j!=k];z[j]=(q*AT[j]-ET[j])/(q*(2*j-l))
            U=(w-z)/2./q;V=(w+z)/2.
            if k:
                factor,F,G=T[k]
                u=lu_solve(factor,W@(A+l*(W@E)))
                v=W@(E+l*B*u)
                den=G[-1]+q*F[-1]
                if d==k:gap.append(den)
                delta=v[-1]+q*u[-1]-w.sum()
                if k==1:
                    inc=-.5 if d==1 else 0.
                    test.append(delta+inc*den)
                else:inc=-delta/den
                u+=inc*F;v+=inc*G
                tail=u[-1]-U.sum()
                U[k]+=tail;V[k]-=q*tail
                if d==k:waist.append(inc)
            else:
                u=W@A;v=f*0.
            info[d,k]=u,v,H,U,V,Z
    if not all_fields:return np.array(test)
    miss=max(max(abs(u[-1]-U.sum()),abs(v[-1]-V.sum())) for u,v,_,U,V,_ in info.values())
    return info,(f,p,W,B,q,alpha,beta),dict(match=float(miss),rows=test,den=gap,leading=waist,C=1.-2*waist[1])
def series(d,W):
    # definite integral over the meridian
    return (W@d.reshape(len(W),-1)).reshape(d.shape)
def compose(a,b,N):
    return np.stack([sum(a[i]*b[j-i] for i in range(j+1)) for j in range(N+1)])
def polyeval(x,A):
    z=A[-1].copy()
    for a in A[-2::-1]:z=a+x*z
    return z
def dot(a,b):return (a*b).sum(axis=-1)
def prepare(info,head,angles,n,N=8):
    f,p,W,B,q,alpha,beta=head
    u,I=weights(n)
    y=1.-u
    fy=alpha+beta*y*y;py=q*(alpha-beta*y*y)
    gy=np.hypot(y,py);g=np.hypot(1.,p)
    rate=np.r_[g/f**2,gy/(q*fy*fy)]
    Wtot=integrate([W,I])*rate
    mer=Wtot.sum(axis=1)
    c=np.r_[p/g,py/gy];s=np.r_[1./g,y/gy]
    cone=np.r_[f/g,fy/gy]
    C=np.r_[B,y*0.+q*q]
    th=np.arange(angles)*(2.*np.pi/angles)
    rows=np.zeros((N+1,len(mer),angles))
    kn=rows.copy();kt=rows.copy();km=rows.copy()
    kn[0]=cone[:,None];kt[0]=(cone**3*C)[:,None]
    arc=np.zeros((N+1,angles))
    for (d,k),(a,b,h,A,B,H) in info.items():
        # u*g0, v*f^2 and H*g0^2 without any angular pole singularities
        cm=np.cos(2*k*th)*(1 if k==0 else 2)
        sm=2*np.sin(2*k*th)
        U=np.r_[a*g**2,gy**2*np.polynomial.polynomial.polyval(y*y,A[1:])]
        V=np.r_[b*f**2,fy**2*np.polynomial.polynomial.polyval(y*y,B[1:])]
        Z=np.r_[h*g**4,gy**4*np.polynomial.polynomial.polyval(y*y,H[2:])]
        kn[d]+=np.outer(cone*U,cm)
        kt[d]+=np.outer(cone**3*(Z-C*U),cm)
        km[d]+=np.outer(V,sm)
        if k:arc[d]+=a[0]*sm/(2*k)
    # The waist tangent angle is theta plus arc(e).  Use the formal exponential.
    az=np.zeros(arc.shape,dtype=complex);az[0]=np.exp(1j*th)
    for d in range(1,N+1):
        az[d]=sum(j*1j*arc[j]*az[d-j] for j in range(1,d+1))/d
    # Column order in the meridian system is E,T,N.
    er=np.column_stack((np.cos(th),np.sin(th),th*0.))
    et=np.column_stack((-np.sin(th),np.cos(th),th*0.))
    ez=np.broadcast_to(np.array([0.,0.,1.]),er.shape)
    E=-c[:,None,None]*er+s[:,None,None]*ez
    T=np.broadcast_to(et,E.shape)
    Y=s[:,None,None]*er+c[:,None,None]*ez
    U=np.stack((E,T,Y),axis=-1)
    # Integrate the world-frame rotation by coefficient, using its
    # skew logarithmic derivative expressed in the undeformed frame.
    A=E[...,None]*Y[...,None,:];A=A-A.swapaxes(-1,-2)
    B=T[...,None]*Y[...,None,:];B=B-B.swapaxes(-1,-2)
    coeff=[None]+[kt[d,...,None,None]*A+km[d,...,None,None]*B for d in range(1,N+1)]
    P=[np.broadcast_to(np.eye(3),U.shape)]
    for d in range(1,N+1):
        z=az[d]*np.exp(-1j*th)
        J=np.zeros((angles,3,3));J[:,0,0]=J[:,1,1]=z.real;J[:,0,1]=-z.imag;J[:,1,0]=z.imag
        v=sum(P[d-j]@coeff[j] for j in range(1,d+1))
        P.append(J+series(v,Wtot))
    del coeff
    R=np.asarray([D@U for D in P])
    del P
    E=R[...,0];T=R[...,1];Y=R[...,2]
    # Set the horizontal centering of the waist by periodic integration.
    freq=np.fft.fftfreq(angles,1./angles);freq[0]=1.
    waist=np.fft.ifft(np.fft.fft(T[:,0],axis=1)/(1j*freq[None,:,None]),axis=1).real
    X=np.array([series(X,Wtot) for X in E])+waist[:,None]
    K=[compose(H[...,None],Y,N) for H in (kt,km,kn)]
    vals=dict(diam=2*np.sqrt(dot(X[0],X[0])).max(),L=mer[-1],
       pole=max(abs(X[:,-1,:,:]-X[:,-1,0:1,:]).max(),abs(X[:,-1,:,:2]).max()),
       anchor=(X[:,0,0,0]-X[:,0,angles//4,1]).tolist())
    return [X,E,T,*K],vals
def measure(fields,z,d):
    X,E,T,A,B,C=[polyeval(z,F[:d+1]) for F in fields]
    a,b,c=dot(E,E),dot(E,T),dot(T,T)
    det=a*c-b*b
    if det.min()<1e-5:return None
    N=np.cross(T,E)/np.sqrt(det)[...,None]
    u,v,w=dot(N,A),dot(N,B),dot(N,C)
    p=.5*(u*c-2*b*v+w*a)/det
    t=np.sqrt(np.maximum(0.,p*p-(u*w-v*v)/det))
    curv=np.max(np.abs(p)+t)
    peak=np.max(.5*np.abs(a+c-2)+np.hypot(b,.5*(a-c)))
    D=2.*np.sqrt(dot(X,X)).max()
    gap=abs(X[0,0,0]-X[0,X.shape[1]//4,1])
    return dict(z=z,d=d,D=D,gap=gap,amp=gap/D,reach=1/(D*curv),peak=peak,sup=float(dot(X,N).min()))


def fit_at(A,B,T,amp,d):
    # Preserve the first-mode coefficient. Fit the other actual spatial
    # fields to the same metric through nonlinear projection.
    coeff=amp**np.arange(d+1)
    if amp==0:return coeff
    U=A[:d+1];V=B[:d+1]
    def combine(z,M):return (z@M.reshape(d+1,-1)).reshape(-1,3)
    def residual(x,y):
        return np.stack([dot(x,x)-1.,np.sqrt(2.)*dot(x,y),dot(y,y)-1.])
    def norm(E):return .5*abs(E[0]+E[2])+np.hypot(.5*(E[0]-E[2]),np.sqrt(.5)*E[1])
    for it in range(9):
        a=combine(coeff,U);b=combine(coeff,V)
        J=np.stack([2*dot(U[2:],a),np.sqrt(2.)*(dot(V[2:],a)+dot(U[2:],b)),2*dot(V[2:],b)],axis=1)
        e=residual(a,b);p=norm(e)
        if p.max()<3.e-13:break
        z=(.01+p/p.max())**min(.23*it,1.36)
        K=(J*z).reshape(d-1,-1)
        t=np.sqrt(np.sum(K*K,axis=1))
        K=K/t[:,None]
        step=np.linalg.solve(K@K.T+2.e-11*np.eye(len(K)),K@(e*z).ravel())/t
        best=1.e99
        for frac in [.97,.55,.27,.095,0.]:
            h=coeff.copy();h[2:]-=frac*step
            q=norm(residual(combine(h,U),combine(h,V)))
            r=.17*float(np.sqrt(np.mean(q*q)))+.83*float(q.max())
            if r<best:best=r;keep=h
        coeff=keep
    return coeff
def warp(fields,d,amp,joint):
    A,B=[v[:d+1,::4,:cfg['angles']//4+1:2].reshape(d+1,-1,3) for v in fields[1:3]]
    m=cfg['time']
    grid=np.cos(np.arange(m+1)*np.pi/m)
    grid[m//2]=0.
    L=[fit_at(A,B,None,amp*s,d) if joint else (amp*s)**np.arange(d+1) for s in grid[:m//2+1]]
    val=np.stack(L+[v*(-1.)**np.arange(d+1) for v in L[:-1][::-1]])
    C=np.linalg.solve(cheb.chebvander(grid,m),val)
    C[0,0]=1.;C[1:,0]=0.
    for j in range(1,d+1):
        C[1-j%2::2,j]=0.
        if j%2==0:C[0,j]=-np.sum(C[2::2,j]*(-1.)**np.arange(1,m//2+1))
    return C

def interval(fields,C,quadrant):
    # Position is Chebyshev in time. Evaluate the quadratic Gram and
    # cubic numerator of the focal test on an exact interpolation set.
    M=3*(len(C)-1)
    d=C.shape[1]-1
    t=np.cos(np.arange(M+1)*np.pi/M)
    weights=cheb.chebvander(t,len(C)-1)@C
    inv=np.linalg.inv(cheb.chebvander(t,M))
    peak=curv=direct=0.
    def linear(Y):
        q=Y[:d+1,k:k+60,:quadrant]
        return (weights@q.reshape(d+1,-1)).reshape(M+1,-1,3)
    def maximum(A,B,C):
        return float((np.abs(A+C)*.5+np.hypot(B,.5*(A-C))).max())
    def upper(A,B,C):
        a,b,c=inv@A,inv@B,inv@C
        return float(np.max((np.abs(a+c)*.5+np.hypot(b,.5*(a-c))).sum(axis=0)))
    for k in range(0,fields[0].shape[1],60):
        U,V,A,B,D=[linear(q) for q in fields[1:]]
        a=dot(U,U)-1.;b=dot(U,V);c=dot(V,V)-1.
        direct=max(direct,maximum(a,b,c))
        peak=max(peak,upper(a,b,c))
        W=np.cross(V,U)
        curv=max(curv,upper(dot(W,A),dot(W,B),dot(W,D)))
    X=fields[0][:d+1]
    y=(np.sum(C,axis=0)@X.reshape(d+1,-1)).reshape(X.shape[1:])
    D=2.*np.sqrt(dot(y,y)).max()
    gap=abs(y[0,0,0]-y[0,cfg["angles"]//4,1])
    return dict(time=len(C)-1,d=d,D=D,gap=gap,ratio=gap/D,major=peak,observed=direct,
        focal=(max(0.,1.-peak)**2)/(D*curv))
def explore(fields,d,joint):
    m=cfg['time']
    t=np.cos(np.pi*np.arange(2*m+1)/(2*m))
    V=cheb.chebvander(t,m)
    A,B=[v[:d+1,::3,:cfg['angles']//4+1:2].reshape(d+1,-1,3) for v in fields[1:3]]
    lo=0.;hi=.32
    for k in range(15):
        mid=.5*(lo+hi);C=warp(fields,d,mid,joint)
        U,W=[((V@C)@x.reshape(d+1,-1)).reshape(len(t),-1,3) for x in [A,B]]
        a,b,c=dot(U,U)-1.,dot(U,W),dot(W,W)-1.
        peak=(.5*abs(a+c)+np.hypot(b,.5*(a-c))).max()
        if peak<1.e-6:lo=mid
        else:hi=mid
    high=lo
    for j in range(7):
        C=warp(fields,d,lo,joint)
        b=interval(fields,C,cfg['angles']//4+1)
        if b['major']<=1.e-6 and b['focal']>.1:break
        if j==6:break
        lo*=min(.985,(.94e-6/b["major"])**(1./(d+1)))
    return dict(joint=joint,initial=high,actual=lo,**b),C

def run():
    base=cfg["seed"]
    x=np.array([base[k][i] for k,i in cfg["free"]]+cfg["ending"])
    start=time.monotonic()
    import traceback
    for j,w in enumerate(cfg["widths"]):
        try:
            def match(z):
                r=jets(z,cfg['n'],w,base)
                return r*np.array([1.,1.,.28,.057,.003,.000046,.00000056])
            x0=x.copy()
            for frac in [.0009,.004]:
                sol=root(match,x,options=dict(xtol=1.e-11,eps=1.e-15,factor=frac,maxfev=120))
                if np.linalg.norm(match(sol.x))<np.linalg.norm(match(x)):x=sol.x
                if np.linalg.norm(match(x))<4.e-10:break
            sub=match(x)
            log("REFIT",id=j,width=w,seed=x.tolist(),error=sub.tolist(),seconds=time.monotonic()-start)
            if np.linalg.norm(sub)>2.e-6:
                x=x0;continue
            if j not in cfg['test']:continue
            n=cfg['check']
            info,grid,rec=jets(x,n,w,base,14,True)
            fields,quality=prepare(info,grid,cfg['angles'],n,14)
            log("COMPARE",id=j,profile=rec,quality=quality,seconds=time.monotonic()-start)
            C={}
            for d,joint in [(10,False),(12,False),(14,False),(10,True),(12,True),(14,True)]:
                v,H=explore(fields,d,joint)
                C["path_%d_%d"%(d,int(joint))]=H
                log("MOVEMENT",id=j,**v,seconds=time.monotonic()-start)
            dst=out/("paths-%d.npz"%j)
            np.savez_compressed(dst,tuning=x,**C)
            log("PATHS",id=j,sha=hashlib.sha256(dst.read_bytes()).hexdigest())
            del fields
        except Exception as e:
            traceback.print_exc();log('MISS',id=j,why=str(e))
if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    run()
