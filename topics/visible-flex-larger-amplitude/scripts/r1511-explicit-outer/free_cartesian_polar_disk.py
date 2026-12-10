"""Finite Cartesian Cauchy data on the positive disk of the R1594 sphere.

The diameter witness fixes a 4.71 increase of the two material poles.  The
two caps have new full second forms.  Their polar Hertz fields are formed
in actual Cartesian material coordinates before the outward development.
No waist condition or Cauchy failure is replaced by a partial collar.
"""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.polynomial import polyval2d,polyder
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp

OUT=Path("free_polar_native")
OUT.mkdir(exist_ok=True)
G=.6
R=.75
D0LOW=11.386
D0HIGH=11.74
POLE0=5.492192501013241
L1=2.0134
R2=3.2061
L2=1.7932809357759263
R3=R2+.25+R2*.28356159312015977
TURN=.72*R2
THT=np.arctan(G/(L1*L2))


def center_series(lam,c,N):
    """A=IIxx, B=IIxy, C=IIyy at the true material center; no polar division."""
    A=np.zeros((N+1,N+1)); B=A.copy(); C=A.copy()
    invden=A.copy()
    for j in range(N//2+1):
        from math import comb
        for k in range(j+1):
            invden[2*k,2*(j-k)]=(-G*G)**j*comb(j,k)
    # The separable cap has A(x,0)=G*lambda/sqrt((1+G²x²)(1+(1-lambda²)G²x²)).
    z=(1-lam**2)*G*G
    ax=np.zeros(N+1);ay=ax.copy();ax[0]=ay[0]=1.
    for j in range(1,N//2+1):
        ax[2*j]=ax[2*j-2]*(-.5-(j-1))*G**2/j
        ay[2*j]=ay[2*j-2]*(-.5-(j-1))*z/j
    A[:,0]=G*lam*np.convolve(ax,ay)[:N+1]
    # Full real independent data along y=0; the principal values at 0 are unchanged.
    for j in range(1,4):
        A[j,0]+=G*c[j-1]; B[j,0]+=G*c[j+2]
    inv=np.zeros(N+1);inv[0]=1/A[0,0]
    for k in range(1,N+1):
        inv[k]=-np.dot(A[1:k+1,0],inv[k-1::-1])/A[0,0]
    for j in range(N+1):
        k=N+1-j
        h=G*G*invden[:k,j].copy()
        for l in range(j+1):
            h+=np.convolve(B[:k,l],B[:k,j-l])[:k]
            if l:h-=np.convolve(A[:k,l],C[:k,j-l])[:k]
        C[:k,j]=np.convolve(inv[:k],h)[:k]
        if k==1:continue
        la=np.zeros(k-1);lb=la.copy()
        for l in range(j+1):
            # Coefficient row of (x B+y C)/D, and (x A+y B)/D.
            w=invden[:k-1,l]
            h1=np.r_[0.,B[:k-2,j-l]]
            h2=np.r_[0.,A[:k-2,j-l]]
            if l<j:
                h1+=C[:k-1,j-l-1];h2+=B[:k-1,j-l-1]
            la+=np.convolve(w,h1)[:k-1];lb+=np.convolve(w,h2)[:k-1]
        ks=np.arange(1,k)
        A[:k-1,j+1]=(ks*B[1:k,j]-G*G*la)/(j+1)
        B[:k-1,j+1]=(ks*C[1:k,j]+G*G*lb)/(j+1)
    return [A,B,C]


def inpolar(h,r,q):
    c=np.cos(q);s=np.sin(q);x,y=r*c,r*s
    A,B,C=[polyval2d(x,y,w) for w in h]
    p=1/np.sqrt(1+(G*r)**2)
    n=s*s*A-2*s*c*B+c*c*C
    m=p*((C-A)*s*c+B*(c*c-s*s))
    ell=p*p*(c*c*A+2*c*s*B+s*s*C)
    return p,n,m,ell


def ramp(x):
    e=.09
    if x<e:
        u=x/e
        return e*u**4*(2.5+u*(-3+u))/(1-e),u**3*(10+u*(-15+6*u))/(1-e)
    if x>1-e:
        h,d=ramp(1-x) if x<=1 else (0.,0.)
        return 1-h,d
    return (x-e/2)/(1-e),1/(1-e)


def geo(k,x):
    if k==5:
        h,d=ramp(x);th=THT+(np.pi/2-THT)*h
        return np.cos(th),np.sin(th),(np.pi/2-THT)*d/TURN,TURN
    if k==1:
        h,d=ramp((x-.75)/.5);nu0=G*x/np.hypot(1.,G*x)
        nu1=G/L1/np.hypot(1.,G/L1)
        nu=(1-h)*nu0+h*nu1
        cur=(1-h)*G/(1+(G*x)**2)**1.5+2*d*(nu1-nu0)
    elif k==2:nu=G/L1/np.hypot(1.,G/L1);cur=0.
    elif k==3:
        u=G/L1;v=u/L2
        a=u/np.hypot(1.,u);b=v/np.hypot(1.,v)
        h,d=ramp((x-(R2-.25))/.5);nu=(1-h)*a+h*b;cur=2*d*(b-a)
    else:nu=np.sin(THT);cur=0.
    p=np.sqrt(1-nu*nu)
    return p,nu,cur,1/p


def cmax(ell,m,n):
    return .5*(abs(ell+n)+np.hypot(ell-n,2*m))


def advance(y,x,h,fun):
    a=fun(x,y);b=fun(x+h/2,y+h*a/2);c=fun(x+h/2,y+h*b/2)
    return y+h*(a+2*b+2*c+fun(x+h,y+h*c))/6


def fops(Q,J):
    k=np.fft.fftfreq(Q)*Q;mask=abs(k)<=J
    def apply(v,order,keep=True):
        w=(1j*k)**order*(mask if keep else 1)
        return np.fft.ifft(np.fft.fft(v,axis=0)*w.reshape((-1,)+(1,)*(v.ndim-1)),axis=0).real
    return apply


def fast(lam,c,deg,J,Q,steps):
    q=np.arange(Q)*2*np.pi/Q;h=center_series(lam,c,deg)
    p,n,m,l=inpolar(h,R,q);diff=fops(Q,J);v=np.stack([n,m]);target=[]
    for rx in (0.,.25,.50,.75):
        _,a,b,z=inpolar(h,rx,q)
        target.extend(np.maximum(cmax(z,b,a)-10/D0HIGH,0)[::3])
    for a,b in ((R,.795),(.795,.9),(.9,1.02),(1.02,1.125),(1.125,1.205)):
        def F(r,V):
            p,nu,k,_=geo(1,r);n,m=V
            # A smooth positive denominator permits a fixed-length objective past an invalid trial.
            npos=.05+np.logaddexp(0,45*(n-.05))/45
            e=(k*nu/r+m*m)/npos
            return np.stack([diff(diff(m,1)+p*(e-n),0),diff(diff(e,1)-2*p*m,0)])/(r*p)
        for si in range(steps):
            r=a+(b-a)*si/steps
            v=advance(v,r,(b-a)/steps,F)
            v=np.nan_to_num(v,nan=0.,posinf=20,neginf=-20).clip(-20,20)
        n,m=v;p,nu,k,_=geo(1,b);ell=(k*nu/b+m*m)/np.maximum(.025,n)
        target.extend(np.maximum(cmax(ell,m,n)-10/D0HIGH+.045,0)[::2])
        target.extend((2*np.maximum(.07-n,0))[::2])
    return np.r_[target,.025*c]


def build_world(lam,c,D,J,Q,phase,tol):
    q=np.arange(Q)*2*np.pi/Q-phase;co=np.cos(q);si=np.sin(q)
    h=center_series(lam,c,D)
    P=np.stack([co,si,np.zeros(Q)],axis=1)
    T=np.stack([-si,co,np.zeros(Q)],axis=1)
    N=np.stack([np.zeros(Q),np.zeros(Q),np.ones(Q)],axis=1)
    ca,sa=np.cos(phase),np.sin(phase)
    rot=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,1.]])
    y=np.stack([np.zeros_like(P),P@rot.T,T@rot.T,N]).ravel()
    diff=fops(Q,J)
    def moving(X,U,T,N,a,b):
        return np.stack([U,a[:,None]*N,b[:,None]*N,-a[:,None]*U-b[:,None]*T])
    def pole(r,y):
        _,U,T,N=y.reshape(4,Q,3)
        p,n,m,l=inpolar(h,r,q)
        return (moving(None,U,T,N,l,m)/p).ravel()
    sol=solve_ivp(pole,[0,R],y,atol=tol,rtol=tol,method="DOP853",dense_output=True,max_step=.075)
    if not sol.success:raise RuntimeError(sol.message)
    capGram=0.;capDef=0.;capC=0.;capWorld=0.
    for r in np.linspace(R/20,R,20):
        X,U,T,N=sol.sol(r).reshape(4,Q,3);p,n,m,l=inpolar(h,r,q)
        capGram=max(capGram,audit(X,U,T,r,diff));capC=max(capC,float(max(cmax(l,m,n))))
        capDef=max(capDef,float(max(abs(l*n-m*m-G**2/(1+(G*r)**2)**2))))
        capWorld=max(capWorld,physical_curvature(X,U,N,l,diff))
    w=sol.y[:,-1]
    p,n,m,l=inpolar(h,R,q)
    data=np.r_[R,n-G*p,m,w];log=[];fields=[];status="waist"
    parts=[(1,R,1.25),(2,1.25,R2-.25),(3,R2-.25,R2+.25),(4,R2+.25,R3),(5,0.,1.)]
    def read(k,x,y):
        r=y[0];p,nu,kr,speed=geo(k,x);v,mm=y[1:1+2*Q].reshape(2,Q)
        nn=nu/r+v;ee=(kr*nu/r+mm*mm)/np.maximum(nn,.008)
        return r,p,nu,kr,speed,v,nn,mm,ee,y[1+2*Q:].reshape(4,Q,3)
    for sec,left,right in parts:
        knots=left+(right-left)*(np.array([0.,.09,.91,1.]) if sec in (1,3,5) else np.array([0.,1.]))
        def rhs(x,y):
            r,p,nu,kr,speed,v,n,m,e,(X,U,T,N)=read(sec,x,y)
            return speed*np.r_[p,diff(diff(m,1)+p*(e-kr-v),0)/r,
                diff(diff(e,1)-2*p*m,0)/r,moving(X,U,T,N,e,m).ravel()]
        def guard(x,y):
            r,p,nu,kr,speed,v,n,m,e,w=read(sec,x,y)
            return min(float(min(n)-.02),float(2.8-max(cmax(e,m,n))))
        guard.terminal=True;guard.direction=-1
        for a,b in zip(knots[:-1],knots[1:]):
            if guard(a,data)<=0:
                status="entering curvature or denominator";break
            arc=solve_ivp(rhs,[a,b],data,rtol=tol,atol=tol,method="DOP853",
                          dense_output=True,events=guard,max_step=(b-a)/8)
            end=float(arc.t[-1]); data=arc.y[:,-1]
            for xx in np.linspace(a,end,11):
                r,p,nu,kr,speed,v,n,m,e,w=read(sec,xx,arc.sol(xx))
                X,U,T,N=w
                log.append([r,float(min(n)),float(max(cmax(e,m,n))),audit(X,U,T,r,diff),physical_curvature(X,U,N,e,diff)])
            fields.append(np.copy(w))
            if len(arc.t_events[0]) or not arc.success:
                status="curvature or denominator" if arc.success else arc.message
                break
        if status!="waist":break
    final=data[1+2*Q:].reshape(4,Q,3)
    raw=dict(status=status,endRadius=float(data[0]),capGram=capGram,capGauss=capDef,
        capC=capC,capWorldC=capWorld,peakWorldC=max(capWorld,max((v[4] for v in log),default=0)),peakC=max(capC,max((v[2] for v in log),default=0)),
        peakGram=max(capGram,max((v[3] for v in log),default=0)),
        Ccross=next((row[0] for row in log if row[2]>10/D0LOW),None))
    return raw,final,np.asarray(log),np.asarray(fields)


