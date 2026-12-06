"""Directed cover of one genuinely new thin eccentric lid and the complete saddle.
The material witness radius is kept separate from the larger hard-cover radius.
Only unresolved dyadic boxes are split; all passed boxes remain certified.
"""
import argparse,hashlib,json,math,time
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
import numpy as np
def rat(x):
    a=Q(str(x));return arb(a.numerator)/a.denominator
def box(i,d):
    n=1<<d;return (arb(i)/n).union(arb(i+1)/n)
def pp(a):return a.max(arb(0))
def root(a):
    # Evaluate the monotone nonnegative-part square root on exact directed
    # endpoints. arb.max/union may reintroduce a tiny negative radius endpoint.
    lo=a.lower();hi=a.upper()
    if not finite(a):raise ArithmeticError("Nonfinite input to directed root")
    if hi<=0:return arb(0)
    low=lo.sqrt() if lo>0 else arb(0)
    high=hi.sqrt()
    result=low.union(high)
    if not finite(result):raise ArithmeticError("Nonfinite endpoint root")
    return result
def finite(a):
    return math.isfinite(float(a.lower())) and math.isfinite(float(a.upper()))
def upper(a):return np.nextafter(float(a.upper()),np.inf)
def lower(a):return np.nextafter(float(a.lower()),-np.inf)
class Cover:
    def __init__(self,c):
        self.c=c;self.p={k:rat(c[k]) for k in ("q","marked_radius","r","R","H","hole","top_radius","roll","ramp","cylinder","eccentricity","smoothing","diameter_cap","clearance_floor","core_gap_floor")}
        p=self.p;r=p["r"];q=p["q"];a=p["hole"];ell=p["top_radius"];rs=p["roll"];tau=p["ramp"];e=p["cylinder"];cc=p["eccentricity"];sm=p["smoothing"]
        assert a>2*r and ell>a and rs>r and q<1 and r<p["R"] and p["R"]<rat(.5)
        assert Q(str(c["marked_radius"]))<=Q(str(c["q"])) and cc>sm and e>0 and tau>0
        self.staticD=root((2*(ell+tau+sm)+cc)**2+(e+2*tau)**2)+2*rs
        q0=p["marked_radius"];A=q0*q0;x=q0-q0**3/3;T=p["H"]+rs+e;L=ell+rs
        assert T>2*A and (T-2*A)*x*x+2*A*x*L>4*A**3
        self.marked=2*A
        assert p["diameter_cap"]<10*r and 3*p["diameter_cap"]/10<self.marked
        assert self.staticD<p["diameter_cap"]
        assert p["H"]-q*q-r>0
        self.orders=((0,1,1),(0,-1,1),(1,0,1),(-1,0,1),(-1,1,2),(1,-1,2))
    def cell(self,desc):
        ip,dp,iv,dv=desc
        return self.intervals(self.p["q"]*box(ip,dp),2*box(iv,dv)-1,str(desc))
    def intervals(self,p,v,desc):
        c=self.p;r=c["r"];H=c["H"];ell=c["top_radius"];rs=c["roll"];tau=c["ramp"];e=c["cylinder"];cc=c["eccentricity"];sm=c["smoothing"];a=c["hole"]
        p2=p*p;den=1+p2;C=p*p2/3;x=p-C;A=p+C;z0=p2*v;sin=root((1-v)/2)
        values={};Ds=[self.staticD];gaps=[]
        for i in (-1,0,1):
            h=-i*r*2*p/den;rho=root((h+x*v)**2+A*A*pp(1-v*v))
            yy=(p-h+C*(1+2*v))*sin;z=z0+i*r*(1-p2)/den
            values[i]=(rho,H+z)
            if i<=0:
                Ds.append(2*(root(rho*rho+z*z)+abs(i)*r))
                shifted=root(rho*rho+cc*cc+2*cc*abs(yy))
                Ds.append(rs+abs(i)*r+root((ell+sm+tau+shifted)**2+(H+z+rs+e+2*tau)**2))
        for i,j,k in self.orders:
            rho,z=values[i]
            gaps += [root(pp(a-rho)**2+pp(z-j*r)**2)-k*r,z+2*rs+e+j*r-k*r]
        if not all(finite(x) for x in Ds+gaps):raise ArithmeticError("Nonfinite directed hard box "+str(desc))
        ok=all(x<c["diameter_cap"] for x in Ds) and all(x>c["clearance_floor"] for x in gaps)
        return ok,max(upper(x) for x in Ds),min(lower(x) for x in gaps)
    def core_cell(self,q0,desc):
        i,d=desc;c=self.p;q=rat(q0);R=c["R"];rs=c["roll"];tau=c["ramp"]
        v=2*box(i,d)-1;q2=q*q;x=q-q**3/3;A=q+q**3/3;h=2*R*q/(1+q2)
        rho=root((h+x*v)**2+A*A*pp(1-v*v))
        z=c["H"]+q2*v-R*(1-q2)/(1+q2)
        # kappa<=1/rs gives rs*sin(gamma)<=w<=rs*sin(gamma)+tau,
        # d>=rs*(1-cos(gamma)), g<=rs+tau. This is a true upper
        # bound on the reflected actual floor, including its flat part.
        floor=rs+2*tau+root((rs+R)**2-pp(c["hole"]-rho-tau)**2)
        gap=z-floor
        if not finite(gap):raise ArithmeticError("Nonfinite actual core-gap box "+str(desc))
        return bool(gap>c["core_gap_floor"]),lower(gap)
