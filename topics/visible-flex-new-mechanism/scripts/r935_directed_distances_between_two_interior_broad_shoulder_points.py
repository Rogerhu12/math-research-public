"""Directed interior material distances for the stored finite broad-shoulder position and height controls."""
from fractions import Fraction as Q
from math import isqrt
from r935_actual_broad_shoulder_and_shared_closed_material import A,B,CENTRAL,CV,ERIGHT,ELEFT,R,WAIST,Z0

BITS=76
def exact(v):
    if isinstance(v,Q):return v
    return Q(v) if isinstance(v,int) else Q.from_float(float(v))


class Box:
    __slots__=('lo','hi')
    def __init__(self,a,b=None):
        self.lo=exact(a);self.hi=self.lo if b is None else exact(b)
        if self.hi<self.lo:raise ValueError('reversed interval')
    def __add__(self,v):
        v=box(v);return Box(self.lo+v.lo,self.hi+v.hi)
    __radd__=__add__
    def __neg__(self):return Box(-self.hi,-self.lo)
    def __sub__(self,v):return self+(-box(v))
    def __rsub__(self,v):return box(v)+(-self)
    def __mul__(self,v):
        v=box(v);a=self.lo*v.lo,self.lo*v.hi,self.hi*v.lo,self.hi*v.hi;return Box(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        if v.lo<=0<=v.hi:raise ArithmeticError('denominator not separated from zero')
        return self*Box(1/v.hi,1/v.lo)
    def __rtruediv__(self,v):return box(v)/self
    def __pow__(self,k):
        if k<0:return 1/(self**(-k))
        if k==0:return Box(1)
        if k%2 or self.lo>=0:return Box(self.lo**k,self.hi**k)
        y=max(abs(self.lo),abs(self.hi))**k
        return Box(0 if self.hi>=0 else self.hi**k,y)
    def sqrt(self):
        if self.lo<0:raise ArithmeticError('square root lacks nonnegative lower bound')
        def root(x):
            return isqrt((x.numerator<<(2*BITS))//x.denominator)
        den=1<<BITS;lo=root(self.lo);hi=root(self.hi)
        top=hi if hi*hi*self.hi.denominator==self.hi.numerator*den*den else hi+1
        return Box(Q(lo,den),Q(top,den))
    def dyadic(self):
        den=1<<BITS
        return Box(Q((self.lo*den).__floor__(),den),Q((self.hi*den).__ceil__(),den))
    def pair(self):return [str(self.lo),str(self.hi)]


def box(v):return v if isinstance(v,Box) else Box(v)
def clamp(v):return Box(max(0,min(1,v.lo)),max(0,min(1,v.hi)))
def quint(v):
    def val(u):return u**3*(10+u*(-15+6*u))
    return Box(val(v.lo),val(v.hi))


def split(c,t):
    a=list(c);left=[a[0]];right=[a[-1]]
    while len(a)>1:
        a=[(1-t)*x+t*y for x,y in zip(a[:-1],a[1:],strict=True)]
        left.append(a[0]);right.append(a[-1])
    return left,right[::-1]


def control_hull(c,a,b,t):
    if not (a<=t.lo<=t.hi<=b):raise ValueError('hull interval outside original control cell')
    lo=(t.lo-a)/(b-a);hi=(t.hi-a)/(b-a)
    left,_=split(c,hi)
    if hi:
        _,left=split(left,lo/hi)
    return Box(min(left),max(left)).dyadic()


def windows(z):
    t=clamp(z)
    f=1-quint(t)
    def integrals(x):
        return x-(Q(5,2)*x**4-3*x**5+x**6),x*x/2-(2*x**5-Q(5,2)*x**6+Q(6,7)*x**7)
    a,b=integrals(t.lo),integrals(t.hi)
    return f,Box(a[0],b[0]),Box(a[1],b[1])


class TargetBoxes:
    """Each finite Bernstein coefficient is read as the exact binary rational it stores."""
    def __init__(self,model):
        self.a,self.b,self.h=exact(A),exact(B),exact(ERIGHT)
        self.w=self.b-self.a;self.e=exact(ELEFT);self.r=exact(R);self.rw=exact(WAIST)
        self.seventh=Box(min(Q(1,7),exact(1/7)),max(Q(1,7),exact(1/7)))
        self.z=exact(Z0);self.dz=exact(model.dz);self.dr=exact(model.r1)-self.rw
        self.central=exact(CENTRAL);self.cv=exact(CV);self.vm=exact(model.middle)
        self.ve=exact(model.ve);self.vp=exact(model.vpe)
        self.hc=[exact(v) for v in model.height.c[:,0]]
        self.tc=[[tuple(exact(z) for z in w) for w in model.turn.c[:,j,:]] for j in range(len(model.turn.x)-1)]
        self.tx=[exact(v) for v in model.turn.x]
        self.breaks=sorted(set([Q(0),self.a,self.b,self.b+self.e,1-self.h,Q(1)]+[self.b-self.w*t for t in self.tx]))
    def interval(self,left,right):
        t=Box(left,right)
        if right<=self.a:
            ch=self.hc;a=Q(0);b=self.a
            z=control_hull(ch,a,b,t);hp=control_hull([(len(ch)-1)*(v-u)/(b-a) for u,v in zip(ch[:-1],ch[1:],strict=True)],a,b,t)
            u=clamp((z-self.z)/self.dz);f=quint(u);df=30*(u**2)*((1-u)**2)
            D=self.rw+self.dr*f
            speed=(hp**2+(self.central/self.dz*df*hp)**2).sqrt()
        elif left>=self.b:
            ly=(1-t)/self.h;p,il,_=windows((t-self.b)/self.e);q,ir,itr=windows(ly)
            speed=self.vm+(self.cv-self.vm)*p+(self.ve-self.vm-self.vp*(1-t))*q
            D=self.r-self.vm*(t-self.b)-(self.cv-self.vm)*self.e*il
            D-=self.h*((self.ve-self.vm)*(Q(1,2)-ir)-self.vp*self.h*(self.seventh-itr))
        else:
            u=(self.b-t)/self.w;j=next((j for j in range(len(self.tc)) if self.tx[j]<=u.lo and u.hi<=self.tx[j+1]),None)
            if j is None:raise ValueError('turn cell crosses an unsplit knot')
            a,b=self.tx[j:j+2];cols=list(zip(*self.tc[j],strict=True))
            D=control_hull(cols[0],a,b,u);vv=[]
            for c in cols:
                diff=[(len(c)-1)*(y-x)/(b-a) for x,y in zip(c[:-1],c[1:],strict=True)]
                vv.append(control_hull(diff,a,b,u)/self.w)
            speed=(vv[0]**2+vv[1]**2).sqrt()
        D=D.dyadic();speed=speed.dyadic()
        if D.lo<=0 or speed.lo<=0:raise ArithmeticError('unresolved material radius or radial speed')
        return D,speed


def integrate(field,a,b,j,cells):
    if a==b:return [Box(0) for _ in range(4)]
    knots=sorted(set([a,b]+[s for s in field.breaks if a<s<b]))
    out=[Box(0) for _ in range(4)]
    for l,r in zip(knots[:-1],knots[1:],strict=True):
        for k in range(cells):
            x=l+(r-l)*k/cells;y=l+(r-l)*(k+1)/cells
            D,m=field.interval(x,y);c=(1-(j/D)**2).dyadic().sqrt();w=m*(y-x)
            for i,h in enumerate((w,w*c,w/c,j*w/(D**2*c))):
                out[i]=(out[i]+h).dyadic()
    return out


def bound_pair(model,y0,y1,p0,p1,momentum,band,subdivisions):
    if subdivisions<1:raise ValueError('need positive subdivisions')
    field=TargetBoxes(model);a,b=map(exact,band);s,t=exact(y0),exact(y1);j=exact(momentum)
    if not (0<=a<=s<=t<=b<=1):raise ValueError('material pair outside declared calibration band')
    if s==t:
        ap=abs(exact(p1)-exact(p0))
        if ap>3 or ap==0:raise ValueError('a distinct short-lift pair on the parallel is required')
        knots=sorted(set([a,b]+[v for v in field.breaks if a<v<b]))
        Dlo=None
        for l,r in zip(knots[:-1],knots[1:],strict=True):
            for k in range(subdivisions):
                lo=l+(r-l)*k/subdivisions;hi=l+(r-l)*(k+1)/subdivisions
                dl=field.interval(lo,hi)[0].lo
                Dlo=dl if Dlo is None else min(Dlo,dl)
        if Dlo is None:raise ValueError('empty band about the material latitude')
        radial_left=integrate(field,a,s,Q(0),subdivisions)[0]
        radial_right=integrate(field,s,b,Q(0),subdivisions)[0]
        stay=Dlo*ap;leave=2*min(radial_left.lo,radial_right.lo)
        upper=field.interval(s,s)[0].hi*ap
        return dict(finite_coefficient_material=model.tag(),endpoints=[str(s),str(t),str(exact(p0)),str(exact(p1))],
               band=[str(a),str(b)],cells_per_piece=subdivisions,parallel=True,
               angular_one_form_coefficient=str(Dlo),short_angular_lift=str(ap),lower_if_remaining=str(stay),
               lower_if_leaving=str(leave),intrinsic_distance=[str(min(stay,leave)),str(upper)],
               checked_physical_endpoint_positions=False)
    # An integral with j must be real on the whole band, including both escape intervals.
    left=integrate(field,a,s,j,subdivisions);right=integrate(field,t,b,j,subdivisions)
    radial,primitive,length,angle=integrate(field,s,t,j,subdivisions)
    ap=abs(exact(p1)-exact(p0))
    # Receives a chosen unwrapped pair of radians with literal separation <=3<pi.
    if ap>3:raise ArithmeticError('supply the short angular lift before calling the directed consumer')
    lower_stay=primitive.lo+abs(j)*ap
    lower_exit=radial.lo+2*min(left[0].lo,right[0].lo)
    d0=radial.lo if j==0 and ap==0 else min(lower_stay,lower_exit)
    actual=exact(p1)-exact(p0)
    mismatch=max(abs(actual-angle.lo),abs(actual-angle.hi))
    # D at the actual upper endpoint bounds the final material parallel correction.
    D1=field.interval(t,t)[0]
    hi=length.hi+D1.hi*mismatch
    return dict(finite_coefficient_material=model.tag(),endpoints=[str(s),str(t),str(exact(p0)),str(exact(p1))],
                momentum=str(j),band=[str(a),str(b)],cells_per_piece=subdivisions,
                radial=radial.pair(),one_form=primitive.pair(),constructed_length=length.pair(),
                constructed_angular_increment=angle.pair(),endpoint_price=str(D1.hi*mismatch),
                lower_if_remaining=str(lower_stay),lower_if_leaving=str(lower_exit),
                intrinsic_distance=[str(d0),str(hi)],
                target_convention='fixed stored finite polynomials, exact algebra on their binary coefficients',
                checked_physical_endpoint_positions=False)
