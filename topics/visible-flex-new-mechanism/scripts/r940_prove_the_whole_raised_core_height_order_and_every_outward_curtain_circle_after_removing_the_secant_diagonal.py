"""Two new whole-domain certificates for the actual retained raised core.
The original physical fields, fan cover and fits are not rerun.
"""
import argparse,hashlib,json,math,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_every_angle_and_both_complete_normal_fans_of_the_actual_raised_radial_core as old

def ar(x):return old.ar(x)
def box(i,d):return (arb(i)/(1<<d)).union(arb(i+1)/(1<<d))
def h2(a,b):return a*a+b*b
class Cover:
    def __init__(self,c):
        self.c=c;self.p={k:ar(c[k]) for k in ("q","R","r","H","hole","roll","ramp","raise_start","raise_width","raise_amount","whole_gap_floor","secant_floor")}
        p=self.p;self.pi=arb.pi();self.A=2*p["R"]*p["q"]/(1+p["q"]**2);self.B=p["q"]**3/3
        self.a=p["q"]+self.A;self.b=p["q"]-self.A
        assert p["R"]>p["r"] and p["roll"]>p["R"]
    def height(self,desc):
        ip,dp,iv,dv=desc;c=self.p
        p=c["q"]*box(ip,dp);v=2*box(iv,dv)-1;den=1+p*p
        h=2*c["R"]*p/den;x=p-p**3/3;A=p+p**3/3
        # This is the true horizontal radius of the inward core point at
        # the same hard material label (p,u), where v=cos(2u).
        rho=old.root((h+x*v)**2+A*A*old.pos(1-v*v))
        floor=c["roll"]+2*c["ramp"]+old.root((c["roll"]+c["R"])**2-old.pos(c["hole"]-rho-c["ramp"])**2)
        raised=ar(Q(5,2))*c["raise_amount"]*c["raise_width"]*old.primitive((rho-c["raise_start"])/c["raise_width"])
        z=c["H"]+p*p*v-c["R"]*(1-p*p)/den
        gap=z-floor-raised
        if not old.finite(gap):raise old.Wide("nonfinite whole-core gap")
        return bool(gap>c["whole_gap_floor"]),[old.lower(gap)]
    def planar(self,desc):
        iu,du,ih,dh=desc;c=self.p;u=self.pi*box(iu,du)/2;h=self.pi*box(ih,dh)
        # Central symmetry gives period pi in u. Reflection maps
        # (u,h) to (pi-u,pi-h), so this quarter of u covers all pairs.
        co,si=u.cos(),u.sin();c3,s3=(3*u).cos(),(3*u).sin();ch,sh=h.cos(),h.sin()
        a,b,B=self.a,self.b,self.B;z=3-4*sh*sh
        dx=-a*si+3*B*s3;dy=b*co+3*B*c3;speed=old.root(dx*dx+dy*dy)
        if not speed>0:raise old.Wide("unresolved actual planar speed")
        # D=(P(u+2h)-P(u))/(2 sin h), extended at h=0,pi.
        D0=-a*(u+h).sin()+B*z*(3*u+3*h).sin()
        D1=b*(u+h).cos()+B*z*(3*u+3*h).cos()
        L=a*si*c3+b*co*s3;M=a*co*c3-b*si*s3;N=b*co*c3-a*si*s3
        # Exactly (dy*D0-dx*D1)/sin h. This polynomial removes both
        # diagonal zeros before interval evaluation.
        T=-16*B*L*sh*ch**3-a*b-3*B*M+B*z*z*(N+3*B)
        gap=D0*D0+D1*D1-(c["R"]+c["r"])*T/speed
        if not old.finite(gap):raise old.Wide("nonfinite divided planar ball gap")
        return bool(gap>c["secant_floor"]),[old.lower(gap),old.lower(speed)]
