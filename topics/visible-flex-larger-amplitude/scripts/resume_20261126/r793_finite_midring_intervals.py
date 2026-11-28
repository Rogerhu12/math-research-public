"""Directed binary fixed-point enclosure of each launch ring over the complete material angle."""
from fractions import Fraction
from math import isqrt

Q=1<<56

def ceiling(a,b):return -((-a)//b)

class I:
    __slots__=("a","b")
    def __init__(self,a,b):self.a=int(a);self.b=int(b)
    def __add__(self,y):
        y=val(y);return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,y):return self+(-val(y))
    def __rsub__(self,y):return val(y)+(-self)
    def __mul__(self,y):
        y=val(y);z=(self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b)
        return I(min(z)//Q,ceiling(max(z),Q))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=val(y)
        if y.a<=0:raise ArithmeticError("nonpositive directed divisor")
        return self*I(Q*Q//y.b,ceiling(Q*Q,y.a))
    def square(self):
        p=self.a*self.a;q=self.b*self.b
        return I(0 if self.a<=0<=self.b else min(p,q)//Q,ceiling(max(p,q),Q))
    def root(self):
        if self.a<0:raise ArithmeticError("negative lower square-root endpoint")
        h=isqrt(self.b*Q)
        return I(isqrt(self.a*Q),h+(h*h!=self.b*Q))
    def absolute(self):return I(0 if self.a<=0<=self.b else min(abs(self.a),abs(self.b)),max(abs(self.a),abs(self.b)))

def val(v):
    if isinstance(v,I):return v
    d=Fraction(str(v));return I(d.numerator*Q//d.denominator,ceiling(d.numerator*Q,d.denominator))

def sc(x):
    # The only calls have |x|<=.09. Taylor remainders after degrees 9/10 are <one word.
    if x.absolute().b>val(".091").b:raise ArithmeticError("short-angle range")
    z=x.square();err=I(-1,1)
    si=x*(1+z*(val(-1)/6+z*(val(1)/120+z*(val(-1)/5040+z*(val(1)/362880)))))
    co=1+z*(val(-1)/2+z*(val(1)/24+z*(val(-1)/720+z*(val(1)/40320-z*(val(1)/3628800)))))
    return si+err,co+err

def arcs(n):
    pi=I(val("3.14159265358979323846264338327950288").a,val("3.14159265358979323846264338327950289").b)
    h=pi/n;si,co=sc(h);s1,c1=sc(2*h);tail=I(-h.b,h.b)
    out=[]
    for j in range(n):
        s,c=si+tail,co+tail
        s2=2*s*c;c2=c.square()-s.square();s3=s2*c+c2*s;c3=c2*c-s2*s
        out.append((s,c,s2,c2,s3,c3))
        si,co=si*c1+co*s1,co*c1-si*s1
    return out

def mean(x,n):return I(x.a//n,ceiling(x.b,n))

def certificate(a,b,grid):
    a,b=val(a),val(b);n=len(grid);r=val(".11")
    k=-val(".1")/(val("1.4")*val(".94"))
    rows=[]
    for s,c,s2,c2,s3,c3 in grid:
        f=a*c2+b*c3;fp=-2*a*s2-3*b*s3;fpp=-4*a*c2-9*b*c3
        q=(1-f.square()).root()
        rows.append((s,c,f,fp,fpp,q))
    lo,hi=val("-.04").a,val(".04").b
    for _ in range(14):
        mid=(lo+hi)//2;d=I(mid,mid);total=val(0)
        for s,c,f,fp,fpp,q in rows:
            st,ct=sc(d*s);total+=q*(c*ct-s*st)
        res=mean(total,n)
        if res.a>0:lo=mid
        elif res.b<0:hi=mid
        else:
            rr=d+res/I(val(".41").a,Q)
            lo,hi=max(lo,rr.a),min(hi,rr.b)
            break
    d=I(lo,hi);tor=val(0);acc=val(0);peaklo=0;peakhi=0
    for s,c,f,fp,fpp,q in rows:
        st,ct=sc(d*s);sl=s*ct+c*st;cl=c*ct-s*st;lp=1+d*c;lpp=-d*s
        qp=-f*fp/q;qpp=-(fp.square()+f*fpp)/q-f.square()*fp.square()/(q*q*q)
        # Spatial components expressed in the positively or negatively oriented
        # moving orthonormal basis (t_lambda,n_lambda,eY). Only p squared enters.
        nu2=qp.square()+(q*lp).square()+fp.square();nu=nu2.root()
        a1=qp;b1=-q*lp;c1=fp
        a2=qpp-q*lp.square();b2=-2*qp*lp-q*lpp;c2=fpp
        det=q*(b1*c2-c1*b2)+f*(a1*b2-b1*a2)
        p2=det.square()/(nu2*nu2*nu2)
        nx=-qp*sl-q*lp*cl;gx=-q*sl;W=1-r*k*c
        sig=W.square()*p2*nx/r;tor+=sig
        acc+=sig-W*k*s*gx-W*k*c*nx/nu2
        N=nu/r;T2=p2*N.square();L=(T2-k*c/(r*W))/N
        largest=(L+N).absolute()/2+((L-N).square()/4+T2).root()
        peaklo=max(peaklo,largest.a);peakhi=max(peakhi,largest.b)
    def record(x):
        return dict(lower_word=x.a,upper_word=x.b,lower=x.a/Q,upper=x.b/Q)
    return dict(closure_label=record(d),mixed_curvature_square_mean_X=record(mean(tor,n)),
                total_centroid_second_s_X=record(mean(acc,n)),peak_absolute_principal=record(I(peaklo,peakhi)))

def all_certificates():
    n=2048;grid=arcs(n)
    return dict(schema="r793-midring-directed-all-angle-v1",denominator=Q,
                closed_angular_cells=n,angles_cover="[0,2pi]",results=[
                    dict(a=a,b=b,**certificate(a,b,grid)) for a,b in
                    (("0","0"),(".045",".020"),(".045","-.020"),(".060",".060"),(".060","-.060"))])
