"""Directed arithmetic for an actual Fourier--time polar shape curve.

Polynomial coefficients of the submitted field are dyadic rationals. The
two spatial residuals are cleared of denominators and formed by exact
integer polynomial convolution. Arb encloses the true meridian factors.
"""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb,fmpz_poly,ctx

ctx.prec=240
Z=arb(0);O=arb(1);T=arb(2);BITS=156;ONE=1<<BITS
G=F(3,5);BASE=F(3,4);LAM=F(117,100)
W=G/F(10067,5000)
HALF=F(1,2)


def R(x):
    if isinstance(x,arb):return x
    if isinstance(x,F):return arb(x.numerator)/arb(x.denominator)
    return arb(x)


def hi(v):return v.upper()
def lo(v):return v.lower()
def absup(v):return hi(abs(v))
def box(v,w):return lo(v).union(hi(w))
def ax(a,k):return a[k] if 0<=k<len(a) else Z


def product(a,b,d):
    return [sum((a[i]*b[j-i] for i in range(max(0,j+1-len(b)),min(j+1,len(a)))),Z) for j in range(d+1)]


def inverse(a,d):
    out=[O/a[0]]
    for j in range(1,d+1):
        out.append(-sum((a[k]*out[j-k] for k in range(1,min(len(a),j+1))),Z)/a[0])
    return out


def root(a,d):
    out=[a[0].sqrt()]
    for j in range(1,d+1):
        out.append((ax(a,j)-sum((out[k]*out[j-k] for k in range(1,j)),Z))/(2*out[0]))
    return out


def scalar_poly(factors,variable):
    out=[Z]
    for f in reversed(factors):
        out=product(out,variable,len(out));out[0]+=R(f)
    return out


def boundseries(a,rho):
    return hi(sum((absup(v)*rho**k for k,v in enumerate(a)),Z))


def geometry(a,b,degree):
    a,b=R(a),R(b);h=(b-a)/2;r0=(a+b)/2;rv=[r0,h];rho=arb(3)
    u=[(r0-R(BASE))*2,2*h]
    if hi(b)<arb('.79500000000000000001'):
        x=[v/arb('.09') for v in u]
        ease=scalar_poly([0,0,0,0,F(5,2),-3,1],x)
        ease=[v*arb('.09')/arb('.91') for v in ease]
    else:ease=[(u[0]-arb('.045'))/arb('.91'),u[1]/arb('.91')]
    d=degree+2
    A=product(rv,rv,2);A=[v*R(G*G) for v in A];A[0]+=1
    norm0=inverse(root(A,d),d)
    nu0=[R(G)*z for z in product(rv,norm0,d)]
    end=R(W)/(1+R(W*W)).sqrt()
    diff=[-v for v in nu0];diff[0]+=end
    bump=product(ease,diff,d)
    nu=[nu0[k]+bump[k] for k in range(d+1)]
    nud=[(k+1)*nu[k+1]/h for k in range(d)]
    p2=[-v for v in product(nu,nu,d)];p2[0]+=1
    pp=root(p2,degree)
    kk=product(product(nu,nud,degree),inverse(rv,degree),degree)
    dp=[v/h for v in product(rv,pp,degree)]
    pk=product(pp,kk,degree)
    amin=lo(1+R(G*G)*r0*r0-R(G*G)*(2*r0*rho*h+(rho*h)**2))
    assert amin>0 and r0>rho*h
    nuprime=hi(R(G)/(amin*amin.sqrt()))
    dn=hi(rho*h*nuprime);hmax=boundseries(ease,rho)
    dhmax=boundseries([k*ease[k]/h for k in range(1,len(ease))],rho)
    between=hi(abs(nu0[0]-end)+dn)
    vbound=hi(abs(nu0[0])+dn+hmax*between)
    assert vbound<1
    kd=hi(vbound*(nuprime*(1+hmax)+dhmax*between)/(r0-rho*h))
    pb=hi((1+vbound*vbound).sqrt())
    factor=1/((rho-1)*rho**degree)
    num=[pp,kk,dp,pk]
    tail=[pb,kd,hi((r0+rho*h)*pb/h),hi(pb*kd)]
    centers=[];errors=[];ranges=[]
    for poly,lim in zip(num,tail):
        c=[];err=hi(lim*factor)
        for v in poly:
            # Midpoint rounding only chooses a rational representative.
            # The complete resulting error is bounded with Arb.
            k=int(float(v.mid())*ONE)
            c.append(k);err=hi(err+absup(v-R(k)/ONE))
        centers.append(c);errors.append(err)
        spread=sum((R(abs(k))/ONE for k in c[1:]),Z)+err
        ranges.append(box(R(c[0])/ONE-spread,R(c[0])/ONE+spread))
    # Bound K_r directly with the differentiated convergent Taylor series.
    dk=sum((R(i*abs(centers[1][i]))/ONE for i in range(1,degree+1)),Z)
    kerror=hi(kd*sum((R(j)/rho**j for j in range(degree+1,degree+130)),Z)+
              kd*R(4*(degree+130))/rho**(degree+130))
    # The coefficient-wise approximation errors are each at most 'errors[1]'.
    dk=hi((dk+degree*errors[1]+kerror)/h)
    return centers,errors,ranges,dk


class Ring:
    def __init__(self,J):
        self.J=J;self.stride=8*J+1

    def poly(self,rows,minimum,bits=BITS):
        n=(len(rows)-1)*self.stride+len(rows[-1])
        vals=[0]*n
        for i,row in enumerate(rows):
            vals[i*self.stride:i*self.stride+len(row)]=row
        return Poly(self,fmpz_poly(vals),minimum,len(rows[0]),len(rows),bits)


