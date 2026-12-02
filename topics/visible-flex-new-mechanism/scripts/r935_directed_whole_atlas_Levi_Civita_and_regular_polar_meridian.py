"""Directed full-time curvature on fixed material charts, including the actual ring's polar profile.

Pure arithmetic. Arguments to atlas_cell are enclosures of ONE frozen global
tensor field and its derivatives. Archived nodal arrays alone do not meet
this interface. A caller must cover both poles and all seams.
"""
from fractions import Fraction
from math import comb, factorial
from flint import arb


def a(x):
    if isinstance(x, arb):
        return x
    q=Fraction(x)
    return arb(q.numerator)/q.denominator


class Undecided(ArithmeticError):
    pass


def positive(x, label):
    if not x > 0:
        raise Undecided(label)
    return x


ORD=3
KEY=[(i,k-i) for k in range(ORD+1) for i in range(k+1)]
Z=(0,0)


class Jet:
    """Bivariate divided derivatives over a box, through total order three."""
    def __init__(self, coefficients):
        self.c=coefficients

    @classmethod
    def scalar(cls,v):
        return v if isinstance(v,cls) else cls({Z:a(v)})

    @classmethod
    def variable(cls,interval,axis):
        return cls({Z:a(interval),((1,0) if axis==0 else (0,1)):arb(1)})

    def get(self,index):
        return self.c.get(index,arb(0))

    @property
    def v(self):
        return self.get(Z)

    def __add__(self,b):
        b=Jet.scalar(b)
        return Jet({k:self.get(k)+b.get(k) for k in self.c.keys()|b.c.keys()})
    __radd__=__add__

    def __neg__(self):
        return Jet({k:-v for k,v in self.c.items()})

    def __sub__(self,b):
        return self+-Jet.scalar(b)
    def __rsub__(self,b):
        return Jet.scalar(b)+(-self)

    def __mul__(self,b):
        b=Jet.scalar(b)
        r={}
        for (i,j),x in self.c.items():
            for (k,l),y in b.c.items():
                p=(i+k,j+l)
                if sum(p)<=ORD:
                    r[p]=r.get(p,arb(0))+x*y
        return Jet(r)
    __rmul__=__mul__

    def compose(self,taylor):
        # The constant values of self are intervals. At each point the
        # chain rule uses derivatives at THAT value, enclosed by taylor.
        delta=Jet({k:x for k,x in self.c.items() if k!=Z})
        out=Jet.scalar(taylor[-1])
        for d in reversed(taylor[:-1]):
            out=out*delta+d
        return out

    def reciprocal(self):
        x=self.v
        if not (x>0 or x<0):
            raise Undecided('division through an unresolved zero')
        return self.compose([(-1)**i/x**(i+1) for i in range(4)])

    def __truediv__(self,b):
        return self*Jet.scalar(b).reciprocal()
    def __rtruediv__(self,b):
        return self.reciprocal()*b

    def __pow__(self,n):
        if type(n)!=int or n<0:
            raise ValueError('jet exponent must be a nonnegative integer')
        out=Jet.scalar(1)
        v=self
        while n:
            if n&1:
                out=out*v
            n//=2
            if n:
                v=v*v
        return out

    def exp(self):
        e=self.v.exp()
        return self.compose([e/factorial(i) for i in range(4)])

    def log(self):
        x=positive(self.v,'logarithm arguments must stay positive')
        return self.compose([x.log(),1/x,-1/(2*x*x),1/(3*x**3)])

    def sqrt(self):
        y=positive(self.v,'square root of a regular positive field').sqrt()
        return self.compose([y,1/(2*y),-1/(8*y**3),1/(16*y**5)])

    def derivative(self,axis):
        out={}
        for (i,j),x in self.c.items():
            if axis==0 and i:
                out[i-1,j]=i*x
            if axis==1 and j:
                out[i,j-1]=j*x
        return Jet(out)


def vdot(u,v):
    return sum((i*j for i,j in zip(u,v,strict=True)),Jet.scalar(0))


def tr(A): return list(map(list,zip(*A,strict=True)))


def mm(A,B):
    return [[vdot(row,col) for col in tr(B)] for row in A]


def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def inv(A):
    v=det(A)
    positive(v.v,'matrix determinant not proven positive')
    return [[A[1][1]/v,-A[0][1]/v],[-A[1][0]/v,A[0][0]/v]]


def cross(u,v):
    return [u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3)]


