"""Outward complete-angle first/second jets of Gamma-P for a finite phase curve.

Every stored phase and Fourier coefficient is interpreted as an exact
binary64 rational. pi, sin, cos, the material interval and endpoint
normalizations are interval evaluated. The full curve is completed by
its exact two reflections, never by a sampled closure condition.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import math
import sys
import time
import mpmath as mp
import numpy as np

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(SCRIPTS/"resume_closed"),str(SCRIPTS)]
from interval_prefix_metric import rational_float
mp.mp.dps=90;mp.iv.dps=80
iv=mp.iv

def low(x):return mp.make_mpf(x._mpi_[0])
def high(x):return mp.make_mpf(x._mpi_[1])
def mag(x):return max(abs(low(x)),abs(high(x)))
def v(x):
    if isinstance(x,(float,np.floating)):x=Q.from_float(float(x))
    if isinstance(x,Q):return iv.mpf(x.numerator)/x.denominator
    return iv.mpf(x)
def outward(x,sign=1):return math.nextafter(float(x),math.inf if sign>0 else -math.inf)
def horner(c,t):
    out=v(0)
    for x in reversed(c):out=out*t+x
    return out
def deriv(c,d=1):
    return [c[j]*math.prod(range(j-d+1,j+1)) for j in range(d,len(c))]
def bernstein_range(c):
    n=len(c)-1
    a=[sum((c[j]*v(Q(math.comb(i,j),math.comb(n,j))) for j in range(i+1)),v(0)) for i in range(n+1)]
    return iv.mpf([min(low(x) for x in a),max(high(x) for x in a)])
def unite(xs):return iv.mpf([min(low(x) for x in xs),max(high(x) for x in xs)])
def norm2(xs):return high(iv.sqrt(sum((x**2 for x in xs),v(0))))


class Phase:
    def __init__(self,data):
        self.N=int(data["phase_count"]);self.L=iv.pi/2
        self.arc=bool(data["phase_exact_arc"]);self.k=v(float(data["phase_curvature"]))
        self.S=v(float(data["phase_halfwidth"]));self.T=self.L-self.S if self.arc else self.L
        self.h=self.T/self.N
        jets=np.asarray(data["phase_jets"],float)
        assert jets.shape==(3,self.N+1) and np.isfinite(jets).all()
        rows=[[v(x) for x in row] for row in jets]
        rows[0][0]=v(0);rows[2][0]=v(0)
        rows[0][-1]=self.L-self.k*self.S if self.arc else self.L
        rows[2][-1]=v(0)
        if self.arc:rows[1][-1]=self.k
        self.polys=[];self.bounds=[mp.mpf(0)]*4;self.kmin=mp.inf
        G=v(0)
        for i in range(self.N):
            y,d,q=[row[i] for row in rows];Y,D,Z=[row[i+1] for row in rows];h=self.h
            e0=Y-y-h*d-h*h*q/2;e1=h*(D-d)-h*h*q;e2=h*h*(Z-q)
            c=[y,h*d,h*h*q/2,10*e0-4*e1+e2/2,-15*e0+7*e1-e2,6*e0-3*e1+e2/2]
            self.polys.append(c)
            for j in range(1,5):
                bound=bernstein_range([x/h**j for x in deriv(c,j)])
                self.bounds[j-1]=max(self.bounds[j-1],mag(bound))
                if j==1:self.kmin=min(self.kmin,low(bound))
            f=lambda x:iv.sin(x)-iv.cos(x)
            G+=h*(f(y)+4*f(horner(c,v(Q(1,2))))+f(Y))/6
        if self.arc:
            self.kmin=min(self.kmin,low(self.k));self.bounds[0]=max(self.bounds[0],mag(self.k))
            G+=(iv.sin(self.k*self.S)+iv.cos(self.k*self.S)-1)/self.k
        K,K1,K2,K3=map(v,self.bounds)
        fourth=2*(K3+4*K*K2+3*K1**2+6*K**2*K1+K**4)
        error=high(self.T*self.h**4*fourth/2880)
        self.gap=G+iv.mpf([-error,error])
        assert self.kmin>0
        self.starts=[self.T*i/self.N for i in range(self.N+1)]

    def point(self,u):
        candidates=[]
        if self.arc and high(u)>=low(self.T):
            candidates.append([self.L+self.k*(u-self.L),self.k,v(0)])
        j=int(math.floor(float((low(u)+high(u))/(low(self.T)+high(self.T))*self.N)))
        for i in range(max(0,j-1),min(self.N-1,j+1)+1):
            if high(u)<low(self.starts[i]) or low(u)>high(self.starts[i+1]):continue
            t=(u-self.starts[i])/self.h;c=self.polys[i]
            candidates.append([horner(deriv(c,d) if d else c,t)/self.h**d for d in range(3)])
        if not candidates:raise ValueError("No validated phase piece contains this exact angle")
        return [unite([row[d] for row in candidates]) for d in range(3)]


def trig_tables(N):
    # Quarter-cell midpoints are (2i+1)*pi/(4N). All Fourier arguments
    # are integral multiples of this angle, reduced modulo 8N.
    C=np.empty(8*N);S=np.empty(8*N);Cr=np.empty(8*N);Sr=np.empty(8*N)
    for j in range(8*N):
        angle=iv.pi*j/(4*N)
        for value,mid,radius in ((iv.cos(angle),C,Cr),(iv.sin(angle),S,Sr)):
            lo=math.nextafter(float(low(value)),-math.inf)
            hi=math.nextafter(float(high(value)),math.inf)
            m=(lo+hi)/2
            mid[j]=m;radius[j]=math.nextafter(max(abs(m-lo),abs(hi-m)),math.inf)
    return C,S,Cr,Sr


def rigorous_dot(weights,trig,trig_radius):
    weights=list(weights);n=len(weights);wm=np.empty(n);wr=np.empty(n)
    for j,x in enumerate(weights):
        lo,hi=rational_float(x);m=(lo+hi)/2
        wm[j]=m;wr[j]=math.nextafter(max(abs(m-lo),abs(hi-m)),math.inf)
    center=wm@trig
    absolute=abs(wm)@abs(trig)
    radius=wr@abs(trig)+abs(wm)@trig_radius+wr@trig_radius
    gamma=16*n*2.**-53
    radius=np.nextafter((radius+gamma*absolute)/(1-gamma)+n*np.nextafter(0.,1.),np.inf)
    return np.nextafter(center-radius,-np.inf),np.nextafter(center+radius,np.inf)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--quarter-boxes",type=int,default=4096)
    args=p.parse_args();start=time.monotonic()
    with np.load(args.data,allow_pickle=False) as z:data={k:z[k] for k in z.files}
    phase=Phase(data);N=args.quarter_boxes;e=v(float(data["chart_E0"]));em=mag(e)
    assert em<1
    odd=np.asarray(data["odd"],int);P=np.asarray(data["core_projection"],float)
    assert np.array_equal(odd,np.arange(1,odd[-1]+1,2))
    count=len(odd);px=list(map(lambda x:Q.from_float(float(x)),P[:count]))
    py=list(map(lambda x:Q.from_float(float(x)),P[count:2*count]))
    C,S,Cr,Sr=trig_tables(N);ix=(odd[:,None]*(2*np.arange(N)[None,:]+1))%(8*N)
    ct,st,cr,sr=C[ix],S[ix],Cr[ix],Sr[ix]
    pd=[]
    for d in (1,2,3):
        cc,ss=((ct,st),(-st,ct),(-ct,-st),(st,-ct))[d%4]
        cer,ser=((cr,sr),(sr,cr),(cr,sr),(sr,cr))[d%4]
        pd.append([rigorous_dot([a*int(k)**d for a,k in zip(px,odd)],cc,cer),
                   rigorous_dot([a*int(k)**d for a,k in zip(py,odd)],ss,ser)])
    K,K1,K2=map(v,phase.bounds[:3])
    u1,u2,u3,u4=map(v,[1+em,2*em,4*em,8*em])
    gamma4=(K2+K**3+3*K*K1)*u1**4+6*(K1+K**2)*u1**2*u2+3*K*u2**2+4*K*u1*u3+u4
    p4=sum((v(abs(a)+abs(b))*int(k)**4 for a,b,k in zip(px,py,odd)),v(0))
    fourth=high(gamma4+p4);width=phase.L/(2*N)
    first=mp.mpf(0);second=mp.mpf(0);third_points=mp.mpf(0);first_points=mp.mpf(0)
    for i in range(N):
        psi=iv.pi*(2*i+1)/(4*N)
        si,co=iv.sin(2*psi),iv.cos(2*psi)
        u=psi-e*si/2;up=1-e*co;upp=2*e*si;uppp=4*e*co
        phi,k,ku=phase.point(u)
        sn,cs=iv.sin(phi),iv.cos(phi);t=[-sn,cs];z=[cs,sn]
        jets=[[x*up for x in t],
              [-k*x*up**2+y*upp for x,y in zip(z,t)],
              [-x*(ku*up**3+3*k*up*upp)+y*(uppp-k*k*up**3) for x,y in zip(z,t)]]
        residual=[]
        for d in range(3):
            residual.append(norm2([jets[d][j]-iv.mpf([pd[d][j][0][i],pd[d][j][1][i]]) for j in range(2)]))
        first_points=max(first_points,residual[0]);third_points=max(third_points,residual[2])
        a=high(v(residual[0])+width*v(residual[1])+width**2*v(residual[2])/2+width**3*v(fourth)/6)
        b=high(v(residual[1])+width*v(residual[2])+width**2*v(fourth)/2)
        first=max(first,a);second=max(second,b)
    # Both the closed centered curve and the odd finite polynomial obey
    # R(psi+pi)=-R(psi). Integrating R' on that half-circle proves this.
    position=high(iv.pi*v(first)/2)
    out=dict(scope=__doc__,data_sha256=hashlib.sha256(args.data.read_bytes()).hexdigest(),quarter_boxes=N,phase_segments=phase.N,
             exact_circular_arc=phase.arc,curvature_interval=[outward(phase.kmin,-1),outward(phase.bounds[0])],
             curvature_first_upper=outward(phase.bounds[1]),curvature_second_upper=outward(phase.bounds[2]),
             support_gap_interval=[outward(low(phase.gap),-1),outward(high(phase.gap))],
             material_curvature=float(data["phase_curvature"]),material_halfwidth=float(data["phase_halfwidth"]),
             position_from_exact_central_symmetry_upper=outward(position),
             first_angular_derivative_upper=outward(first),second_angular_derivative_upper=outward(second),
             first_at_validated_centers_upper=outward(first_points),third_at_validated_centers_upper=outward(third_points),
             full_piecewise_fourth_derivative_upper=outward(fourth),
             proof="Closed quarter reflections; exact finite shared physical phase jets; outward trig/linear forms; full Taylor boxes with a proven piecewise fourth derivative bound; no sampled extrapolation.",
             seconds=time.monotonic()-start)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n");print(json.dumps(out),flush=True)
if __name__=="__main__":main()
