"""Dyadic Chebyshev series with a certified weighted l1 tail and regular polar division."""
from fractions import Fraction as Q


def ceildiv(a,b):
    return -((-a)//b)


def iconv(x,y):
    if not x or not y:return []
    bits=max(max(abs(a).bit_length() for a in x)+max(abs(a).bit_length() for a in y)
             +min(len(x),len(y)).bit_length()+2,4);base=1<<bits;half=base>>1
    def pack(a):
        n=0
        for c in reversed(a):n=(n<<bits)+c
        return n
    p=pack(x)*pack(y);out=[]
    for _ in range(len(x)+len(y)-1):
        a=((p+half)&(base-1))-half;out.append(a);p=(p-a)>>bits
    if p:raise ArithmeticError('signed integer convolution bound')
    return out


class Space:
    def __init__(self,radius,degree,precision=185):
        self.r=Q(radius);self.degree=degree;self.D=1<<precision
        if self.r<=1:raise ValueError('strict analytic ellipse required')
        self.weights=[]
    def weight(self,n):
        while len(self.weights)<=n:
            q=self.D*self.r**len(self.weights)
            self.weights.append(ceildiv(q.numerator,q.denominator))
        return self.weights[n]
    def round(self,c):
        q=Q(c)*self.D
        v=(2*q.numerator+q.denominator)//(2*q.denominator)
        return v,abs(q-v)
    def scalar(self,a,b=None):
        if b is None:b=a
        a,b=map(Q,(a,b));mid=(a+b)/2
        v,err=self.round(mid);h=self.D*(b-a)/2+err
        return Series(self,[v],ceildiv(h.numerator,h.denominator))
    def polynomial(self,values):
        vv=[];debt=Q(0)
        for n,q in enumerate(values):
            v,e=self.round(q);vv.append(v);debt+=e*self.weight(n)/self.D
        return Series(self,vv,ceildiv(debt.numerator,debt.denominator))
    def z(self):return self.polynomial([0,1])


class Series:
    def __init__(self,space,co,err=0):
        self.g=space;self.c=list(co);self.e=err
        while len(self.c)>1 and not self.c[-1]:self.c.pop()
        N=space.degree+1
        if len(self.c)>N:
            self.e+=ceildiv(sum(abs(c)*space.weight(i) for i,c in enumerate(self.c[N:],N)),space.D)
            self.c=self.c[:N]
        if not self.c:self.c=[0]
    def nominal(self):return Series(self.g,self.c)
    def rad(self,value):
        r=self.g.D*Q(value)
        if r<0:raise ValueError('negative analytic uncertainty')
        return Series(self.g,self.c,self.e+ceildiv(r.numerator,r.denominator))
    def normi(self):
        return ceildiv(sum(abs(c)*self.g.weight(i) for i,c in enumerate(self.c)),self.g.D)
    def norm(self):return Q(self.normi()+self.e,self.g.D)
    def at0(self):
        m=sum(((-1)**(j//2))*x for j,x in enumerate(self.c) if j%2==0)
        return Q(m-self.e,self.g.D),Q(m+self.e,self.g.D)
    def absmean(self):
        # Integral against dz/2 on [-1,1].
        m=sum(Q(v,1-j*j) for j,v in enumerate(self.c) if j%2==0)/self.g.D
        e=Q(self.e,self.g.D)
        return m-e,m+e
    def shrink(self,g):
        if g.r>self.g.r or g.D!=self.g.D:raise ValueError('invalid ellipse transfer')
        return Series(g,self.c,self.e)
    def __neg__(self):return Series(self.g,[-a for a in self.c],self.e)
    def __add__(self,x):
        if not isinstance(x,Series):x=self.g.scalar(x)
        if x.g is not self.g:raise ValueError('different coefficient spaces')
        c=[0]*max(len(self.c),len(x.c))
        for i in range(len(self.c)):c[i]=self.c[i]
        for i,t in enumerate(x.c):c[i]+=t
        return Series(self.g,c,self.e+x.e)
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if not isinstance(x,Series):return self.scale(x)
        if x.g is not self.g:raise ValueError('different coefficient spaces')
        def bilateral(a):return a[:0:-1]+[2*a[0]]+a[1:]
        a=iconv(bilateral(self.c),bilateral(x.c));n=(len(a)-1)//2
        return self.reduce([a[n]]+[2*t for t in a[n+1:]],4*self.g.D,
                  ceildiv(self.e*(x.normi()+x.e)+x.e*self.normi(),self.g.D))
    __rmul__=__mul__
    def reduce(self,values,den,err):
        out=[];rem=0
        for i,v in enumerate(values):
            q=(2*v+den)//(2*den);out.append(q)
            rem+=abs(v-q*den)*self.g.weight(i)
        return Series(self.g,out,err+ceildiv(rem,den*self.g.D))
    def scale(self,x):
        x=Q(x);return self.reduce([v*x.numerator for v in self.c],x.denominator,
                                   ceildiv(abs(x.numerator)*self.e,x.denominator))
    def derivative(self,to):
        if to.r>=self.g.r or self.g.D!=to.D:raise ValueError('positive loss required for a derivative')
        n=len(self.c)-1;co=[0]*(n+2)
        for j in range(n-1,-1,-1):co[j]=co[j+2]+2*(j+1)*self.c[j+1]
        co[0]//=2
        v=to.r/self.g.r;m=max(1,int(v/(1-v))+1)
        mx=max(Q(j)*v**j for j in range(max(1,m-2),m+4))
        # n v^n is increasing until n >= v/(1-v).
        factor=2*mx/(to.r*(1-1/to.r**2))
        return Series(to,co[:max(1,n)],ceildiv(self.e*factor.numerator,factor.denominator))
    def over_S(self):
        # Used only when the true analytic numerator has zeros at +1 and -1.
        a=[];n=len(self.c)-1
        for i in range(max(1,n-1)):
            a.append(-(2 if i==0 else 4)*sum(j*self.c[i+2*j] for j in range(1,(n-i)//2+1)))
        f=4*self.g.r**2/(self.g.r**2-1)**2
        return Series(self.g,a,ceildiv(self.e*f.numerator,f.denominator))
    def inverse(self,proposal):
        if proposal.g is not self.g:raise ValueError('reciprocal trial space')
        residual=(1-self*proposal).norm()
        if residual>=1:raise ArithmeticError(('analytic reciprocal residual',float(residual)))
        return proposal.rad(proposal.norm()*residual/(1-residual))
    def sqrt(self,proposal,invproposal):
        # Positive branch with a trial nonvanishing on this complex ellipse.
        inv=proposal.inverse(invproposal);res=((self-proposal*proposal)*inv*inv).norm()
        if res>=1 or proposal.at0()[0]<=0:raise ArithmeticError(('analytic square-root trial',float(res)))
        # |sqrt(1+x)-1| series has positive coefficient majorant <=res/(1-res).
        return proposal.rad(proposal.norm()*res/(1-res))

    def primitive(self):
        # The integration constant is chosen so that the primitive vanishes at the equator z=0.
        p=[Q(0)]*(len(self.c)+1);d=self.g.D
        for j,x in enumerate(self.c):
            q=Q(x,d)
            if j==0:p[1]+=q
            elif j==1:p[2]+=q/4
            else:
                p[j+1]+=q/(2*(j+1));p[j-1]-=q/(2*(j-1))
        p[0]-=sum(((-1)**(i//2))*a for i,a in enumerate(p) if i%2==0)
        return self.g.polynomial(p).rad(2*self.g.r*Q(self.e,d))
