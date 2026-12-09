"""A clamped radial curvature target with a fixed positive material speed and exact Bernstein enclosure."""
from math import comb
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse


def insert(U,cp,p,u):
    k=max(i for i in range(len(U)-1) if U[i]<=u<U[i+1])
    s=U.count(u)
    out=cp[:k-p+1]
    for i in range(k-p+1,k-s+1):
        alpha=Fraction(u-U[i],U[i+p]-U[i])
        if isinstance(cp[i],np.ndarray):alpha=float(alpha)
        out.append(alpha*cp[i]+(1-alpha)*cp[i-1])
    out+=cp[k-s:]
    return U[:k+1]+[u]+U[k+1:],out


def extract(cells,coef,degree):
    U=[0]*degree+list(range(cells+1))+[cells]*degree
    cp=list(coef)
    for j in range(1,cells):
        for _ in range(degree-1):
            U,cp=insert(U,cp,degree,j)
    if len(cp)!=cells*degree+1:raise ValueError("Bezier extraction length")
    return [cp[i*degree:i*degree+degree+1] for i in range(cells)]


def elevate(c):
    d=len(c)-1
    out=[c[0]]
    for i in range(1,d+1):
        f=Fraction(i,d+1)
        if isinstance(c[i],np.ndarray):f=float(f)
        out.append(f*c[i-1]+(1-f)*c[i])
    return out+[c[-1]]


class Speed:
    def __init__(self,stop,flat,coeff):
        self.stop=float(stop);self.flat=float(flat);self.coeff=np.asarray(coeff)
        n=len(coeff)-3
        if min(coeff)<=0:raise ValueError("unit-speed change must be increasing")
        self.k=np.r_[[0.]*3,np.arange(n+1,dtype=float),[float(n)]*3]
        self.q=BSpline(self.k,coeff,3)
        self.prim=self.q.antiderivative()
        self.cells=n
        self.physical_stop=float(self.length(stop))
    def speed(self,s):
        z=np.asarray(s);return np.where(z>=self.stop,self.flat,self.q(np.clip(z/self.stop*self.cells,0,self.cells)))
    def length(self,s):
        z=np.asarray(s);t=np.clip(z/self.stop*self.cells,0,self.cells)
        return self.stop/self.cells*(self.prim(t)-self.prim(0))+np.maximum(z-self.stop,0)*self.flat
    def exact_length(self):
        n=self.cells
        return Fraction(self.stop)/n*sum(Fraction(float(x))*int(self.k[j+4]-self.k[j])/4 for j,x in enumerate(self.coeff))


def make_speed(spline,stop,flat,n=22,factor=1.):
    t=np.r_[[0.]*3,np.arange(n+1,dtype=float),[float(n)]*3]
    positions=np.array([sum(t[i+1:i+4])/3 for i in range(n+3)])*stop/n
    a=np.exp(spline(positions)[:,0])*factor
    a[:3]=1.;a[-3:]=flat
    return Speed(stop,flat,a)


