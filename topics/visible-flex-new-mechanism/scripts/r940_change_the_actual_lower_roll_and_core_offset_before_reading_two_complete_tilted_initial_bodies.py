"""Two actual tilted initial bodies with a new lower roll and a new core offset.
The previous height failure occurred below the radial raise. This input changes
that physical reflected quarter and recomputes its complete six jets.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import tilted_core as tilted
previous,base,raised=tilted.previous,tilted.base,tilted.raised

def new_quarter(c,nr=49,nu=167,shift=.373):
    end=np.pi*c["roll"]/2+c["ramp"];ps=c["core_neck"]+.001
    lo,hi=0.,end
    for _ in range(60):
        m=(lo+hi)/2;w,d,ga,k,kp=base.quarter(np.array([m]),c["roll"],c["ramp"])
        rho=float(c["hole"]-w[0]-c["offset_radius"]*np.sin(ga[0]))
        if rho>ps:lo=m
        else:hi=m
    cut=(lo+hi)/2;W=2*end-cut;neck=end-cut;tau=c["ramp"]
    xx=np.unique(np.r_[np.linspace(0,W,nr),W-np.linspace(0,2*tau,17),neck+np.linspace(-tau,tau,17)])
    xx=xx[(xx>=0)&(xx<=W)];u=2*np.pi*(np.arange(nu)+shift)/nu
    x,U=np.meshgrid(xx,u,indexing="ij");x,U=x.ravel(),U.ravel()
    high=x<=neck;ell=np.where(high,cut+x,2*end-cut-x)
    w,d,ga,k,kp=base.quarter(ell,c["roll"],c["ramp"]);v=np.where(high,1.,-1.)
    rho=c["hole"]-w;z=np.where(high,2*c["g"]-d,d);co,si=np.cos(U),np.sin(U)
    cg,sg=np.cos(ga),np.sin(ga);zero=np.zeros_like(x)
    j=np.array([np.c_[rho*co,rho*si,z],np.c_[-v*cg*co,-v*cg*si,-sg],
        np.c_[-rho*si,rho*co,zero],np.c_[k*sg*co,k*sg*si,-v*k*cg],
        np.c_[v*cg*si,-v*cg*co,zero],np.c_[-rho*co,-rho*si,zero]])
    N,G,K,area=base.geometry(j,1)
    return dict(j=j,N=N,G=G,k=K,area=area,normal_factor=np.ones(len(x)),normal_identity_error=0.),np.c_[x,U],dict(cut=cut,end=end,span=W,core_start_radius=ps)

def main(config,out):
    started=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    rec=previous.restore(cfg["parent"],out/"retained");previous.write(out/"restore-receipt.json",rec)
    c=json.loads((out/"retained"/"smaller-geometry.json").read_text())
    for key in ("roll","offset_radius","target_reach","diameter_limit"):c[key]=cfg[key]
    end=np.pi*c["roll"]/2+c["ramp"];c["g"]=float(base.quarter(np.array([end]),c["roll"],c["ramp"])[0][0])
    c["core_neck"]=c["hole"]-c["g"]-c["offset_radius"]
    quarter,ql,receipt=new_quarter(c);previous.write(out/"new-quarter-receipt.json",receipt)
    previous.write(out/"new-actual-geometry.json",c)
    np.savez_compressed(out/"new-actual-quarter.npz",actual=quarter["j"],normal=quarter["N"],curvature=quarter["k"],labels=ql)
    hard=base.hard(c,69,319);tabs=base.meridians(c,773)
    np.savez_compressed(out/"new-hard-and-new-static-meridians.npz",position=hard[0],normal=hard[1],
        **{"lower_meridians_"+str(s):v for s,v in tabs.items()})
    rows=[]
    for i,a in enumerate(cfg["angles"]):
        Q=tilted.matrix(a)
        row=tilted.read(c,Q,[39,163,31,.397],quarter,ql,hard,tabs,out,f"new-roll-tilt-{i:02d}-work")
        row.update(index=i,angle=a,layout="work");rows.append(row)
        previous.write(out/f"new-roll-tilt-{i:02d}-work.json",row);print("NEW_ROLL_TILTED_CORE",json.dumps(row),flush=True)
        if row["passed_finite"]:
            row=tilted.read(c,Q,[77,337,61,.487],quarter,ql,hard,tabs,out,f"new-roll-tilt-{i:02d}-held")
            row.update(index=i,angle=a,layout="held");rows.append(row)
            previous.write(out/f"new-roll-tilt-{i:02d}-held.json",row);print("NEW_ROLL_TILTED_HELD",json.dumps(row),flush=True)
    result=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),results=rows,
        new_quarter=receipt,seconds=time.perf_counter()-started,
        scope="New actual lower roll and true tilted complete free pieces. No transferred common metric, marked bound, continuous tube or C2 transverse sewing.")
    previous.write(out/"summary.json",result);print("NEW_ROLL_TILTED_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();main(a.config,a.out)