def physical_curvature(X,U,N,ell,diff):
    Xq=diff(X,1,False);Xqq=diff(X,2,False);Uq=diff(U,1,False)
    v=np.cross(U,Xq);area=np.linalg.norm(v,axis=1)
    if np.min(area)<=1e-12:return 1e12
    normal=v/area[:,None]
    dot=lambda a,b:np.sum(a*b,axis=1)
    e=dot(U,U);f=dot(U,Xq);g=dot(Xq,Xq)
    l=ell*dot(N,normal);m=dot(Uq,normal);n=dot(Xqq,normal)
    tr=(g*l-2*f*m+e*n)/area**2
    de=(l*n-m*m)/area**2
    return float(np.max((abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*de)))/2))


def audit(X,U,T,r,diff):
    Qx=diff(X,1,False)/r
    e=np.sum(U*U,axis=1);f=np.sum(U*Qx,axis=1);g=np.sum(Qx*Qx,axis=1)
    return float(np.max(abs((e+g)/2-1)+np.hypot((e-g)/2,f)))


def join(a,b,chord):
    # Opposing proper-meridian frames meet along the same material waist.
    # Give arbitrary rigid poses: reflect upper z first, then only proper rotations.
    ref=np.array([1.,1.,-1.]);x,u,t,n=a;y,v,w,m=b*ref
    xc=x.mean(0);yc=y.mean(0)
    AA=np.concatenate([x-xc,u,t,n]); BB=np.concatenate([y-yc,-v,w,m])
    # Reversing the meridian and reflecting the ambient frame cancel in the normal.
    # At the zero-state waist the lower and reflected upper normals coincide.
    mat=BB.T@AA;l,s,rt=np.linalg.svd(mat)
    S=l@np.diag([1.,1.,np.linalg.det(l@rt)])@rt
    off=xc-yc@S
    return dict(poleDistance=float(np.linalg.norm(off)),target=chord,
                chordError=float(abs(np.linalg.norm(off)-chord)),
                position=float(np.max(np.linalg.norm(y@S+off-x,axis=1))),
                conormal=float(np.max(np.linalg.norm(v@S+u,axis=1))),
                tangent=float(np.max(np.linalg.norm(w@S-t,axis=1))))


