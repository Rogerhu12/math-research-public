"""Outward enclosure of the exact complete R930 action, true Cartesian surface and frozen target."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import source
from r930_two_monotone_maps_and_exact_circle_action import labels

ZERO=interval(0);ONE=interval(1);DELTA=Q(1,16);WIDTH=Q(39,50);START=Q(1,25);CUT=Q(4,5)


def union(v):
    return I(min(z.lo for z in v),max(z.hi for z in v))


class Dual:
    def __init__(self,a=0,b=0,c=0):
        self.a=interval(a);self.b=interval(b);self.c=interval(c)
    def __add__(self,z):
        z=D(z);return Dual(self.a+z.a,self.b+z.b,self.c+z.c)
    __radd__=__add__
    def __neg__(self):return Dual(-self.a,-self.b,-self.c)
    def __sub__(self,z):return self+(-D(z))
    def __rsub__(self,z):return D(z)-self
    def __mul__(self,z):
        z=D(z);return Dual(self.a*z.a,self.b*z.a+self.a*z.b,self.c*z.a+self.a*z.c)
    __rmul__=__mul__
    def __truediv__(self,z):
        z=D(z);v=self.a/z.a
        return Dual(v,(self.b-v*z.b)/z.a,(self.c-v*z.c)/z.a)
    def square(self):return Dual(self.a.sq(),2*self.a*self.b,2*self.a*self.c)
    def sc(self,k):
        t=self.a/(2*PI);c,s=wave(t.lo,t.hi,k)
        return Dual(s,k*c*self.b,k*c*self.c),Dual(c,-k*s*self.b,-k*s*self.c)


def D(z):return z if isinstance(z,Dual) else Dual(z)


def bern(c,z):
    a=list(c)
    while len(a)>1:a=[(1-z)*v+z*w for v,w in zip(a[:-1],a[1:],strict=True)]
    return a[0]


class Map:
    def __init__(self,world):
        self.world=world
        self.degree=tuple(world['degrees'])
        self.q={name:Q(float(v)) for name,v in zip(labels(*self.degree),world['action'],strict=True) if v}
        self.idle=not self.q
        self.params=[Q(float(v)) for v in world['q']]
        self.modes=world['labels']
        if len(self.params)!=len(self.modes):raise ValueError('physical labels missing')

    def radial(self,x,p):
        n,kr,_,_=self.degree
        controls=[]
        for i in range(3,n-2):
            a=D(1)
            for j in range(-kr,kr+1):
                v=self.q.get(('radial_action',i,j),0)
                if v:
                    t=(p.sc(abs(j))[j>=0] if j else D(1));a+=v*t
            controls.append(a.square()+DELTA)
        mean=sum(controls,D(0))/len(controls)
        speeds=[D(1)]*3+[v/mean for v in controls]+[D(1)]*3
        c=[D(0)]
        for v in speeds:c.append(c[-1]+v/len(speeds))
        for j in range(4):c[j]=D(Q(j,len(speeds)));c[-j-1]=D(1-Q(j,len(speeds)))
        return bern(c,x)

    def angular(self,y,p):
        _,_,d,ka=self.degree
        trig=[p.sc(k) for k in range(1,2*ka+1)]
        T=[D(1)]
        if d:T.append(2*y-1)
        while len(T)<=d:T.append(2*(2*y-1)*T[-1]-T[-2])
        win=256*(y*(1-y)).square().square()
        a=[sum((self.q.get(('angular_action',i,k),0)*v for i,v in enumerate(T)),D(0))*win for k in range(1,ka+1)]
        b=[sum((self.q.get(('angular_action',i,-k),0)*v for i,v in enumerate(T)),D(0))*win for k in range(1,ka+1)]
        mean=1+DELTA+sum((v.square()+w.square() for v,w in zip(a,b,strict=True)),D(0))/2
        def ic(k):return trig[abs(k)-1][0]/abs(k) if k else D(0)
        def is_(k):return (1-trig[abs(k)-1][1])/k if k else D(0)
        z=D(0);raw=D(1)
        for k,(v,w) in enumerate(zip(a,b,strict=True),1):
            raw+=v*trig[k-1][1]+w*trig[k-1][0]
            z+=2*(v*ic(k)+w*is_(k))
            for j,(h,t) in enumerate(zip(a,b,strict=True),1):
                z+=(v*h+w*t)*ic(k-j)/2+(v*h-w*t)*ic(k+j)/2+v*t*(is_(k+j)+is_(j-k))
        return p+z/mean,(raw.square()+DELTA)/mean

    def forward(self,x,turn):
        if self.idle:return x,((ONE,ZERO),(ZERO,ONE)),ONE
        xx=Dual(x,1,0);p=Dual(2*PI*turn,0,1)
        y=self.radial(xx,p);a,R=self.angular(y,p)
        value=I(max(0,y.a.lo),min(1,y.a.hi))
        return value,((y.b,y.c),(a.b,a.c)),y.b*R.a

    @staticmethod
    def bracket(fun,target,repeats=40):
        if target.lo<0 or target.hi>1:raise ValueError('inverse target outside exact unit interval')
        # Each bound uses monotonicity at every parameter represented in the box.
        lo=Q(0);hi=Q(1)
        for _ in range(repeats):
            mid=(lo+hi)/2
            if fun(mid).hi<target.lo:lo=mid
            else:hi=mid
        low=lo;lo=Q(0);hi=Q(1)
        for _ in range(repeats):
            mid=(lo+hi)/2
            if fun(mid).lo>target.hi:hi=mid
            else:lo=mid
        return I(low,hi)

    def inverse(self,y,turn):
        turn=Q(turn)
        if self.idle:return y,interval(turn)
        p=interval(turn) if turn in (0,1) else self.bracket(
            lambda v:self.angular(D(y),D(2*PI*v))[0].a/(2*PI),interval(turn))
        x=(y if y.lo==y.hi and y.lo in (0,1) else self.bracket(
            lambda v:self.radial(D(v),D(2*PI*p)).a,y))
        return x,p

    def six(self,x,p):
        t=START+WIDTH*x
        t=I(max(START,t.lo),min(Q(41,50),t.hi))
        fields=[]
        if t.lo<=CUT:fields.append(source('bridge',(t.lo,min(CUT,t.hi),p.lo,p.hi),self.modes,self.params))
        if t.hi>=CUT:fields.append(source('return',(max(t.lo,CUT),t.hi,p.lo,p.hi),self.modes,self.params))
        scale=(1,WIDTH,1,WIDTH*WIDTH,WIDTH,1)
        return [[union([Y[i][k] for Y in fields])*scale[i] for k in range(3)] for i in range(6)]

    def orbit_gram(self,y,turn):
        x,p=self.inverse(y,turn);Y=self.six(x,p)
        _,A,det=self.forward(x,p)
        if det.lo<=0:raise ArithmeticError('inverse Jacobian interval requires subdivision')
        J=((A[1][1]/det,-A[0][1]/det),(-A[1][0]/det,A[0][0]/det))
        return pull(gram(Y),J)


def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),ZERO)


def gram(Y):
    return (sum((z.sq() for z in Y[1]),ZERO),dot(Y[1],Y[2]),sum((z.sq() for z in Y[2]),ZERO))


def pull(M,J):
    E,F,G=M;(a,b),(c,d)=J
    return (E*a.sq()+2*F*a*c+G*c.sq(),E*a*b+F*(a*d+b*c)+G*c*d,
            E*b.sq()+2*F*b*d+G*d.sq())


def difference(a,b,k=1):
    return tuple(k*x-y for x,y in zip(a,b,strict=True))


def minors(a):
    return (a[0],a[2],a[0]*a[2]-a[1].sq())


def hull_text(z):return [str(z.lo),str(z.hi)]


def target(frozen,y,count):
    if count<=0:raise ValueError('no positive weights in frozen matrix')
    terms=[frozen.orbit_gram(y,Q(j,count)) for j in range(count)]
    return tuple(sum(row,ZERO)/count for row in zip(*terms,strict=True))


def cell(current,frozen,x,p,count,tol,base=None,target_reader=None):
    y,J,_=current.forward(x,p)
    Y=current.six(x,p);g=gram(Y)
    M=pull(target(frozen,y,count) if target_reader is None else target_reader(y),J)
    lower=minors(tuple(a-(1-tol)*b for a,b in zip(g,M,strict=True)))
    upper=minors(difference(M,g,1+tol))
    metric_pass=all(z.lo>0 for z in (*lower,*upper))
    metric_fail=any(z.hi<0 for z in (*lower,*upper))
    result=dict(lower=[hull_text(z) for z in lower],upper=[hull_text(z) for z in upper],
                metric_pass=metric_pass,metric_fail=metric_fail)
    if base:
        U,V=Y[1:3]
        N=[U[(k+1)%3]*V[(k+2)%3]-U[(k+2)%3]*V[(k+1)%3] for k in range(3)]
        area=sum((z.sq() for z in N),ZERO).sqrt()
        ii=[dot(Z,N) for Z in Y[3:]]
        g0=gram(base.six(x,p))
        stretch=minors(difference(g0,g,Q(1002,1000)**2))
        shape=[]
        for sign in (-1,1):
            shape.extend(minors(tuple(Q(111,10)*area*v+sign*b for v,b in zip(g,ii,strict=True))))
        result.update(immersion=area.lo>0,length_and_curvature_pass=area.lo>0 and all(z.lo>0 for z in (*stretch,*shape)),
                      metric_stretch=[hull_text(z) for z in stretch],both_curvatures=[hull_text(z) for z in shape])
    return result
