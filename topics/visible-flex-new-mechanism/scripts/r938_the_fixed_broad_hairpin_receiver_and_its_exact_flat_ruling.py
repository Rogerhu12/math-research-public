"""Physical hairpin inlet, fixed broad meridian, and endpoint-constrained radial columns."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import BSpline
from scipy.special import expit, roots_legendre

D = 2.56
R = D / np.pi
LEFT = .58
RIGHT = LEFT + .90
END = RIGHT + .26 + .02
EPS = 1e-12
A = (1.568-.002)/(3.9-.002)


def gate(x, deriv=0):
    z=np.asarray(x,dtype=float)
    ok=(z>0)&(z<1)
    h=np.clip(z,1e-12,1-1e-12)
    y=expit(1/(1-h)-1/h)
    if deriv:
        return np.where(ok,y*(1-y)*(1/h**2+1/(1-h)**2),0.)
    return np.where(z<=0,0.,np.where(z>=1,1.,y))


# The analytic definition is the normalized primitive of the even-ended density.
# Each positive shoulder has width .07 and the constant core has length .83.
# Both shoulder integrals together contribute .07; the normalization is .90.
GL, GW=roots_legendre(48)
def step(x,deriv=0):
    z=np.clip(np.asarray(x,dtype=float),0.,1.)
    if deriv:
        l=(z-.015)/.07; r=(.985-z)/.07
        if deriv==1:return gate(l)*gate(r)/.90
        return (gate(l,1)*gate(r)-gate(l)*gate(r,1))/(.07*.90)
    y=np.minimum(z,1-z)
    rr=np.clip((y-.015)/.07,0,1)
    integ=.07*rr*np.sum(gate(.5*rr[...,None]*(GL+1))*GW,axis=-1)/2
    integ=(integ+np.maximum(y-.085,0))/.90
    return np.where(z<=.5,integ,1-integ)


def prof(s):
    s=np.asarray(s)
    v=np.zeros(s.shape);vp=np.zeros(s.shape)
    mask=s<=.32;x=s[mask]/.32;q=step(x);q1=step(x,1);q2=step(x,2)
    v[mask]=-EPS*q1*(1-2*q)/.32
    vp[mask]=-EPS*(q2*(1-2*q)-2*q1*q1)/.32**2
    for start,sgn in ((.32,1.),(RIGHT,-1.)):
        for offset,v0,delta in ((0,0,.58),(.18,.58,-.58)):
            mask=(s>=start+offset)&(s<=start+offset+.08)
            z=(s[mask]-start-offset)/.08
            v[mask]=sgn*(v0+delta*step(z));vp[mask]=sgn*delta*step(z,1)/.08
        mask=(s>start+.08)&(s<start+.18)
        v[mask]=sgn*.58
    return v,vp


def logistic(x):
    l=expit(2000*(A-x));r=expit(-2000*(A+x))
    return .002+3.898*(l-r), -7796*(l*(1-l)-r*(1-r))


class Waist:
    def __init__(self,phase):
        self.phase=phase
        self.cuts=[0,A-.012,A,A+.012,1.005,1.01,D/2]
        def integrate(f):
            return sum(quad(f,a,b,epsabs=3e-15,epsrel=3e-14)[0]
                       for a,b in zip(self.cuts[:-1],self.cuts[1:]))
        ic=integrate(lambda x:float(1-gate((x-1.005)/.005)))
        ik=integrate(lambda x:float((1-gate((x-1.005)/.005))*((1-phase)*.5+phase*logistic(x)[0])))
        self.outer=(np.pi/2-ik)/(D/2-ic)
        def rhs(x,y):
            k=self.curv(x)[0]
            return [k,-np.sin(y[0]),np.cos(y[0]),y[1]*np.cos(y[0])]
        self.sol=solve_ivp(rhs,(0,D/2),[0.,0.,0.,0.],method='DOP853',max_step=.0035,
                           rtol=2e-13,atol=4e-15,dense_output=True)
        end=self.sol.y[:,-1];self.x0=-end[1];self.y1=end[2]
        self.area=4*(end[3]+self.x0*end[2])
        if not self.sol.success or abs(end[0]-np.pi/2)>3e-11 or self.outer<=.0001:
            raise ValueError('Physical hairpin closure')
        self.grid=np.unique(np.r_[np.linspace(0,D/2,2049),self.cuts])
        self.tgrid=self.sol.sol(self.grid)[0]

    def curv(self,x):
        k,dk=logistic(x);c=1-gate((x-1.005)/.005);cx=-gate((x-1.005)/.005,1)/.005
        k=(1-self.phase)*.5+self.phase*k
        return c*k+(1-c)*self.outer,cx*(k-self.outer)+c*self.phase*dk

    def inverse(self,a):
        # Use a full continuous lift. At mirror endpoints both adjacent formulas agree.
        quadrant=np.floor(a/(np.pi/2)).astype(int)
        z=a-quadrant*(np.pi/2)
        even=quadrant%2==0
        q=np.where(even,z,np.pi/2-z)
        x=np.interp(q,self.tgrid,self.grid)
        for _ in range(7):
            x=np.clip(x+(q-self.sol.sol(x.ravel())[0].reshape(x.shape))/self.curv(x)[0],0,D/2)
        values=self.sol.sol(x.ravel()).reshape((4,)+x.shape)
        if np.max(abs(values[0]-q))>6e-11:raise ValueError('Material waist inverse')
        k,kx=self.curv(x)
        lift=quadrant*np.pi/2+np.where(even,x/R,np.pi/2-x/R)
        A0=lift-a
        xy=np.stack(((self.x0+values[1])*np.where(np.isin(quadrant%4,[0,3]),1,-1),
                      values[2]*np.where(quadrant%4<2,1,-1)),axis=-1)
        return A0,1/(R*k)-1,-np.where(even,1,-1)*kx/(R*k**3),xy

    def material(self,u):
        j=np.floor(u/(np.pi/2)).astype(int);z=u-j*np.pi/2
        q=np.where(j%2==0,z,np.pi/2-z)
        v=self.sol.sol((R*q).ravel()).reshape((4,)+q.shape)
        a=j*np.pi/2+np.where(j%2==0,v[0],np.pi/2-v[0])
        x=(self.x0+v[1])*np.where(np.isin(j%4,[0,3]),1,-1)
        y=v[2]*np.where(j%4<2,1,-1)
        return a,np.stack((x,y),axis=-1),self.curv(R*q)[0]


class Radial:
    """Every column has zero final v' moment; the ruling column has zero left moment."""
    def __init__(self,n):
        knots=np.r_[np.zeros(4),np.arange(1,n-3)/(n-3),np.ones(4)]
        self.bs=BSpline(knots,np.eye(n),3,extrapolate=False)
        self.n=n
        cut={0.,.32,.40,.50,LEFT,RIGHT,RIGHT+.08,RIGHT+.18,RIGHT+.26,END}
        for a,L in ((0,.32),(.32,.08),(.50,.08),(RIGHT,.08),(RIGHT+.18,.08)):
            cut.update(a+L*z for z in (.015,.085,.915,.985))
        for j in range(1,n-3):
            x=brentq(lambda z:float(step(np.asarray(z))-j/(n-3)),.015,.985,xtol=1e-15)
            cut.update((LEFT*x,RIGHT+(END-RIGHT)*x))
        # Actual radial spline break preimages are included in the moment quadrature.
        self.cut=np.array(sorted(cut))
        self.left_den=self.integral(lambda s:prof(s)[1]*self.bump(s,.32,.40)[0],0,LEFT)
        self.right_den=self.integral(lambda s:prof(s)[1]*self.bump(s,RIGHT,RIGHT+.08)[0],RIGHT,END)
        self.left_gain=self.integral(lambda s:prof(s)[1]*self.raw(s)[0][:,-1],0,LEFT)/self.left_den
        self.left_mom=self.integral(lambda s:prof(s)[1][:,None]*self.raw(s)[0],0,LEFT)
        self.left_mom[0]=0.;self.left_mom[-1]=0.
        self.final=self.integral(lambda s:prof(s)[1][:,None]*self.after_left(s)[0],0,END)/self.right_den
        self.final[0]=0.
        def rhs(t,y):
            x=np.array([t]);v,vp=prof(x)
            return np.r_[-v[0],vp[0]*self.columns(x)[0][0]]
        dim=4*n+2
        self.ode=solve_ivp(rhs,(0,END),np.r_[R,np.zeros(dim)],method='DOP853',rtol=5e-12,
                            atol=1e-14,max_step=.002,dense_output=True)
        if not self.ode.success:raise ValueError('Radial quadrature')
        self.Pleft=self.ode.sol(LEFT)[1:]
        self.Pleft[0]=0.;self.Pleft[1+2*n:]=0.

    @staticmethod
    def bump(s,a,b):
        t=(s-a)/(b-a);S=step(t);d=step(t,1)/(b-a)
        return 4*S*(1-S),4*d*(1-2*S)

    def integral(self,f,a,b):
        knots=np.unique(np.r_[a,self.cut[(self.cut>a)&(self.cut<b)],np.arange(a,b,.008),b])
        lo=knots[:-1];hi=knots[1:];xx=(lo[:,None]+hi[:,None]+(hi-lo)[:,None]*GL)/2
        y=f(xx.ravel());w=((hi-lo)[:,None]*GW/2).ravel()
        return np.tensordot(w,y,axes=(0,0))

    def raw(self,s):
        s=np.asarray(s);n=self.n
        ar=np.zeros((len(s),2*n+2));ds=np.zeros_like(ar)
        def S(a,b):
            z=(s-a)/(b-a)
            return step(z),step(z,1)/(b-a)
        f,df=S(0,.32);ar[:,0]=1-f;ds[:,0]=-df
        l,dl=S(0,LEFT);r,dr=S(RIGHT,END);B=self.bs(l);B1=self.bs(l,1)*dl[:,None]
        ar[:,1:1+n]=B*l[:,None]*(1-r[:,None])
        ds[:,1:1+n]=(B1*l[:,None]+B*dl[:,None])*(1-r[:,None])-B*l[:,None]*dr[:,None]
        V=self.bs(r);V1=self.bs(r,1)*dr[:,None]
        ar[:,1+n:-1]=V*(r*(1-r))[:,None]
        ds[:,1+n:-1]=V1*(r*(1-r))[:,None]+V*((1-2*r)*dr)[:,None]
        e,de=S(.32,LEFT);ar[:,-1]=(s-LEFT)*e*(1-r)
        ds[:,-1]=(e+(s-LEFT)*de)*(1-r)-(s-LEFT)*e*dr
        return ar,ds

    def after_left(self,s):
        b,d=self.raw(s);w,dw=self.bump(s,.32,.40)
        b[:,-1]-=self.left_gain*w;d[:,-1]-=self.left_gain*dw
        return b,d

    def columns(self,s):
        b,d=self.after_left(s);a,da=self.bump(s,RIGHT,RIGHT+.08)
        b=b-a[:,None]*self.final;d=d-da[:,None]*self.final
        l,dl=self.bump(s,.32,.40)
        q=l/self.left_den-a/self.right_den;dq=dl/self.left_den-da/self.right_den
        lm=self.left_mom[1:-1]
        # Extra columns keep the entire non-Fourier waist movable, with no undifferentiated
        # waist contribution in the ruling angle or its two angular derivatives.
        return (np.column_stack((b[:,:-1],b[:,1:-1]-q[:,None]*lm,b[:,-1])),
                np.column_stack((d[:,:-1],d[:,1:-1]-dq[:,None]*lm,d[:,-1])))

    def fields(self,s):
        s=np.asarray(s);v,vp=prof(s);arch=self.ode.sol(s)
        phi,ds=self.columns(s);P=arch[1:].T.copy()
        flat=(s>=LEFT)&(s<=RIGHT)
        P[flat]=self.Pleft
        P[s>=END-1e-14]=0.
        return arch[0],v,vp,phi,ds,P


