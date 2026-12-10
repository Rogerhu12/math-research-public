"""Directed diameter and normal-curvature covers for the explicit solvable sphere."""
from pathlib import Path
import json
from flint import arb,ctx

ctx.prec=96
A=arb
def rat(i,j):return A(i)/j
def sure(x):
    if not x.is_finite():raise ValueError("indeterminate interval")
    return x
def upper(x):return sure(x).upper()
def mag(x):return upper(abs(x))
def hull(x,y):return sure(x.union(y))
def positive_lower(x):
    a=sure(x).lower()
    return a if a>0 else A(0)
def maximum(x,y):return x if x>y else y if y>x else upper(x.union(y))

def main():
    scales=[rat(n,100) for n in (23,25,27,29,31,33,35,38,40)]
    n=12288;dx=rat(12,n)
    zero=A(0);one=A(1)
    cmax=[rat(35,100) for l in scales]
    dmax=[upper(2*(rat(447,1000)**2+16*l*l).sqrt()) for l in scales]
    primary=[zero for l in scales]
    a=one;ap=zero
    for i in range(n):
        left=i*dx;right=left+dx;x=hull(left,right);v=x/4
        ch,sh=v.cosh(),v.sinh()
        pot=hull(1/(4*right.cosh()**2),1/(4*left.cosh()**2))
        acell=hull(a,a+rat(29,100)*dx)
        acc=sure(pot*acell)
        apcell=hull(ap,ap+dx*acc)
        pr=apcell*ch-acell*sh/4
        mer0=acell*ch**3*(pot-rat(1,16))
        r=acell/ch
        W=1/x.cosh().sqrt()
        radial=W/ch
        radialx=radial*(-x.tanh()/2-v.tanh()/4)
        for j,l in enumerate(scales):
            rz=pr/l
            denlo=positive_lower(abs(rz))
            speed=(1+denlo*denlo).sqrt().lower()
            km=mag(mer0)/(l*l*speed**3)
            kt=1/(r.lower()*speed)
            cmax[j]=maximum(cmax[j],maximum(upper(km),upper(kt)))
            z=4*l*v.tanh()
            dmax[j]=maximum(dmax[j],upper(2*(mag(z)**2+mag(r)**2).sqrt()))
            az=radialx*ch**2/l
            f=(-r*az-3*rz*radial)/4
            primary[j]=maximum(primary[j],mag(f))
        a,ap=sure(a+dx*ap+dx*dx*acc/2),sure(ap+dx*acc)
    rows=[]
    for l,c,d,f in zip(scales,cmax,dmax,primary):
        # The derivative bound on the preceding compact piece is independent
        # of this simple exterior certificate. The pole itself has zero II.
        if not (rat(29,100)*(1/A(3).tanh())<rat(292,1000)):
            raise ValueError("exterior derivative budget")
        bd=rat(3825,1000)/4-rat(292,1000)
        tail_m=l*rat(3825,1000)/(16*A(3).tanh()**3*bd**3)
        tail_p=l/(rat(3825,1000)*A(3).tanh()*bd)
        if not (tail_m<rat(35,100) and tail_p<rat(35,100)):
            raise ValueError("exterior curvatures")
        if not (rat(448,100)/A(3).cosh()<rat(447,1000)):
            raise ValueError("exterior radius")
        row=dict(L=str(l),diameter_upper=str(d),curvature_upper=str(c),
                 product_upper=str(upper(c*d)),proved_tenth=bool(c*d<10),
                 primary_compact_height_upper=str(f))
        rows.append(row)
        print("SOLVABLE_SPHERE",json.dumps(row),flush=True)
    Path("sphere.json").write_text(json.dumps(rows)+"\n")
if __name__=="__main__":main()
