"""Global continuous Codazzi reconstruction with two exact waist traces.
The sphere, meridian, prescribed curvature time law, and forcing width are
fixed across every clock; only the first stage may design the radial metric.
"""
from pathlib import Path
import json, os
import numpy as np
from numpy.polynomial import Polynomial as P
from numpy.polynomial.chebyshev import chebvander
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


ampl=.94
def design(c):
    e,f=c
    t=P([0,1]);y=t*t
    d=y/2+(e*y*y+f*y**3)*(1-y)**2
    p=-t+(1-y)*d.deriv()
    u,rem=divmod(1-p*p,1-y)
    if np.max(abs(rem.coef))>2e-9:raise ValueError("polar polynomial division")
    return d,p,u


def hard(q,a):
    return 1+ampl*((a+a**3/8)*np.cos(2*q)-a**3/8*np.cos(6*q))


class Basis:
    def __init__(self,ab,n,h,t,nodes):
        self.n=n;self.h=h;self.t=t
        self.d,self.p,self.u=design(ab)
        D,pp,uu=self.d,self.p,self.u
        w=uu(t)
        if np.min(w)<=0:raise ValueError("nonvertical meridian")
        self.K=-pp.deriv()(t)*np.exp(-2*D(t))
        self.lat=np.exp(-D(t))*np.sqrt(w)
        self.mer=self.K/self.lat
        self.shape=[]
        self.part=[]
        self.transforms=[]
        x,wx=leggauss(nodes)
        x=(x+1)/2;wx=wx/2
        for p in range(h+1):
            k=2*p
            def model(v):
                Y=chebvander(2*v*v-1,n-1)
                H=((1-v*v)**p)[:,None]*Y
                def comp(v):
                    if p:
                        s=-1+(1+v[:,None])*x
                        factor=(2*np.exp(-2*D(v))*(1-v)**(p-1)*(1+v)**p)
                        weight=x**k*np.exp(2*D(s))*(k+pp(s))
                    else:
                        s=v[:,None]+(1-v[:,None])*x
                        factor=-2*np.exp(-2*D(v))/(1+v)
                        weight=np.exp(2*D(s))*pp(s)
                    return factor[:,None]*np.einsum(
                        "tg,tgn,g->tn",weight,chebvander(2*s*s-1,n-1),wx)
                plus=comp(v)
                minus=comp(-v) if k else plus
                N=(plus+minus)/2
                return np.array([2*H-N,(minus-plus)/2,N])
            data=model(t)
            trace=model(np.array([0.]))
            trace=np.array([trace[2,0],(trace[0,0]+trace[2,0])/2])
            # Coefficients paying the prescribed n and H at the true waist.
            # At K=0 these are kappa and kappa/2 for the inward orientation.
            u,s,vt=np.linalg.svd(trace,full_matrices=True)
            if s[-1]<1e-7:raise ValueError(("linear boundary traces",k,s))
            lift=vt[:2].T@((u.T@np.array([1.,.5]))/s)
            null=vt[2:].T
            self.transforms.append((lift,null))
            self.shape.append(data@null)
            self.part.append(data@lift)
        self.K0=(h+1)*(n-2)

    def hard_component(self,k,phase):
        if k==2:return ampl*(phase+phase**3/8)
        if k==6:return -ampl*phase**3/8
        return 0.

    def matrices(self,q):
        w=len(q);N=len(self.t)*w;nc=self.K0
        F=np.zeros((3,N,nc));B=np.zeros((self.h+1,3,N))
        for i,(basis,part) in enumerate(zip(self.shape,self.part)):
            k=2*i
            A=np.array([np.cos(k*q),np.sin(k*q),np.cos(k*q)])
            j=self.n-2
            F[:,:,i*j:(i+1)*j]=(basis[:,:,None,:]*A[:,None,:,None]).reshape(3,N,j)
            B[i]=(part[:,:,None]*A[:,None,:]).reshape(3,N)
        ref=np.repeat(np.array([self.mer,np.zeros(len(self.t)),self.lat]),w,axis=1)
        return F,B,ref

    def field(self,phase,v,mat):
        F,par,ref=mat
        val=ref+F@v
        for i in (1,3):
            if i<=self.h:val+=self.hard_component(2*i,phase)*par[i]
        return val


