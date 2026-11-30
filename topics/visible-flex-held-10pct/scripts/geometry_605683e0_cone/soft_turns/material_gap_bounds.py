"""Outward interval evaluation of a protected twofold core having physical support gap 4/25."""
from fractions import Fraction as Q
import mpmath as mp
iv=mp.iv
iv.dps=45
def val(x):
    r=Q(x)
    return iv.mpf(r.numerator)/r.denominator

k=val("0.55");S=val(".7");width=val(".25");eta=val(".06")
L=iv.pi/2;U=L-S
kc=(2*L-k*(2*S+width))/(2*L-2*S-width)
assert kc>val("1.497") and kc<val("1.498")
assert U/2<U-width
assert kc-val("1.05")>val(".447") and kc+val("1.05")<val("2.55")
mass=2*U**2*((val(".44")**2-val(".06")**2)/2-val(".03")*(val(".44")-val(".06")))
assert mass>val(".126")

def ant(t):return t**4*(val("2.5")-3*t+t*t)

def before(a,b):
    if a<b:return True
    if a>=b:return False
    raise ArithmeticError("An interval crosses a piece boundary")

def sleeve(u):
    s=u/U
    if before(val(1),s):return val(0)
    if before(val(".5"),s):s=1-s
    if before(s,eta):return U*eta*ant(s/eta)
    if before(s,val(".5")-eta):return U*(s-eta/2)
    z=(s-val(".5")+eta)/(2*eta)
    return U*(val(".5")-val("1.5")*eta+2*eta*(z-2*ant(z)))

def base_angle(u):
    if before(u,U-width):return kc*u
    if before(U,u):return L-k*(L-u)
    t=(u-U+width)/width
    prim=t**6*(21+t*(-60+t*(val("67.5")+t*(-35+7*t))))
    return kc*u-(kc-k)*width*prim

def gap(c,n=4096):
    h=L/n;acc=val(0)
    for j in range(n):
        u=(2*j+1)*h/2
        phi=base_angle(u)+c*sleeve(u)
        acc+=iv.sin(phi)-iv.cos(phi)
    # |(sin(phi)-cos(phi))'| <= sqrt(2)*2.55 < 4.
    return acc*h+iv.mpf([-1,1])*(L**2/n)

flo=gap(val("-1.05"));fhi=gap(val("-1.02"))
assert flo<val(".16") and fhi>val(".16")
print("G(-1.05)",flo,"G(-1.02)",fhi,"k_c",kc,flush=True)
