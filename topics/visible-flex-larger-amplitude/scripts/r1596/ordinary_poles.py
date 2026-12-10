"""Enclose the complete ordinary-pole physical spheres with one resonance."""
from pathlib import Path
import json,os
from flint import arb,ctx
ctx.prec=112
A=arb
def rat(i,j=1):return A(i)/j
def finite(x):
    if not x.is_finite():raise ValueError("nonfinite scalar")
    return x
def hi(x):return finite(x).upper()
def lo(x):return finite(x).lower()
def hull(x,y):return finite(x.union(y))
def magnitude(x):return hi(abs(x))
def maximum(x,y):return hi(hull(x,y))
def hyp(x,y):return hi((magnitude(x)**2+magnitude(y)**2).sqrt())

def main():
    tag=os.environ["SCIENCE_INPUT"]
    B=rat(1,6) if tag=="analytic" else rat(2,5)
    a=B*B+B/2
    T=24 if tag=="analytic" else 14
    n=2048*T
    h=rat(T,n)
    Lset=([.18,.20,.22,.24,.26,.28,.30,.32,.35,.38]
          if tag=="analytic" else [.28,.32,.36,.40,.44,.48,.52,.56,.60,.64])
    lengths=[rat(round(100*l),100) for l in Lset]
    M=[A(0) for l in lengths];D=[A(0) for l in lengths]
    g,d,z=A(1),A(0),A(0)
    unit=hull(A(0),A(1));tau=h*unit
    for i in range(n):
        y=i*h
        pot=hull(B*B-a/y.cosh()**2,B*B-a/(y+h).cosh()**2)
        K=magnitude(pot)
        G=(magnitude(g)+h*magnitude(d))/(1-K*h*h/2)
        dg=hull(-K*G,K*G)
        gc=g+tau*d+tau*tau*dg/2
        if not gc>0:raise ValueError("inverse radius lost its sign")
        dd=pot*gc;dc=d+tau*dd
        integ=1/gc**2
        zc=z+tau*integ
        for j,L in enumerate(lengths):
            dm=lo(abs(dc))
            if not dm>0:dm=A(0)
            X=hi(gc/(1+(dm/L)**2).sqrt())
            M[j]=maximum(M[j],maximum(X,hi(K*X**3/(L*L))))
            D[j]=maximum(D[j],2*hyp(1/gc,L*zc))
        g,d,z=finite(g+h*d+h*h*dd/2),finite(d+h*dd),finite(z+h*integ)
    lower=rat(97,100)*B
    if not (d/g>lower and B*B-a/A(T).cosh()**2>lower**2):
        raise ValueError("the whole outer-ray logarithmic derivative")
    # Riccati comparison forces g'/g>=lower throughout the remaining ray.
    # Variation of constants also gives the enclosure of the remaining height.
    endI=z+1/(g*(lower*g+d))
    rows=[]
    for j,L in enumerate(lengths):
        X=L/lower
        C=maximum(M[j],maximum(X,B*B*X**3/L**2))
        diam=maximum(D[j],2*hyp(1/g,L*endI))
        prod=hi(C*diam)
        row=dict(B=str(B),L=str(L),D=str(diam),curvature=str(C),CD=str(prod),
                 tenth=bool(prod<10),tail_start=T,panels=n)
        rows.append(row)
        print("SIMPLE_RESONANCE_SPHERE",tag,json.dumps(row),flush=True)
    Path("simple.json").write_text(json.dumps(rows)+"\n")
if __name__=="__main__":main()
