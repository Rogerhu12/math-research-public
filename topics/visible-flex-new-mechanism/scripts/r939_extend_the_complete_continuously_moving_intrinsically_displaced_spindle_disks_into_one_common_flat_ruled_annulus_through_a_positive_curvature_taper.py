"""The fixed spherical material caps, their positive taper and the full common expanding ruled section."""
from fractions import Fraction as F
from flint import arb
import numpy as np
from scipy.integrate import solve_ivp
import r938_develop_the_physical_short_negative_taper_and_continue_its_actual_normal_rulings_across_a_flat_metric as straight
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as source
a=source.a


def enclose_shape(S,angle):
    s,c=angle.sin(),angle.cos();tmin=a(F(1,50));bmax=a(F(29,100));kmax=a(F(139,100))
    todo=[(i,16,j,96,0) for i in range(16) for j in range(96)]
    leaves=0;minq=arb(5);maxb=arb(0);maxk=arb(0);depth=0
    while todo:
        i,n,j,m,k=todo.pop()
        time=a(F(i,n)).union(a(F(i+1,n)));u=(2*arb.pi()*j/m).union(2*arb.pi()*(j+1)/m)
        h=(93-9*time)/100;eta=(13-25*time)/100
        ce,se=eta.cos(),eta.sin();cu,su=u.cos(),u.sin()
        y=ce*s*su+se*c;yu=ce*s*cu
        A=se*s-ce*c*su;B=ce*cu;Au=-ce*c*cu;Bu=-ce*su
        b=1-y**2;d=1-h**2*y**2
        # A^2+B^2=b. Rewriting the denominator removes the dependency on two cancelling angle squares.
        D=(1-h*h)*A**2+h*h*b**2
        Du=2*(1-h*h)*A*Au-4*h*h*b*y*yu
        beta=(1-h*h)*A*B/D
        bu=((1-h*h)*(Au*B+A*Bu)-beta*Du)/D
        q=c*(1+beta**2)-bu;kap=(d/b).sqrt()/(S*h)
        if q>tmin and abs(beta)<bmax and kap<kmax:
            minq=min(minq,q.lower());maxb=max(maxb,abs(beta).upper());maxk=max(maxk,kap.upper())
            leaves+=1;depth=max(depth,k)
        elif k<10:
            todo.extend((2*i+d0,2*n,2*j+d1,2*m,k+1) for d0 in (0,1) for d1 in (0,1))
        else:raise ArithmeticError('Angular ruling enclosure unresolved')
    y=(angle+a(F(13,100))).sin();h0=a(F(84,100))
    all_k=((1-h0**2*y**2)/(1-y**2)).sqrt()/(S*h0)
    return dict(cells=leaves,depth=depth,gauss_convexity_lower=str(minq),shear_ratio_upper=str(maxb),
                maximum_rim_principal_curvature=str(maxk),complete_cap_principal_curvature_upper=str(all_k.upper()))


class Identity:
    rotation=np.eye(3)
    translation=np.zeros(3)
    def strict_rigid(self):return np.eye(3,dtype=int).tolist(),[0,0,0]


def donor(t):
    w=t**3*(10-15*t+6*t*t)
    S=1.02;h=.93-.09*w;eta=.13-.25*w;H=1.12+.95*w
    return source.Cap([S,H,.71,h,0,1],[0.,0.,0.],[0.,0.,0.,0.],Identity(),eta,0.,0.)


def cap_field(cp,s,u):
    q=np.zeros((6,)+u.shape);v=np.zeros_like(q)
    q[0]=cp.cut+s/cp.S;q[1]=1/cp.S;v[0]=u;v[2]=1.
    return cp.evaluate(q,v)[0]


class Clock:
    def __init__(self,cp,width):
        self.taper=width;self.K0=1/cp.S**2
        P0=cp.S*np.sin(cp.cut);v0=np.cos(cp.cut)
        self.ends=[(P0,v0,self.K0)]
        def f(t,y):return [y[1],-self.K0*self.gate(t)*y[0]]
        sol=solve_ivp(f,[0,width],[P0,v0],method='DOP853',rtol=5e-14,atol=3e-15,dense_output=True,max_step=width/18)
        if not sol.success:raise ArithmeticError('Common positive taper did not reach its flat end')
        self.sol=sol.sol
    def gate(self,t):
        x=np.asarray(t,dtype=float)/self.taper
        # A polynomial cutoff with zero first and second derivative on both sides gives continuous K''.
        x=np.clip(x,0.,1.);z=1-x
        return z**3*(10-15*z+6*z*z)
    def field(self,s):
        s=np.asarray(s);P,v=self.sol(s)
        return P,v,-self.K0*self.gate(s)*P


class Shell(straight.Taper):
    def __init__(self,t,n,steps,width):
        cp=donor(t);u=2*np.pi*np.arange(n)/n
        native=cap_field(cp,np.zeros_like(u),u)
        self.snapshots=[];self.calls=0
        super().__init__(Clock(cp,width),native,u,n,steps)
        self.snapshots.append(self.final.copy());self.cp=cp
        self.ends_spectrum={}
    def rhs(self,s,Q):
        if self.calls%4==0:self.snapshots.append(Q.copy())
        self.calls+=1
        return super().rhs(s,Q)
    def point(self,s,u):
        if s<0:return cap_field(self.cp,np.full_like(u,s),u)
        if s>=self.clock.taper:return self.reading(s-self.clock.taper,u)[0]
        # Whole physical taper stations come directly from the integrated frame.
        j=round(s/self.clock.taper*self.steps)
        if abs(j/self.steps-s/self.clock.taper)>1e-10:raise ValueError('Use a stored physical taper stage')
        if j not in self.ends_spectrum:self.ends_spectrum[j]=straight.Series(self.snapshots[j])
        Q=self.ends_spectrum[j].jets(u,0)[0];P,v,A=(z[0] for z in self.clock.field([s]))
        ell=Q[:,0]/P;m=Q[:,1]/P**2;n=(-A/P+m*m)/ell
        X,T,e,N=(Q[:,j:j+3] for j in (2,5,8,11))
        return np.stack((X,T,P*e,n[:,None]*N,(P*m)[:,None]*N+v*e,(P*P*ell)[:,None]*N-P*v*T))


def invert_radial(W):
    out=W.copy();out[[1,4]]*=-1;return out
