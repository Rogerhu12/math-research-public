"""Integer upper bounds for both complete upper disks, any clamped isometric realizations."""
from math import isqrt
import json
import sys
from pathlib import Path

D=10**15
def val(a,b=1): return a*D//b
def divup(a,b): return (a+b-1)//b
def mul(a,b): return divup(a*b,D)
def down(a,b): return a*b//D
def rat(a,b): return divup(a*D,b)
def sqrtup(a):
    y=isqrt(a*D)
    return y+(y*y<a*D)
def sqrtdown(a): return isqrt(a*D)

one=D
R=val(106,100);radius=val(29,100)
rleft=val(55,1000);sl=val(539,1000);m=val(34,10)
q=val(24254,100000);top=val(94,100)
tail=val(242,100000)
eps=val(1,10**6);scale=D+val(1,2*10**6)
h=val(1,4000);dr=val(1,200)
n=sl//h;assert n*h==sl

def peak_sq(a,b):
    nupper=min(top,val(1,10**8)+mul(m,max(0,b-rleft)),q+mul(m,max(0,sl-a)))
    nn=mul(nupper,nupper)
    return rat(nn,D-nn)

w2=[peak_sq(j*h,(j+1)*h) for j in range(n)]
mer=[0]
for f in w2:
    mer.append(mer[-1]+mul(h,sqrtup(D+f)-D))

def length(r):
    used=min(n,divup(r,h))
    return r+mer[used]+(tail if r>sl else 0)

def radial_lens(r,delta):
    exc=tail
    for j in range(r//h,n):
        s=(j+1)*h
        t=sqrtup(D-down(r*D//s,r*D//s))
        f=w2[j]
        exc+=mul(h,rat(mul(f,t),D+sqrtdown(D+down(f,down(t,t)))))
    dy=sqrtup(mul(R,R)-down(r,r))
    # Subtract the same exact dy squared symbolically prior to rounding.
    er=eps
    k2=mul(exc,2*dy+exc)+mul(er,mul(dy+exc,dy+exc))
    k2+=mul(delta,2*mul(scale,dy+exc)+delta)
    return sqrtup(k2)

def certify(delta):
    L=length(R)
    p=sqrtup(mul(mul(scale,L)+delta,mul(scale,L)+delta)-down(R,R))
    records=[]
    for i in range(R//dr):
        lo=i*dr;hi=(i+1)*dr
        s=mul(scale,length(hi));k=radial_lens(lo,delta)
        bound=min(2*s+p,2*k+p,s+k)
        records.append((bound,lo,hi,s,k))
    maximum=max(records)
    return dict(maximum=maximum[0]/D,shell_bound=(p+2*delta)/D,
                full=max(maximum[0],p+2*delta)/D,active_cell=[x/D for x in maximum[1:3]],
                active_meridian=maximum[3]/D,active_tangent_lens=maximum[4]/D,
                normalized_bound_over_D=(max(maximum[0],p+2*delta)/D)/(2.7-2*delta/D),
                numerator_integer=max(maximum[0],p+2*delta),denominator=D,
                min_actual_diameter=2.7-2*delta/D,radial_excess_upper=(L-R)/D,
                radial_blocks=len(records),radial_integral_cells=n)
def main():
    results={str(d):certify(val(d,10000)) for d in (0,5,10,20,35)}
    print('TWIN TANGENT RIM LENSES',json.dumps(results),flush=True)
    assert results['0']['numerator_integer']*100 < 81*D
    if len(sys.argv)>1:
        out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
        (out/'all-fixed-exterior-metric-material-upper-bounds.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
