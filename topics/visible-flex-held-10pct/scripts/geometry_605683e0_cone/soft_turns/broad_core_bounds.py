"""Rigorous material bounds for the analytic raw a1=.08 broad protected core, prior to the spatial BVP."""
from fractions import Fraction
import mpmath as mp

iv=mp.iv;iv.dps=35
def rat(x):
    q=Fraction(x)
    return iv.mpf(q.numerator)/q.denominator
def before(x,y):
    if x<y:return True
    if x>=y:return False
    raise ArithmeticError("Inconclusive piece comparison")
zero=rat(0);one=rat(1);L=iv.pi/2;S=rat(".83");k=rat(".72");b=rat(".65");U=L-S;eta=rat(".16")
N=8192
def bounded(q):
    if q<=zero:return zero
    if q>=one:return one
    return iv.mpf([max(zero,q.a),min(one,q.b)])
def increasing_step(t):
    def at(x):return x**5*(126+x*(-420+x*(540+x*(-315+70*x))))
    q=bounded(t)
    return bounded(iv.mpf([at(q.a).a,at(q.b).b]))
def sleeve(u):
    s=u/U
    if before(one,s):return zero
    if before(rat(".5"),s):s=1-s
    def B(t):return t**4*(rat("2.5")-3*t+t*t)
    if before(s,eta):return U*eta*B(s/eta)
    if before(s,rat(".5")-eta):return U*(s-eta/2)
    z=(s-rat(".5")+eta)/(2*eta)
    return U*(rat(".5")-rat("1.5")*eta+2*eta*(z-2*B(z)))
def raw_kappa(u):
    # For u=phi-.12 sin(2phi), every true solution remains in each displayed interval.
    phi=u+iv.mpf([-1,1])*rat(".12")
    for _ in range(11):phi=u+rat(".12")*iv.sin(2*phi)
    return 1/(1-rat(".24")*iv.cos(2*phi))

def run():
    h=L/N;rows=[];bint=zero;area=zero
    for j in range(N):
        x=iv.mpf([(j*h).a,((j+1)*h).b])
        v=sleeve((j+rat(".5"))*h)+iv.mpf([-1,1])*h/2
        v=iv.mpf([max(zero,v.a),max(zero,v.b)])
        area+=v*h
        chi=increasing_step((x-U+b)/b);kap=raw_kappa(x)
        rows.append((kap,chi,v));bint+=chi*(kap-k)*h
    beta=bint/(U-b/2)
    assert beta>rat(".530") and beta<rat(".542")
    assert area>rat(".0951")
    lo,hi=rat("-.015"),rat(".035")
    raw_min=1/(1+rat(".24"));raw_max=1/(1-rat(".24"))
    kl=min(k,raw_min+beta)-hi;ku=max(k,raw_max+beta)+hi
    assert kl>rat(".684") and ku<rat("1.894")
    phi=zero;gaps=[zero,zero]
    for kap,chi,v in rows:
        kb=chi*k+(1-chi)*(kap+beta)
        phis=phi+iv.mpf([0,h.b])*kb
        for i,c in enumerate((lo,hi)):
            angle=phis+c*v
            gaps[i]+=(iv.sin(angle)-iv.cos(angle))*h
        phi+=h*kb
    assert gaps[0]<rat(".34") and gaps[1]>rat(".34")
    assert phi.a<L.b and phi.b>L.a
    xs=iv.sin(k*S)/k;ys=(1-iv.cos(k*S))/k;d=rat(".34")-xs+ys
    y=ys+(iv.sqrt(2*U**2-d**2)-d)/2
    motion=2*(1/k-y)*iv.sin(k*rat(".935")/2)-rat(".000002")
    chord=2*iv.sin(k*rat(".715")/2)/k
    assert motion>rat(".352527") and chord>rat(".707130") and 10*motion>rat("3.5252")
    print("raw support .08; beta",beta,"curvature lower",kl,"upper",ku,"mass",area)
    print("G(-.015)",gaps[0],"G(.035)",gaps[1],"axis Y <=",y,"motion >=",motion,"open chord",chord)

if __name__=="__main__":run()
