"""A periodic angular basis and a positive height interpolation through two registered Gauss rims."""
import math
import numpy as np
from scipy.interpolate import CubicSpline,CubicHermiteSpline,PPoly,BPoly

TAU=2*np.pi


def norm(x):return np.linalg.norm(x,axis=-1)
def dot(x,y):return np.sum(x*y,axis=-1)


def periodic(x,f):
    x=np.asarray(x);f=np.asarray(f)
    return CubicSpline(np.r_[x,x[0]+TAU],np.concatenate((f,f[:1]),axis=0),bc_type='periodic',extrapolate='periodic')


def measured_rim(X,u,P,t,K):
    p=X[0];T,U,TT,TU,UU=X[1:]
    C=np.cross(U,T);mag=norm(C);N=C/mag[:,None]
    def normal_change(c):return (c-dot(N,c)[:,None]*N)/mag[:,None]
    Ny=P*normal_change(np.cross(TU,T)+np.cross(U,TT));Nu=normal_change(np.cross(UU,T)+np.cross(U,TU))
    theta=np.unwrap(np.arctan2(N[:,1],N[:,0]))
    if np.any(np.diff(np.r_[theta,theta[0]+TAU])<=0):raise ValueError('Nonmonotone measured Gauss longitude')
    r2=1-N[:,2]**2
    theta_u=np.cross(N,Nu)[:,2]/r2;theta_y=np.cross(N,Ny)[:,2]/r2
    if min(theta_u)<=0 or min(r2)<=0 or abs(K)<1e-9:raise ValueError('Degenerate marked donor')
    u_y=-theta_y/theta_u;u_t=u_y/(K*P*P)
    inv=CubicHermiteSpline(np.r_[theta,theta[0]+TAU],np.r_[u,u[0]+TAU],np.r_[1/theta_u,1/theta_u[0]])
    target=TAU*np.ceil(theta[0]/TAU);c=float(inv(target))
    en=U/norm(U)[:,None];eth=np.stack((-np.sin(theta),np.cos(theta),np.zeros(len(u))),axis=1)
    b=np.cross(N,eth);phase=np.arctan2(periodic(theta,dot(en,b))(0.),periodic(theta,dot(en,eth))(0.))
    return dict(theta=theta,u=u,Z=N[:,2],j=1/theta_u,ut=u_t,c=c,cy=float(periodic(theta,u_y)(0.)),phi=float(phase),
        t=float(t),P=float(P),K=float(K),N=N,Ny=Ny,Nu=Nu,e=en,T=np.cross(N,en),X=p)


def bank(rims,count):
    # Install the original nonuniform longitude knots from both ends. This resolves narrow angular features.
    xx=np.sort(np.r_[np.arange(count)*TAU/count,*[q['theta']%TAU for q in rims]])
    x=[0.]
    for a in xx:
        if x[-1]+1e-9<a<TAU-1e-9:x.append(float(a))
    x=np.r_[x,TAU];w=x[:-1];h=np.diff(x)
    coeff=np.zeros((7,len(h),7));coeff[-1,:,0]=1.
    ends=[]
    for i,q in enumerate(rims):
        off=1+3*i;z,j,u_t=[periodic(q['theta'],q[k])(w) for k in ('Z','j','ut')]
        if min(j)<=0:raise ValueError('The measured rim sampling is too coarse for the positive density')
        zz=periodic(w,z);zz.c[-1]+=q['t']-float(zz.integrate(0,TAU))/TAU
        coeff[3:,:,off]=zz.c
        root=periodic(w,np.sqrt(j));sq=np.zeros((7,len(h)))
        for a in range(4):
            for b in range(4):sq[a+b]+=root.c[a]*root.c[b]
        sq[-1]+=1e-12
        sq/=float(PPoly(sq,x).integrate(0,TAU))/TAU
        coeff[:,:,off+1]=sq
        rate=periodic(w,u_t).derivative();coeff[-3:,:,off+2]=rate.c
        ends.append([q['c'],q['cy'],q['phi'],q['t']])
    return x,coeff,np.array(ends)


