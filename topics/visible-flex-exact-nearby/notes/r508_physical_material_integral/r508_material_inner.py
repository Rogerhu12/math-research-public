"""Full F and the nonsingular physical endpoint remainder on a real root box."""
import numpy as np
from r508_material_scalar import Ball,AngleField

class J:
    def __init__(self,a,b=0.,c=0.):
        self.a=[x if isinstance(x,Ball) else Ball(x) for x in (a,b,c)]
    @staticmethod
    def get(x):return x if isinstance(x,J) else J(x)
    def __add__(x,y):
        y=J.get(y);return J(*[a+b for a,b in zip(x.a,y.a)])
    __radd__=__add__
    def __neg__(x):return J(*[-a for a in x.a])
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(x,y):
        y=J.get(y);a=x.a;b=y.a
        return J(a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
    __rmul__=__mul__
    def recip(x):
        a=x.a;b=a[0].recip();c=-a[1]*b*b
        return J(b,c,-(a[2]*b+a[1]*c)*b)
    def __truediv__(x,y):return x*J.get(y).recip()
    def sqrt(x):
        a=x.a;b=a[0].sqrt();d=(2*b).recip();c=a[1]*d;return J(b,c,(a[2]-c*c)*d)

def pol(a,x):
    p=J(a[-1])
    for b in reversed(a[:-1]):p=p*x+b
    return p

def innerD2(AF,side,row,cwidth=0.,radialCuts=4,sensitivity=False):
    # Include all true root positions, all 2e-5 of physical radius, and
    # the caller's whole real angular cells in y, with positive Jacobian.
    eps=1-2*side;Z=AF.Z
    get=lambda k:[Ball.endpoints(*a) for a in row[k]]
    root=Ball.endpoints(*row["root"]);K=get("kap")
    w,u,k=[J(*get(a)) for a in ("w","u","k")]
    kap=J(*K[:3]);kp=J(K[1],2*K[2],3*K[3]);zk=kap.sqrt()
    i=np.searchsorted(Z.times,root.c)-1;h=Ball(Z.times[i+1])-Ball(Z.times[i]);field=AF.base(i)
    lower=float("inf");upper=-float("inf")
    for z in range(radialCuts):
        t=J(Ball.endpoints(np.nextafter(2e-5*z/radialCuts,-np.inf),np.nextafter(2e-5*(z+1)/radialCuts,np.inf)),1.)
        tau=t*eps+root;X=tau-Z.times[i];x=X/h
        if x.a[0].c<=x.a[0].r or x.a[0].c+x.a[0].r>=1:raise ArithmeticError("inner cap crosses scalar knot")
        R=(t*kp/kap+1.)*(.5*eps);w2=w*w
        v=[];p=[];q=None
        for j,f in enumerate(field):
            cf=[f.at(n+2) for n in range(6)]
            v0=(pol([a/((n+1)*(n+2)) for n,a in enumerate(cf)],x)*X+f.at(1))*X+f.at(0)
            p0=pol([a/(n+1) for n,a in enumerate(cf)],x)*X+f.at(1)
            if side:
                L=Ball(6.)-Ball(5.05);a,b=(AF.bubbles[j].at(n) for n in range(2))
                v0=v0+((tau-6.)*L/140+(L*L)/280)*a-(L*L)*b/2520
                p0=p0+L*a/140
            v.append(v0);p.append(p0)
            if j==0:q=pol(cf,x)
        V=v[0]+Ball(0.,cwidth);P=p[0];A=v[1];W=V*2-(P*P+A*A)/w2
        S=(q-u*P)/w2-1;C=(v[2]+u*P)/w2-1;M=(p[1]-u*A)/w2
        det=S*C-M*M;F=det-k*W/w2;rt=W.sqrt();Q=(-C)*w/rt
        G=P*det*2/(W*C)-u;H=(P*M+A*C)*(-2)/W
        WV=k*2/(w2*rt)+F*3/(W*rt)
        T=R+t*G
        D=Q*T*T/(zk*8)-t*t*w*w*w*WV/(zk*2)-t*t*t*zk*H*H/(Q*8)
        if sensitivity:
            # Derivative with respect to the scalar DC shift. C, M, S are fixed,
            # W'=2, F'=-2K; the t-dependent optical variable R is unchanged.
            Db=-Q*(T*T+4*t*T*(G+u))/(W*zk*8)
            Db=Db+t*t*w*w*w*(k*8/(w2*W*rt)+F*9/(W*W*rt))/(zk*2)
            Db=Db+t*t*t*zk*H*H*3/(Q*W*8)
            D=Db
        avg=(D/AF.jac).a[2].sum()*2/AF.N
        lo,hi=avg.hull();lower=min(lower,np.nextafter(lo,-np.inf));upper=max(upper,np.nextafter(hi,np.inf))
    return Ball.endpoints(lower,upper)