class CircleRadius:
    def __init__(self,speed,total,bc,cells=25,kmax=.95):
        self.speed=speed;self.stop=speed.stop;self.total=total
        self.L=speed.physical_stop;self.bc=tuple(bc);self.cells=cells;self.kmax=kmax
        self.knots=np.r_[[0.]*5,np.arange(cells+1,dtype=float),[float(cells)]*5]
        nc=cells+5;self.n=nc
        self.b=BSpline(self.knots,np.eye(nc),5)
        B=[];second=[]
        for poly in extract(cells,np.eye(nc),5):
            D=[20*(poly[j+2]-2*poly[j+1]+poly[j])/(self.L/cells)**2 for j in range(4)]
            B.extend(poly);second.extend(elevate(elevate(D)))
        self.B=np.asarray(B);self.D=np.asarray(second)
        self.const_ineq=np.vstack((self.D-kmax*self.B,-self.D-kmax*self.B))
        hard=self.boundary([float(x) for x in bc],self.L/cells,speed.flat*(total-self.stop))
        self.bounds=[(0.01,15.)]*nc
        for j,h in zip([0,1,2,nc-3,nc-2,nc-1],hard):
            self.bounds[j]=h,h
    @staticmethod
    def boundary(bc,h,last):
        c,d,dd=bc
        a=c+h*d/5
        b=a+2*(a-c+h*h*dd/20)
        # Straight regular polar end, dC/dell=-1.
        return [c,a,b,last+3*h/5,last+h/5,last]
    def evaluate(self,s,c):
        s=np.asarray(s);y=self.speed.length(s)*self.cells/self.L
        return np.where(s>=self.stop,self.speed.flat*(self.total-s),self.b(np.clip(y,0,self.cells))@c)
    def schur(self,s,g,t):
        A=self.speed.speed(s);D=self.total-s;e=np.exp(t);f=1/e
        U=e*A*A-g[:,0,0];L=g[:,0,0]-f*A*A
        cross=g[:,0,1]**2
        if min(U.min(),L.min())<1e-11:return None
        a=f*(g[:,1,1]+cross/U);b=e*(g[:,1,1]-cross/L)
        if (b<=0).any() or (a>b+1e-12).any():return None
        return D*np.sqrt(a),D*np.sqrt(b)
    def solve(self,s,g,t):
        ranges=self.schur(s,g,t)
        if ranges is None:return None
        lo,hi=ranges
        # Every material point enters. Restricting to a near worst direction would invalidate this test.
        free=s<self.stop
        pole=self.speed.flat*(self.total-s[~free])
        if (pole<lo[~free]-5e-10).any() or (pole>hi[~free]+5e-10).any():return None
        # Repeated radial positions share a row; retain their full supremum and infimum.
        nodes,rev=np.unique(s[free],return_inverse=True)
        l=np.full(len(nodes),-np.inf);u=np.full(len(nodes),np.inf)
        np.maximum.at(l,rev,lo[free]);np.minimum.at(u,rev,hi[free])
        if (l>u+1e-10).any():return None
        M=self.b(np.clip(self.speed.length(nodes)*self.cells/self.L,0,self.cells))
        C=sparse.vstack([sparse.csr_matrix(self.const_ineq),sparse.csr_matrix(M),sparse.csr_matrix(-M)],format="csr")
        rhs=np.r_[np.full(len(self.const_ineq),-2e-7),u,-l]
        sol=linprog(np.zeros(self.n),A_ub=C,b_ub=rhs,bounds=self.bounds,method="highs")
        if not sol.success:return None
        return sol.x
    def interval_proof(self,c):
        coef=[Fraction(float(v)) for v in c]
        h=self.speed.exact_length()/self.cells
        last=Fraction(self.speed.flat)*(Fraction(float(self.total))-Fraction(self.stop))
        hard=self.boundary([Fraction(float(v)) for v in self.bc],h,last)
        for j,v in zip([0,1,2,self.n-3,self.n-2,self.n-1],hard):coef[j]=v
        low=None;upper=Fraction(0);GB=Fraction(0)
        for ps in extract(self.cells,coef,5):
            d=elevate(elevate([20*(ps[k+2]-2*ps[k+1]+ps[k])/(h*h) for k in range(4)]))
            for p,sec in zip(ps,d):
                if p<=0:raise ArithmeticError("positive curvature target has a nonpositive Bernstein ordinate")
                upper=max(upper,abs(sec)/p)
                low=p if low is None else min(low,p)
        if upper>Fraction(98,100)/Fraction(101,100)**2:raise ArithmeticError(("whole target curvature guard",float(upper)))
        # The exact integer comparisons precede the printed, outward float summary.
        return dict(K_absolute_upper=float(np.nextafter(float(upper),np.inf)),
                    minimum_Bernstein_radius=float(np.nextafter(float(low),-np.inf)),
                    speed_minimum_coefficient=float(self.speed.coeff.min()),cells=self.cells,
                    curvature_bernstein_inequalities=12*self.cells,certified_to_radius_1p01=True,
                    full_physical_meridian_length=float(h*self.cells+last),
                    boundary_decimals_are_exact_binary_inputs=True)
