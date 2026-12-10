"""Directed early test of actual finite cone-entry data on the R1594 sphere.

The scalar cutoff includes the true root box, every remaining latitude up to
the common waist, and the quadrature error for any C2 surface of the stated
reach matching the saved finite position and meridian-tangent samples.
"""
from pathlib import Path
from fractions import Fraction as F
import json,os
import numpy as np
from mpmath import iv
iv.dps=39
OUT=Path("finite_cone_entry_native");OUT.mkdir(exist_ok=True)
def v(x):
    f=F(x)
    return iv.mpf(f.numerator)/f.denominator
def span(a,b):return a+(b-a)*iv.mpf([0,1])
def bounds(x):return [float(x.a),float(x.b)]
def smooth(t):
    e=F(9,100)
    if t<e:
        u=t/e
        return e*u**4*(F(5,2)-3*u+u*u)/(1-e)
    if t>1-e:return 1-smooth(1-t)
    return (t-e/2)/(1-e)
def sinecos(slope):
    p=1/iv.sqrt(1+slope**2)
    return slope*p,p
def average(fn,N):
    return sum((fn(F(i,N),F(i+1,N)) for i in range(N)),v(0))/N
def quantities(N):
    g=v('.6');r0=v('1.25');r1=v('2.9561');dr=r1-r0
    C=10/v('11.386');R=v('3.2061')
    lam=v('1.7932809356078756')+v('0.00000001')*iv.mpf([-1,1])
    tail=v('.2835615931524743')+v('.00000001')*iv.mpf([-1,1])
    z1,p=sinecos(g/v('2.0134'));z2,p2=sinecos(g/v('2.0134')/lam)
    def first(lo,hi):
        t=span(v(lo),v(hi));h=span(v(smooth(lo)),v(smooth(hi)))
        rad=v('.75')+t/2;start,_=sinecos(g*rad)
        nu=(1-h)*start+h*z1
        return nu/iv.sqrt(1-nu**2)
    def second(lo,hi):
        h=span(v(smooth(lo)),v(smooth(hi)));z=(1-h)*z1+h*z2
        return (1-z)/iv.sqrt(1-z**2)
    def turn(lo,hi):
        h=span(v(smooth(lo)),v(smooth(hi)))
        angle=iv.atan2(z2,p2)*(1-h)+iv.pi*h/2
        return 1-iv.sin(angle)
    zin=g*v('.75')**2/2+average(first,N)/2
    zend=zin+dr*z1/p
    residual=average(second,N)/2+R*tail*(1-z2)/p2+v('.72')*R*average(turn,N)
    T=zend+v('2.355')-residual
    return T,dr/p,C*r0/p,zin,z1,r0,p,C
def kernels(N,M,betas):
    r0=v('1.25');r1=v('2.9561')
    # Left/right Riemann bounds in radius for a fixed rho. Convex interpolation
    # in rho has second derivative bounded by 2 for the normalized integral.
    k2=[(r0/(r0+(r1-r0)*i/N))**2 for i in range(N+1)]
    maxima={b:v(0) for b in betas}
    for j in range(M+1):
        rho=v(F(j,M));y=rho**2
        vals=[rho*iv.sqrt(1-k*(1-y)) for k in k2[1:]]
        # At r=r0 the expression equals y exactly, so no square-root noise there.
        left=(y+sum(vals[:-1],v(0)))/N;right=sum(vals,v(0))/N
        for b in betas:
            rem=span(left,right)-v(b)*y
            maxima[b]=max(maxima[b],abs(rem).b)
    return {b:q+v(max(b,abs(1-b)))/4/M**2 for b,q in maxima.items()}
def exact_mean(vectors):
    return [v(sum((F.from_float(float(k)) for k in vectors[:,j]),F(0))/len(vectors)) for j in range(3)]
def norm(m):return iv.sqrt(sum((x**2 for x in m),v(0)))
def main():
    root=Path(os.environ["ORIGINAL_GOURSAT"]);bs=list(map(F,[".95","1","1.05","1.10","1.15","1.20","1.25"]))
    out=[]
    for N,M in [(32,32),(128,96),(384,160)]:
        T,L,c,zin,nu,r,p,C=quantities(N);errors=kernels(N,M,bs)
        record={"radial":N,"rho":M,"requiredAtExit":bounds(T),"rows":[]}
        for b in bs:
            lim=T-L*c*errors[b]
            record["rows"].append(dict(beta=str(b),kernelMax=bounds(errors[b]),threshold=bounds(lim),
                rotationalEntry=bounds(zin+L*v(b)*nu),rotationalMargin=bounds(lim-zin-L*v(b)*nu)))
        print("CONE-CUTOFF",json.dumps(record),flush=True)
        if N==384:
            word=[]
            for tag in ("strong","intermediate","mild"):
                for D in (24,40):
                    actual=[]
                    for side in (0,1):
                        f=next(root.rglob(f"{tag}_{side}_{D}_1.00.npz"))
                        with np.load(f) as a:
                            st=a["rows"];fields=a["fields"]
                            if len(st)<33 or abs(st[32,0]-1.25)>1e-9 or len(fields)<3:
                                actual=[];break
                            X,U=fields[2,:2]
                            actual.append((len(X),exact_mean(X),exact_mean(U)))
                    if len(actual)!=2:
                        word.append(dict(tag=tag,degree=D,entry=False));continue
                    for b in bs:
                        vals=[]
                        for Q,x,u in actual:
                            mom=norm([j+L*v(b)*h for j,h in zip(x,u)])
                            # Nearest-node average Lipschitz for U; second-order
                            # trapezoid bound for X. Positions are pole-centered.
                            angular=iv.sqrt(p**2+(r*C)**2)
                            quad=r*angular*iv.pi**2/(3*Q**2)+L*v(b)*angular*iv.pi/(2*Q)
                            vals.append((mom,quad))
                        observable=sum((m+q for m,q in vals),v(0))/2
                        margin=T-L*c*errors[b]-observable
                        word.append(dict(tag=tag,degree=D,beta=str(b),entry=True,
                                  meanPlusQuadrature=bounds(observable),margin=bounds(margin),
                                  excluded=bool(margin>0)))
            record["finiteWords"]=word
            print("CONE-ENTRY-WORDS",json.dumps(word),flush=True)
        out.append(record)
    (OUT/"entry_results.json").write_text(json.dumps(out,indent=2))
if __name__=="__main__":main()