def stereographic(u,v,sign):
    if sign not in (-1,1):
        raise ValueError('orientation sign')
    s=u*u+v*v
    return [2*u/(1+s),sign*2*v/(1+s),sign*(1-s)/(1+s)]


def harmonics(n,J):
    """Exact normalizations used by Scalars, without longitudes at either pole."""
    x,y,z=n
    re,im=Jet.scalar(1),Jet.scalar(0)
    norm=arb(1)
    vals=[]
    for m in range(J+1):
        if m:
            re,im=re*x-im*y,re*y+im*x
            norm*=-(a(2*m+1)/(2*m)).sqrt()
        v=[Jet.scalar(norm)]
        if m<J:
            v.append(z*v[0]*a(2*m+3).sqrt())
        for l in range(m+2,J+1):
            den=l*l-m*m
            aa=(a(4*l*l-1)/den).sqrt()
            bb=(a((l-1)**2-m*m)/(4*(l-1)**2-1)).sqrt()
            v.append((z*v[-1]-v[-2]*bb)*aa)
        slots=[re] if m==0 else [re*a(2).sqrt(),im*a(2).sqrt()]
        vals.extend(q*phase for phase in slots for q in v)
    return vals


def recovered_ambient(n,J,coeff):
    basis=harmonics(n,J)
    if len(coeff)!=6*len(basis):
        raise ValueError('unexpected fixed Galerkin coefficient count')
    f=[sum((v*a(coeff[6*i+j]) for i,v in enumerate(basis)),Jet.scalar(0)) for j in range(6)]
    b,c,d=[q/a(2).sqrt() for q in f[3:]]
    return [[1+f[0],b,d],[b,1+f[1],c],[d,c,1+f[2]]]


def atlas_cell(X, ambient_G, ambient_generator, rd, material_m, material_M):
    """Actual coordinate formula on any regular chart.

    X: three third-order jets. ambient_G: 3x3 second-order jets including I.
    ambient_generator: 3x3 first-order jets on the ENTIRE time subinterval,
    supplied after enclosing the continuous temporal Bernstein polynomial.
    rd: the 2x2 round covariant metric. m,M: rational fixed speed thresholds.
    The two speed margins being positive prove strict global speed bounds
    if every cell passes. Returned curvature is valid irrespective of them.
    """
    m0,M0=a(material_m),a(material_M)
    if not (m0>0 and M0>m0):
        raise ValueError('strictly ordered positive solder budget required')
    E=[[q.derivative(i) for i in range(2)] for q in X]
    S=mm(tr(E),E)
    arg=det(S)
    normal=[v/arg.sqrt() for v in cross(*tr(E))]
    II=[[vdot(normal,[q.derivative(j) for q in col]) for j in range(2)] for col in tr(E)]
    U=inv(S)
    G=mm(mm(U,mm(mm(tr(E),ambient_G),E)),U)
    positive(G[0][0].v,'inverse metric first minor not positive')
    g=inv(G)
    K=[]
    for l in range(2):
        K.append([[sum((G[l][a0]*(g[j][a0].derivative(i)+g[i][a0].derivative(j)
                          -g[i][j].derivative(a0)) for a0 in range(2)),Jet.scalar(0))/2
                  for j in range(2)] for i in range(2)])
    curv=[]
    for l in range(2):
        curv.append(K[l][1][1].derivative(0)-K[l][0][1].derivative(1)
                    +sum(K[l][0][k]*K[k][1][1]-K[l][1][k]*K[k][0][1] for k in range(2)))
    R1212=vdot(g[0],curv)
    A=mm(U,mm(mm(tr(E),ambient_generator),E))
    trace=(A[0][0]+A[1][1])/2
    for i in range(2): A[i][i]=A[i][i]-trace
    de=det(A)
    D=1+de/4
    positive(D.v,'positive Cayley sheet not certified')
    T=[[(A[i][j]+(int(i==j))*(1-de/4))/D for j in range(2)] for i in range(2)]
    B=mm(tr(T),mm(II,T))
    cod=[B[1][i].derivative(0)-B[0][i].derivative(1)
         +sum(K[k][1][i]*B[0][k]-K[k][0][i]*B[1][k] for k in range(2)) for i in range(2)]
    round_area2=det(rd).v
    positive(round_area2,'round coordinate area')
    # Use exact det(T)=1 and true covariant tensors. Squares below use
    # values only; ambient_generator's unused higher coefficients are irrelevant.
    normal_sq=(R1212.v-det(II).v)**2/positive(det(g).v,'metric area')
    tang=sum(cod[i].v*G[i][j].v*cod[j].v for i in range(2) for j in range(2))
    f2=(normal_sq+tang)/round_area2
    def first_det(scale,sign):
        B=[[sign*(g[i][j]-rd[i][j]*scale) for j in range(2)] for i in range(2)]
        return [B[0][0].v,det(B).v]
    return dict(curvature_squared=f2,gauss_squared=normal_sq/round_area2,cayley_D=D.v,low_speed_minors=first_det(m0*m0,1),
                high_speed_minors=first_det(M0*M0,-1),gauss_numerator=R1212.v-det(II).v,
                codazzi=[u.v for u in cod])

