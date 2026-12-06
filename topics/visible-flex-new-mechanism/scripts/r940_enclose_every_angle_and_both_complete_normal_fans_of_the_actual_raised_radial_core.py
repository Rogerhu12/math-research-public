"""Whole-circle interval bounds for both real normal fans, the actual curtain
and the raised core's true floor gap. No physical grid or old fit is repeated.
"""
import argparse,hashlib,json,math,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
class Wide(Exception):pass
def ar(x):
    x=Q(str(x));return arb(x.numerator)/x.denominator
def finite(x):return math.isfinite(float(x.lower())) and math.isfinite(float(x.upper()))
def root(x):
    if not finite(x):raise Wide("nonfinite root argument")
    lo,hi=x.lower(),x.upper()
    if hi<=0:return arb(0)
    z=(lo.sqrt() if lo>0 else arb(0)).union(hi.sqrt())
    if not finite(z):raise Wide("nonfinite endpoint root")
    return z
def pos(x):return x.max(arb(0))
def hull(lo,hi):return lo.union(hi)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def scale(a,s):return [x*s for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def norm(a):return root(dot(a,a))
def unit(a):
    n=norm(a)
    if not n>0:raise Wide("unresolved unit denominator")
    return scale(a,1/n)
def upper(x):return float(np.nextafter(float(x.upper()),np.inf))
def lower(x):return float(np.nextafter(float(x.lower()),-np.inf))
def polynomial_step(x):return 35*x**4-84*x**5+70*x**6-20*x**7
def step(x):
    lo,hi=x.lower(),x.upper()
    if hi<=0:return arb(0),arb(0)
    if lo>=1:return arb(1),arb(0)
    lo=max(arb(0),lo);hi=min(arb(1),hi)
    S=polynomial_step(lo).union(polynomial_step(hi))
    def v(t):return 140*t**3*(1-t)**3
    v0,v1=v(lo),v(hi);vl=min(v0.lower(),v1.lower())
    vh=ar(Q(35,16)) if lo<=ar(Q(1,2)) and hi>=ar(Q(1,2)) else max(v0.upper(),v1.upper())
    return S,vl.union(vh)
def primitive_one(x):
    if x<=0:return arb(0)
    if x>=1:return x-ar(Q(1,2))
    return 7*x**5-14*x**6+10*x**7-ar(Q(5,2))*x**8
def primitive(x):return primitive_one(x.lower()).union(primitive_one(x.upper()))
def multiply(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def quarter_start(c):
    tau,rs=Q(str(c["ramp"])),Q(str(c["roll"]));poly=[Q(0)]*5;poly[3]=tau/rs;poly[4]=-tau/(2*rs)
    square=multiply(poly,poly);power=[Q(1)];integ=Q(0)
    for k in range(4):
        integ+=(-1)**k*sum(v/Q(j+1) for j,v in enumerate(power))/math.factorial(2*k)
        power=multiply(power,square)
    w=tau*integ;rem=tau*(tau/(2*rs))**8/math.factorial(8)
    w=ar(w).union(ar(w+rem));angle=ar(tau/(2*rs))
    return w,angle.sin()
def arc_bound(Cu,Cuu,N0,N1):
    speed2=dot(Cu,Cu)
    if not speed2>0:raise Wide("unresolved true edge speed")
    t=scale(Cu,1/root(speed2));T=cross(t,N0)
    cs,sn=dot(N0,N1),dot(T,N1)
    if not sn>0:raise Wide("normal fan not yet enclosed inside (0,pi)")
    A,B=dot(N0,Cuu)/speed2,dot(T,Cuu)/speed2
    end=dot(N1,Cuu)/speed2;derivative_end=-A*sn+B*cs
    # A cos(theta)+B sin(theta), 0<=theta<=psi<pi.
    # If initially nonincreasing or finally nondecreasing there is no
    # interior maximum, since two derivative zeros are pi apart.
    if B<=0 or derivative_end>=0:
        value=max(A.upper(),end.upper())
    else:value=root(A*A+B*B).upper()
    if not finite(value):raise Wide("nonfinite normal-fan bound")
    return value
class Certificate:
    def __init__(self,c):
        self.c=c;self.p={k:ar(c[k]) for k in ("q","R","r","H","hole","roll","ramp","raise_start","raise_width","raise_amount","fan_cap","gap_floor")}
        p=self.p;w,sg=quarter_start(c);self.ae=p["hole"]-w+p["roll"]*sg
        self.outer=p["hole"]-w-p["R"]*sg;self.sg=sg;self.S=p["roll"]+p["R"]
        assert p["r"]<p["R"]<p["roll"] and p["R"]<ar(.5)
        assert p["fan_cap"]<1/(2*p["R"])
        assert (p["hole"]-p["raise_start"])/self.S+p["raise_amount"]<ar(.65)
        self.pi=arb.pi()
    def cell(self,i,depth):
        p=self.p;q,R,H=p["q"],p["R"],p["H"];u=(2*self.pi*i/(1<<depth)).union(2*self.pi*(i+1)/(1<<depth))
        co,si=u.cos(),u.sin();co3,si3=(3*u).cos(),(3*u).sin();co2,si2=(2*u).cos(),(2*u).sin()
        A=2*R*q/(1+q*q);B=q**3/3
        P=[(q+A)*co-B*co3,(q-A)*si+B*si3]
        D=[-(q+A)*si+3*B*si3,(q-A)*co+3*B*co3]
        D2=[-(q+A)*co+9*B*co3,-(q-A)*si-9*B*si3]
        rho=norm(P)
        if not rho>ar(.14):raise Wide("unresolved rim radius")
        wall=unit([D[1],-D[0],arb(0)])
        N0=[-2*q*co/(1+q*q),2*q*si/(1+q*q),(1-q*q)/(1+q*q)]
        Cu=D+[-2*q*q*si2];Cuu=D2+[-4*q*q*co2]
        upper_fan=arc_bound(Cu,Cuu,N0,wall)
        plane=dot(wall,D2+[arb(0)])/dot(D,D)
        if rho.upper()<=self.outer.lower():
            y0=(self.ae-rho)/self.S;yp0=-1/self.S
        elif rho.lower()>=p["hole"].upper():
            y0=arb(0);yp0=arb(0)
        else:
            top=max(((self.ae-rho.lower())/self.S).upper(),self.sg.upper(),arb(0))
            y0=arb(0).union(top);yp0=(-1/self.S).union(arb(0))
        st,sp=step((rho-p["raise_start"])/p["raise_width"])
        y=y0+p["raise_amount"]*st;yp=yp0+p["raise_amount"]*sp/p["raise_width"]
        rad=1-y*y
        if not rad>0:raise Wide("unresolved raised sine slope")
        cc=root(rad);fp=y/cc;fpp=yp/cc**3
        dr=dot(P,D)/rho;d2r=(dot(D,D)+dot(P,D2)-dr*dr)/rho
        BC= D+[fp*dr];BC2=D2+[fpp*dr*dr+fp*d2r]
        NF=[y*P[0]/rho,y*P[1]/rho,-cc]
        lower_fan=arc_bound(BC,BC2,wall,NF)
        floor=p["roll"]+2*p["ramp"]+root(self.S*self.S-pos(p["hole"]-rho-p["ramp"])**2)
        raise_bound=ar(Q(5,2))*p["raise_amount"]*p["raise_width"]*primitive((rho-p["raise_start"])/p["raise_width"])
        height=H+q*q*co2-R*(1-q*q)/(1+q*q)
        gap=height-floor-raise_bound
        vals=[upper_fan,lower_fan,plane,gap]
        if not all(finite(v) for v in vals):raise Wide("nonfinite final interval")
        passed=all(v<p["fan_cap"] for v in vals[:3]) and gap>p["gap_floor"]
        return bool(passed),[upper(v) for v in vals[:3]]+[lower(gap)]
def main(c,out):
    ctx.prec=c["precision"];out=Path(out);out.mkdir(parents=True,exist_ok=True);start=time.monotonic();cert=Certificate(c)
    (out/"exact-proof-input.json").write_text(json.dumps(c,indent=2)+"\n")
    todo=[(i,c["initial_depth"]) for i in range(1<<c["initial_depth"])];done=[];left=[];checked=0;wide=0
    while todo:
        i,d=todo.pop();checked+=1
        try:ok,row=cert.cell(i,d)
        except Wide as e:ok=False;row=[None]*4;wide+=1
        if ok:done.append([i,d,*row])
        elif d>=c["max_depth"]:left.append([i,d,*row])
        else:todo.extend([(2*i,d+1),(2*i+1,d+1)])
        if checked%8192==0:
            (out/"live-cover.json").write_text(json.dumps(dict(passed=done,unresolved=left,pending=todo),allow_nan=False))
            print("ACTUAL_RIM_PROOF_PROGRESS",checked,len(done),len(left),len(todo),flush=True)
    area=sum(Q(1,1<<int(row[1])) for row in done+left)
    if area!=1:raise AssertionError("Whole-angle cover incomplete")
    (out/"complete-angle-cover.json").write_text(json.dumps(dict(passed=done,unresolved=left),allow_nan=False)+"\n")
    result=dict(scientific_seconds=time.monotonic()-start,parameters=c,actual_boxes=checked,passed=len(done),unresolved=len(left),wide_boxes=wide,exact_area=str(area),
       fan_and_curtain_upper=[max(row[j] for row in done) for j in (2,3,4)] if done else None,
       true_raised_floor_gap_lower=min((row[5] for row in done),default=None),
       exact_radial_core_upper=upper(1/cert.S),all_physical_curvature_upper=upper(1/cert.p["R"]),complete=not left,
       scope="The complete original rim, both full normal arcs, curtain and actual radial-core curvature. Not a continuous nonlocal tube or C2 seam/common metric certificate.")
    (out/"whole-rim-proof.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_WHOLE_RAISED_CORE_RIM_PROOF",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