def angular(a,waist,m):
    w0,w1,w2,xy=waist.inverse(a)
    k=2*np.arange(1,m+1)[:,None]
    tr=k*a[None,:]
    tab=[np.vstack((q,k**i*np.sin(tr+i*np.pi/2))) for i,q in enumerate((w0,w1,w2))]
    # Higher derivatives of the waist are not required, since its fixed radial column has zero integrated left moment.
    tab.extend(np.vstack((np.zeros_like(w0),k**i*np.sin(tr+i*np.pi/2))) for i in (3,4))
    return tab,xy


def flat_rate(pc,p,tab):
    # P is stored as angular coefficients at the inlet. pc[0] is exactly zero.
    v=[pc @ t for t in tab];phi=-v[0];y,yp,ypp,yppp=v[1:]
    r=np.sqrt(1-y*y);rp=-y*yp/r;rpp=-(yp*yp+y*ypp+rp*rp)/r
    w=yp/r;wp=(ypp-w*rp)/r;wpp=(yppp-w*rpp-2*wp*rp)/r
    co=np.cos(phi);si=np.sin(phi);L=r*co+w*si;M=-r*si+w*co
    Lp=rp*co+wp*si-y*M;Mp=-rp*si+wp*co+y*L
    Lpp=rpp*co+wpp*si-2*y*(-rp*si+wp*co)-yp*M-y*y*L
    Mpp=-rpp*si+wpp*co+2*y*(rp*co+wp*si)+yp*L-y*y*M
    z=-M/(p*L);zp=(-Mp/p-z*Lp)/L;zpp=(-Mpp/p-z*Lpp-2*zp*Lp)/L
    return [z,zp,zpp],L
