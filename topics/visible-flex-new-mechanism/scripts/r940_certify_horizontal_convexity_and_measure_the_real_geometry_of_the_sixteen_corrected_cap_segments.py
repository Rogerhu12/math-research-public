"""Complete horizontal convexity on all seventeen literal fields and every affine interpolant."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import numpy as np
from flint import arb,ctx
import json,sys,hashlib
from r940_prove_the_full_normal_tube_and_material_invertibility_of_a_closed_moving_oval_by_bernstein_boxes import basis,cheb,tobez,quotient,unit

def ball(x):
    q=Q(x)
    return arb(int(q.numerator))/int(q.denominator)

def divide(A,axis):
    if axis:A=A.T
    left=np.empty_like(A);right=np.empty_like(A)
    Qs=A.copy();n=len(A)
    for j in range(n):
        left[j]=Qs[0];right[-j-1]=Qs[-1]
        if j<n-1:Qs=(Qs[:-1]+Qs[1:])/2
    return (left.T,right.T) if axis else (left,right)

def hull(A):
    v=A.flat[0]
    for x in A.flat:v=v.union(x)
    return v

def cover(P,Qexp,lo,hi,depth=0):
    global count,minimum,maxdepth
    count+=1;maxdepth=max(maxdepth,depth)
    exp=(-18*ball(lo).union(ball(hi))).exp()
    lower=hull(P)+exp*hull(Qexp)
    if lower>0:
        minimum=min(minimum,lower.lower())
        return True
    if lower<0 or depth>=24:return False
    axis=depth%2
    pl,pr=divide(P,axis);ql,qr=divide(Qexp,axis)
    mid=(lo+hi)/2
    return cover(pl,ql,lo,hi if axis else mid,depth+1) and cover(pr,qr,lo if axis else mid,hi,depth+1)

def actual_fields(cfg,data,kn):
    assert cfg["power"]==10 and cfg["modes"]==11 and cfg["fade"]==18
    H=Q(str(cfg["height"]));P=Q(str(cfg["pole"]));K=Q(str(cfg["start_K"]))
    M=Q(str(cfg["gap"]))/(Q(4**10,21*comb(20,10))-Q(1,21))
    C=Q(str(cfg["base"]))+M*Q(comb(20,10),4**10)
    freq=np.array([Q(2*j) for j in range(12)],dtype=object)
    rho0=np.array([C]+[M*Q(2*(-1)**j*comb(20,10+j),4**10) for j in range(1,11)]+[Q(0)],dtype=object)
    drho=0*rho0
    drho[[2,4,6]]=np.array([25,-168,143],dtype=object)*Q(str(cfg["motion"]))/336
    endpoint=np.array([0,0,0,10,-15,6],dtype=object)*Q(1)
    pole=np.array([0,1,0,-6,8,-3],dtype=object)*Q(1)
    second=np.array([0,0,0,Q(1,2),-1,Q(1,2)],dtype=object)
    angular=cheb(1)@tobez(11,Q(-1),Q(2)).T
    def directed(A):return np.vectorize(ball,otypes=[object])(A)
    for span,(a,b) in enumerate(zip(kn,kn[1:])):
        N=basis(span,kn);T=tobez(5,1-a,a-b)
        def coefficients(X):return directed(T@(quotient(X) if b==1 else X)@angular)
        polar=coefficients(np.outer(P*pole,unit(12)))
        for it,field in enumerate(data):
            h=np.array([Q(float(v)) for v in field],dtype=object).reshape(-1,12)
            rho=rho0+Q(it,16)*drho
            main=np.outer(endpoint,rho)+(N.T@h)*(1-freq*freq)
            exp=np.outer(-K*H**2*second,rho*(1-freq*freq))
            Q1=coefficients(main)+polar*(arb.pi()/2)
            Q2=coefficients(exp)*(arb.pi()/2)**2
            yield span,it,a,b,Q1,Q2

def main():
    global count,maxdepth,minimum
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    ctx.prec=cfg["precision"];source=cfg["sources"][0];file=Path(source["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==source["sha"]
    a=np.load(file,allow_pickle=False);data=a["restored"]
    kn=[Q(str(v)) for v in cfg["knots"]]
    count=maxdepth=0;minimum=arb(100)
    rows=[];bad=[]
    for j,it,lo,hi,A,B in actual_fields(cfg,data,kn):
        before=count
        result=cover(A,B,lo,hi)
        rows.append([j,it,count-before,result])
        if not result:bad.append([j,it])
    output=dict(precision=ctx.prec,cells=count,depth=maxdepth,minimum=str(minimum),
        bad=bad,spans=len(rows),fields=len(data))
    file=out/"actual-horizontal-convexity.json";file.write_text(json.dumps(dict(output,rows=rows)))
    print("ACTUAL_HORIZONTAL_CONVEXITY",json.dumps(dict(output,sha=hashlib.sha256(file.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
