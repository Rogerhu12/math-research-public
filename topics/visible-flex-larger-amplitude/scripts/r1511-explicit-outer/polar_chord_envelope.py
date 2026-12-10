"""Certified scalar polar-chord envelopes for the fixed thick 2/3 sphere.

Set w=<h_s> and eta=asin(w), for the height in the actual pole-axis
direction of any exact isometric embedding of curvature at most C. The
two diagonal Hessian entries have circle means w' and p w/r. Eigenvalue
sum/difference bounds, Gauss, and Jensen give the four scalar comparisons.
All meridian, initial, step, obstacle, and accumulated height bounds
below use outward real balls. No isometric shoulder is assumed to exist.
"""
import json
from pathlib import Path
from flint import arb,ctx

ctx.prec=144
OUT=Path("polar_chord_native")
OUT.mkdir(exist_ok=True)
ONE=arb(1);ZERO=arb(0);HALF=ONE/2;E=arb(".09")
PARAM=arb("1.7932809356078756 +/- .000000010000001")
RATIO=arb(".2835615931524743 +/- .000000010000001")
R=arb("3.2061");B=arb(".72")*R;G=arb(".6");CUT=arb(".75")
W1=G/arb("2.0134");W2=W1/PARAM
PI2=arb.pi()/2


def lo(x):return x.lower()
def hi(x):return x.upper()
def join(a,b):return a.union(b)
def topmin(*x):return min(hi(a) for a in x)
def safe_sqrt(x):return (x if x>=0 else join(ZERO,hi(x))).sqrt()
def normal(w):return w/(1+w*w).sqrt()


def ease(x,n):
    if n==1:return (x-E/2)/(1-E),1/(1-E)
    t=(x if n==0 else 1-x)/E
    # Quintic smoothstep is increasing on the unit interval. Evaluate
    # endpoint ranges with the selected polynomial on this closed cell.
    def val(u):return E*u**4*(arb("2.5")-3*u+u*u)
    def speed(u):return u**3*(10-15*u+6*u*u)
    left=max(ZERO,lo(t));right=min(ONE,hi(t))
    v=join(val(left),val(right));d=join(speed(left),speed(right))
    return (v if n==0 else 1-E-v)/(1-E),d/(1-E)


def slabs(N):
    rT=R*(1+RATIO)+arb(".25")
    for sec in (1,2,3,4,5):
        knots=[ZERO,E,1-E,ONE] if sec in (1,3,5) else [ZERO,ONE]
        if sec==5:turn=rT
        for iz,(a,b) in enumerate(zip(knots[:-1],knots[1:])):
            count=max(2,int(round(float(b-a)*N)))
            for i in range(count):
                dx=(b-a)/count
                x=join(a+i*dx,a+(i+1)*dx)
                if sec in (1,3):
                    r=(CUT if sec==1 else R-arb(".25"))+x/2
                    h,h1=ease(x,iz)
                    n1=normal(G*r) if sec==1 else normal(W1)
                    n2=normal(W1 if sec==1 else W2)
                    c=(1-h)*n1+h*n2
                    p=safe_sqrt(1-c*c)
                    k=(G/(1+(G*r)**2)**arb("1.5")*(1-h) if sec==1 else ZERO)+2*h1*(n2-n1)
                    speed=HALF/p
                elif sec in (2,4):
                    left,right,w=(arb("1.25"),R-arb(".25"),W1) if sec==2 else (R+arb(".25"),rT,W2)
                    span=right-left;r=left+x*span
                    c=normal(w);p=1/(1+w*w).sqrt();k=ZERO
                    speed=span/p
                else:
                    h,h1=ease(x,iz);theta0=W2.atan()
                    theta=theta0+(PI2-theta0)*h
                    c,p=theta.sin_cos();speed=B;k=(PI2-theta0)*h1/B
                    # Monotone radius, including the end with p=0.
                    dr=B*dx*join(ZERO,hi(p));r=join(turn,turn+dr)
                    turn=turn+B*dx*p
                yield sec,dx*speed,r,join(max(ZERO,lo(p)),max(ZERO,hi(p))),k*c/r


def cap_start(lam,C):
    p=1/(1+(G*CUT)**2).sqrt()
    return (G*CUT*p*(lam+1/lam)/2).asin(), G*CUT**2*(lam+1/lam)/4


def advance(N,C,lam,trace_and_difference):
    eta,height=cap_start(lam,C)
    ends=[];last=1
    for sec,ds,r,p,K in slabs(N):
        if sec!=last:ends.append([last,float(hi(eta)),float(hi(height))]);last=sec
        step=hi(ds);low=lo(ds);g=p/r
        # A barrier with constant slope between -C and C. At first contact
        # its value lies inside this phase interval, even if the actual
        # solution started well below the upper initial bound eta.
        a=lo(eta-C*step);b=hi(eta+C*step)
        slowdown=C
        if trace_and_difference:
            if a>-PI2:
                amin=(g*a.tan()).lower()
                slowdown=topmin(slowdown,C+K/C-amin)
            if b<PI2:
                amax=(g*b.tan()).upper()
                slowdown=topmin(slowdown,C-K/C+amax)
        slowdown=max(-C,slowdown)
        peak=topmin(PI2,eta+max(slowdown,ZERO)*step)
        if lo(g)>0:peak=topmin(peak,(C/lo(g)).atan())
        # height'=sin(eta); nonnegative upper bound, including a free
        # upper cap pose whose mean rise is at most cap_start().
        v=hi(peak.sin()) if peak<lo(PI2) else ONE
        height=hi(height+max(v,ZERO)*step)
        eta=topmin(PI2,eta+slowdown*(step if slowdown>=0 else low))
        if lo(g)>0:eta=topmin(eta,(C/lo(g)).atan())
    ends.append([last,float(hi(eta)),float(hi(height))])
    return height,ends


if __name__=="__main__":
    C=1/arb("1.1386")
    rows=[]
    for N in (100,300,900,2700):
        for sharp in (False,True):
            halves=[advance(N,C,v,sharp) for v in (arb("1.20"),1/arb("1.17"))]
            bound=hi(sum(z[0] for z in halves))
            row=dict(N=N,curvature=str(C),trace_difference=sharp,
                     chord_upper=str(bound),half_terminals=[x[1] for x in halves])
            rows.append(row);print("POLAR-CHORD",json.dumps(row),flush=True)
            (OUT/"bounds.json").write_text(json.dumps(rows,indent=2))