class Poly:
    def __init__(self,ring,data,start,width,height,bits):
        self.ring=ring;self.data=data;self.start=start
        self.width=width;self.height=height;self.bits=bits

    def __mul__(self,o):
        if isinstance(o,int):
            return Poly(self.ring,self.data*o,self.start,self.width,self.height,self.bits)
        wid=self.width+o.width-1
        assert wid<=self.ring.stride
        return Poly(self.ring,self.data*o.data,self.start+o.start,wid,
                    self.height+o.height-1,self.bits+o.bits)

    __rmul__=__mul__

    def __add__(self,o):
        start=min(self.start,o.start)
        bits=max(self.bits,o.bits)
        def aligned(p):
            shift=p.start-start
            z=p.data*(1<<(bits-p.bits))
            return z*fmpz_poly([0]*shift+[1]) if shift else z
        return Poly(self.ring,aligned(self)+aligned(o),start,
                    max(self.start+self.width,o.start+o.width)-start,
                    max(self.height,o.height),bits)

    def __neg__(self):return self*(-1)
    def __sub__(self,o):return self+(-o)

    def col(self,j):
        if j<self.start or j>=self.start+self.width:return [0]
        k=j-self.start
        return [(int(self.data[i*self.ring.stride+k]) if i*self.ring.stride+k<len(self.data) else 0) for i in range(self.height)]

    def maj(self):
        result={}
        for j in range(self.start,self.start+self.width):
            c=sum(abs(v) for v in self.col(j))
            if c:result[j]=hi(R(c)/(1<<self.bits))
        return result

    def interval(self,j):
        c=self.col(j);spread=sum(abs(k) for k in c[1:])
        return box(R(c[0]-spread)/(1<<self.bits),R(c[0]+spread)/(1<<self.bits))

    def endpoint(self,j,side):
        return R(sum(v*side**i for i,v in enumerate(self.col(j))))/(1<<self.bits)


def cheb_rows(co,sub,count,J):
    # First fix a single finite even/odd Fourier model on each parent slab.
    # The restrictions at every dyadic subdivision are exact rationals.
    L=co.shape[1]-1
    D=BITS-L*(count.bit_length()-1)-3
    c0=F(2*sub+1,count)-1;c1=F(1,count)
    tt=[[F(1)],[c0,c1]]
    for k in range(2,L+1):
        prev=tt[-1];last=[F(0)]*(k+1)
        for j,v in enumerate(prev):
            last[j]+=2*c0*v;last[j+1]+=2*c1*v
        for j,v in enumerate(tt[-2]):last[j]-=v
        tt.append(last)
    basis=[[int(t*(1<<(BITS-D))) for t in row] for row in tt]
    assert all(F(b,1<<(BITS-D))==c for row,vals in zip(basis,tt) for b,c in zip(row,vals))
    out=[]
    for im in (0,1):
        arr=[[0]*(2*J+1) for _ in range(L+1)]
        for j in range(0,J+1,2):
            if im and not j:continue
            for k in range(L+1):
                z=co[im,k,J+j]
                d=round(F.from_float(float(z.imag if im else z.real))*(1<<D))
                for n,c in enumerate(basis[k]):arr[n][J+j]+=d*c
            if j:
                for row in arr:row[J-j]=(-1 if im else 1)*row[J+j]
        out.append(arr)
    return out


def weighted(a,rho):
    return hi(sum((v*rho[abs(j)] for j,v in a.items()),Z))


class Slab:
    def __init__(self,left,right,coef,sub,num,degree):
        self.a=left+(right-left)*sub/num
        self.b=left+(right-left)*(sub+1)/num
        self.h=R(self.b-self.a)
        self.J=(coef.shape[-1]-1)//2;J=self.J
        ring=Ring(J)
        row,imag=cheb_rows(coef,sub,num,J)
        def make(x):return ring.poly(x,-J)
        def deriv(rows):return make([[i*v for v in rows[i]] for i in range(1,len(rows))])
        A=make(row);B=make(imag);AX=deriv(row);BX=deriv(imag)
        C=make([[j*v for j,v in zip(range(-J,J+1),rowj)] for rowj in row])
        D=make([[-j*v for j,v in zip(range(-J,J+1),rowj)] for rowj in imag])
        geom,err,rg,self.Krad=geometry(self.a,self.b,degree)
        P,K,rate,PK=[ring.poly([[v] for v in co],0) for co in geom]
        self.errors=err;self.geom=rg
        aa=A*A;bb=B*B
        f=rate*A*AX-A*D+P*(bb+aa)-PK
        g=rate*aa*BX-2*B*A*D+(K-bb)*C+2*P*B*aa
        self.maj=[v.maj() for v in (A,B,AX,BX,C,D,f,g)]
        self.forms=[A,B,C,D];self.zero=lo(A.interval(0))
        self.qrange=[[v.interval(j) for j in range(J+1)] for v in self.forms]

    def values(self,rho):
        E=[hi((rho*j).exp()) for j in range(3*self.J+1)]
        N,M,Nx,Mx,Nq,Mq,f,g=[weighted(v,E) for v in self.maj]
        ep,ek,ed,ez=self.errors
        f=hi(f+ed*N*Nx+ep*(M*M+N*N)+ez)
        g=hi(g+ed*N*N*Mx+ek*Nq+2*ep*M*N*N)
        non=weighted({k:v for k,v in self.maj[0].items() if k},E)
        return N,M,Nq,Mq,f,g,lo(self.zero-non)

    def endpoint(self,x):
        return [[v.endpoint(j,x) for j in range(-self.J,self.J+1)] for v in self.forms[:2]]
