"""Full relative Gram maximum and a registration-independent C0 correction for R1273."""
import json
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from flint import arb, ctx


def ar(x):
    x=F(x)
    return arb(x.numerator)/arb(x.denominator)


def span(a,b):
    mid=(a+b)/2
    return arb(mid,max(abs(a-mid),abs(b-mid)).upper())


def abs_bound(a):
    return max(abs(a.lower()),abs(a.upper())).upper()


def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]


def norm(x):
    return sum(t*t for t in x).sqrt()


def positive_square(x):
    return abs(x)**2


def positive_sqrt(x):
    # Arb squares can contain a tiny negative lower endpoint after rounding
    # or a dependency in an interval sum; take the interval image on x>=0.
    lo=max(arb(0),x.lower()).sqrt().lower()
    hi=max(arb(0),x.upper()).sqrt().upper()
    return span(lo,hi)


class Helix:
    def __init__(self, n):
        self.n=n; self.step=arb.pi()/n
        self.rho=ar(".345");self.b=ar(".25")
        base=[arb(0)]
        for j in range(n):
            rate=self.frame_values(j,j+1)[2]
            assert rate<0
            base.append(base[-1]+self.step*rate)
        self.sigma=base
        self.omega=base[-1]/arb.pi()

    @lru_cache(maxsize=250000)
    def frame_values(self,i,j):
        q=self.step*span(arb(i),arb(j))
        c=(2*q).cos(); s=(2*q).sin()
        b=self.b
        W=positive_sqrt((1+b*c)**2+4*b*b)
        cr=-4*b*s*(1-b*c)
        ct=-(8*b*b+2*b*c+2*b*b*c*c)
        cz=1+8*b*b+6*b*c-3*b*b*c*c
        c2=positive_square(cr)+positive_square(ct)+positive_square(cz)
        if not c2>0:
            raise ArithmeticError("cell must be subdivided before evaluating torsion")
        kap=positive_sqrt(c2)/W**3
        det=-6*b*(8*b+(1-16*b*b)*c-6*b*c*c+b*b*c**3)
        return W,kap,W*det/c2

    def primitive_point(self,i):
        laps,ix=divmod(i,self.n)
        return self.sigma[ix]+laps*self.sigma[-1]

    def primitive(self,i,j):
        # Sigma is strictly decreasing over all real q by the exact signed torsion proof.
        return span(self.primitive_point(j).lower(),self.primitive_point(i).upper())

    def P(self,i,j):
        return self.primitive(i,j)-self.omega*self.step*span(arb(i),arb(j))

    def spectrum(self,q0,q1,d0,d1):
        W0,k0,_=self.frame_values(q0,q1)
        W1,k1,_=self.frame_values(q0+d0,q1+d1)
        phase=self.P(q0,q1)+self.P(d0,d1)-self.P(q0+d0,q1+d1)
        lam=1+ar(".02")*span(arb(d0),arb(d1))/self.n
        a0=self.rho*k0; a1=self.rho*k1
        den=1-a0*a0
        if not den>0: raise ArithmeticError("invalid curvature-cell upper bound")
        c,s=phase.cos(),phase.sin()
        discr=positive_square(a1*c-lam*a0)+den*positive_square(a1*s)
        tangent=(lam-a0*a1*c+positive_sqrt(discr))/den
        return (W1*tangent/W0)**2-1

    def position(self,i,w,lam):
        q=self.step*i; b=self.b
        c=(2*q).cos();s=(2*q).sin()
        vel=[-2*b*s,1+b*c,2*b*c]
        acc=[-1-5*b*c,-4*b*s,-4*b*s]
        cros=cross(vel,acc); bend=norm(cros);speed=norm(vel)
        T=[a/speed for a in vel]; B=[a/bend for a in cros];N=cross(B,T)
        old=[1+b*c,arb(0),b*s]
        y=[lam*t+self.rho*(a*w.cos()+b1*w.sin()) for t,a,b1 in zip(old,N,B)]
        return [y[0]*q.cos()-y[1]*q.sin(),y[0]*q.sin()+y[1]*q.cos(),y[2]]


def maximize(shape,cfg):
    n=shape.n; width=n//cfg["initial_q_cells"]
    cells=[(q,d,width) for q in range(0,n,width) for d in range(0,n//2,width)]
    lower=arb(0);witness=None;counts=[]
    for level in range(cfg["levels"]):
        keep=[];upper=arb(0)
        for q,d,w in cells:
            val=shape.spectrum(q,q+w,d,d+w)
            if val.upper()<lower:continue
            qi,di=q+w//2,d+w//2
            point=shape.spectrum(qi,qi,di,di).lower()
            if point>lower:lower,witness=point,[qi,di,n]
            keep.append((q,d,w,val.upper()))
            upper=max(upper,val.upper())
        keep=[row for row in keep if row[3]>=lower]
        counts.append(dict(level=level,visited=len(cells),active=len(keep),lower=str(lower),upper=str(upper)))
        if not keep:raise ArithmeticError("no maximizer boxes")
        if keep[0][2]<=2 or level+1==cfg["levels"]:break
        cells=[(q+a*w//2,d+b*w//2,w//2) for q,d,w,_ in keep for a in (0,1) for b in (0,1)]
    return dict(lower=str(lower),upper=str(upper),witness_grid_q_delta_pi=witness,levels=counts)


def spatial_chords(shape):
    n=shape.n;j0=n//2
    center0=shape.primitive_point(j0)
    center1=shape.primitive_point(n)
    upper=arb(0);best=arb(0);row=None;rows=[]
    for j in range(1,n//2+1):
        i=j0+j-1
        w=arb.pi()-shape.primitive(i,i+1)+center0
        W,k,_=shape.frame_values(i,i+1)
        upper+=(shape.step*W*(1-shape.rho*k*w.cos())).upper()
        if j%max(1,n//512):continue
        x=[]
        for t in (n-j,n+j):
            w1=arb.pi()-shape.primitive_point(t)+center1
            x.append(shape.position(t,w1,ar("1.01")))
        chord=norm([a-b for a,b in zip(x[0],x[1])]).lower()
        allowable=ar("1.000001").sqrt()*2*upper
        eta=((chord-allowable)/2).lower()
        data=dict(halfwidth_over_pi=str(F(j,n)),source_length_upper=str(2*upper),target_chord_lower=str(chord),position_correction_lower=str(eta))
        rows.append(data)
        if eta>best:best=eta;row=data
    return row,rows


def main():
    ctx.prec=128
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);start=time.perf_counter_ns()
    report={}
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    shape=Helix(cfg["pi_panels"])
    report["omega"]=str(shape.omega);report["source"]=cfg["target_source"];save()
    peak=maximize(shape,cfg);report["relative_max"]=peak;save()
    print("HELIX_TRUE_METRIC_MAX",json.dumps(peak),flush=True)
    best,rows=spatial_chords(shape)
    (out/"spatial-chord-witnesses.json").write_text(json.dumps(rows,indent=2)+"\n")
    report["physical_correction"]=best
    rho=ar(".345");r=ar(".319")
    tail=rho*((ar("3.5")-arb.pi()**2/3)*((rho/r)**2-1)).sqrt()
    report["above_first_angular_harmonic_upper_for_exact_isometry"]=str(tail)
    report["earlier_workflow_evaluations_repeated"]=0;save()
    print("HELIX_SPATIAL_CORRECTION",json.dumps(best),flush=True)
    print("HELIX_EXACT_FIBER_TAIL",str(tail),flush=True)


if __name__=="__main__":
    main()