class Problem:
    def __init__(self,n,h,nlat,nq,times,L,nodes,hold=False):
        self.n,self.h,self.L=n,h,L
        u=np.r_[0.,(np.arange(nlat)+(.313 if hold else .5))/nlat,1.]
        self.t=np.sin(np.pi*u/2)
        self.q=(np.arange(nq)+(.361 if hold else .073))*2*np.pi/nq
        self.times=times;self.nodes=nodes
        self.M=(h+1)*(n-2)
        self.cache={}
    def model(self,ab):
        k=tuple(ab)
        if k not in self.cache:
            b=Basis(ab,self.n,self.h,self.t,self.nodes)
            if len(self.cache)>16:self.cache.clear()
            self.cache[k]=b,b.matrices(self.q)
        return self.cache[k]
    def calculate(self,C,ab,jac=False,detail=False):
        bas,mat=self.model(ab)
        F,_,_=mat
        K=np.repeat(bas.K,len(self.q))
        R=[];D=[];values=[]
        for a in self.times:
            B=np.array([a**i for i in range(1,self.L+1)])
            field=bas.field(a,B@C,mat)
            l,m,n=field;G=l*n-m*m-K
            H=(l+n)/2;Y=(l-n)/2
            S=np.sqrt(Y*Y+m*m+1e-18)
            curv=np.abs(H)+S
            # Fixed conservative practical curvature screen, reported separately.
            coef=.55
            penalty=coef*np.maximum(curv-3.1,0)
            R.extend([G,penalty])
            values.append(dict(phase=float(a),gauss=float(np.max(abs(G))),
                               RMS=float(np.sqrt(np.mean(G*G))),C=float(np.max(curv))))
            if jac:
                DG=n[:,None]*F[0]+l[:,None]*F[2]-2*m[:,None]*F[1]
                DH=(F[0]+F[2])/2
                DC=np.sign(H)[:,None]*DH+((Y/S)[:,None]*(F[0]-F[2])/2+(m/S)[:,None]*F[1])
                DC*=coef*(curv>3.1)[:,None]
                D.extend([np.concatenate([v*DG for v in B],axis=1),
                          np.concatenate([v*DC for v in B],axis=1)])
        if detail:return values
        if jac:return np.vstack(D)
        return np.concatenate(R)


