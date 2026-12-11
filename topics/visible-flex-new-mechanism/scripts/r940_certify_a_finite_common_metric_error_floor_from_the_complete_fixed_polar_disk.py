"""Finite relative-Gram obstruction from the full actual polar tensor and a complete ball comparison."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import json,sys,hashlib
from math import comb
from r940_enclose_the_fixed_polar_metric_curvature_and_compare_it_with_the_required_reach import add,times,scale,spline_last,interval
def polynomials(B,coeff):
    out=[F(0)]*6
    for b,c in zip(B,coeff):out=add(out,scale(b,F(float(c))))
    return out
def integral(p,r):return sum(c*r**(i+1)/(i+1) for i,c in enumerate(p))
def at(p,r):return sum(c*r**i for i,c in enumerate(p))
def abs_poly(p):return [abs(c) for c in p]
def envelope(v):return [sum(abs(c) for c in row) for row in zip(*v)]
def bishop(S,R,eps):
    z=(1+eps)*S*S/(R*R);term=F(1);out=F(0)
    for k in range(1,17):
        term*=z/F((2*k)*(2*k-1));out+=term
    first=term*z/F(34*33);ratio=z/F(36*35)
    assert ratio<1
    return R*R*(out+first/(1-ratio))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(file,allow_pickle=False);seed=v["seed"][0]
    B=spline_last(cfg["knots"]);n=len(B)
    Q=polynomials(B,seed[3:3+n]);D=polynomials(B,seed[3+n:3+2*n])
    L=F(str(cfg["scale"]));D[0]+=L
    BT=spline_last(cfg["radial"]);m=cfg["modes"]
    tensor=v["M"].reshape(3,len(BT),2*m+1)
    P=[[polynomials(BT,tensor[i,:,j]) for j in range(2*m+1)] for i in range(3)]
    A,Bb,C=P;ae,be,ce=[envelope(q) for q in P]
    ze=add(add(ae,ce),add(times(ae,ce),scale(times(be,be),F(1,2))))
    zmean=add(A[0],C[0])
    for j in range(2*m+1):
        w=F(1 if j==0 else 1,1 if j==0 else 2)
        zmean=add(zmean,scale(add(times(A[j],C[j]),scale(times(Bb[j],Bb[j]),F(-1,2))),w))
    factor=add([F(1)],add(scale(zmean,F(1,2)),scale(times(ze,ze),F(-1,6))))
    cu=add(C[0],envelope(C[1:]))
    Srate=times(D,add([F(1)],scale(cu,F(1,2))))
    p=cfg["power"];den=F(1)
    for i in range(1,p+1):den*=F(2*i,2*i+1)
    M=F(str(cfg["gap"]))/(den-F(1,2*p+1))
    c=F(str(cfg["base"]))+M*F(comb(2*p,p),4**p)
    K=F(str(cfg["start_K"]))
    J=[F(0),L,F(0),10*c-c*K*L*L/2-6*L,-15*c+c*K*L*L+8*L,6*c-c*K*L*L/2-3*L]
    plo=F("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
    phi=plo+F(1,10**100)
    major=F(str(cfg["base"]))+M*den
    R=major/5
    fixed=times(times(J,D),factor);part=times(times(Q,D),factor)
    rows=[]
    for rr in cfg["radii"]:
        r=F(str(rr))
        assert r<1-F(str(cfg["knots"][-2])) and r<1-F(str(cfg["radial"][-2]))
        assert at(ze,r)<F(1,10)
        # Positivity of both reference polar factors on the entire disk.
        assert L>sum(abs(D[i])*r**i for i in range(1,len(D)))
        assert L>sum((abs(J[i])+4*abs(Q[i])/plo)*r**(i-1) for i in range(2,len(J)))
        b=integral(fixed,r);q=integral(part,r)
        area=min(b+4*q/pi for pi in [plo,phi])
        S=integral(Srate,r)
        eps=F(1,10**6)
        margin=(1-eps)*area-bishop(S,R,eps)
        lo=F(0);hi=F(1,100)
        if area>bishop(S,R,0):
            for j in range(45):
                z=(lo+hi)/2
                if (1-z)*area>bishop(S,R,z):lo=z
                else:hi=z
        row=dict(raw_radius=float(r),path_upper=interval(S,S)[1],area_over_2pi_lower=interval(area,area)[0],
          tensor_interval_radius=interval(at(ze,r),at(ze,r))[1],
          one_ppm_margin_over_2pi=interval(margin,margin),
          excluded_relative_error=float(lo),error_bracket=interval(lo,hi))
        rows.append(row)
    result=dict(rows=rows,one_ppm_excluded=any(q["one_ppm_margin_over_2pi"][0]>0 for q in rows),
        reference_reach_lower=interval(R,R),method="Exact polynomial integration, Fourier mean, sqrt lower bound, rational cosh tail.")
    file=out/"polar-ball-area.json";file.write_text(json.dumps(result,indent=2))
    print("POLAR_BALL_AREA "+json.dumps(dict(result,sha=hashlib.sha256(file.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
