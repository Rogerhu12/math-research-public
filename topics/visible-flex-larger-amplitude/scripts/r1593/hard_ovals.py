"""Absolute enclosures of one compact physical full-cap metric and its hard clocks.
All polynomial, meridian, and planar-oval integrals are independent of a
Cartesian closure or a full nonlinear Gauss solve.
"""
import json, math
from pathlib import Path
from flint import arb,ctx,fmpq as Q,fmpq_poly as P
ctx.prec=120
Z=arb
def I(x):return Z(x)
def finite(a):
    if not a.is_finite():raise ValueError("finite interval required")
    return a
def hull(a,b):return finite(a.union(b))
def hi(a):return finite(a).upper()
def lo(a):return finite(a).lower()
def big(a,b):return hi(hull(a,b))
def small(a,b):return lo(hull(a,b))
def rootupper(x):return hi(hi(x).sqrt())
def value(a):return str(finite(a))
def bernstein(poly):
    d=poly.degree()
    return [I(sum(Q(math.comb(j,i),math.comb(d,i))*poly[i] for i in range(j+1)))
            for j in range(d+1)]
def split(x):
    a,b=[x[0]],[x[-1]]
    while len(x)>1:
        x=[(u+v)/2 for u,v in zip(x,x[1:])]
        a.append(x[0]);b.append(x[-1])
    return a,list(reversed(b))
def tree(parts,depth):
    if depth==0:
        out=[]
        for row in parts:
            a=row[0]
            for v in row[1:]:a=hull(a,v)
            out.append(a)
        yield out
    else:
        cut=[split(row) for row in parts]
        yield from tree([l for l,r in cut],depth-1)
        yield from tree([r for l,r in cut],depth-1)


def meridian():
    t=P([0,1]);y=t*t
    e,f=Q(117,100),Q(9,20)
    d=y/2+(e*y*y+f*y**3)*(1-y)**2
    p=-t+(1-y)*d.derivative()
    u,rem=divmod(1-p*p,1-y)
    if rem:raise ArithmeticError("exact spherical derivative quotient")
    depth=12;N=2**depth;h=I(1)/N
    z=I(0);C=I(0);D=I(0);umin=I(100);pmax=I(0)
    for j,(db,pb,dp,ub) in enumerate(tree(list(map(bernstein,(d,p,p.derivative(),u))),depth)):
        if not ub>0:raise ValueError(("regular positive vertical meridian",j,ub))
        umin=small(umin,ub);pmax=big(pmax,abs(pb))
        ed=db.exp()
        dz=ed*ub.sqrt()
        zbox=hull(z,z+h*dz)
        # r^2 is evaluated as the signed polynomial 1-t^2 times exp(2d).
        r2=(1-hull(j*h,(j+1)*h)**2)*ed**2
        D=big(D,2*rootupper(hi(r2)+hi(abs(zbox))**2))
        C=big(C,big(ub.sqrt()/ed,abs(dp)/(ub.sqrt()*ed)))
        z=finite(z+h*dz)
    pi=Z.pi();w=pi/(2*N)
    length=I(0)
    for j in range(N):
        theta=hull(j*w,(j+1)*w)
        y=theta.sin()**2
        db=y/2+(I(e)*y**2+I(f)*y**3)*(1-y)**2
        length=finite(length+w*db.exp())
    return length,D,C,z,umin,pmax


def oval(C,b,M):
    C,b=I(C),I(b);pi=Z.pi()
    eta=(1-b)/(C-b);modes=[]
    for j in range(1,M+1):
        aj=(C-b)*(1-I(j)/(M+1))*(pi*j*eta).sin()/(pi*j*j)
        modes.append(aj)
    # The angle is increasing with derivative in [b,C]. Evaluate just the
    # midpoint at full precision and augment by the Lipschitz half-cell.
    N=8192;dq=pi/(2*N)
    delta=I(0)
    for i in range(N):
        q=(i+I(1)/2)*dq
        theta=q+sum(a*(2*j*q).sin() for j,a in enumerate(modes,1))
        e=hi(C*dq/2)
        theta+=hull(-e,e)
        delta=finite(delta+dq*(theta.sin()-theta.cos()))
    return delta


def main():
    length,D,C,z,umin,pmax=meridian()
    rows=[]
    for cap,b,M in ((Q(23,10),Q(1,100),48),(Q(7,3),Q(1,100),64),
                    (Q(47,20),Q(1,50),64)):
        gap=oval(cap,b,M)
        rows.append(dict(C=str(cap),lower=str(b),degree=2*M,
              waist_difference=value(gap),intrinsic_macro=bool(gap>2*length/5),
              intrinsic_ratio_lower=value(lo(gap/(2*length))),
              waist_times_intrinsic_diameter=value(hi(I(cap)*2*length)),
              waist_compatible=bool(I(cap)*2*length<10)))
    out=dict(length=value(length),axis_D_upper=value(D),axis_C_upper=value(C),
             axis_CD_upper=value(hi(C*D)),axis_pole_height=value(z),
             positive_vertical_square=value(umin),abs_p_upper=value(pmax),
             polar_cells=4096,angular_cells=8192,rows=rows)
    print("WHOLE_ACTUAL_HARDWARE",json.dumps(out),flush=True)
    Path("hard.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