def actual_positions(ab,model,C,phase,nlat=300,nq=112):
    n,h,L=model
    v=np.array([phase**i for i in range(1,L+1)])@C
    q=2*np.pi*np.arange(nq)/nq
    th=np.linspace(0,np.pi/2,nlat+1)
    mid=(th[1:]+th[:-1])/2
    b=Basis(ab,n,h,np.sin(mid),96)
    field=b.field(phase,v,b.matrices(q)).reshape(3,nlat,nq)
    ds=np.exp(b.d(np.sin(mid)))*(th[1]-th[0])
    ang=q+ampl*((phase+phase**3/8)*np.sin(2*q)/2-phase**3*np.sin(6*q)/48)
    T=np.column_stack((-np.sin(ang),np.cos(ang),np.zeros(nq)))
    modes=np.fft.fftfreq(nq)*nq
    prim=np.zeros(nq,dtype=complex)
    prim[1:]=1/(1j*modes[1:])
    xy=np.fft.ifft(np.fft.fft(T[:,0]+1j*T[:,1])*prim)
    X=np.column_stack((xy.real,xy.imag,np.zeros(nq)))
    F=np.stack((np.tile([0.,0.,1.],(nq,1)),T,
                np.column_stack((-np.cos(ang),-np.sin(ang),np.zeros(nq)))),axis=2)
    poses=[X.copy()];tang=[F[:,:,1].copy()]
    for j in range(nlat):
        l,m,nn=field[:,j]
        w=ds[j]*np.column_stack((m,-l,np.zeros(nq)))
        half=Rotation.from_rotvec(w/2).as_matrix()
        X=X+ds[j]*(F@half)[:,:,0]
        F=F@half@half
        poses.append(X.copy());tang.append(F[:,:,1].copy())
    X=np.array(poses)
    # True exit-coincidence and relative azimuthal derivative on the
    # reconstructed meridian development. The exact polar row is separate.
    t=np.sin(th);r=np.cos(th)*np.exp(b.d(t))
    Xq=np.fft.ifft(np.fft.fft(X,axis=1)*(1j*modes[None,:,None]),axis=1).real
    err=np.linalg.norm(Xq[:-1]-r[:-1,None,None]*np.array(tang)[:-1],axis=2)/r[:-1,None]
    G=np.sum((Xq[:-1]/r[:-1,None,None])**2,axis=2)-1
    diameter=2*np.max(np.linalg.norm(X,axis=2))
    zp=cumulative_trapezoid(np.exp(b.d(t))*np.sqrt(b.u(t)),t,initial=0)
    Daxis=2*np.max(np.hypot(r,zp))
    return dict(polar_spread=float(np.max(np.linalg.norm(X[-1]-X[-1].mean(axis=0),axis=1))),
                sphere_development=float(np.max(err)),G=float(np.max(abs(G))),
                mark=float(xy[0].real-xy[nq//4].imag),sample_diameter=diameter,
                initial_axis_sample_diameter=float(Daxis))


def main():
    tag=os.environ["SCIENCE_INPUT"]
    is_broad=tag=="terminal"
    target=1. if is_broad else .80
    result=dict(a=ampl,terminal=target,stages=[])
    old=None
    ab=np.array([.64,0.])
    for n,h,nt,nq,L,N,free in ((6,3,19,24,3,36,True),(8,4,27,36,3,52,False)):
        grid=np.linspace(target/6,target,6)
        fit=Problem(n,h,nt,nq,grid,L,N)
        audit=Problem(n,h,2*nt+1,2*nq+1,np.linspace(0,target,17),L,96,True)
        init=np.zeros((L,fit.M))
        if old is not None:
            no,ho,co=old
            # Keep the old H itself when increasing angular and radial spaces;
            # at the new controls each null-space parameterization is different.
            o=Basis(ab,no,ho,np.array([0.]),96);nn=fit.model(ab)[0]
            for k in range(ho+1):
                oldlift,oldnull=o.transforms[k];newlift,newnull=nn.transforms[k]
                for j in range(L):
                    vv=oldnull@co[j,k*(no-2):(k+1)*(no-2)]
                    strength=(ampl if j==0 and k==1 else
                              ampl/8 if j==2 and k==1 else -ampl/8 if j==2 and k==3 else 0)
                    vv=vv+strength*oldlift
                    tmp=np.zeros(n);tmp[:no]=vv
                    init[j,k*(n-2):(k+1)*(n-2)]=newnull.T@(tmp-strength*newlift)
        def unpack(v):
            return (v[:L*fit.M].reshape(L,fit.M),v[-2:] if free else ab)
        def fun(v):return fit.calculate(*unpack(v))
        def jac(v):
            c,p=unpack(v);J=fit.calculate(c,p,True)
            if free:
                for d in np.eye(2)*7e-6:
                    J=np.column_stack((J,(fit.calculate(c,p+d)-fit.calculate(c,p-d))/1.4e-5))
            return J
        x0=np.r_[init.ravel(),ab] if free else init.ravel()
        lo=np.r_[np.full(L*fit.M,-12.),.27,-.45] if free else np.full(len(x0),-12.)
        hi=np.r_[np.full(L*fit.M,12.),1.17,.45] if free else np.full(len(x0),12.)
        sol=least_squares(fun,np.clip(x0,lo+1e-8,hi-1e-8),jac=jac,bounds=(lo,hi),
             x_scale="jac",max_nfev=100 if free else 100,xtol=1e-11,ftol=1e-11,gtol=1e-12)
        C,params=unpack(sol.x);ab=np.array(params);old=(n,h,C.copy())
        vals=audit.calculate(C,ab,detail=True)
        xyz=[actual_positions(ab,(n,h,L),C,w) for w in [0,target/2,target]]
        row=dict(n=n,h=h,controls=ab.tolist(),trained=free,nfev=sol.nfev,
             coeff=C.tolist(),audit=vals,positions=xyz)
        result["stages"].append(row)
        print("CODAZZI_MOVIE",tag,n,h,ab.tolist(),sol.nfev,
              max(v["gauss"] for v in vals),max(v["C"] for v in vals),xyz,flush=True)
        Path("codazzi.json").write_text(json.dumps(result,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