def gp(y,N,C,H,k):
    """Taylor coefficients of gamma(y+d) via (1+y^N)(1+Hy^N)gamma'=(1-H)y^{N-1}gamma."""
    def power(p,i):
        return comb(p,i)*y**(p-i) if i<=p else arb(0)
    yn=power(N,0)
    ratio=(1+yn)/positive(1+H*yn,'ring logarithm denominator')
    c=[C*(positive(ratio,'ring logarithm').log()/N).exp()]
    A=[1+(1+H)*yn+H*power(2*N,0)]
    A.extend((1+H)*power(N,i)+H*power(2*N,i) for i in range(1,k+1))
    L=[(1-H)*power(N-1,i) for i in range(k+1)]
    for n in range(k):
        h=sum(L[i]*c[n-i] for i in range(n+1))
        h-=sum(A[i]*(n-i+1)*c[n-i+1] for i in range(1,n+1))
        c.append(h/((n+1)*positive(A[0],'ring differential denominator')))
    return c


def average(y,N,C,H,panels,degree):
    """Directed sixth-order panel integration of all requested divided derivatives."""
    if type(panels)!=int or panels<1:
        raise ValueError('positive panel count')
    h=a(Fraction(1,2*panels))
    out=[arb(0) for _ in range(degree+1)]
    for i in range(panels):
        mid=(2*i+1)*h
        slab=(2*i*h).union((2*i+2)*h)
        c=gp(mid*y,N,C,H,degree+5)
        whole=gp(slab*y,N,C,H,degree+6)
        def term(j,k,center,d):
            return sum(comb(j,l)*center**(j-l)*comb(j+k-l,k-l)*d[j+k-l]*y**(k-l)
                       for l in range(min(k,j)+1))
        for j in range(degree+1):
            main=sum(2*h**(k+1)/(k+1)*term(j,k,mid,c) for k in (0,2,4))
            # Order-six Taylor remainder integrated against a nonnegative even kernel.
            out[j]+=main+(2*h**7/7)*term(j,6,slab,whole)
    return out