def original_endpoint_diagnostic(c,out):
    # Four actual boundary boxes of the old 100x300 cover. This does not
    # rerun its search or whole cover; it checks a concrete newly found bug.
    old=dict(c,q=.865766,marked_radius=.865766,H=2.119942,hole=1.0114,
             top_radius=1.0184,roll=.5022,ramp=.0035,cylinder=.028,
             eccentricity=.11,smoothing=.002,diameter_cap=4.99699,clearance_floor=0.)
    cov=Cover(old);directed_root=globals()["root"];rows=[]
    for i,j in ((0,0),(0,299),(99,0),(99,299)):
        p=rat(old["q"])*rat(Q(i,100)).union(rat(Q(i+1,100)))
        v=rat(Q(2*j,300)-1).union(rat(Q(2*j+2,300)-1))
        globals()["root"]=lambda t:pp(t).sqrt()
        try:
            result=cov.intervals(p,v,str((i,100,j,300)))
            rows.append(dict(box=[i,100,j,300],legacy_all_finite=True,result=result))
        except ArithmeticError as e:
            rows.append(dict(box=[i,100,j,300],legacy_all_finite=False,error=str(e)))
        finally:globals()["root"]=directed_root
        rows[-1]["corrected"]=cov.intervals(p,v,str((i,100,j,300)))
    (out/"original-four-endpoint-box-diagnostic.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_ORIGINAL_ENDPOINT_DIAGNOSTIC",json.dumps(rows,allow_nan=False),flush=True)

def main(c,out):
    start=time.monotonic();ctx.prec=c["precision"];out=Path(out);out.mkdir(parents=True,exist_ok=True);cov=Cover(c)
    (out/"exact-new-input.json").write_text(json.dumps(c,indent=2,allow_nan=False)+"\n")
    original_endpoint_diagnostic(c,out)
    dp,dv=c["initial_depths"];todo=[(i,dp,j,dv) for i in range(1<<dp) for j in range(1<<dv)]
    done=[];left=[];checked=0;maxd=0;mind=math.inf
    np.savez_compressed(out/"live-new-hard-cover.npz",passed=np.empty((0,6)),unresolved=np.empty((0,6)),pending=np.asarray(todo))
    while todo:
        desc=todo.pop();checked+=1
        if checked%4096==0:
            np.savez_compressed(out/"live-new-hard-cover.npz",passed=np.asarray(done),unresolved=np.asarray(left),pending=np.asarray([desc,*todo]))
            print("DIRECTED_NEW_HARD_PROGRESS",checked,len(done),len(left),len(todo),flush=True)
        ok,D,gap=cov.cell(desc)
        if ok:
            done.append((*desc,D,gap));maxd=max(maxd,D);mind=min(mind,gap);continue
        ip,pd,iv,vd=desc
        if max(pd,vd)>=c["maximum_depth"] or checked>=c["maximum_evaluations"]:
            left.append((*desc,D,gap));continue
        if pd<=vd:todo.extend([(2*ip,pd+1,iv,vd),(2*ip+1,pd+1,iv,vd)])
        else:todo.extend([(ip,pd,2*iv,vd+1),(ip,pd,2*iv+1,vd+1)])
    area=sum(Q(1,1<<(int(x[1])+int(x[3]))) for x in done)
    remaining_area=sum(Q(1,1<<(int(x[1])+int(x[3]))) for x in left)
    if area+remaining_area!=1:raise AssertionError("Dyadic cover lost parameter area")
    np.savez_compressed(out/"all-certified-and-unresolved-new-hard-boxes.npz",passed=np.asarray(done),unresolved=np.asarray(left))
    cores=[]
    for q0 in c["core_radii"]:
        todo=[(j,c["initial_core_depth"]) for j in range(1<<c["initial_core_depth"])];good=[];bad=[]
        while todo:
            desc=todo.pop();ok,gap=cov.core_cell(q0,desc)
            if ok:good.append((*desc,gap));continue
            i,d=desc
            if d>=c["maximum_depth"]:bad.append((*desc,gap))
            else:todo.extend([(2*i,d+1),(2*i+1,d+1)])
        ar=sum(Q(1,1<<int(t[1])) for t in good)+sum(Q(1,1<<int(t[1])) for t in bad)
        if ar!=1:raise AssertionError("Core rim cover incomplete")
        np.savez_compressed(out/("true-reflected-floor-gap-"+str(q0)+".npz"),passed=np.asarray(good),unresolved=np.asarray(bad))
        cores.append(dict(radius=q0,passed=len(good),unresolved=len(bad),minimum_lower=min((x[2] for x in good),default=None)))
    result=dict(scientific_seconds=time.monotonic()-start,parameters=c,actual_hard_boxes=checked,passed_hard_boxes=len(done),unresolved_hard_boxes=len(left),
       normalized_certified_area=str(area),hard_D_upper=maxd if done else None,hard_clearance_lower=mind if done else None,
       marked_lower=lower(cov.marked),fixed_witness_radius=c["marked_radius"],larger_complete_cover_radius=c["q"],actual_core_floor_gaps=cores,
       passed=not left and all(x["unresolved"]==0 for x in cores),
       scope="The complete new hard pieces and required inside balls only. All phases of all six cross orders; original material witnesses unchanged. The unknown bridge and common metric remain open.")
    (out/"directed-complete-new-window.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_THIN_ECCENTRIC_HARD_WINDOW",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
