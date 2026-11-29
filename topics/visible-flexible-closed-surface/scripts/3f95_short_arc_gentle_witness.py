"""Directed full mixed-Gram witness for the public gentle07 physical donor.

The incoming radial knot is the last literal knot. The chosen material point
lies on the S9 transition, so use the certified true R351 Gamma tangent with its
own amplitude and width. This directional cross term is an operator lower bound.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import numpy as np
from mpmath import iv

iv.dps=65
COARSE="054da88080ab7476dd41c66f79a1daef557549729fbed2e828a295a6dc4e5d93"
FINE="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
U=Q(".9273772892009916")


def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as fp:
        for z in iter(lambda:fp.read(2**20),b""):h.update(z)
    return h.hexdigest()


def ident(q):
    return iv.mpf(q.numerator)/q.denominator


def numbers(z):
    return [float(np.nextafter(float(z.a),-np.inf)),float(np.nextafter(float(z.b),np.inf))]


def run(path):
    r=json.loads(path.read_text());payload=path.parent/r["payload_file"]
    sha=digest(payload)
    if (r["case"]!="gentle07" or sha!=r["payload_sha256"] or sha not in (COARSE,FINE)
        or r["exact_ramp_fpp"]!="49/100" or r["physical_end"]!=1.046 or r["s"][-1]!=r["physical_end"]):
        raise ValueError("Use the actual public coarse or fine gentle07 physical field")
    a=np.memmap(payload,mode="r",dtype="<f8",shape=tuple(r["shape"]))[-1]
    u=ident(U)
    # R351's originally proved 10^-8 width interval already works at the
    # physical witness. The later signed-seam checker supplies this tighter one.
    w=iv.mpf([".05523651221783",".05523651221786"])
    u0=iv.mpf(".89");k0=iv.mpf(".63");end=iv.pi/3
    amp=(end-k0*end)/(end-u0-w/2)
    t=(u-u0)/w
    if float(t.a)<=0 or float(t.b)>=1:raise ArithmeticError("Witness left the true ramp")
    integral=w*t**6*(21+t*(-60+t*(iv.mpf("67.5")+t*(-35+7*t))))
    alpha=k0*u+amp*integral
    T=[-iv.sin(alpha-u),iv.cos(alpha-u),iv.mpf(0)]
    V=[iv.mpf(0),iv.mpf(0),iv.mpf(1)]
    for i in range(a.shape[-1]):
        n=3*i;c=iv.cos(n*u);sn=iv.sin(n*u)
        R,Y,Z=[ident(Q.from_float(float(a[0,j,i]))) for j in range(3)]
        T[0]-=n*R*sn+Y*sn
        T[1]+=n*Y*c+R*c
        T[2]-=n*Z*sn
        for j,trig in enumerate((c,sn,c)):
            V[j]+=ident(Q.from_float(float(a[1,j,i])))*trig
    mixed=sum(x*y for x,y in zip(T,V))
    f0=iv.mpf(1)+iv.mpf(".0001")*iv.mpf(".4")**4
    p0=4*iv.mpf(".0001")*iv.mpf(".4")**3
    c0=12*iv.mpf(".0001")*iv.mpf(".4")**2
    h=iv.mpf(".018");k=iv.mpf(".49");j=(k-c0)/h
    f1=f0+p0*h+c0*h*h/2+j*h**3/6;p1=p0+c0*h+j*h*h/2
    mu=iv.sqrt(k/f1);delta=mu*(ident(Q.from_float(float(r["s"][-1])))-iv.mpf(".418"))
    co=(iv.exp(delta)+iv.exp(-delta))/2;si=(iv.exp(delta)-iv.exp(-delta))/2
    f=f1*co+p1*si/mu
    norm=numbers(mixed/f)
    lower=max(norm[0],-norm[1],0.)
    if sha==COARSE and lower<=2.40e-7:
        raise ArithmeticError(("Witness did not separate the coarse field from the complete fine enclosure",norm))
    return dict(field=sha,manifest=digest(path),source=digest(Path(__file__)),case=r["case"],
        radial_knot=len(r["s"])-1,material_angle=str(U),angular_tangent_rule="R351 true S9 with moment width",
        mixed_Gram=numbers(mixed),f=numbers(f),normalized_mixed=norm,operator_lower=lower)


if __name__=="__main__":
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument("manifest",nargs="+",type=Path)
    for path in q.parse_args().manifest:print(json.dumps(run(path)),flush=True)