class RingCap:
    def __init__(self,width,N,panels=64,root_steps=48):
        if N<1 or int(N)!=N or not a(width)>0 or panels<1 or root_steps<1:
            raise ValueError('positive-width integer-sharpness regularization required')
        self.N,self.panels,self.steps=int(N),panels,root_steps
        self.C=(2*a(width)).exp()
        self.H=(2*self.N*a(width)).exp()
        self.y0=a(-92).exp()
        # Exact Delta is C*y0 - integral_0^y0 gamma. Enclose it using a
        # positive integral with no subtraction of O(1) quantities:
        # C-gamma(v) = integral_0^v (-gamma'(t))dt.
        # Delta/y0 = y0 integral_0^1 (1-t)(-gamma'(t*y0))dt.
        # A coarse positive enclosure alone has nonvanishing width. Use
        # the analytic Taylor quadrature for that integral at actual precision.
        self.delta_avg=self.deficit()

    def deficit(self):
        h=a(Fraction(1,2*self.panels))
        v=arb(0)
        for i in range(self.panels):
            mid=(2*i+1)*h
            reg=(2*i*h).union((2*i+2)*h)
            c=gp(mid*self.y0,self.N,self.C,self.H,6)
            cs=gp(reg*self.y0,self.N,self.C,self.H,7)
            def term(t,k,b):
                z=-(1-t)*(k+1)*b[k+1]*self.y0**(k+1)
                if k:
                    z+=k*b[k]*self.y0**k
                return z
            v+=sum(2*h**(k+1)/(k+1)*term(mid,k,c) for k in (0,2,4))
            v+=2*h**7/7*term(reg,6,cs)
        # This exact inequality also applies at very small sharp-tail values.
        bound=self.C*(self.H-1)*self.y0**self.N/(self.N*(self.N+1))
        return v.intersection(arb(0).union(bound))

    def mean(self,y,d):
        base=average(y,self.N,self.C,self.H,self.panels,d)
        # Clip the small branch in dimensionless units. Arb balls containing
        # both y0 and macroscopic y may round across zero, so the uniform
        # large-branch bound is formed from 1/y0, never 1/[0,ymax].
        branches=[]
        if not y>self.y0:
            u=(y/self.y0).intersection(arb(0).union(arb(1)))
            w=Jet.variable(u,0)
            small=sum(((-1)**i*comb(5,i)*2772*w**(5+i)/(6+i) for i in range(6)),Jet.scalar(0))
            branches.append([self.delta_avg*small.get((j,0))/self.y0**j for j in range(d+1)])
        if not y<self.y0:
            den=self.y0.lower().max(y.lower())
            positive(den,'finite-initialization ordinate')
            scale=arb(0).union((1/den).upper())
            if y>self.y0: scale=1/y
            branches.append([(-1)**j*self.delta_avg*self.y0*scale**(j+1) for j in range(d+1)])
        for j in range(d+1):
            b=branches[0][j]
            for more in branches[1:]: b=b.union(more[j])
            base[j]+=b
        return base

    def multiplier(self,s):
        # s = |n_h|^2/eps^2. s is mathematically nonnegative on the chart.
        sl=arb(0).max(s.v.lower())
        su=arb(0).max(s.v.upper())
        if not su.is_finite():
            raise Undecided('unbounded true material radius')
        # The mean of beta on [0,w] is at most max(beta)<=2772/1024.
        top=self.C+3*self.delta_avg.abs_upper()
        lo=(sl/top).lower()
        hi=su.upper()  # gamma>=1, including the nonnegative correction
        # Enclose each endpoint root independently. When a midpoint sign is
        # unresolved use inverse Lipschitz 1 to tighten, retaining both endpoints.
        def one(target):
            left=(target/top).lower()
            right=target.upper()
            for _ in range(self.steps):
                mid=((left+right)/2).mid()
                if not (mid>left and mid<right):
                    break
                diff=mid*self.mean(mid,0)[0]-target
                if diff>0:
                    right=mid
                elif diff<0:
                    left=mid
                else:
                    left=left.max(mid-diff.abs_upper()).lower()
                    right=right.min(mid+diff.abs_upper()).upper()
                    break
            return left,right
        if su>0:
            lo=one(sl)[0]
            hi=one(su)[1]
        y=lo.union(hi)
        H=self.mean(y,3)
        # For s=y H(y), y'=1/s', y''/2=-s''/(2 s'^3),
        # y'''/6=2(s''/2)^2/s'^5-(s'''/6)/s'^4.
        H[0]=H[0].intersection(arb(1).union(top))
        d1=positive((H[0]+y*H[1]).intersection(arb(1).union(top)),'inverse cap ordinate')
        d2=H[1]+y*H[2]
        d3=H[2]+y*H[3]
        yy=s.compose([y,1/d1,-d2/d1**3,2*d2*d2/d1**5-d3/d1**4])
        return yy.compose(H).sqrt().reciprocal()


def actual_reference(n,static_a,b,d,columns,parameters,eps,P,A,cap):
    """X=A diag(P_1^-1/2,P_2^-1/2,1)(V n1,V n2,n3), including the poles.

    b,d are the exact static rectangle midpoints. P and A are frozen once.
    All parameter conversion conventions must be recorded by the caller.
    """
    z=n[2]
    t=z*z
    s=n[0]*n[0]+n[1]*n[1]
    a0,b,d=map(a,(static_a,b,d))
    octic=((t*(-2*d)+(3*d-a0))*t+(1-b+a0-d))*t+b
    cs={int(j):a(c) for j,c in zip(columns,parameters,strict=True)}
    if len(cs)!=len(columns) or any(j<0 for j in cs):
        raise ValueError('distinct nonnegative Chebyshev columns required')
    last=Jet.scalar(0)
    v=Jet.scalar(1)
    w=2*t-1
    g=Jet.scalar(0)
    for j in range(1+max(cs,default=-1)):
        if j in cs: g+=s*v*(cs[j]/(j+1)**2)
        last,v=v,(w if j==0 else 2*w*v-last)
    V=octic.sqrt()*g.exp()*cap.multiplier(s/(a(eps)**2))
    cols=[n[0]*V/positive(a(P[0]),'first stretch').sqrt(),
          n[1]*V/positive(a(P[1]),'second stretch').sqrt(),z]
    return [sum((q*a(v) for q,v in zip(cols,row,strict=True)),Jet.scalar(0)) for row in A]

