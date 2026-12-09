"""Continue the unique joined cap with new physical fields and a fixed feasible curvature target."""
from pathlib import Path
import json,time
import numpy as np
import r940_control_both_full_gram_eigenvalues_of_the_reclocked_cap_by_exact_finite_world_tangent_cones as problem
cap=problem.cap
OUT="actual-joined-cap-after-finite-world-gram-cones-with-a-fixed-curvature-limited-target"


def combine(stats):
    keys=("log","rms","focal","ordinary","opposite","diameter","gauss_peak","gauss_rms")
    return {k:max((s[k] for s in stats if k in s),default=0.) for k in keys}


def recordable(z):
    return {k:float(v) for k,v in z.items()}


def merit(s):
    return s["log"]+.1*s["rms"]+12*max(0.,max(s["focal"],s["ordinary"],s["opposite"])-.995)


def independent(p,world,metric,x,extensive):
    nu=512 if extensive else 256
    t=p.d.nodes
    rad=np.unique(np.r_[(3*t[:-1]+t[1:])/4,(t[:-1]+3*t[1:])/4,
                         np.linspace(0,p.D,147 if extensive else 73),.565068493,2.58267123,.728938356,p.D,p.total-.38*p.ri])
    rad=rad[rad<p.total]
    best=np.full(4,-np.inf);where=np.zeros((4,2));diam=0.;ssum=0.;num=0;rank=float("inf")
    for i in range(0,len(rad),7):
        s=rad[i:i+7];a=np.arange(nu)*2*np.pi/nu
        W=world.true_world(s,nu,x)
        sh=cap.shell(W,np.zeros((len(s),2)),s,p.total)
        L=metric.frame(np.repeat(s,nu),np.tile(a,len(s)))
        E,log=problem.physical_spectrum(sh,L)
        val=np.c_[1.01*abs(sh["k"]),-log[:,0],log[:,1]]
        j=val.argmax(axis=0)
        for k in range(4):
            if val[j[k],k]>best[k]:
                best[k]=val[j[k],k];where[k]=[s[j[k]//nu],a[j[k]%nu]]
        diam=max(diam,float(2*np.linalg.norm(sh["w"][:,0],axis=1).max()))
        ssum+=np.sum(log**2);num+=log.size;rank=min(rank,float(sh["rank"].min()))
    return dict(full_angle=nu,radial=len(rad),focal_and_relative_log=best.tolist(),material_peaks=where.tolist(),
                diameter=diam,rms=float(np.sqrt(ssum/num)),minimum_normalized_area=rank)


def main():
    begun=time.perf_counter()
    p,original=problem.registered.restore();h=problem.FixedMetric(p)
    test=np.unique(np.r_[np.linspace(.16,p.D-.17,52),np.linspace(1.52,1.81,15)])
    W=p.physical(test,64)[0];s=np.repeat(test,64);u=np.tile(np.arange(64)*np.pi/32,len(test))
    sh=cap.shell(W,np.zeros((len(test),2)),test,p.total);_,logs=problem.physical_spectrum(sh,h.frame(s,u))
    centers=problem.separated(s,u,np.max(abs(logs),axis=1),14,.40,.33)
    pts=np.stack([s[centers],u[centers]],axis=1)
    world=problem.World(p,pts);x=np.zeros(world.nw);trust=.023
    report=dict(complete=False,parent_world_run=48298172390,clock_run=48300291857,metric_parent=48300858666,
            accepted=0,fixed_gaussian_metric=h.cert,new_physical_supports=pts.tolist(),world_columns=world.nw,history=[])
    def save():
        np.savez_compressed(OUT+"-checkpoint.npz",world_increment=x,centers=pts,accepted_count=report["accepted"])
        Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    depths1=np.unique(np.r_[np.linspace(0,p.D,62),np.linspace(1.52,1.81,19),p.total-.46*p.ri])
    depths2=np.unique(np.r_[np.linspace(p.D/162,p.D,82),np.linspace(1.53,1.80,13),[0,.437692,.56506849,
         .72893836,1.0114983,2.36075342,2.58267123,p.D,p.total-.31*p.ri]])
    banks=[problem.Bank(p,world,h,depths1,64,True),problem.Bank(p,world,h,depths2,128,True)]
    data=[b.calc(x) for b in banks];parent=combine([s["statistics"] for s in data]);report["parent"]=parent
    print("ACTUAL FIXED-CURVATURE TARGET AND JOINED WHOLE POSITION",json.dumps(parent),flush=True)
    report["initial_independent"]=independent(p,world,h,x,False)
    # Direct full derivative check at a physical site with distinct singular values.
    b=banks[0];j=int(abs(data[0]["log"]).max(axis=1).argmax())
    rng=np.random.default_rng(20261209);r=.01*rng.normal(size=len(x));dx=np.einsum("ack,k->ac",b.physical_col(j),r)
    dt=2e-5;Em=b.calc(x-dt*r,False)["E"][j];Ep=b.calc(x+dt*r,False)["E"][j]
    report["true_whitened_tangent_derivative_error"]=float(np.max(abs((Ep-Em)/(2*dt)-dx)))
    if report["true_whitened_tangent_derivative_error"]>1e-7:raise ArithmeticError("fixed-metric world derivative mismatch")
    save()
    for it in range(15):
        before=combine([s["statistics"] for s in data]);step,info=problem.solve_step(banks,data,world,trust)
        rec=dict(cone=info,before=before,trials=[]);report["history"].append(rec)
        if step is None:
            trust*=.5;save()
            if trust<.001:break
            continue
        taken=None
        for a in (1.,.65,.4,.25,.125,.0625,.03125):
            y=x+a*step
            try:
                cheap=[b.calc(y,False)["statistics"] for b in banks];pre=combine(cheap)
                row=dict(alpha=a,focal=pre["focal"],sampled_log=pre["log"]);rec["trials"].append(row)
                if pre["focal"]>min(.9996,max(.996,before["focal"]+.0004)) or pre["diameter"]>10.095 or pre["log"]>before["log"]+.002:continue
                q=[b.calc(y) for b in banks];stats=combine([v["statistics"] for v in q]);row.update(stats)
                if max(stats["ordinary"],stats["opposite"])>.9994 or merit(stats)>=merit(before)-1e-5:continue
                taken=(y,q,stats,a);break
            except (ArithmeticError,np.linalg.LinAlgError) as e:
                rec["trials"].append(dict(alpha=a,error=str(e)))
        if taken is None:
            trust*=.52;save()
            if trust<.001:break
            continue
        x,data,actual,a=taken
        report["accepted"]+=1;rec.update(accepted_alpha=a,after=actual)
        trust=min(.043,trust*(1.30 if a>=.4 else .9))
        save();print("ACCEPTED ACTUAL FIXED-TARGET CAP",it,a,json.dumps(actual),flush=True)
    report["independent"]=independent(p,world,h,x,True)
    # A third rolling bank owns different routes, radii and angles.
    del banks,data
    rad=np.unique(np.r_[np.linspace(0,p.D,107),np.linspace(1.54,1.84,19),p.total-p.ri*.23])
    held=problem.Bank(p,world,h,rad,256,True)
    report["independent_rolling"]=held.calc(x)["statistics"]
    report.update(complete=True,wall_seconds=time.perf_counter()-begun)
    save();print("COMPLETE TRUE CAP WITH EXACT FINITE TANGENT CONES",json.dumps({k:v for k,v in report.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
