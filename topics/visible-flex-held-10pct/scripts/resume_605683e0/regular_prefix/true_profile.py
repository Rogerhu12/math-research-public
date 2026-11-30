"""Outward transfer from the frozen analytic two-turn metric to its auxiliary quintic.

The physical profile is defined only by the frozen peak, two curvature caps,
cut R/W and binary64 rounding parameter .1. Integration is mathematical.
A fixed polynomial material coordinate makes the stored terminal rs,rss
the exact seam atlas. No field-dependent radius is declared the target g.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json
import math
import sys
import time

import mpmath as mp
import numpy as np

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(SCRIPTS))
sys.path.insert(0,str(SCRIPTS/"resume_closed"))
from geometry_f9f458c8_q20_metric_algebra import affine

mp.mp.dps=90
mp.iv.dps=80
iv=mp.iv


def low(x): return mp.make_mpf(x._mpi_[0])
def high(x): return mp.make_mpf(x._mpi_[1])
def bound(x): return max(abs(low(x)),abs(high(x)))


def v(x):
    if isinstance(x,Q): return iv.mpf(x.numerator)/x.denominator
    if isinstance(x,(float,np.floating)): return v(Q.from_float(float(x)))
    return iv.mpf(x)


def union(values):
    return iv.mpf([min(low(x) for x in values),max(high(x) for x in values)])


def uf(x): return math.nextafter(float(x),math.inf)
def lf(x): return math.nextafter(float(x),-math.inf)


def integral_coefficients(angle,p,q):
    coefficients=[v(0) for _ in range(82)]
    sine,cosine=iv.sin(angle),iv.cos(angle)
    for n in range(41):
        trig=sine if n%2==0 else cosine
        factor=trig*((-1)**(n//2))/math.factorial(n)
        for j in range(n+1):
            coefficients[n+j+1]+=factor*math.comb(n,j)*p**(n-j)*(q/2)**j/(n+j+1)
    return coefficients


def primitive(piece,u):
    result=v(0)
    for coefficient in reversed(piece["integral"]):
        result=result*u+coefficient
    umax=bound(u)
    phase=v(bound(piece["p"]))*v(umax)+v(bound(piece["q"]))*v(umax)**2/2
    error=high(v(umax)*phase**41/math.factorial(41))
    return result+iv.mpf([-error,error])


class TrueTurns:
    def __init__(self,meta,data):
        self.R=v(meta["physical_cut"]["radius"])
        self.W=v(meta["physical_cut"]["backgroundSlope"])
        peak=v(meta["frozen_peak"])
        caps=[v(x) for x in meta["turn_caps"]]
        assert low(peak)>0 and high(peak)<1.12 and low(self.W)>0
        eta=v(.1)
        final=-iv.atan2(v(1),self.W)
        s=v(0);radius=v(1);pieces=[]
        for first,last,cap in ((v(0),peak,caps[0]),(peak,final,caps[1])):
            sign=1 if low(last-first)>0 else -1
            duration=sign*(last-first)/(cap*(1-eta))
            angle=first
            for length,p,q in ((eta*duration,v(0),sign*cap/(eta*duration)),
                               ((1-2*eta)*duration,sign*cap,v(0)),
                               (eta*duration,sign*cap,-sign*cap/(eta*duration))):
                row=dict(start=s,end=s+length,radius=radius,angle=angle,p=p,q=q,cap=cap)
                row["integral"]=integral_coefficients(angle,p,q)
                radius=radius+primitive(row,length)
                angle=angle+p*length+q*length**2/2
                s=s+length
                pieces.append(row)
        rate=-1/iv.sqrt(1+self.W**2)
        length=(self.R-radius)/rate
        assert low(length)>0
        cone=dict(start=s,end=s+length,radius=radius,angle=final,p=v(0),q=v(0),cap=v(0),rate=rate)
        cone["integral"]=integral_coefficients(final,v(0),v(0))
        pieces.append(cone)
        self.pieces=pieces;self.end=s+length
        self.L=v(float(data["knots"][-1]))
        self.scale=self.end/self.L
        self.saved_rs=v(float(data["radius_jets"][1,0,-1]))
        assert float(data["radius_jets"][2,0,-1])==0.
        self.delta=self.saved_rs/rate-self.scale
        self.hp=union([self.scale+self.delta*v(Q(-64,125)),self.scale+self.delta])
        assert low(self.hp)>.999999999 and high(self.hp)<1.000000001
        d=bound(self.delta);L=low(self.L)
        self.hbounds=[None,v(bound(self.hp)),168*v(d)/v(L),372*v(d)/v(L)**2,528*v(d)/v(L)**3,360*v(d)/v(L)**4,v(0)]

    def coordinate(self,s):
        t=s/self.L
        B=-4*t**3+7*t**4-3*t**5
        B1=-12*t**2+28*t**3-15*t**4
        B2=-24*t+84*t**2-60*t**3
        return self.scale*s+self.L*self.delta*B,self.scale+self.delta*B1,self.delta*B2/self.L

    def jets(self,s):
        at,hp,hpp=self.coordinate(s)
        rows=[]
        for piece in self.pieces:
            if high(at)<low(piece["start"]) or low(at)>high(piece["end"]): continue
            # At an interval-rounded breakpoint both analytic continuations
            # are included, never selected by an unvalidated midpoint.
            u=at-piece["start"]
            angle=piece["angle"]+piece["p"]*u+piece["q"]*u*u/2
            a=piece["radius"]+primitive(piece,u)
            ap=iv.sin(angle)
            app=iv.cos(angle)*(piece["p"]+piece["q"]*u)
            rows.append((a,ap*hp,app*hp*hp+ap*hpp))
        if not rows:
            # The exact endpoints are specified independently of accumulated
            # integral roundoff. Endpoint derivatives follow the same atlas.
            if low(s)==0 and high(s)==0:
                return v(1),v(0),v(0)
            if low(s)==low(self.L) and high(s)==high(self.L):
                return self.R,self.saved_rs,v(0)
            raise ValueError("Reference coordinate is outside the complete profile")
        return tuple(union([row[j] for row in rows]) for j in range(3))

    def piece_for(self,left,right):
        a=self.coordinate(v(left))[0]
        b=self.coordinate(v(right))[0]
        for row in self.pieces:
            if low(a)>=high(row["start"]) and high(b)<=low(row["end"]):
                return row
        return None

    def sixth_bound(self,row):
        p=v(bound(row["cap"]));q=v(bound(row["q"]))
        outer=[None,v(1),p,p*p+q,p**3+3*p*q,
               p**4+6*p*p*q+3*q*q,p**5+10*p**3*q+15*p*q*q]
        B={(0,0):v(1)}
        for n in range(1,7):
            for k in range(1,n+1):
                B[n,k]=sum(math.comb(n-1,j-1)*self.hbounds[j]*B.get((n-j,k-1),0)
                           for j in range(1,n-k+2))
        return high(sum((outer[k]*B.get((6,k),v(0)) for k in range(1,7)),v(0)))

    def report(self):
        return dict(physical_end_interval=[lf(low(self.end)),uf(high(self.end))],
                    stored_domain_end=float(self.L.a),
                    coordinate_scale_interval=[lf(low(self.scale)),uf(high(self.scale))],
                    coordinate_end_derivative_correction=[lf(low(self.delta)),uf(high(self.delta))],
                    coordinate_derivative_interval=[lf(low(self.hp)),uf(high(self.hp))],
                    exact_terminal_atlas_rs=float(self.saved_rs.a),exact_terminal_atlas_rss=0,
                    minimum_physical_radius=float(self.R.a),
                    fixed_coordinate="h(s)=lambda*s+L*(rs/vcut-lambda)*(-4t^3+7t^4-3t^5), t=s/L",
                    parameters_from_frozen_meridian_only=True)


def auxiliary_coefficients(knots,jets):
    left,right=map(lambda x:Q.from_float(float(x)),knots)
    h=right-left
    y,d,q=(Q.from_float(float(x)) for x in jets[:,0])
    Y,D,Q2=(Q.from_float(float(x)) for x in jets[:,1])
    e0=Y-y-h*d-h*h*q/2;e1=D-d-h*q;e2=Q2-q
    return [y,h*d,h*h*q/2,10*e0-4*h*e1+h*h*e2/2,
            -15*e0+7*h*e1-h*h*e2,6*e0-3*h*e1+h*h*e2/2]


def bernstein(coefficients):
    n=len(coefficients)-1
    return [sum((v(coefficients[j])*v(Q(math.comb(k,j),math.comb(n,j)))
                 for j in range(k+1)),v(0)) for k in range(n+1)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("data","provenance","auxiliary","out"):
        p.add_argument("--"+key,type=Path,required=True)
    args=p.parse_args();started=time.monotonic()
    with np.load(args.data,allow_pickle=False) as z: data={k:z[k] for k in z.files}
    meta=json.loads(args.provenance.read_text())
    aux=json.loads(args.auxiliary.read_text())
    profile=TrueTurns(meta,data)
    maximum=mp.mpf(0);worst=None;leaves=0;tiny=0
    knots=data["knots"]
    for i in range(len(knots)-1):
        left,right=(Q.from_float(float(x)) for x in knots[i:i+2]);h=right-left
        original=auxiliary_coefficients(knots[i:i+2],data["radius_jets"][:,0,i:i+2])
        pending=[(left,right,0)]
        while pending:
            a,b,depth=pending.pop();width=b-a
            polynomial=affine(original,(a-left)/h,width/h)
            controls=bernstein(polynomial)
            row=profile.piece_for(a,b)
            if row is None and width>Q(1,10**13):
                mid=(a+b)/2;pending.extend([(a,mid,depth+1),(mid,b,depth+1)])
                continue
            if row is None:
                # A tiny interval containing a physical C2 breakpoint: use
                # the proven |a_s|<=max|h'| and complete polynomial range.
                mid=(a+b)/2;value=profile.jets(v(mid))[0]
                padding=high(v(bound(profile.hp))*v(width)/2)
                physical=value+iv.mpf([-padding,padding])
                error=bound(physical-union(controls));tiny+=1
            else:
                y0,d0,q0=profile.jets(v(a));y1,d1,q1=profile.jets(v(b));ww=v(width)
                target=[y0,y0+ww*d0/5,y0+2*ww*d0/5+ww*ww*q0/20,
                        y1-2*ww*d1/5+ww*ww*q1/20,y1-ww*d1/5,y1]
                error=max(bound(x-y) for x,y in zip(target,controls))
                error=high(v(error)+v(profile.sixth_bound(row))*v(width)**6/46080)
            leaves+=1
            if error>maximum:
                maximum=error;worst=dict(span=i,s=[float(a),float(b)],depth=depth,upper=uf(error))
        if i%100==0:
            print(json.dumps(dict(event="true_turns_transfer",done=i+1,total=len(knots)-1,
                                  error=uf(maximum),leaves=leaves,tiny_break_boxes=tiny,
                                  seconds=time.monotonic()-started)),flush=True)
    eps=iv.mpf([0,maximum]);R=profile.R
    transfer=max(high(1/profile.hp**2),high((1+eps/R)**2))
    difference=max(bound(1/profile.hp**2-1),bound((1+iv.mpf([-maximum,maximum])/R)**2-1))
    aux_exact=Q(int(aux["exact_upper"][0]),int(aux["exact_upper"][1]))
    full=high(v(aux_exact)*v(transfer)+v(difference))
    out=dict(physical_metric_transfer_paid=True,
             full_physical_metric_upper=uf(full),
             physical_radius_vs_auxiliary_upper=uf(maximum),
             auxiliary_metric_upper=aux["auxiliary_full_metric_upper"],
             metric_transfer_norm_upper=uf(transfer),diagonal_metric_difference_upper=uf(difference),
             profile=profile.report(),worst=worst,leaves=leaves,tiny_break_boxes=tiny,
             method="80-digit outward analytic integration; exact auxiliary Hermite controls; C6 Hermite remainder on each true turn piece; Lipschitz boxes across C2 breakpoints.",
             fixed_target_independent_of_auxiliary_mesh=True,
             passes_1e_6=full<mp.mpf("1e-6"),seconds=time.monotonic()-started)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    main()
