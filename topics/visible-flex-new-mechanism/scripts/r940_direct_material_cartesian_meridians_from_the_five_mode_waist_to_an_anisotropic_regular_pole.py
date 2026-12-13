# Position series from a fixed six-ramp sphere, floating-point exploration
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
    a,t,c,b,q=x
    h=.14369191
    rates=np.array([a,-1.5736263,1.85,-1.,c,-1.,q/b])*b
    phases=np.array([.1075,.1075,.63,h,h,3*h+t])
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
def jets(x,n,width,base,N=9,all_fields=False):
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

def scalar_den(a):
    w=np.zeros(11);w[0]=1.;w[2::2]=a
    return w
def smoothpad(x,a):
    # x is a complete fixed background expansion
    N=len(x)-1
    d=scalar_den(a)
    return np.stack([x[j]+sum(d[k]*x[j-k] for k in range(2,j+1,2)) for j in range(N+1)])
def fit(values):
    X,E,T=values[:3]
    A=E[:,::6,::4];B=T[:,::6,::4]
    m=11
    # At degree 11 the metric mismatch after matching ten terms is
    # linear in the denominator, since lower formal metric rows vanish.
    def col(i):
        a=A[i];b=B[i]
        return np.stack((2.*dot(a,A[0]),np.sqrt(2.)*(dot(A[0],b)+dot(B[0],a)),2.*dot(b,B[0])))
    h=0.
    for i in range(1,m):
        j=m-i
        h=h+np.stack((dot(A[i],A[j]),np.sqrt(2.)*dot(A[i],B[j]),dot(B[i],B[j])))
    R=np.stack([col(m-i) for i in range(2,m,2)])
    w=np.ones(h.shape[1:])
    coeff=[]
    for step in range(5):
        J=(R*w).reshape(5,-1)
        q=np.linalg.solve(J@J.T+1.e-11*np.eye(5),J@(h*w).ravel())
        r=h-np.einsum('i,ijkl->jkl',q,R)
        size=np.sqrt(np.sum(r*r,axis=0))
        w=(.06+size/size.max())**.77
        coeff.append(q)
    return [coeff[0],coeff[-1]]
def charges(E,T,A,B,C,L):
    W=np.convolve(L,L)
    M=len(E)-1
    h=[]
    for d in range(2*M+1):
        v=u=w=0.;n=0.
        for i in range(max(0,d-M),min(M,d)+1):
            j=d-i;v=v+dot(E[i],E[j]);w=w+dot(T[i],T[j]);u=u+dot(E[i],T[j])
            n=n+np.cross(T[i],E[j])
        h.append((v-W[d],u,w-W[d],n))
    def op(v,u,w):
        return .5*abs(v+w)+np.hypot(.5*(v-w),u)
    err=np.array([op(*row[:3]) for row in h])
    focal=[]
    cubes=np.convolve(W,L)
    for d in range(3*M+1):
        values=[sum(dot(h[d-i][3],K[i]) for i in range(max(0,d-2*M),min(d,M)+1)) for K in (A,B,C)]
        if d==0:
            baseline=values
            principal=op(*values)
        focal.append(op(*[x-cubes[d]*y for x,y in zip(values,baseline)]))
    return err,np.array(focal),principal
def pay(rows,v):
    y=rows[-1]
    for r in reversed(rows[:-1]):y=r+v*y
    return float(y.max())
def attempt(fields,a):
    L=scalar_den(a)
    P=[smoothpad(M,a) for M in fields]
    err,focal,principal=charges(*P[1:],L)
    def price(z):
        lo=1.-sum(max(0.,-L[k])*z**k for k in range(2,11,2))
        if lo<.01:return 2.,1000.
        e=pay(err,z)/(lo*lo)
        f=float(np.max(principal+polyeval(z,focal)/lo**3))/max(.0001,(1.-e)**2)
        return e,f
    left=0.;right=.35
    for k in range(30):
        mid=.5*(left+right)
        e,f=price(mid)
        if e<=1e-6 and f<=1./.525:left=mid
        else:right=mid
    den=np.polynomial.polynomial.polyval(left,L)
    result=measure([U/den for U in P],left,10)
    result.update(bounds=list(price(left)),coef=a.tolist(),eleven=float(err[11].max()),twelve=float(err[12].max()))
    return result

def run(spec):
    import traceback
    from scipy.optimize import least_squares
    i,base,x=spec
    t0=time.monotonic();data=[]
    for w in cfg['widths']:
        try:
            n=cfg['n']
            def rows(x):
                v=jets(x,n,w,base)
                return v*np.array([1.,1.,.4,.02,.002])
            for trial in range(3):
                sol=root(rows,x,options=dict(xtol=5e-12,eps=2e-15,factor=.004))
                if np.linalg.norm(rows(sol.x))<np.linalg.norm(rows(x)):x=sol.x
                if np.linalg.norm(rows(x))<1e-9:break
                res=least_squares(rows,x,x_scale='jac',ftol=1.e-13,xtol=1.e-13,gtol=1.e-13,max_nfev=50)
                x=res.x
            log("TUNING",idx=i,w=w,x=list(x),rows=rows(x).tolist(),seconds=time.monotonic()-t0)
            if np.linalg.norm(rows(x))>2e-6:continue
            for n in cfg["checks"]:
                info,grid,rec=jets(x,n,w,base,10,True)
                fields,quality=prepare(info,grid,cfg['angles'],n,10)
                table=[]
                for d in (6,8,10):
                    lo=0.;hi=.42
                    for step in range(26):
                        z=.5*(lo+hi);v=measure(fields,z,d)
                        if v and v['peak']<1e-6 and v['reach']>.1:lo=z
                        else:hi=z
                    table.append(measure(fields,lo,d))
                extra=[measure(fields,p,10) for p in cfg['at']]
                quality['rational']=[attempt(fields,v) for v in [np.zeros(5),*fit(fields)]]
                log("ACTUAL_TEN",idx=i,w=w,n=n,profile=rec,quality=quality,poss=table,seconds=time.monotonic()-t0)
                data.append(dict(w=w,x=list(x),n=n,profile=rec,quality=quality,table=table,extra=extra))
                del fields
        except Exception as e:
            traceback.print_exc();log("MISS",idx=i,w=w,why=str(e))
    f=dst/f'fields{i}.json'
    f.write_text(json.dumps(data,sort_keys=True))
    log('MOTION_DATA',idx=i,sha=hashlib.sha256(f.read_bytes()).hexdigest(),count=len(data))
if __name__=="__main__":
    import concurrent.futures
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        list(pool.map(run,[(j,base,np.array(x)) for j,(base,x) in enumerate(cfg['seeds'])]))