def exact_area(rows):return sum(Q(1,1<<(int(row[1])+int(row[3]))) for row in rows)
def run_cover(kind,cert,c,out):
    dp,dv=c[kind+"_initial_depths"];todo=[(i,dp,j,dv) for i in range(1<<dp) for j in range(1<<dv)]
    passed=[];left=[];wide=0;count=0;fun=getattr(cert,kind);start=time.monotonic()
    while todo and count<c["box_limit"]:
        desc=todo.pop();count+=1
        try:ok,row=fun(desc)
        except old.Wide:ok=False;row=[];wide+=1
        if ok:passed.append([*desc,*row]);continue
        ip,dp,iv,dv=desc
        if max(dp,dv)>=c["max_depth"]:left.append([*desc,*row])
        elif dp<=dv:todo.extend([(2*ip,dp+1,iv,dv),(2*ip+1,dp+1,iv,dv)])
        else:todo.extend([(ip,dp,2*iv,dv+1),(ip,dp,2*iv+1,dv+1)])
        if count%10000==0:
            (out/(kind+"-live-cover.json")).write_text(json.dumps(dict(passed=passed,unresolved=left,pending=todo),allow_nan=False))
            print("ACTUAL_NEW_CORE_COVER_PROGRESS",kind,count,len(passed),len(left),len(todo),flush=True)
    area=exact_area(passed+left+todo)
    if area!=1:raise AssertionError("Exact whole input cover is not one")
    data=dict(passed=passed,unresolved=left,pending=todo)
    (out/(kind+"-complete-cover.json")).write_text(json.dumps(data,allow_nan=False)+"\n")
    return dict(kind=kind,seconds=time.monotonic()-start,actual_boxes=count,passed=len(passed),unresolved=len(left),pending=len(todo),wide_boxes=wide,exact_area=str(area),
       passed_area=str(exact_area(passed)),lower_bound=min((row[4] for row in passed),default=None),complete=not left and not todo)
def identity_diagnostic(c):
    # A fixed algebra identity diagnostic, not a new physical search or proof.
    q,R,r=c["q"],c["R"],c["r"];B=q**3/3;A=2*R*q/(1+q*q);a=q+A;b=q-A;err=0
    for i in range(19):
        u=2*math.pi*(i+.217)/19;co,si=math.cos(u),math.sin(u);c3,s3=math.cos(3*u),math.sin(3*u)
        dx,dy=-a*si+3*B*s3,b*co+3*B*c3
        for j in range(1,18):
            h=math.pi*j/18;sh,ch=math.sin(h),math.cos(h);z=3-4*sh*sh
            D0=-a*math.sin(u+h)+B*z*math.sin(3*u+3*h);D1=b*math.cos(u+h)+B*z*math.cos(3*u+3*h)
            L=a*si*c3+b*co*s3;M=a*co*c3-b*si*s3;N=b*co*c3-a*si*s3
            T=-16*B*L*sh*ch**3-a*b-3*B*M+B*z*z*(N+3*B)
            err=max(err,abs(T-(dy*D0-dx*D1)/sh))
    if not err<1e-10:raise AssertionError("Divided secant identity failed")
    return err
def main(c,out):
    ctx.prec=c["precision"];out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/"exact-new-core-domain-input.json").write_text(json.dumps(c,indent=2)+"\n")
    diag=identity_diagnostic(c);cert=Cover(c);reports={}
    for kind in ("height","planar"):
        reports[kind]=run_cover(kind,cert,c,out);print("ACTUAL_NEW_CORE_DOMAIN",json.dumps(reports[kind],allow_nan=False),flush=True)
    result=dict(parameters=c,identity_diagnostic_roundoff=diag,reports=reports,
       scope="Whole actual top-core versus raised-floor order, and global outward planar circles of radius R+r. Not the remaining upper/fan nonlocal balls, C2 seams, or common metric.")
    (out/"whole-new-core-domain-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_WHOLE_NEW_CORE_DOMAIN_RESULT",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
