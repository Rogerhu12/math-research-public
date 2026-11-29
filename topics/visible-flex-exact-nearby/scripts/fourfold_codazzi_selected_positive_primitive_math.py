"""Signed radial moments for the original moving-angle positive selected candidate.

i**parity times a real Fourier sequence, with angular monomial exp(4 i j phi).
All retained polynomial coefficients are exact integers in units 2^-160.
One nonnegative remainder per frequency covers every radial point.
"""
from fractions import Fraction as F
from math import comb, factorial, nextafter, inf

BITS = 160
ONE = 1 << BITS
ORDER = 3
STRIDE = 2 * ORDER + 1
DELTA = F(1, 10**10)
WEIGHTS = (0, 1, 3)

def ceilq(x):
    return -(-x.numerator // x.denominator)

def roundup(x, d):
    return (x + d - 1) // d

def nearest(x, d):
    return (2*x + d)//(2*d)

def fixed(x):
    scaled = x*ONE
    return nearest(scaled.numerator, scaled.denominator)

def affine(poly, x, y):
    return [sum(a*comb(k,h)*x**(k-h)*y**h for k,a in enumerate(poly) if k>=h)
            for h in range(len(poly))]

class Field:
    """Exact dyadic centre polynomial and frequency-resolved uniform errors."""
    def __init__(self, p, rows, err):
        self.p, self.rows, self.e = p, rows, err
        self.d = (len(rows)-1)//2
        assert len(rows) == 2*self.d+1 == len(err)
    @classmethod
    def exact(cls, n):
        return cls(0, [[n*ONE,0,0,0]], [0])
    def __neg__(self):
        return Field(self.p,[[-v for v in row] for row in self.rows],self.e)
    def __sub__(self,y):
        return self+-y
    def __add__(self,y):
        if isinstance(y,int):
            y=Field.exact(y)
        if y.d>self.d:
            return y+self
        assert self.p==y.p
        gap=self.d-y.d
        rows=self.rows[:gap]+[[a+b for a,b in zip(x,z)]
                for x,z in zip(self.rows[gap:gap+len(y.rows)],y.rows)]+self.rows[gap+len(y.rows):]
        er=self.e[:gap]+[x+z for x,z in zip(self.e[gap:gap+len(y.e)],y.e)]+self.e[gap+len(y.e):]
        return Field(self.p,rows,er)
    __radd__=__add__
    def __mul__(self,y):
        if isinstance(y,int):
            return Field(self.p,[[y*a for a in row] for row in self.rows],[abs(y)*a for a in self.e])
        from flint import fmpz_poly as Z
        def coeff(z,n):
            v=list(map(int,z.coeffs()))
            return v+[0]*(n-len(v))
        def expand(f):
            return Z([a for row in f.rows for a in (row+[0]*ORDER)])
        def mags(f):
            return Z([sum(map(abs,row)) for row in f.rows])
        n=len(self.rows)+len(y.rows)-1
        products=coeff(expand(self)*expand(y),n*STRIDE)
        ae,be=Z(self.e),Z(y.e)
        er=coeff(mags(self)*be+mags(y)*ae+ae*be,n)
        sign=-1 if self.p and y.p else 1
        rows=[];errors=[]
        for j in range(n):
            block=products[j*STRIDE:(j+1)*STRIDE]
            mid=[nearest(a,ONE) for a in block[:ORDER+1]]
            tail=sum(abs(a-ONE*w) for a,w in zip(block,mid))+sum(map(abs,block[ORDER+1:]))
            rows.append(mid if sign==1 else [-v for v in mid])
            errors.append(roundup(er[j]+tail,ONE))
        return Field(self.p^y.p,rows,errors)
    __rmul__=__mul__
    def mean(self):
        assert self.p==0
        return Field(0,[self.rows[self.d]],[self.e[self.d]])
    def derivative(self):
        s=-1 if self.p else 1
        factors=[s*4*j for j in range(-self.d,self.d+1)]
        return Field(self.p^1,[[a*v for a in row] for v,row in zip(factors,self.rows)],
                     [abs(v)*e for v,e in zip(factors,self.e)])
    def primitive(self):
        sign=1 if self.p else -1
        rows=[];er=[]
        for j,row,e in zip(range(-self.d,self.d+1),self.rows,self.e):
            if not j:
                rows.append([0]*len(row));er.append(0)
                continue
            d=4*abs(j);s=sign*(1 if j>0 else -1)
            v=[nearest(s*a,d) for a in row]
            rows.append(v);er.append(roundup(e+sum(abs(s*a-d*b) for a,b in zip(row,v)),d))
        return Field(self.p^1,rows,er)

def interval_ball(ball):
    # float(lower/upper) rounds to nearest. Enlarge each by one binary64 ulp.
    return F.from_float(nextafter(float(ball.lower()),-inf)),F.from_float(nextafter(float(ball.upper()),inf))

def enclosed(poly, radius):
    """Scale a rational centre polynomial and an arbitrary non-polynomial error."""
    z=[fixed(x) for x in poly]
    fee=sum(abs(x*ONE-a) for x,a in zip(poly,z))
    return z+[0]*(ORDER+1-len(z)),ceilq(ONE*radius+fee)

def scalar(row,name,lo,hi,read):
    a,b=map(F,row["interval"])
    assert a<=lo<hi<=b
    x=(lo+hi-a-b)/2;y=(hi-lo)/2
    R=max(abs(x-y),abs(x+y))
    mid=[];err=F(0)
    for k in range(4):
        key=name+(str(k) if k else "")
        src=row["intrinsic_whole_third_jets"] if k==3 else row["intrinsic_midpoint_jets"]
        l,h=interval_ball(read(src[key]));m=(l+h)/(2*factorial(k))
        mid.append(m);err+=(h-l)*R**k/(2*factorial(k))
    z,e=enclosed(affine(mid,x,y),err)
    return Field(0,[z],[e])

def cubic(saved,off,piece,lo,hi,alpha,direction_scale):
    knot=F.from_float(float(saved["radial_nodes"][piece]))
    end=F.from_float(float(saved["radial_nodes"][piece+1]))
    assert knot<=lo<hi<=end
    raw=saved["piece_coefficients"][:,piece,:][::-1]
    d=(raw.shape[1]-1)//2
    assert raw.shape==(4,2*d+1) and d in (32,96)
    x=(lo+hi)/2-knot;y=(hi-lo)/2
    out=[]
    for is_radial in (False,True):
        pairs=[]
        for p in (1,0):
            pos=[];errors=[]
            for j in range(d+1):
                if p and not j:
                    pos.append([0]*4);errors.append(0);continue
                i=j-1 if p else d+j
                # exactly the old unnormalized sine/cosine data including its independent mean
                fac=direction_scale*(F(-1,2) if p else (F(1,2) if j else 1))
                a=[alpha*fac*F.from_float(float(raw[k,i])) for k in range(4)]
                rad=F(0)
                if is_radial:
                    a=[k*a[k] for k in range(1,4)]
                else:
                    l=F.from_float(float(off["lower"][piece,i]));h=F.from_float(float(off["upper"][piece,i]))
                    assert l<=h
                    a[0]+=fac*(l+h)/2;rad=abs(fac)*(h-l)/2
                z,e=enclosed(affine(a,x,y),rad);pos.append(z);errors.append(e)
            neg=[[-v for v in z] if p else z for z in reversed(pos[1:])]
            pairs.append(Field(p,neg+pos,errors[1:][::-1]+errors))
        out.append(pairs)
    return out

def sources(helper,base,direction,offsets,row,piece,lo,hi,read):
    assert F(helper.DELTA)==F(4684129926501,50000000000000000000000) and 0<helper.DELTA<=DELTA
    assert lo>=helper.ROOT[0]>helper.CONTROL[1]
    beta,K,gamma,s=[scalar(row,n,lo,hi,read) for n in ("beta","K","gamma","s")]
    (u,w),(ur,wr)=cubic(base,offsets["base"],piece,lo,hi,F(helper.ALPHA),F(1))
    (a,b),(ar,br)=cubic(direction,offsets["direction"],piece,lo,hi,F(1),DELTA)
    v=s+w; uu=u*u;vv=v*v
    S=uu+K*vv
    L=2*(u*a+K*(v*b));T=a*a+K*(b*b)
    d0,d1,d2=[-beta*h.primitive() for h in (S,L,T)]
    m,n=v.mean(),b.mean()
    up,vp,ap,bp=[h.derivative() for h in (u,v,a,b)]
    J=gamma*K
    f0=(d0*up+(J*m)*vp-beta*(u*(1+S))-ur,
        d0*vp-(gamma*m)*up+beta*(w-uu*v-K*(w*(vv+v*s+s*s)))-wr)
    f1=(d0*ap+d1*up+J*(m*bp+n*vp)-beta*(a*(1+S)+u*L)-ar,
        d0*bp+d1*vp-gamma*(m*ap+n*up)+beta*(b-b*S-v*L)-br)
    f2=(d2*up+d1*ap+(J*n)*bp-beta*(a*L+u*T),
        d2*vp+d1*bp-(gamma*n)*ap-beta*(b*L+v*T))
    f3=(d2*ap-beta*(a*T),d2*bp-beta*(b*T))
    assert [max(x.d for x in pair) for pair in (f0,f1,f2,f3)]==[96,160,224,288]
    return (f0,f1,f2,f3), scalar_caps_from_fields(beta,K,gamma,(u,v,a,b))

# Compression to 2^-112 applies only after each moment was enclosed at 2^-160.
LOG_BITS=112
LOG_ONE=1<<LOG_BITS
DIV=ONE//LOG_ONE
INDICES=tuple(range(1,289))+(0,)+tuple(range(1,289))
# ordinary complex coefficient convention in the docstring; negative frequencies
# have equal magnitude, and the independent mean is counted exactly once.
MULT=tuple(2 if j else 1 for j in INDICES)
W=tuple(tuple(m*(1 if k==0 else 4*j if k==1 else (1+4*j)**3)
                for j,m in zip(INDICES,MULT)) for k in range(3))

def norms(centres,radii):
    # The physical value is sum y^k C[k], ONE fixed |y|<=1 on the entire interval.
    ab=[sum(abs(c[j])+e[j] for c,e in zip(centres,radii)) for j in range(577)]
    return [sum(x*z for x,z in zip(w,ab)) for w in W]

def cell_moments(columns,length):
    num,den=length.numerator,length.denominator
    centers=[];radii=[];bubble=[0]*577;source=[0]*577
    for col in columns:
        C=[0]*577;E=[0]*577
        for fld in col:
            for j in range(1 if fld.p else 0,fld.d+1):
                idx=j-1 if fld.p else 288+j
                a,b,c,d=fld.rows[fld.d+j];e=fld.e[fld.d+j]
                n=num*(3*a+c);q=3*den*DIV
                m=nearest(n,q)
                C[idx]=m
                E[idx]=roundup(3*num*e+abs(n-m*q),q)
                bubble[idx]+=roundup(num*(6*abs(b)+4*abs(c)+3*abs(d)+12*e),24*den*DIV)
                source[idx]+=roundup(abs(a)+abs(b)+abs(c)+abs(d)+e,DIV)
        centers.append(C);radii.append(E)
    budgets=lambda a:[sum(x*z for x,z in zip(w,a)) for w in W]
    return centers,radii,budgets(bubble),budgets(source)

def scalar_caps_from_fields(beta_field,K_field,gamma_field,fields):
    def magnitude(f):
        return F(sum(map(abs,f.rows[0]))+f.e[0],ONE)
    K=max(1,magnitude(K_field))
    beta=min(F(6),magnitude(beta_field)*K)
    gamma=min(F(14),magnitude(gamma_field)*K)
    def bound(f,power):
        return F(sum((4*abs(j) if power else 1)*(sum(map(abs,v))+e)
                     for j,v,e in zip(range(-f.d,f.d+1),f.rows,f.e)),ONE)
    # y is common. Triangle is taken only for this receive bound.
    A=min(F(7000001,1000000),sum(bound(f,0) for f in fields))
    D=min(F(6000001,1000000),sum(bound(f,1) for f in fields))
    return [ceilq(x*LOG_ONE) for x in (A,D,beta,gamma)]

def recv(state, cap):
    """Returns ceil (L0 |h| + L1 |h_phi|) in LOG_ONE units."""
    h,dp,h3=state
    A,D,beta,gamma=(F(x,LOG_ONE) for x in cap)
    A+=F(h,LOG_ONE);D+=F(dp,LOG_ONE)
    L1=beta*A*A/4+gamma*A
    L0=gamma*D+beta*(1+3*A*A+A*D/2)
    return ceilq(L0*h+L1*dp)
