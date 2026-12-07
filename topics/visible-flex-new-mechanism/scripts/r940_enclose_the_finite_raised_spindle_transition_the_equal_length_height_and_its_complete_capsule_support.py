"""Directed finite cap, angular cutoff and height root on the fixed complete two-shoulder carrier."""
from flint import arb,ctx
import sys,json
from pathlib import Path
ctx.prec=112;out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
def q(n,d=1):return arb(n)/int(d)
def interval(a,b):
    aa=a.lower();bb=b.upper()
    return arb((aa+bb)/2,(bb-aa)/2)
def sq(x):
    a=abs(x);lo=a.lower();up=a.upper()
    if lo<0:lo=q(0)
    return interval(lo*lo,up*up)
def vecdot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def sumsq(a):return sum(sq(x) for x in a)
R=q(11);h=q(51,100);a=R*h;p0=q(64,100);p1=q(138,100);r=q(9425,10000);L=q(316,100)
theta=interval(q(108102,100000),q(108132,100000));rc=q(955,1000);H=q(1526,1000)+2*rc*theta.sin()+q(48,100)*theta.cos()+rc
def lam_integral(lat):
    # Taylor enclosure for 0<=lat<.14. The error uses sin²(t)>=t²-t⁴/3 and the exact square-root remainder.
    rad=(h*h/6+h**4/2)*abs(lat).upper()**5/5
    return lat-h*h*lat**3/6+arb(0,rad)
def axis_speed(p,alt,mode):
    theta=2*(p/(2*R)).atan()
    d=1/(1+sq(p/(2*R))); t=(p-p0)/(p1-p0)
    w=(1-t)**3*(1+3*t+6*t*t)
    dw=-30*t*t*(1-t)**2/(p1-p0)
    # The radial difference is evaluated at this interval; its leading terms cancel analytically.
    u=p/(2*R)
    rt=2*R*(-u**3/3+u**5/5-u**7/7)+arb(0,2*R*abs(u).upper()**9/9)
    if mode==0:
        v=theta/h
        diff=rt+a*(-v**3/6+v**5/120)+arb(0,a*abs(v).upper()**7/5040)
        dx=v.cos()*d;dy=-v.sin()*d;hy=alt-2*a*(v/2).sin()**2
    else:
        diff=rt-R*h*h*theta**3/6+arb(0,R*(h*h/6+h**4/2)*abs(theta).upper()**5/5)
        dx=(1-sq(h*theta.sin())).sqrt()*d;dy=-h*theta.sin()*d;hy=alt-2*a*(theta/2).sin()**2
    return (1+w*(dx-1)+dw*diff),w*dy+dw*hy
def ax_integral(alt):
    ans=q(0);nc=8192;dp=(p1-p0)/nc
    for i in range(nc):
        pp=interval(p0+dp*i,p0+dp*(i+1));x,y=axis_speed(pp,alt,0);X,Y=axis_speed(pp,alt,1)
        sp=(sq(x)+sq(y)).sqrt();ss=(sq(X)+sq(Y)).sqrt()
        ans+=dp*((x-X)*(x+X)+(y-Y)*(y+Y))/(sp+ss)
    return ans
d1=ax_integral(q(8,100));d2=ax_integral(q(9,100))
# Direct bound from both true cut shoulders, allowing either signed axis difference.
assert d1>q(5,100000) and d2<-q(5,100000),(d1,d2)
print('directed signed length differences with shoulder reserve',d1,d2,flush=True)
class Jet:
    def __init__(self,v,p=0,u=0,pp=0,pu=0,uu=0):self.c=(v,p,u,pp,pu,uu)
    @property
    def v(self):return self.c[0]
    def __neg__(self):return Jet(*[-x for x in self.c])
    def __add__(self,y):return Jet(*[x+w for x,w in zip(self.c,j(y).c)])
    __radd__=__add__
    def __sub__(self,y):return self+-j(y)
    def __rsub__(self,y):return j(y)+-self
    def __mul__(self,y):
        v,p,u,a,b,c=self.c;w,s,t,A,B,C=j(y).c
        return Jet(v*w,p*w+v*s,u*w+v*t,a*w+2*p*s+v*A,b*w+p*t+u*s+v*B,c*w+2*u*t+v*C)
    __rmul__=__mul__
    def fun(self,v,d,dd):
        _,p,u,a,b,c=self.c
        return Jet(v,p*d,u*d,a*d+p*p*dd,b*d+p*u*dd,c*d+u*u*dd)
    def inv(self):v=self.v;return self.fun(1/v,-1/(v*v),2/(v*v*v))
    def __truediv__(self,y):return self*j(y).inv()
    def __rtruediv__(self,y):return self.inv()*y
    def sin(self):return self.fun(self.v.sin(),self.v.cos(),-self.v.sin())
    def cos(self):return self.fun(self.v.cos(),-self.v.sin(),-self.v.cos())
    def atan(self):
        v=self.v;d=1/(1+sq(v));return self.fun(v.atan(),d,-2*v*d*d)
    def asin(self):
        v=self.v;d=1/(1-sq(v)).sqrt();return self.fun(v.asin(),d,v*d*d*d)
