"""Directed tensor sampling of a combined polynomial on the full phase times disk.

All scalar argument and Hermite evaluations use Arb. Large Cartesian columns are
evaluated in IEEE binary64 with an explicit forward-error charge. Matrix products
are plain finite dot products; no approximate science is read as an enclosure.
"""
from math import comb
import numpy as np
from flint import arb, fmpq, ctx

ctx.prec=138

def ar(x):
    if isinstance(x,(int,np.integer)):return arb(int(x))
    n,d=float(x).as_integer_ratio()
    return arb(fmpq(n,d))

def upper(x):
    if not x.is_finite():raise ArithmeticError('Nonfinite directed scalar')
    return np.nextafter(float(x.upper()),np.inf)

def pack(x):
    center=float(x.mid());return center,upper(abs(x-ar(center)))

down=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)

class Ball:
    """Endpoints use IEEE double with one outward step after each real operation."""
    def __init__(self,lo,hi=None):self.lo,self.hi=lo,lo if hi is None else hi
    def __add__(self,y):
        if not isinstance(y,Ball):y=Ball(y)
        return Ball(down(self.lo+y.lo),up(self.hi+y.hi))
    __radd__=__add__
    def __neg__(self):return Ball(-self.hi,-self.lo)
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return (-self)+y
    def __mul__(self,y):
        if not isinstance(y,Ball):y=Ball(y)
        a,b,c,d=self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi
        return Ball(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def sqrt(self):
        if np.min(self.lo)<0:raise ArithmeticError('Negative radicand')
        return Ball(down(np.sqrt(self.lo)),up(np.sqrt(self.hi)))
    def magnitude(self):return np.maximum(abs(self.lo),abs(self.hi))


def nodes(n):
    return [(1-(arb.pi()*i/n).cos())/2 if 0<i<n else arb(i//n) for i in range(n+1)]


def spatial_polynomials(degree,modes):
    ans=[]
    def append(m,radial):
        P={}
        for ell,co in enumerate(radial):
            for k in range(0,m+1,2):
                h=comb(m,k)*(-1)**(k//2)
                for r in range(ell+1):
                    ij=(m-k+2*r,k+2*(ell-r))
                    P[ij]=P.get(ij,0)+co*comb(ell,r)*h
        row=[]
        for i,j in ((2,0),(1,1),(0,2)):
            U={}
            for (a,b),z in P.items():
                if a<i or b<j or not z:continue
                a1,b1=a-i,b-j
                # The middle Hessian entry is sqrt(xi*eta) times its stored polynomial.
                key=(a1//2,b1//2)
                f=comb(a,i)*comb(b,j)*(2 if i==2 or j==2 else 1)
                U[key]=U.get(key,0)+16*z*f
            row.append(U)
        ans.append(row)
    for m in modes:append(int(m),[1])
    for m in range(0,degree+1,2):
        for j in range((degree-m)//2+1):
            F=[(-1)**(j-k)*comb(j,k)*comb(j+m+k,j) for k in range(j+1)]
            append(m,[F[0],*[b-a for a,b in zip(F[:-1],F[1:])],-F[-1]])
    return ans


def trig_factor(degree,n):
    # Parameter z=(1-cos(theta))/2 removes endpoint Markov loss.
    loss=(arb.pi()*degree/n)**2/8
    if not loss<1:raise ValueError('Unsuitable trigonometric sampling grid')
    return 1/(1-loss)


class Validator:
    def __init__(self,degree,modes,nxy,nphase,nroot):
        self.degree,self.nphase,self.nroot=degree,nphase,nroot
        samples=[pack(x) for x in nodes(nxy)]
        u=np.array([s[0] for s in samples]);self.phase_nodes=nodes(nphase)
        err=max(s[1] for s in samples)
        if err>2e-15 or u.min()<0 or u.max()>1:raise ArithmeticError('Spatial node error budget exceeded')
        self.x,self.y=np.meshgrid(u,u,indexing='ij')
        y0=(1-self.x)*self.y
        xi,eta=self.x.ravel(),y0.ravel()
        self.X=Ball(np.maximum(0,down(xi-3e-15)),np.minimum(1,up(xi+3e-15)))
        self.Y=Ball(np.maximum(0,down(eta-8e-15)),np.minimum(1,up(eta+8e-15)))
        self.xy=self.X*self.Y
        self.E=1+.5625*self.X;self.D=self.E+.5625*self.Y
        pol=spatial_polynomials(degree,modes)
        self.values=[];self.errors=[]
        for j in range(3):
            vv=[];ee=[]
            for row in pol:
                dic=row[j]
                if not dic:vv.append(0*xi);ee.append(0.);continue
                # Exact integer numerator, common denominator 9 (1/a^2=16/9).
                n=1+max(max(k) for k in dic)
                P=np.zeros((n,n))
                for (a,b),z in dic.items():
                    if abs(z)>=2**53:raise OverflowError('Use exact coefficients of higher precision')
                    P[a,b]=z
                val=np.polynomial.polynomial.polyval2d(xi,eta,P)/9
                norm=arb(sum(abs(z) for z in dic.values()))/9
                # Horner including final /9: at most 4n+2 dependent flops.
                # Coordinates differ from the target nodes by <=3e-15,8e-15;
                # each first partial is bounded by (n-1) times coefficient L1.
                # 32(n+1)*2^-50 dominates both on the unit square.
                ee.append(upper(norm*(32*(n+1))*arb(2)**-50+arb('1e-270')))
                vv.append(val)
            self.values.append(np.array(vv).T.copy());self.errors.append(np.array(ee))
        sp=degree+6+3*nroot;qp=12+2*nroot
        self.p_factor=trig_factor(sp,nxy)**2*trig_factor(qp,nphase)
        self.c_factor=trig_factor(degree+3,nxy)**2*trig_factor(10,nphase)
        delta=(arb(41)/32).sqrt()*(arb(9)/41)**(nroot+1)/(1-arb(9)/41)
        self.tail=3*(arb(94)/100)*(arb(25)/16)**2*(arb(5)/4+delta)**2*delta

    def span(self,i,qs,jet,bound):
        l,r=ar(qs[i]),ar(qs[i+1]);length=r-l
        hmin=arb(84)/100+l/10
        jets=[[list(map(ar,v)) for v in jet[k]] for k in (i,i+1)]
        b=[[ar(y) for y in v] for v in bound]
        worstA,worstC=0.,0.
        diagmax=0.;offmax=0.
        for batch in range(0,len(self.phase_nodes),8):
            ctr=[];rad=[];hh=[];he=[]
            for t in self.phase_nodes[batch:batch+8]:
                q=l+t*length
                side=int(qs[i]>=.5);z=2*q-side;w=z**3*(10+z*(-15+6*z))
                g=[b[side][k]+w*(b[side+1][k]-b[side][k]) for k in range(len(b[0]))]
                f=t**3*(10+t*(-15+6*t));lt=1-t
                weights=(1-f,length*t*lt**3*(1+3*t),length**2*t*t*lt**3/2,
                         f,-length*lt*t**3*(1+3*lt),length**2*lt*lt*t**3/2)
                for vals in zip(*jets[0],*jets[1],strict=True):
                    g.append(sum(a*y for a,y in zip(weights,vals,strict=True)))
                packed=[pack(v) for v in g];ctr.append([x[0] for x in packed]);rad.append([x[1] for x in packed])
                h,er=pack(arb(84)/100+q/10);hh.append(h);he.append(er)
            co=np.array(ctr).T.copy();er=np.array(rad).T.copy()
            h=Ball(down(np.array(hh)-he),up(np.array(hh)+he))
            J=[];nc=len(co)
            for v,e in zip(self.values,self.errors,strict=True):
                center=v@co
                # gamma_{2n} < 4n*2^-53. Factor 2 also encloses rounding
                # in positive matrix products used to compute this budget.
                uncertainty=up(2*(abs(v)@er+e@(abs(co)+er)+(4*nc*2.**-53)*(abs(v)@abs(co)))+1e-265)
                J.append(Ball(down(center-uncertainty),up(center+uncertainty)))
            xx,xy,yy=J
            diagmax=max(diagmax,float(np.max(xx.magnitude())),float(np.max(yy.magnitude())))
            offmax=max(offmax,float(np.max(xy.magnitude())))
            expand=lambda b:Ball(b.lo[:,None],b.hi[:,None])
            E,D,Eta,XiY=map(expand,(self.E,self.D,self.Y,self.xy))
            G=E+(1-h*h)*.5625*Eta
            Nxx=G*E*(1+.5625*Eta)+(h*h-1)*D*(.5625**2)*XiY
            Nyy=G*E*E+(h*h-1)*D*E*E
            A=D*D*(Nyy*xx+Nxx*yy+2*.5625*XiY*(G*E+(h*h-1)*D*E)*xy)
            C=D*D*(xx*yy-XiY*xy*xy)
            Q=h*E*D*(G*E*D).sqrt()
            ac=float(np.max((A+C*Q).magnitude()));cv=float(np.max(C.magnitude()))
            if not np.isfinite(ac+cv):raise ArithmeticError('Nonfinite full-grid enclosure')
            worstA=max(worstA,ac);worstC=max(worstC,cv)
        bound=(self.p_factor*(ar(worstA)+ar(worstC)*self.tail)+self.c_factor*ar(worstC)*self.tail)/hmin
        jfac=trig_factor(self.degree//2+1,len(self.x)-1)**2*trig_factor(5,self.nphase)
        # sqrt(xi*eta)<=1/2 on the simplex. The nonpositive rank-one term of H0
        # can be discarded for the upper bound; c A <= 1/(.84*.8).
        lam=1/(arb(fmpq(84,100))*arb(fmpq(4,5)))+jfac*(ar(diagmax)+ar(offmax)/2)
        detfloor=(1-bound)*(arb(16)/25)**2
        return dict(hessian_upper=upper(lam),conditional_positive_hessian_lower=-upper(-detfloor/lam),
            q=[float(l),float(r)],sample_A_plus_CQ=worstA,sample_C=worstC,
            uniform_relative_MA=upper(bound),upper_text=str(bound.upper()),polynomial_factor=upper(self.p_factor),
            determinant_factor=upper(self.c_factor),Q_tail=upper(self.tail))
