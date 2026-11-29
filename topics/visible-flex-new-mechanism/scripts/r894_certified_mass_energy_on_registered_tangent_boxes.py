"""Primal/dual enclosure on complete registered cells with genuine world tangent boxes."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt


BITS=76
S=1<<BITS


def q(x):
    if hasattr(x,'item'):x=x.item()
    return Q(x)


def floorq(x):return x.numerator//x.denominator
def ceilq(x):return -floorq(-x)


@dataclass(frozen=True)
class I:
    lo:Q
    hi:Q

    def __post_init__(self):
        if self.lo>self.hi:raise ValueError('reversed enclosure')

    def __add__(self,o):
        o=interval(o);return hull(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+(-interval(o))
    def __rsub__(self,o):return interval(o)-self
    def __mul__(self,o):
        o=interval(o);v=[a*b for a in (self.lo,self.hi) for b in (o.lo,o.hi)]
        return hull(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=interval(o)
        if o.lo<=0<=o.hi:raise ArithmeticError('denominator contains zero')
        return self*hull(1/o.hi,1/o.lo)

    def sq(self):
        a,b=self.lo,self.hi
        return hull(0 if a<=0<=b else min(a*a,b*b),max(a*a,b*b))

    def sqrt(self):
        if self.lo<0:raise ArithmeticError('negative squared length')
        a=isqrt(floorq(self.lo*S*S));b=isqrt(floorq(self.hi*S*S))
        return I(Q(a,S),Q(b+int(Q(b*b,S*S)<self.hi),S))


def hull(a,b):
    return I(Q(floorq(q(a)*S),S),Q(ceilq(q(b)*S),S))


def interval(x):
    if isinstance(x,I):return x
    if isinstance(x,(tuple,list)):return hull(*x)
    return hull(x,x)


def atani(x,n):
    v=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n));v1=v+(-1)**n*x**(2*n+1)/(2*n+1)
    return hull(min(v,v1),max(v,v1))


PI=16*atani(Q(1,5),30)-4*atani(Q(1,239),12)


@lru_cache(maxsize=32768)
def wave(turn0,turn1,n):
    # Bound the values at the midpoint, then enclose the full interval by the global derivative.
    t=n*(turn0+turn1)/2;k=floorq(4*t+Q(1,2));x=PI*(2*(t-Q(k,4)))
    xx=x.sq();sn=x;cs=interval(1);ss=sn;cc=cs
    for j in range(1,15):
        sn=-(sn*xx)/((2*j)*(2*j+1));ss=ss+sn
        cs=-(cs*xx)/((2*j-1)*(2*j));cc=cc+cs
    # |x| <= pi/4 < 1, Taylor's remainder for degree 28/29 is at most 1/29!.
    fac=1
    for j in range(1,30):fac*=j
    pad=interval(Q(1,fac))+PI*(n*(turn1-turn0));wide=I(-pad.hi,pad.hi)
    c,s=((cc,ss),(-ss,cc),(-cc,-ss),(ss,-cc))[k%4]
    def clip(z):
        a=z+wide;return I(max(a.lo,Q(-1)),min(a.hi,Q(1)))
    return clip(c),clip(s)


def split(c,t):
    left=[c[0]];right=[c[-1]]
    while len(c)>1:
        c=[(1-t)*a+t*b for a,b in zip(c,c[1:])]
        left.append(c[0]);right.append(c[-1])
    return left,right[::-1]


def restricted(c,lo,hi):
    if lo:_,c=split(c,lo)
    if hi<1:c,_=split(c,(hi-lo)/(1-lo))
    return hull(min(c),max(c))


def material(board,x0,x1,p0,p1,cut):
    """Actual Bernstein and real Fourier coefficients interpreted as exact rationals."""
    left,right=cut;nu=len(board)-1;k=(len(board[0])-1)//2
    lo,hi=(x0-left)/(right-left),(x1-left)/(right-left)
    b=[restricted([row[i] for row in board],lo,hi) for i in range(2*k+1)]
    d=[restricted([nu*(board[j+1][i]-board[j][i])/(right-left) for j in range(nu)],lo,hi) for i in range(2*k+1)]
    val=b[0];du=d[0];dp=interval(0)
    for n in range(1,k+1):
        c,s=wave(p0,p1,n);i=2*n-1
        val+=b[i]*c+b[i+1]*s
        du+=d[i]*c+d[i+1]*s
        dp+=n*(b[i+1]*c-b[i]*s)
    return val,du,dp


def rational_rotation(f,k,cosine,sine):
    c,s=q(cosine),q(sine)
    if c*c+s*s!=1:raise ValueError('rotation must be an exact point of the rational unit circle')
    z=f.copy();v,w=Q(1),Q(0);na=2*k+1
    for j in range(1,k+1):
        v,w=v*c-w*s,w*c+v*s
        for base in (0,na):
            i=base+2*j-1
            z[i],z[i+1]=v*f[i]+w*f[i+1],-w*f[i]+v*f[i+1]
    return z


def mix(table,vec):
    return [sum(q(a)*b for a,b in zip(row,vec,strict=True)) for row in table]


class AdmissibleTests:
    """One actual pair of trace tests. No finite quadrature matrix is used as a rigorous energy."""
    def __init__(self,reader,trace,cosine,sine):
        if not reader.hard:raise ValueError('the actual finite full-cap solve is required')
        self.cuts=list(map(q,reader.cuts));self.nu=reader.nu;self.k=reader.k;self.mu=q(reader.mu)
        f=list(map(q,trace));na=2*self.k+1
        if len(f)!=2*na:raise ValueError('the full data of both named rims are required')
        other=rational_rotation(f,self.k,cosine,sine)
        coeff=mix(reader.C,other);flux=mix(reader.H,f)
        coeff[:na]=other[:na];coeff[-na:]=other[-na:]
        def tab(v):return [v[i:i+na] for i in range(0,len(v),na)]
        self.U=tab(coeff);self.Ju=tab(flux[:reader.n]);self.Ja=tab(flux[reader.n:])
        bw=Q(0)
        for j in range(na):
            bw+=(2 if j==0 else 1)*(f[na+j]*self.Ju[-1][j]-f[j]*self.Ju[0][j])
        self.twice_boundary=2*PI*bw

    def integrate_cell(self,i,u0,u1,p0,p1,tangents):
        cut=self.cuts[i:i+2];a,b,p,r=map(q,(u0,u1,p0,p1))
        if not cut[0]<=a<b<=cut[1] or not 0<=p<r<=1:raise ValueError('invalid material box')
        X,Y=[[interval(v) for v in row] for row in tangents]
        if len(X)!=3 or len(Y)!=3:raise ValueError('two true Cartesian material tangents required')
        cross=[X[(j+1)%3]*Y[(j+2)%3]-X[(j+2)%3]*Y[(j+1)%3] for j in range(3)]
        sq=sum((z.sq() for z in cross),interval(0));rho=sq.sqrt()
        if rho.lo<=0:return None
        def field(table):
            board=table[i*self.nu:(i+1)*self.nu+1]
            return material(board,a,b,p,r,cut)
        U,ur,up=field(self.U);ju,jur,_=field(self.Ju);ja,_,jap=field(self.Ja)
        # Sum of physical squared vectors avoids estimating cancelling metric entries separately.
        g=sum(((ur*y-up*x).sq() for x,y in zip(X,Y)),interval(0))/rho
        v=sum(((ju*x+ja*y).sq() for x,y in zip(X,Y)),interval(0))/rho
        primal=g+self.mu*rho*U.sq();dual=v+(jur+jap).sq()/(self.mu*rho)
        area=2*PI*((b-a)*(r-p))
        return area*primal,area*dual

    def verify(self,world_identity,tangent_box,radial_parts,angular_parts,target_eta):
        """Source must rigorously bound both true registered tangents on every closed cell."""
        if type(radial_parts) is not int or type(angular_parts) is not int or min(radial_parts,angular_parts)<1:
            raise ValueError('positive whole-cell subdivision counts required')
        eta=q(target_eta)
        if not 0<=eta<1:raise ValueError('invalid desired relative Gram accuracy')
        up=interval(0);dn=interval(0);unresolved=[];count=0
        for i,(left,right) in enumerate(zip(self.cuts,self.cuts[1:])):
            for a in range(radial_parts):
                lo=left+(right-left)*Q(a,radial_parts);hi=left+(right-left)*Q(a+1,radial_parts)
                for j in range(angular_parts):
                    box=(lo,hi,Q(j,angular_parts),Q(j+1,angular_parts));source=tangent_box(*box)
                    if (source['world_identity']!=world_identity or list(map(q,source['cell']))!=list(box)
                            or source['coordinates']!='registered_u_and_phi_radians' or source['certified'] is not True):
                        raise ValueError('different world, labels, extent or unproved enclosure')
                    z=self.integrate_cell(i,*box,(source['Xu'],source['Xphi']));count+=1
                    if z is None:unresolved.append(list(map(str,box)));continue
                    pu,dn0=z;up+=pu;dn+=dn0
        if unresolved:return dict(strict=False,unresolved_area_boxes=unresolved,cells=count)
        lower=(self.twice_boundary-dn).lo;upper=up.hi
        if upper<=0:raise ValueError('a nonzero Dirichlet datum is required')
        justified=lower>upper
        obstruction=(lower-upper)/(lower+upper) if justified else Q(0)
        return dict(strict=obstruction>eta,lower_energy_of_source=str(lower),upper_energy_of_rotated=str(upper),
                    relative_Gram_lower=str(obstruction),target_eta=str(eta),world_identity=world_identity,cells=count,
                    continuous_world_tangent_cover=True)