def main():
    plans=[("original-pole-values",1.20,1/1.17),("new-pole-values",1.115,1/1.085)]
    results=[];coarse=[]
    for tag,l,u in plans:
        cc=[]
        for i,lam in enumerate((l,u)):
            # This uses both odd and even Cartesian derivatives at the finite pole.
            c0=np.array([.03,-.04,.015,-.02,.035,-.012])*(-1 if i else 1)
            sol=least_squares(lambda c:fast(lam,c,12,8,32,5),c0,bounds=(-.55,.55),
                              max_nfev=12,method="trf",diff_step=.001)
            cc.append(sol.x)
            coarse.append(dict(tag=tag,side=i,cost=float(sol.cost),calls=int(sol.nfev),
                               coefficients=sol.x.tolist(),status=int(sol.status)))
        for D,J,Q,tol,ts in ((20,12,56,2e-9,[0,.5,1.]),(28,18,80,2e-10,[0,.25,.5,.75,1.])):
            for h in ts:
                z=[];world=[]
                for i,lam in enumerate((l,u)):
                    ph=h*np.pi/5 if i else 0.
                    p=h*cc[i];ll=lam**h
                    out,w,rows,fs=build_world(ll,p,D,J,Q,ph,tol)
                    np.savez_compressed(OUT/f"{tag}_{i}_{D}_{h:.2f}.npz",stations=rows,
                                        fields=fs,waist=w,control=p,lambda_value=ll,phase=ph)
                    z.append(out);world.append(w)
                chord=POLE0+4.71*h**3-.03901*h*h*(1-h)
                fit=join(*world,chord) if all(v["status"]=="waist" for v in z) else None
                r=dict(tag=tag,degree=D,angular=J,nodes=Q,time=h,halves=z,join=fit)
                results.append(r)
                print("FREE-POLE",json.dumps(r),flush=True)
                (OUT/"summary.json").write_text(json.dumps(dict(fits=coarse,candidates=results),indent=2))
if __name__=="__main__":main()
