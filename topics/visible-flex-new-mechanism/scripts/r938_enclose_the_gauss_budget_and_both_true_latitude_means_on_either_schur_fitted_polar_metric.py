"""Enclose each radial clock and the angular Codazzi mean using exact input spline coefficients."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb,fmpq


def a(q):
    q=F(q)
    return arb(fmpq(q.numerator,q.denominator))


def span(boxes,a0,b):
    q=boxes(a0);v=boxes(b)
    return q.union(v)


def spline_value(t,c,x,k=5):
    i=min(len(c)-1,max(k,np.searchsorted(t,x,'right')-1))
    d=[c[i-k+j] for j in range(k+1)]
    for rank in range(1,k+1):
        for j in range(k,rank-1,-1):
            al=(x-t[i-k+j])/(t[i+1+j-rank]-t[i-k+j])
            d[j]=(1-al)*d[j-1]+al*d[j]
    return d[k]


def bernstein(c,x,y):
    # Monotonic hull after exact rational restriction to [x,y].
    c=list(c)
    def split(a,z):
        levels=[list(a)]
        while len(levels[-1])>1:levels.append([(1-z)*v+z*w for v,w in zip(levels[-1],levels[-1][1:])])
        return [v[0] for v in levels],[v[-1] for v in levels[::-1]]
    if x>0:c=split(c,x)[1];y=(y-x)/(1-x)
    if y<1:c=split(c,y)[0]
    return a(min(c)).union(a(max(c)))


class Piece:
    def __init__(self,metric):
        self.M=metric;self.old=metric.old.old
        self.t=list(map(lambda x:F(float(x)),metric.B.t));self.k=list(map(lambda x:F(float(x)),metric.knots))
        coeff=[[F(0)]*3+[F(float(v)) for v in row]+[F(0)]*3 for row in metric.co]
        n=5;samples=[F(i,n) for i in range(n+1)]
        C=[[comb(n,k)*s**k*(1-s)**(n-k) for k in range(n+1)]+[F(int(i==j)) for j in range(n+1)] for i,s in enumerate(samples)]
        for i in range(n+1):
            piv=C[i][i];C[i]=[v/piv for v in C[i]]
            for j in range(n+1):
                if j!=i:
                    val=C[j][i];C[j]=[v-val*w for v,w in zip(C[j],C[i])]
        self.polys=[]
        for row in coeff:
            blocks=[]
            for l,r in zip(self.k,self.k[1:]):
                y=[spline_value(self.t,row,l+s*(r-l)) for s in samples]
                value=[F(1)+sum(b*z for b,z in zip(rr[n+1:],y)) for rr in C]
                d=[n*(w-v)/(r-l) for v,w in zip(value,value[1:])]
                dd=[(n-1)*(w-v)/(r-l) for v,w in zip(d,d[1:])]
                blocks.append([value,d,dd])
            self.polys.append(blocks)
        self.knots=list(map(lambda x:F(float(x)),metric.rk))
        self.rk=list(map(lambda x:F(float(x)),self.old.rk))
        self.xh=F(float(metric.old.xh));self.ret=F(float(metric.old.return_at));self.L=a(float(metric.L))

    def jet(self,idx,l,r):
        if r<=self.k[0] or l>=self.k[-1]:return arb(1),arb(0),arb(0)
        i=int(np.searchsorted(self.k,(l+r)/2,'right')-1)
        x=(l-self.k[i])/(self.k[i+1]-self.k[i]);y=(r-self.k[i])/(self.k[i+1]-self.k[i])
        return tuple(bernstein(c,x,y) for c in self.polys[idx][i])

    def base(self,l,r):
        m=self.M.old
        q=a(float(m.hyp.q));x=a(l).union(a(r));u=x*self.L*q
        pa=a(float(m.hyp.p0))*u.cosh()+a(float(m.hyp.v0))*u.sinh()/q
        va=a(float(m.hyp.p0))*q*u.sinh()+a(float(m.hyp.v0))*u.cosh()
        ma=-q*q*pa
        if r<=self.xh:return pa,va,ma
        i=int(np.searchsorted(self.rk,(l+r)/2,'right')-1)
        z=(x-a(self.rk[i]))/a(self.rk[i+1]-self.rk[i]);dt=self.L*a(self.rk[i+1]-self.rk[i])
        poly=[a(float(v)) for v in self.old.poly[i]]
        def hor(c):
            h=c[-1]
            for v in c[-2::-1]:h=v+z*h
            return h
        mb=hor(poly);v0=a(float(self.old.V[i]));vb=v0-dt*z*hor([v/(k+1) for k,v in enumerate(poly)])
        pb=a(float(self.old.P[i]))+dt*z*v0-(dt*z)**2*hor([v/((k+1)*(k+2)) for k,v in enumerate(poly)])
        if l>=self.ret:return pb,vb,mb
        width=a(self.ret-self.xh)*self.L;t=(x-a(self.xh))/a(self.ret-self.xh)
        b=t**3*(10+t*(-15+6*t));d=30*t**2*(1-t)**2/width
        dd=60*t*(1-t)*(1-2*t)/width**2
        return (1-b)*pa+b*pb,(1-b)*va+b*vb+d*(pb-pa),(1-b)*ma+b*mb-2*d*(vb-va)-dd*(pb-pa)

    def evaluate(self,l,r):
        p,v,m=self.base(l,r);j,dj,_=self.jet(0,l,r);q,dq,ddq=self.jet(1,l,r)
        if not (p>0 and j>0 and q>0):raise ValueError('Positive angular radius and lapse are required')
        pp=p*p;u=2*self.L*p*v;h=2*self.L**2*(v*v-p*m)
        Qp=u*q+pp*dq;Qpp=h*q+2*u*dq+pp*ddq
        K=-(j*(Qpp-self.L*v*Qp/p)+dj*Qp/2)/(2*self.L**2*pp)
        P=p*q.sqrt();Px=Qp/(2*P)
        return P,Px,K


def cap_angular_mean(b,q,h,count=384):
    # Mirror of the donor across either material axis leaves the integral unchanged.
    S=b/h;alpha=q*h;s=alpha.sin();c=alpha.cos();total=arb(0)
    for j in range(count):
        u=arb.pi()*j/(2*count);v=arb.pi()*(j+1)/(2*count)
        y2=s*s*u.sin().union(v.sin())**2
        rad=(1-y2).sqrt();d=(1-h*h*y2).sqrt()
        total+=d*c*c*y2/(h*h*rad**3)+(s*s-y2)/(rad*d)
    return h*total/(s*count)


def intersect(x,y):
    l=max(x.lower(),y.lower());h=min(x.upper(),y.upper())
    return l.union(h) if l<=h else None


def read(metric,cap,depth):
    p=Piece(metric);edges=[v for v in p.knots if v>=p.xh]
    cells=[]
    for l,r in zip(edges,edges[1:]):
        for i in range(2**depth):
            z=l+(r-l)*i/2**depth;w=z+(r-l)/2**depth
            cells.append((z,w,*p.evaluate(z,w)))
    right=cap_angular_mean(*[a(float(v)) for v in cap[:3]])
    ans=dict(right=str(right),cells=len(cells),K_range=[str(min(c[4].lower() for c in cells)),str(max(c[4].upper() for c in cells))],tests=[])
    for B in (a(F(25,9)).upper(),a(F(297,100)).upper()):
        dv= a(F(8,1000))*B
        left=(1-dv).lower().union((1+dv).upper());zero=arb(0);far=max(c[2].upper() for c in cells)*B
        z=[(-far).lower().union(far.upper()) for _ in range(len(cells)+1)];z[0]=left;z[-1]=right
        row=dict(B=str(B),left=str(left),strict=False)
        for it in range(8):
            ok=True
            for rev in (False,True):
                for i in (range(len(cells)-1,-1,-1) if rev else range(len(cells))):
                    l,r,P,Px,K=cells[i];dt=a(r-l);v=(dt*abs(Px)*B).upper()
                    both=intersect(z[i]+(-v).union(v),z[i+1]+(-v).union(v))
                    if both is not None:
                        ell=both/P
                        A=(B+K.upper()/B).upper();D=(B-K.lower()/B).upper()
                        nr=intersect((-B).union(B),(-A).union(A)-ell) if A>=0 and D>=0 else None
                        if nr is not None:nr=intersect(nr,ell+(-D).union(D))
                        if nr is not None and K>0:
                            if ell>0:nr=intersect(nr,(K.lower()/ell.upper()).lower().union(B))
                            if ell<0:nr=intersect(nr,(-B).union((K.lower()/ell.lower()).upper()))
                        if nr is not None:
                            inc=dt*Px*nr;j=i if rev else i+1
                            val=intersect(z[j],z[i+1]-inc if rev else z[i]+inc)
                            if val is not None:z[j]=val;continue
                    row.update(strict=True,index=i,iteration=it,descending=rev,x=[str(l),str(r)],K=str(K),P=str(P),
                        before=str(z[i]),after=str(z[i+1]));ok=False;break
                if not ok:break
            if not ok:break
        ans['tests'].append(row)
    return ans
