#!/usr/bin/env python3
"""Certify the sixteen fixed sextic twists in the even local sectors of R1405.

Run in GitHub Actions with PARI/GP and Cremona elldata. Curves are listed in
their original global equations y²=x³+d. All rank calculations and reduction
witnesses are exact. Central-value intervals use modularity and the original
outward-rounded Machin/exponential routines of the A102 certificate.
"""
from __future__ import annotations
import ast
import hashlib
import math
import pathlib
import subprocess
from fractions import Fraction
from certify_a102_actual_conductor import (
    SCALE, atan_interval, ceil_div, scaled_fraction, exp_minus,
    add_term, enclose_text,
)

PAIRS = [
    (-360,3125), (-56250,20), (-9000,125), (-90,12500),
    (-25000,45), (-250,4500), (-1000,1125), (-10,112500),
]
GP = r"""
run(d) = {
  my(E=ellinit([0,d]), N=ellglobalred(E)[1], sg=ellrootno(E), data=0, pts, lab);
  iferr(data=ellidentify(E),err,data=0);
  if(type(data)=="t_VEC",
    lab=data[1][1]; pts=vector(#data[1][3],i,ellchangepointinv(data[1][3][i],data[2])),
    lab="outside-elldata";pts=[]);
  if(!vecprod(vector(#pts,i,ellisoncurve(E,pts[i]))),error("database model mismatch"));
  my(rk=ellrank(E,1,pts), T=8*(sqrtint(N)+1));
  if(!#pts,pts=rk[4]);
  my(coords=vector(#pts,i,[numerator(pts[i][1]),denominator(pts[i][1]),
                           numerator(pts[i][2]),denominator(pts[i][2])]));
  print("ROW|",d,"|",N,"|",sg,"|",lab,"|",rk[1],"|",rk[2],"|",elltors(E)[1],"|",coords);
  if(sg==1,print("AN|",d,"|",ellan(E,T)));
};
for(i=1,#ds,run(ds[i]));
print("GP-COMPLETE");
"""
def point_add(P, Q, l):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x==u and (y+v)%l==0:
        return None
    slope = (3*x*x*pow(2*y,-1,l) if P==Q else (v-y)*pow(u-x,-1,l))%l
    z=(slope*slope-x-u)%l
    return z,(slope*(x-z)-y)%l

def point_mul(n,P,l):
    Q=None
    while n:
        if n&1:
            Q=point_add(Q,P,l)
        P=point_add(P,P,l)
        n//=2
    return Q

def primes(limit):
    for i in range(5,limit):
        if all(i%j for j in range(2,math.isqrt(i)+1)):
            yield i

def certify_two_points(d,pts,tors):
    # For each projective direction mod q find a good reduction that kills
    # qE(F_l) and does not kill the indicated rational combination.
    for q in (5,7,11):
        if tors%q==0:
            continue
        missing={(1,j) for j in range(q)}|{(0,1)}
        witnesses={}
        for l in primes(4000):
            if d%l==0 or l==q or any((dx*dy)%l==0 for _,dx,_,dy in pts[:2]):
                continue
            N=1+l+sum(0 if r==0 else (1 if pow(r,(l-1)//2,l)==1 else -1)
                      for x in range(l) for r in [(x*x*x+d)%l])
            if N%q:
                continue
            small=[point_mul(N//q,(x*pow(dx,-1,l)%l,y*pow(dy,-1,l)%l),l)
                   for x,dx,y,dy in pts[:2]]
            for a,b in sorted(missing):
                nonzero=point_add(point_mul(a,small[0],l),point_mul(b,small[1],l),l)
                if nonzero is not None:
                    missing.remove((a,b))
                    witnesses[a,b]=[l,N,nonzero]
            if not missing:
                return q,witnesses
    raise AssertionError("independent reduction witnesses not found")

def central_interval(N,an):
    p0,p1=atan_interval(5,80)
    q0,q1=atan_interval(239,24)
    m=math.isqrt(N*SCALE*SCALE)
    clo=scaled_fraction((32*p0-8*q1)*SCALE/(m+1))
    chi=scaled_fraction((32*p1-8*q0)*SCALE/m,True)
    qlo=exp_minus(chi)[0]
    qhi=exp_minus(clo)[1]
    lo=hi=SCALE
    total=(0,0)
    for n,a in enumerate(an,1):
        assert abs(a)<=2*n
        lo=lo*qlo//SCALE
        hi=ceil_div(hi*qhi,SCALE)
        total=add_term(total,2*a,n,(lo,hi))
    tail=ceil_div(4*hi*qhi,SCALE-qhi)
    return total[0]-tail,total[1]+tail

def main():
    ds=[x for pair in PAIRS for x in pair]
    assert len(set(ds))==len(ds)==16
    preamble="ds="+str(ds)+";\n"
    proc=subprocess.run(["gp","-f","-q","-s","256M"],input=preamble+GP,
                        text=True,capture_output=True,check=True)
    if proc.stderr.strip() or "GP-COMPLETE" not in proc.stdout:
        raise RuntimeError(proc.stderr or "incomplete PARI output")
    rows={}
    coeffs={}
    for line in proc.stdout.splitlines():
        if line.startswith("ROW|"):
            _,d,N,sg,lab,low,high,tors,coords=line.split("|")
            rows[int(d)]=(int(N),int(sg),lab,int(low),int(high),int(tors),ast.literal_eval(coords))
        elif line.startswith("AN|"):
            _,d,v=line.split("|")
            coeffs[int(d)]=ast.literal_eval(v)
    assert set(rows)==set(ds)
    for d in ds:
        N,sg,lab,low,high,tors,pts=rows[d]
        assert all(Fraction(y,dy)**2==Fraction(x,dx)**3+d for x,dx,y,dy in pts)
        print(f"d={d} N={N} sign={sg} Cremona={lab} descent=[{low},{high}] tors={tors} points={pts}")
        if lab!="outside-elldata":
            assert low<=len(pts)<=high
            print("  Cremona database rank",len(pts))
        if len(pts)>=2:
            print("  two independent classes (prime and projective witnesses)",certify_two_points(d,pts,tors))
        if sg==-1:
            print("  L(1)=0 by sign")
        else:
            v=central_interval(N,coeffs[d])
            print("  rigorous L(1) interval",enclose_text(v))
            if low>0:
                assert v[0]<=0<=v[1]
                print("  L(1)=0 by positive algebraic rank and the analytic rank-zero theorem")
            elif v[0]>0:
                print("  L(1)>0")
            else:
                print("  interval includes zero; central nonvanishing not certified")
    print("CERTIFIED SIXTEEN ROWS",hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":
    main()
