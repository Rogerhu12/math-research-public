"""One positive R879 material marking of the actual R877 meridian and inherited infinite collar."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb
from r871_enneper_interval_equations import DEN, I, val, union
from r874_certified_first_parabolic_circle import raw

T=Q(3,4)
TC=Q.from_float(.82)
SPEED=Q.from_float(.60)
EDGE=Q(1,64)
FIRST=Q(7,25)
LEFT=Q(3,20)
RIGHT=Q(2,5)
CONE=Q(-3,4)
R0=T*(1+T*T)
U0=(1+3*T*T)/(1+T*T)


def endpoints(x):
    return Q(x.lo,DEN),Q(x.hi,DEN)


def polyval(c,t):
    r=val(0)
    for a in reversed(c):r=r*t+a
    return r


def integral(c,x):
    return x*polyval([a/(i+1) for i,a in enumerate(c)],x)


def polyadd(a,b):
    return [(a[i] if i<len(a) else val(0))+(b[i] if i<len(b) else val(0)) for i in range(max(len(a),len(b)))]


def polyproduct(a,b):
    c=[val(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c


def restrict(c,l,r):
    """Convex hull of Bernstein controls on a true subspan of one polynomial."""
    y=[sum((v*comb(i,j)*l**(i-j)*(r-l)**j for i,v in enumerate(c) if i>=j),val(0))
       for j in range(len(c))]
    n=len(y)-1
    bz=[sum((y[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)),val(0)) for i in range(n+1)]
    return I(min(z.lo for z in bz),max(z.hi for z in bz))


def arc_clock(length):
    old=Q.from_float(.22);sim=Q.from_float(1.02)/old;cut=Q(1,512)
    rate=sim*cut/(1-TC);w=cut**4/2;wp=2*cut**3;wpp=6*cut**2
    n=val(1+w*w).sqrt();M=rate*n;Mp=-(rate**2*w*wp/sim)/n
    Mpp=rate**3/sim**2*(val(wp**2)/(n*n.sq())+val(w*wpp)/n)
    knots=[Q(0),EDGE,2*EDGE,TC-2*EDGE,TC-EDGE,TC]
    smooth=list(map(val,[0,0,0,10,-15,6]));one=[val(1)]
    left=[val(1)-smooth[0],*[-x for x in smooth[1:]]]
    weights=[one,left,[val(0)],smooth,one]
    ends=[];free=[];mass=val(0);admitted=val(0)
    for j,(a,b) in enumerate(zip(knots,knots[1:])):
        h=b-a
        if j<2:
            z=T+SPEED*a
            fixed=[val(SPEED*(1+z*z)),val(2*SPEED**2*z*h),val(SPEED**3*h*h)]
        else:
            e=a-TC
            fixed=[M+Mp*e+Mpp*e*e/2,h*(Mp+Mpp*e),Mpp*h*h/2]
        w=weights[j];v=polyadd(one,[-x for x in w]);p=polyproduct(w,fixed)
        mass+=h*integral(p,Q(1));admitted+=h*integral(v,Q(1));ends.append(p);free.append(v)
    c=(length-mass)/admitted
    if c.lo<=0:raise ValueError('unresolved positive free meridian speed')
    coeff=[polyadd(p,[y*c for y in w]) for p,w in zip(ends,free,strict=True)]
    cumulative=[val(0)]
    for a,b,p in zip(knots,knots[1:],coeff):
        if restrict(p,Q(0),Q(1)).lo<=0:raise ArithmeticError('positive material speed is unresolved')
        cumulative.append(cumulative[-1]+(b-a)*integral(p,Q(1)))
    return knots,coeff,cumulative


class Material:
    def __init__(self,design,paid_cells,right_cells,old_outer):
        self.terminal=design;self.outer=old_outer
        self.length=raw(design['new_central_length'])
        self.cut_radius=raw(design['outer_cut_radius_and_derivatives'][0])
        self.Rs,self.Us,self.As=map(raw,design['starting_radius_and_derivatives'])
        self.flat=raw(design['exactly_determined_flat_length'])
        self.knots,self.coeff,self.cumulative=arc_clock(self.length)
        self.cells=sorted(paid_cells)
        self.left_starts=[];self.first_bounds=[]
        r,u=val(R0),val(U0)
        for a,b,src in self.cells:
            if (self.left_starts and self.first_bounds[-1][1]!=a) or (not self.left_starts and a!=0):
                raise ValueError('missing paid interval of initial arc')
            self.left_starts.append(a)
            A=raw(src['actual_second_derivative'])
            if max(abs(u.lo),abs(u.hi))+(b-a)*max(abs(A.lo),abs(A.hi))>3*DEN:
                raise ValueError('initial radius Lipschitz range exceeds the stored observation bound')
            self.first_bounds.append((a,b,r,u,A))
            h=b-a;r+=u*h+A*h*h/2;u+=raw(src['slope_increment'])
        if self.first_bounds[-1][1]!=FIRST:raise ValueError('incomplete initial arc')
        self.right=[raw(z) for z in right_cells]
        if not self.right:raise ValueError('missing original right turn mass')
        self.suffix=[val(0)]*(len(self.right)+1)
        for i in reversed(range(len(self.right))):self.suffix[i]=self.suffix[i+1]+self.right[i]
        self.left_U=[self.Us,self.As*LEFT,3*(CONE-self.Us)-2*LEFT*self.As,
                     2*(self.Us-CONE)+LEFT*self.As]
        uv=restrict(self.left_U,Q(0),Q(1))
        if max(abs(uv.lo),abs(uv.hi))>3*DEN:raise ValueError('left-turn radius Lipschitz range unresolved')
        self.cone_R=self.Rs+LEFT*integral(self.left_U,Q(1))

    def arc(self,t):
        if t==TC:return self.length
        i=min(len(self.coeff)-1,bisect_right(self.knots,t)-1)
        a,b=self.knots[i:i+2];x=(t-a)/(b-a)
        return self.cumulative[i]+(b-a)*integral(self.coeff[i],x)

    def central_speed(self,l,r):
        hits=[]
        for a,b,p in zip(self.knots,self.knots[1:],self.coeff):
            if max(a,l)<=min(b,r):
                hits.append(restrict(p,(max(a,l)-a)/(b-a),(min(b,r)-a)/(b-a)))
        return I(min(x.lo for x in hits),max(x.hi for x in hits))

    def radius(self,box):
        l,r=endpoints(box);hits=[]
        if l<=FIRST and r>=0:
            p=max(l,Q(0));q=min(r,FIRST);m=(p+q)/2
            i=min(len(self.cells)-1,bisect_right(self.left_starts,m)-1)
            a,b,R,U,A=self.first_bounds[i];ds=m-a
            v=R+U*ds+A*ds*ds/2
            hits.append(v+union(-3*(q-p)/2,3*(q-p)/2))
        if l<=FIRST+LEFT and r>=FIRST:
            x=max(l,FIRST);y=min(r,FIRST+LEFT);p=((x+y)/2-FIRST)/LEFT
            v=self.Rs+LEFT*integral(self.left_U,p)
            hits.append(v+union(-3*(y-x)/2,3*(y-x)/2))
        cone_end=self.length-RIGHT;l0,r0=endpoints(cone_end)
        if l<=r0 and r>=FIRST+LEFT:
            p=max(l,FIRST+LEFT);q=min(r,r0)
            hits.append(self.cone_R+CONE*(union(p,q)-FIRST-LEFT))
        if r>=l0 and l<=endpoints(self.length)[1]:
            z=(box-cone_end)/RIGHT
            x,y=endpoints(z);x=max(x,Q(0));y=min(y,Q(1))
            if x<=y:
                m=(x+y)/2;n=len(self.right);j=min(n-1,int(m*n))
                # Each paid cell stores its complete integral. The unresolved
                # portion has length (j+1)/n-m and |cos(theta)| <= 1.
                h=RIGHT*(Q(j+1,n)-m)
                v=self.cut_radius-self.suffix[j+1]+union(-h,h)
                hits.append(v+union(-RIGHT*(y-x)/2,RIGHT*(y-x)/2))
        if not hits:raise ValueError('material label outside the true central law')
        return I(min(v.lo for v in hits),max(v.hi for v in hits))

    def bound(self,lo,hi):
        lo,hi=Q(lo),Q(hi)
        if not 0<=lo<=hi<=1:raise ValueError('invalid true material interval')
        if lo>=TC:return self.outer(lo,hi)
        if lo<TC<hi:
            x,y=self.bound(lo,TC),self.bound(TC,hi)
            return [union(a,b) for a,b in zip(x,y,strict=True)]
        if lo==hi==0:return [val(SPEED*(1+T*T)),val(R0)]
        ar=union(self.arc(lo),self.arc(hi));return [self.central_speed(lo,hi),self.radius(ar)]