class Height:
    def __init__(self,x,coeff,ends):
        self.x=x;self.coeff=coeff;self.end=ends
        self.f=PPoly(coeff,x);self.primitive=self.f.antiderivative();self.zero=self.primitive(0.)
        B=BPoly.from_power_basis(self.f).c
        def bounds(a):
            val=B@a
            return float(val.min()),float(val.max())
        basis=np.eye(7);o=basis[0];z=np.zeros(7)
        keys=[(-1.,-o,o,z),(ends[0,3],*basis[1:4]),(ends[1,3],*basis[4:7]),(1.,o,o,z)]
        self.slices=[];self.minimum_bound=1.
        for (a,za,ja,ka),(b,zb,jb,kb) in zip(keys[:-1],keys[1:],strict=True):
            gap=bounds(zb-za)[0]
            if not gap>0:raise ValueError('The two complete Gauss height graphs are not separated')
            def width(j,k):
                lo,hi=bounds(j);M=max(abs(v) for v in bounds(k))
                if lo<=0:raise ValueError('Angular density lacks positive Bernstein certificate')
                return min((b-a)/5,gap/(8*hi),lo/(4*max(M,1e-14)),np.sqrt(gap/(8*max(M,1e-14))))
            h,k=width(ja,ka),width(jb,kb)
            central=(zb-za-h*ja/2-h*h*ka/7-k*jb/2+k*k*kb/7)/(b-a-(h+k)/2)
            bound=min(bounds(central)[0],.75*bounds(ja)[0],.75*bounds(jb)[0])
            if not bound>0:raise ValueError('Nonpositive angular transition density')
            self.minimum_bound=min(self.minimum_bound,bound);base=za.copy()
            for side,lo,hi in ((0,a,a+h),(1,a+h,b-k),(2,b-k,b)):
                # Power coefficients in z=(t-lo)/(hi-lo), in increasing degree.
                jco=np.zeros((7,7));jco[0]=central
                if side!=1:
                    if side==0:chi=[1,0,0,-10,15,-6];value=ja-central;slope=h*ka
                    else:chi=[0,0,0,10,-15,6];value=jb-central-k*kb;slope=k*kb
                    for m,c in enumerate(chi):
                        jco[m]+=c*value;jco[m+1]+=c*slope
                hco=np.vstack((base,(hi-lo)*jco/np.arange(1,8)[:,None]))
                self.slices.append((lo,hi,hco,jco));base=np.sum(hco,axis=0)
            if max(abs(base-zb))>2e-11:raise ArithmeticError('Failed analytic radial mass matching')
        self.stop=np.array([q[1] for q in self.slices])
    def weights(self,t):
        if not -1<=t<=1:raise ValueError('Intrinsic scalar leaves the open sphere chart')
        lo,hi,H,j=self.slices[min(len(self.slices)-1,np.searchsorted(self.stop,t,side='right'))]
        z=(t-lo)/(hi-lo);power=z**np.arange(8)
        return power@H,power[:7]@j,(np.arange(1,7)*power[:6])@j[1:]/(hi-lo)
    def integrate(self,theta):
        local=np.asarray(theta)%TAU
        return self.primitive(local)-self.zero
    def row(self,t,c,u):
        """Invert the monotone primitive in its real lift, then evaluate the full angular basis."""
        H,j,jt=self.weights(t);w=np.asarray(u)-c;turn=np.floor(w/TAU);w=w-turn*TAU
        # Each derivative is positive on the whole circle. Test the cumulative knot masses.
        mass=self.integrate(self.x[:-1])@j
        if np.any(np.diff(np.r_[mass,TAU])<=0):raise ValueError('Mass ordering failed at radial station')
        idx=np.searchsorted(mass,w,side='right')-1;idx=np.clip(idx,0,len(self.x)-2)
        lo=self.x[idx].copy();hi=self.x[idx+1].copy()
        theta=lo+(hi-lo)*(w-mass[idx])/(np.r_[mass,TAU][idx+1]-mass[idx])
        for _ in range(22):
            F=self.integrate(theta);v=self.f(theta);J=F@j;dy=v@j;err=J-w
            if max(abs(err),default=0)<3e-13:break
            lo=np.where(err<0,theta,lo);hi=np.where(err>=0,theta,hi)
            trial=theta-err/dy
            move=np.where((trial>lo)&(trial<hi),trial,(hi+lo)/2)
            theta=np.where(abs(err)<8e-15,theta,move)
        F=self.integrate(theta);v=self.f(theta);J=F@j
        if np.max(abs(J-w),initial=0)>8e-12:raise ArithmeticError('Failed material-angle inversion')
        return theta+turn*TAU,v@H,self.f(theta,nu=1)@H,v@j,F@jt,J+turn*TAU,F@H+turn*TAU*t
