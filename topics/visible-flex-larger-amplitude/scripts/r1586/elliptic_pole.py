"""Exact rational outer elliptic-cap second field and resonant integrand."""
import sympy as s
import hashlib
from pathlib import Path
w,R,H,A,D=s.symbols("w R H A D",positive=True)
c=s.cancel
rad=2*R*s.sqrt(w)/(1+w)
dv=lambda f:c(-((1+w)**2)/(2*H)*s.diff(f,w))
rp=c(dv(rad))
a=c(A*rad*w);ap=dv(a)
f=c(A*R**2*w*(3-w)/(2*H*(1+w)));fp=dv(f)
q=c(9*a*a/16+f*f)
q0=-q
p4=c(-3*ap**2/16-fp**2/4);p0=c(-5*ap**2/16-fp**2/4)
e=c(H/R**2*(dv(q)-2*rp*q/rad-4*(3*a*ap/4+f*fp)))
g=c(16*H**2*(1-((1-w)/(1+w))**2)*p4/R**2-4*e)
def primitive(z):
    return c(s.integrate(s.apart(z,w),w,risch=True))
prim=primitive(w*g)
T=s.factor((prim-s.limit(prim,w,0))/(2*w**2))
y0=primitive(-(e+T)/(2*w**3))
y=c(w**2*(D+y0))
b=c(rad*y)
bp=dv(b)
bq=c((q/rad-b)/4);bqp=dv(bq)
b0=c(-q/rad);b0p=dv(b0)
bZ=c((-rad*bp-15*rp*b+R**2/H*e)/16)
bZp=c(p4-rp*bp);bZ0p=c(p0-rp*b0p)
# Exact trig coefficients of the cubic pairing with the mode two.
p3=c(-ap*b0p-ap*bp/2+ap*bqp/4-fp*bZ0p-fp*bZp/2)
# sin2*sin4 product contributes +cos2/2, cos2*cos4 +cos2/2.
# The signs below include Q3=-<Vq,Wq>.
q3=c(-3*a*(4*b+bq)/4-4*f*bZ)
# sin4*cos2 gives +sin2/2, sin2*cos4 gives -sin2/2.
b3=c(ap*(4*b+bq)/2+ap*(b0-(b+4*bq)/2)/2+2*fp*bZ
     +3*a*(b0p-bp/2)/2+2*f*(bZ0p-bZp/2))
E3=c(dv(q3)-2*rp*q3/rad-2*b3)
integrand=c((dv(a/rad)*E3+4*a*p3/rad)*2*H/(1+w)**2)
formulas=dict(e=s.factor(e),T=T,y_base=s.factor(y0),integrand=s.factor(integrand))
out=[]
for key,value in formulas.items():
    x=str(value)
    out.append(key+" = "+x)
    print("ELLIPSOID_EXACT",key,len(x),x[:9000],flush=True)
assert s.simplify(-2*w*s.diff(T,w)-4*T+g)==0
assert s.simplify(-2*w*s.diff(y,w)+4*y-e-T)==0
Path("exact.txt").write_text("\n".join(out)+"\n")
