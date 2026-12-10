"""One-sided, validated second-order pole-distance coefficient on the exact root.

All geometry and the first mode use the same fixed R1594 root box.
The two-pole coefficient is a single-half integral for the reflected
regular mode two. Parabolic and straight-cone integrals are exact.
"""
import json
from pathlib import Path
from flint import arb,arb_mat,arb_series,ctx
from finite_thick_two_mode_root import (R,L1,G,B,KNOTS,Dual,const,geometry,
                                        coeff,horner,ease,divide,as_series)
ctx.prec=176
OUT=Path("polar_coefficient_native")
OUT.mkdir(exist_ok=True)


def norm(A):
    return max(sum(A[i,j].abs_upper() for j in range(2)).upper() for i in range(2))


def matrices(g,n):
    r,c,p,ds,_=g
    a=-3*ds*p/r;b=-4*ds*c/r;u=-p/c
    vals=[as_series(z.v) for z in (a,b,u*a,u*b)]
    return [arb_mat([[vals[0][i],vals[1][i]],[vals[2][i],vals[3][i]]]) for i in range(n)]


def series(M,order):
    C=[arb_mat([[1,0],[0,1]])]
    for k in range(order):
        x=M[0]*C[k]
        for j in range(1,k+1):x+=M[j]*C[k-j]
        C.append(x/(k+1))
    return C


def uncertain(M,e):
    for i in range(2):
        for j in range(2):M[i,j]+=arb(0,e)
    return M


def append_product(stack,A):
    size=1
    while stack and stack[-1][0]==size:
        A=A*stack.pop()[1];size*=2
    stack.append((size,A))


def prefix(stack,v):
    for _,A in stack:v=A*v
    return v


def advance(sec,v,r0,w1,w2,order,n):
    total=arb(0);stack=[];rleft=r0
    for zone,m in enumerate((max(n//10,2),n,max(n//10,2))):
        dx=(KNOTS[zone+1]-KNOTS[zone])/m
        interval=arb(dx/2,dx/2)
        for i in range(m):
            x0=KNOTS[zone]+i*dx
            h=geometry(sec,x0,zone,rleft,w1,w2)
            g=geometry(sec,x0+interval,zone,rleft,w1,w2)
            if sec==5:
                bound=coeff(g[4],0).map(lambda z:arb(0,dx*z.abs_upper()))
                g=geometry(sec,x0+interval,zone,rleft+bound,w1,w2)
                vals=[coeff(h[4],j)*(1/arb(j+1)) for j in range(order-1)]
                rleft=rleft+dx*horner(vals,dx)+coeff(g[4],order-1)*(dx**order/order)
            mp=matrices(h,order);ms=matrices(g,order)
            terms=series(mp,order-1)
            error=dx**order*norm(series(ms,order)[-1])*(dx*norm(ms[0])).exp()
            y=uncertain(horner(terms,interval),error)*prefix(stack,v)
            a=y[0,0];f=y[1,0]
            rr,c,p,ds,_=g
            r,c0,p0,rate=[as_series(z.v)[0] for z in (rr,c,p,ds)]
            if sec==5:
                k=(arb.pi()/2-w2.v.atan())*ease(arb_series([x0+interval,1]),zone)[1]/B
            else:k=2*as_series(c.v)[1]
            ad=-(3*p0*a+4*c0*f)/r;fd=-p0*ad/c0
            As=(5*ad**2/4+fd**2)/2
            Bs=(9*a**2/4+4*f**2)/(2*r**2)
            total+=dx*rate*(k*r*Bs/c0**2-As/c0)
            append_product(stack,uncertain(horner(terms,dx),error))
    return prefix(stack,v),total


def cone(v,w,ri,ro):
    a=v[0,0];f=v[1,0]
    slope=(3*a/w+4*f)/ri;end=f+slope*(ro-ri)
    last=w*(ro*slope-4*end)/3
    integral=-(5*w*w/4+1)*slope**2*(ro-ri)/(2*w)
    return arb_mat([[last],[end]]),integral


def check(order,n):
    ctx.cap=order+3
    lam=arb("1.7932809356078756 +/- .000000010000001")
    t=arb(".2835615931524743 +/- .000000010000001")
    cut=arb(".75");ri=R+arb(".25");rt=(1+t)*R+arb(".25")
    w1=const(G/L1);w2=const(w1.v/lam)
    total=-arb(".3")*cut**4
    v=arb_mat([[-2*G*cut**3/3],[cut**2]])
    bands=[str(total)]
    for sec in (1,2,3,4,5):
        if sec in (1,3,5):
            v,add=advance(sec,v,const(rt if sec==5 else 0),w1,w2,order,n)
        elif sec==2:v,add=cone(v,w1.v,arb("1.25"),R-arb(".25"))
        else:v,add=cone(v,w2.v,ri,rt)
        total+=add;bands.append(str(add))
    d2=total*(G*arb("1.2").log()/2)**2
    return dict(order=order,n=n,bands=bands,raw=str(total),coefficient=str(d2),
                upper=str(d2.upper()),lower=str(d2.lower()),negative=bool(d2<0))


if __name__=="__main__":
    rows=[]
    for order,n in ((9,100),(12,360)):
        z=check(order,n);rows.append(z);print("SECOND-ENCLOSURE",json.dumps(z),flush=True)
        (OUT/"coefficient.json").write_text(json.dumps(rows,indent=2))