def bernstein_time(controls,t):
    """Horner-free convex recursion on one time interval, including first spatial jets."""
    rows=[[[Jet.scalar(v) for v in row] for row in A] for A in controls]
    if not rows:
        raise ValueError('empty time basis')
    while len(rows)>1:
        rows=[[[L[i][j]*(1-t)+R[i][j]*t for j in range(3)] for i in range(3)]
              for L,R in zip(rows,rows[1:])]
    return rows[0]


def test_atlas(provider,m,M,f_limit,budget,max_depth):
    """Two full oriented stereographic squares x [0,1], closed boxes.

    The provider(sign,u,v,n) must return X, ambient_G and all ambient
    Bernstein controls for ONE globally specified field. The user of this
    function verifies agreement under the stereographic transition from its
    defining material formula. Do not supply two independently fitted charts.
    """
    if not (0<budget and 0<=max_depth and 0<a(f_limit)):
        raise ValueError('invalid atlas budget')
    q=Fraction
    box=((q(-1),q(1)),(q(-1),q(1)),(q(0),q(1)))
    pending=[(s,0,box) for s in (-1,1)]
    held=[]
    passed=0
    visits=0
    worst=arb(0)
    while pending and visits<budget:
        sign,depth,box=pending.pop()
        visits+=1
        fail='insufficient margin'
        try:
            lo,hi=zip(*box)
            U=[a(x).union(a(y)) for x,y in box]
            u,v=Jet.variable(U[0],0),Jet.variable(U[1],1)
            n=stereographic(u,v,sign)
            X,G,B=provider(sign,u,v,n)
            # Round length in this chart is 2/(1+u^2+v^2).
            w=(2/(1+u*u+v*v))**2
            rd=[[w,Jet.scalar(0)],[Jet.scalar(0),w]]
            row=atlas_cell(X,G,bernstein_time(B,U[2]),rd,m,M)
            if all(t>0 for t in row['low_speed_minors']+row['high_speed_minors']) and row['curvature_squared']<a(f_limit)**2:
                worst=worst.max(row['curvature_squared'].upper())
                passed+=1
                continue
        except Undecided as exc:
            fail=str(exc)
        if depth>=max_depth:
            held.append((sign,depth,box,fail))
            continue
        width=[y-x for x,y in box]
        i=max(range(3),key=width.__getitem__)
        x,y=box[i]
        mid=(x+y)/2
        for leg in ((mid,y),(x,mid)):
            b=list(box)
            b[i]=leg
            pending.append((sign,depth+1,tuple(b)))
    return dict(passed_boxes=passed,visits=visits,held=held,pending=pending,
                all_boxes_passed=not held and not pending,
                passed_curvature_squared_upper=worst,positive_speed_window=(m,M))

def both_poles(static_a,b,d,columns,parameters,eps,P,A,width,N,J,coeff,m,M,f_limit):
    """Exact all-time polar test for the declared native-argument, zero-generator caps.

    N>=2 makes the horizontal coordinate difference vs using e^-width
    O(|local ordinate|^5) at the pole. Thus the reference THREE-jet is
    genuinely identical here, without a cap integral or coordinate fit.
    """
    if N<2 or int(N)!=N or not a(width)>0 or not a(f_limit)>0:
        raise ValueError('the exact pole simplification requires N>=2 and positive budgets')
    class PolarThreeJet:
        def multiplier(self,s):
            return Jet.scalar((-a(width)).exp())
    out=[]
    for sg in (-1,1):
        u,v=Jet.variable(arb(0),0),Jet.variable(arb(0),1)
        n=stereographic(u,v,sg)
        X=actual_reference(n,static_a,b,d,columns,parameters,eps,P,A,PolarThreeJet())
        G=recovered_ambient(n,J,coeff)
        M0=[[Jet.scalar(0) for _ in range(3)] for _ in range(3)]
        rd=[[Jet.scalar(4*int(i==j)) for j in range(2)] for i in range(2)]
        rec=atlas_cell(X,G,M0,rd,m,M)
        proof=bool(rec['gauss_squared']>a(f_limit)**2 or rec['curvature_squared']>a(f_limit)**2)
        speed_rejected=any(q<0 for q in rec['low_speed_minors']+rec['high_speed_minors'])
        out.append(dict(sign=sg,curvature_budget_exceeded=proof,
                        requested_speed_window_violated=bool(speed_rejected),**rec))
    return out
