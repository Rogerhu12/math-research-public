"""Frozen physical plateau metric; exact coordinate calibration away from the core."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import math

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(SCRIPTS/"resume_605683e0/regular_prefix"),
              str(SCRIPTS/"geometry_605683e0_cone/soft_turns"),
              str(SCRIPTS/"resume_605683e0/q20"),str(SCRIPTS)]
import true_profile as reference
from true_profile import v,iv,low,high,bound,union,primitive,integral_coefficients
from regular_cap_factory import FIXED_R052_W030 as DISK

H0=[0,0,0,0,35,-84,70,-20]
H1=[0,0,0,0,-15,39,-34,10]
def polynomial(c,t,d=0):
    out=v(0)
    for j in range(len(c)-1,d-1,-1):
        out=out*t+v(c[j]*math.prod(range(j-d+1,j+1)))
    return out

class Plateau(reference.TrueTurns):
    def __init__(self,meta,data):
        meta=meta.get("source_metadata",meta)
        if meta["config_sha256"]!=DISK.sha256:raise ValueError("Different fixed physical disk")
        self.R=v(DISK.radius);self.W=v(DISK.slope);K=v(.55);eta=v(Q(1,10))
        peak=v(meta["peak"]);mid=v(meta["intermediate_cone_angle"])
        up,down=[v(x) for x in meta["turn_caps"]]
        tau=iv.atan2(iv.sin(peak),iv.sqrt(K*K-iv.sin(peak)**2))
        final=-iv.atan2(v(1),self.W);ve=-1/iv.sqrt(1+self.W**2);vm=iv.sin(mid)
        final_length=v(meta["final_cone_length"])
        assert low(peak)>0 and high(mid)<0 and low(mid)>high(final)
        pieces=[];s=v(0);radius=v(1)
        def turn(first,last,cap,weight):
            nonlocal s,radius
            sign=1 if low(last-first)>0 else -1
            duration=sign*(last-first)/(cap*(1-eta));angle=first
            for length,p,q in ((eta*duration,v(0),sign*cap/(eta*duration)),
                               ((1-2*eta)*duration,sign*cap,v(0)),
                               (eta*duration,sign*cap,-sign*cap/(eta*duration))):
                row=dict(start=s,end=s+length,radius=radius,angle=angle,p=p,q=q,cap=cap,weight=weight)
                row["integral"]=[weight*x for x in integral_coefficients(angle,p,q)]
                radius=radius+primitive(row,length);angle=angle+p*length+q*length*length/2;s+=length
                pieces.append(row)
        turn(v(0),tau,up,K);turn(peak,mid,down,v(1))
        insert=len(pieces);middle_start=s;middle_radius=radius
        turn(mid,final,down,v(1))
        wait=(self.R-ve*final_length-radius)/vm
        assert low(wait)>0
        for row in pieces[insert:]:
            row["start"]+=wait;row["end"]+=wait;row["radius"]+=wait*vm
        middle=dict(start=middle_start,end=middle_start+wait,radius=middle_radius,
                    angle=mid,p=v(0),q=v(0),cap=v(0),weight=v(1))
        middle["integral"]=integral_coefficients(mid,v(0),v(0))
        pieces.insert(insert,middle)
        s+=wait;radius+=wait*vm
        cone=dict(start=s,end=s+final_length,radius=radius,angle=final,p=v(0),q=v(0),cap=v(0),weight=v(1))
        cone["integral"]=integral_coefficients(final,v(0),v(0));pieces.append(cone)
        self.pieces=pieces;self.end=s+final_length;self.L=v(float(data["knots"][-1]))
        self.saved_rs=v(float(data["radius_jets"][1,0,-1]))
        if float(data["radius_jets"][2,0,-1])!=0.:raise ValueError("A different terminal second jet was supplied")
        self.shift=self.end-self.L;self.delta=self.saved_rs/ve-1
        self.width=self.L/8;self.chart_left_q=7*Q.from_float(float(data["knots"][-1]))/8
        self.chart_left=v(self.chart_left_q)
        def derivative_bound(d):
            a=sum(abs(H0[j])*math.prod(range(j-d+1,j+1)) for j in range(d,len(H0)))
            b=sum(abs(H1[j])*math.prod(range(j-d+1,j+1)) for j in range(d,len(H1)))
            return high(v(bound(self.shift))*a/self.width**d+v(bound(self.delta))*b/self.width**(d-1))
        eps=derivative_bound(1);self.hp=v(1)+iv.mpf([-eps,eps])
        assert low(self.hp)>0
        self.hbounds=[None,v(bound(self.hp))]+[v(derivative_bound(d)) for d in range(2,7)]
        self.canonical=dict(radius=float(DISK.radius),slope=float(DISK.slope),peak=meta["peak"],
                            intermediate_angle=meta["intermediate_cone_angle"],turn_caps=meta["turn_caps"],
                            positive_speed_scale=.55,transition_fraction="1/10",final_cone_length=meta["final_cone_length"],
                            physical_config_sha256=DISK.sha256,intermediate_duration_interval=[float(low(wait)),float(high(wait))])

    def coordinate(self,s):
        if high(s)<=low(self.chart_left):return s,v(1),v(0)
        t=(s-self.chart_left)/self.width
        rows=[s+self.shift*polynomial(H0,t)+self.width*self.delta*polynomial(H1,t),
              1+self.shift*polynomial(H0,t,1)/self.width+self.delta*polynomial(H1,t,1),
              self.shift*polynomial(H0,t,2)/self.width**2+self.delta*polynomial(H1,t,2)/self.width]
        if low(s)<high(self.chart_left):
            return tuple(union([a,b]) for a,b in zip((s,v(1),v(0)),rows))
        return tuple(rows)

    def jets(self,s):
        at,hp,hpp=self.coordinate(s);rows=[]
        for piece in self.pieces:
            if high(at)<low(piece["start"]) or low(at)>high(piece["end"]):continue
            u=at-piece["start"];angle=piece["angle"]+piece["p"]*u+piece["q"]*u*u/2
            a=piece["radius"]+primitive(piece,u)
            ap=piece["weight"]*iv.sin(angle)
            app=piece["weight"]*iv.cos(angle)*(piece["p"]+piece["q"]*u)
            rows.append((a,ap*hp,app*hp**2+ap*hpp))
        if not rows:
            if low(s)==0 and high(s)==0:return v(1),v(0),v(0)
            if low(s)==low(self.L) and high(s)==high(self.L):return self.R,self.saved_rs,v(0)
            raise ValueError("Outside the frozen complete physical profile")
        return tuple(union([row[j] for row in rows]) for j in range(3))

    def piece_for(self,left,right):
        if left<self.chart_left_q<right:return None
        return super().piece_for(left,right)

    def report(self):
        return dict(canonical=self.canonical,stored_domain_end=float(self.L.a),
                    exact_terminal_atlas_rs=float(self.saved_rs.a),exact_terminal_atlas_rss=0,
                    physical_end_interval=[reference.lf(low(self.end)),reference.uf(high(self.end))],
                    coordinate_derivative_interval=[reference.lf(low(self.hp)),reference.uf(high(self.hp))],
                    terminal_length_difference_interval=[reference.lf(low(self.shift)),reference.uf(high(self.shift))],
                    coordinate_end_derivative_correction=[reference.lf(low(self.delta)),reference.uf(high(self.delta))],
                    fixed_coordinate="h=s below 7L/8; h=s+(Ltrue-L)H0(t)+(L/8)(rs/vcut-1)H1(t) above, t=(s-7L/8)/(L/8)",
                    coordinate_smoothness="C3; first three endpoint jets shared; exact identity on the entire core neighborhood",
                    minimum_physical_radius=float(self.R.a),parameters_from_frozen_meridian_only=True)

if __name__=="__main__":
    reference.TrueTurns=Plateau
    reference.main()
