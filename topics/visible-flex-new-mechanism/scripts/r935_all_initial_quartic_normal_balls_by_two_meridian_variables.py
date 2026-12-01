"""Outward rational covering of every initial ordered rolling-ball pair and of the moment sign."""
from fractions import Fraction as Q
from math import isqrt
from collections import deque


class I:
    def __init__(self,lo,hi=None):
        self.a=Q(lo);self.b=Q(lo if hi is None else hi)
    def __add__(x,y):
        y=as_i(y);return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-as_i(y)
    def __rsub__(x,y):return as_i(y)+-x
    def __mul__(x,y):
        y=as_i(y);v=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b);return I(min(v),max(v))
    __rmul__=__mul__
    def sq(x):
        return I(0 if x.a<=0<=x.b else min(x.a*x.a,x.b*x.b),max(x.a*x.a,x.b*x.b))
    def sqrt(x):
        den=1<<48
        def low(y):return isqrt(max(0,y.numerator)*den*den//y.denominator)
        return I(Q(low(x.a),den),Q(low(x.b)+1,den))
    def split(x):
        c=(x.a+x.b)/2;return I(x.a,c),I(c,x.b)


def as_i(x):return x if isinstance(x,I) else I(x)


def disk_pair(b,z,w,tau):
    v=1-b;zs=z.sq();ws=w.sq()
    def P(t):return (1-t)*(b+v*t)
    Pz=P(zs);Pw=P(ws)
    g=(4*Pz+(2*z*(1-2*b-2*v*zs)).sq()).sqrt().a
    h=2*tau
    if g<=h:return False
    A=1-2*b-v*(2*zs+(z+w).sq())
    if g+h*A.a>0:return True
    # u_min=(difference quotient of P)^2/(sqrt(Pz)+sqrt(Pw))^2.
    num=((z+w)*(1-2*b-v*(zs+ws))).sq().a
    den=(Pz.sqrt().b+Pw.sqrt().b)**2
    return (g-h)*num+(g+h*A.a)*den>0


def cover(left,right,tau,limit):
    queue=deque([(I(left,right),I(0,1),I(-1,1))]);paid=0;passed=0
    while queue and paid<limit:
        B,z,w=queue.popleft();paid+=1
        if disk_pair(B,z,w,tau):passed+=1;continue
        box=[B,z,w];j=max(range(3),key=lambda k:box[k].b-box[k].a)
        for x in box[j].split():
            new=box.copy();new[j]=x;queue.append(tuple(new))
    return dict(tau=str(tau),b=[str(left),str(right)],whole_initial_reach=not queue,
                paid=paid,passed=passed,remaining=len(queue),
                first_remaining=[(str(x.a),str(x.b)) for x in queue[0]] if queue else None)


def positive_A(coeff,limit=3000):
    # Interval evaluation of the Legendre recurrence on successive real source boxes.
    coeff=[Q.from_float(x) for x in coeff]
    def at(x):
        h0=I(1);h1=x;y=coeff[0]*h0
        if len(coeff)>1:y+=coeff[1]*h1
        for j in range(2,len(coeff)):
            u=(Q(2*j-1,j)*x*h1-Q(j-1,j)*h0)
            y+=coeff[j]*u;h0,h1=h1,u
        return y.a
    boxes=deque([I(0,1)]);minimum=None;paid=0
    while boxes and paid<limit:
        b=boxes.popleft();paid+=1;v=at(b)
        if v<=0:boxes.extend(b.split())
        else:minimum=v if minimum is None else min(minimum,v)
    return dict(complete=not boxes,boxes=paid,remaining=len(boxes),
                lower=float(minimum) if minimum is not None else None,
                all_odd_coefficients_exact_zero=all(x==0 for x in coeff[1::2]))