def j(x):return x if isinstance(x,Jet) else Jet(x)
def capjets(p,u,alt):
    pp=Jet(p,1);uu=Jet(u,0,1);x=pp*uu.cos();z=pp*uu.sin()
    z2=pp*pp/(4*R*R);D=1+z2;co=(1-z2)/D
    U=x/(D*R);S=z/(D*R)
    lt=S.asin();phi=(U/co).atan()/h
    zz=lt.fun(R*lam_integral(lt.v),R*(1-sq(h*lt.v.sin())).sqrt(),-R*h*h*lt.v.sin()*lt.v.cos()/(1-sq(h*lt.v.sin())).sqrt())
    XX=lt.cos()*phi.sin()*a;yy=(lt.cos()*phi.cos()-1)*a+alt
    t=(pp-p0)/(p1-p0)
    # Stable value and derivatives of the blending polynomial in the radial variable.
    v=t.v;wf=(1-v)**3*(1+3*v+6*v*v)
    w=t.fun(wf,-30*v*v*(1-v)**2,-60*v*(1-v)*(1-2*v))
    return [x+w*(XX-x),j(H)+w*yy,z+w*(zz-z)]
def verify(p,u,alt):
    W=capjets(p,u,alt)
    X,A,B,A2,AB,B2=zip(*(v.c for v in W));B=[v/p for v in B]
    no=cross(B,A);nn=sumsq(no).sqrt()
    if not nn>0:return False
    no=[v/nn for v in no]
    if not no[1]>0:return False
    inc=[v-r*n for v,n in zip(X,no)]
    if not sumsq(X)<q(4709,1000)**2 or not sumsq(inc)<(q(4709,1000)-r)**2:return False
    if not inc[1]>L or not vecdot(inc,no)-L*no[1]>q(1,1000):return False
    g0=sumsq(A);g1=vecdot(A,B);g2=sumsq(B)
    b0=vecdot(no,A2);b1=vecdot(no,[(v-w)/(p) for v,w in zip(AB,B)]);b2=vecdot(no,[(v+p*w)/(p*p) for v,w in zip(B2,A)])
    for sg in [-1,1]:
        t=sg*r;aa=g0+t*b0;cc=g2+t*b2
        if not aa>0 or not cc>0 or not aa*cc>sq(g1+t*b1):return False
    return True
count=[0,0,0];bad=[]
def cut(i,jj,nh,ip,jp,level):
    pp=interval(p0+(p1-p0)*q(i,2**ip),p0+(p1-p0)*q(i+1,2**ip))
    uu=arb.pi()/2*interval(q(jj,2**jp),q(jj+1,2**jp))
    alt=interval(q(64+nh,800),q(65+nh,800))
    if verify(pp,uu,alt):
        count[0]+=1;count[2]=max(count[2],level);return
    if level>=26:
        if len(bad)<10:bad.append([i,ip,jj,jp,nh])
        return
    count[1]+=1
    if ip<=jp+1:
        cut(i*2,jj,nh,ip+1,jp,level+1);cut(i*2+1,jj,nh,ip+1,jp,level+1)
    else:
        cut(i,jj*2,nh,ip,jp+1,level+1);cut(i,jj*2+1,nh,ip,jp+1,level+1)
for altitude in range(8):
    for i in range(8):
        for k in range(8):
            cut(i,k,altitude,3,3,6)
            if bad:break
        if bad:break
    print('fixed elevation subinterval',altitude,'verified',count,'remaining',bad,flush=True)
    if bad:break
result=dict(height_signs=[str(d1),str(d2)],cap_raise_range=['.08','.09'],reference_height=str(H),radius=str(r),capsule_half_length=str(L),boxes=count,unresolved=bad)
(out/'full-directed-raised-cap.json').write_text(json.dumps(result,indent=2));assert not bad
