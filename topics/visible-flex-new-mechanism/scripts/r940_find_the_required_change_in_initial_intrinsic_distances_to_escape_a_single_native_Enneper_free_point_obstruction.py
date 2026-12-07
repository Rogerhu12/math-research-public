"""Quantify the amount by which true material lengths must change to escape a certified Enneper obstruction."""
import ast,math,json,time,hashlib
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
Q=6553600;ctx.prec=160
def init():
    ns=[]
    for f,n in [("independent.py",["get_root","tree","replay"]),("geometry.py",["point","snap","ceil"])]:
        p=ast.parse(Path(f).read_text());ns.extend(q for q in p.body if isinstance(q,ast.FunctionDef) and q.name in n)
    if len(ns)!=6:raise ArithmeticError("incomplete physical kernels")
    exec(compile(ast.Module(ns,[]),"source-differentiated-budget","exec"),globals())
def main():
    tic=time.perf_counter();out=Path("out");out.mkdir(exist_ok=True);init()
    p=next(Path("proof").rglob("one-genuine-Enneper-material-cannot-be-placed-*.json"));old=json.loads(p.read_text())
    bank=np.load(next(Path("bank").rglob("all-directed-closed-Enneper-world-to-hard-distance-brackets.npz")))
    info=bank["hard_registration"];q=arb(43)/40;bounds={i:(u,l) for i,u,l in old["material_distance_bounds"]}
    X=old["true_world_base"];e=old["initial_point_error"];rows=old["rows"]
    if not old["leaf_count"]:raise ValueError("missing existing exclusion")
    physical=[]
    for typ,*a in rows:
        mark=a[-1]
        if typ in (1,2):kk,ku,nu=map(int,info[mark]);sgn=0;pp=q*kk/100;ang=2*arb.pi()*ku/nu
        else:
            site,si=divmod(mark,2);kk,ku=(0,0) if not site else (1+(site-1)//256,(site-1)%256)
            sgn=1 if si else -1;pp=q*kk/32;ang=2*arb.pi()*ku/256
        xx,n=point(pp,ang,arb(0));p0=snap([Q*v for v in xx])
        physical.append(dict(kind=typ,source_index=mark,sign=sgn,radius=float(pp),angle=float(ang),initial_hard_position=(np.array(p0)/Q).tolist(),
             initial_bare_to_query=math.sqrt(sum((x-y)**2 for x,y in zip(X,p0)))/Q,upper_lower=None if typ==3 else [v/Q for v in bounds[mark]]))
    logs=[]
    for R in sorted(set([old["radius"],Q*3844//10000])):
        def price(a,half,save=False):
            rr=[]
            for row,lab in zip(rows,physical):
                typ=row[0];i=lab["source_index"]
                yy=lab["angle"];pp=lab["radius"]
                if typ<3:
                    kk,ku,nu=map(int,info[i]);p=q*kk/100;ang=2*arb.pi()*ku/nu;h,n=point(p,ang,arb(3)/5)
                    c=snap([Q*z for z in h]);U,L=bounds[i];err=ceil(29*Q*half,10000000)+4
                    if typ==1:r=ceil((U+a)*1000002,10**6)+err
                    else:
                        arc=arb(max(0,L-a))*999998/(2*R*10**6);v=2*R*(arb(1) if arc>arb.pi()/2 else arc.sin())
                        r=max(0,math.floor(float(v.lower()))-err)
                        if r and not arb(r+err)<=v:raise ArithmeticError("directed lower chord")
                else:
                    site,si=divmod(i,2);kk,ku=(0,0) if not site else (1+(site-1)//256,(site-1)%256)
                    p=q*kk/32;ang=2*arb.pi()*ku/256;h,n=point(p,ang,arb(3)/5);sgn=1 if si else -1
                    c=snap([Q*z+sgn*R*w for z,w in zip(h,n)]);r=R-ceil((29*Q+20*R)*half,10000000)-4
                rr.append([typ,*c,r,typ,i])
            cf=tree(rr,27,9500)
            if cf is None:return False
            leaves,gap,_=replay(rr,cf)
            if save:
                name=f"length-budget-{R}-{half}.json";(out/name).write_text(json.dumps(dict(Q=Q,material=old["material_id"],radius=R,halfwidth=half,additional_length=a,
                    rows=rr,root=cf[:3],tree=cf[3],leaves=leaves,gap=gap),separators=(",",":")))
                logs.append(dict(R=R/Q,halfwidth=half/1e6,budget=a/Q,leaves=leaves,squared_slack=gap/Q**2))
            return True
        for half in [0,10000]:
            if not price(0,half):continue
            lo=0;hi=Q//2
            for j in range(11):
                mid=(lo+hi)//2
                if price(mid,half):lo=mid
                else:hi=mid
            if not price(lo,half,True):raise ArithmeticError("nondeterministic closed-tree replay")
    result=dict(id=old["material_id"],actual_initial=(np.array(X)/Q).tolist(),bracket=e/Q,physical=physical,proofs=logs,seconds=time.perf_counter()-tic)
    (out/"physical-stations-and-required-change-in-the-Enneper-initial-distance-budget.json").write_text(json.dumps(result,indent=2))
    print("TRUE_INITIAL_CAP_DISTANCE_CHANGE_REQUIRED",json.dumps(result),flush=True)
if __name__=="__main__":main()
