"""Use the actual jointly moved cap and curvature-certified comparison as a parent for a complete material-map solve."""
from pathlib import Path
import json,time
import numpy as np
import r940_pull_the_curvature_controlled_radial_metric_through_positive_compact_two_coordinate_changes_on_the_actual_soft_cap as maps
branch=maps.branch;base=branch.base
OUT="entire-positive-material-map-on-the-thirty-third-physical-cap"


def load():
    [ff]=list(Path("joint-world").rglob(branch.OUT+"-checkpoint.npz"))
    [fj]=list(Path("joint-world").rglob(branch.OUT+".json"))
    o=json.loads(fj.read_text())
    if not o["complete"] or o["accepted"]!=7:raise ValueError("missing actual seven-step joint result")
    p,_=base.registered.restore();H=base.FixedMetric(p)
    with np.load(ff) as f:
        x=f["world"];H.coeff=f["circumference"]
        w=branch.fresh.ContactWorld(p,f["old_centers"],f["contacts"]);retained=f["retained"]
    return p,H,w,x,retained,o


def regular(O,H,W,x,rad,nu,full=False):
    if 2048%nu:raise ValueError("the physical Fourier parent requires an exact 2048-angle stride")
    us=np.arange(nu if full else nu//4+1)*2*np.pi/nu
    wr=[]
    for k in range(0,len(rad),7):
        v=W.true_world(rad[k:k+7],nu,x);wr.append(v[:,:len(us)].reshape(-1,6,3))
    return maps.Table(O,H,np.repeat(rad,len(us)),np.tile(us,len(rad)),np.concatenate(wr))


def maxstats(vals):
    return dict(peak=max(max(v["lower"],v["upper"]) for v in vals),
                lower=max(v["lower"] for v in vals),upper=max(v["upper"] for v in vals),
                rms=max(v["rms"] for v in vals))


def main():
    begin=time.perf_counter();p,H,W,x,ret,original=load();O=maps.Clock(H)
    a=np.unique(np.r_[p.d.nodes[:-1],np.linspace(0,p.D,67),p.total-.45*p.ri])
    b=np.unique(np.r_[np.linspace(0,p.D,123),(p.d.nodes[:-1]+p.d.nodes[1:])/2,p.total-.305*p.ri])
    banks=[regular(O,H,W,x,a,128),regular(O,H,W,x,b,256)]
    pe=np.asarray(original["held"]["material_peaks"]);pe[:,1]=branch.fresh.quarter(pe[:,1])
    retained=np.unique(np.round(np.vstack((ret,pe)),10),axis=0)
    wb=branch.fresh.Sites(p,W,H,branch.fresh.between.Points(p.d),retained[:,0],retained[:,1])
    jets=wb.calc(x,False)["sh"]["w"];banks.append(maps.Table(O,H,retained[:,0],retained[:,1],jets))
    # Validate the coordinate convention against the prior physical Cholesky pricing at identical actual sites.
    alias=base.Bank(p,W,H,a[:12],128,False)
    check=regular(O,H,W,x,a[:12],128,True)
    target_logs=check.price(full=True)[2];direct_logs=alias.calc(x,False)["log"]
    agree=float(np.max(abs(target_logs-direct_logs)))
    if agree>3.e-10:raise ArithmeticError(("physical frame common baseline mismatch",agree))
    test=banks[0];ids=np.arange(13,1200,51);rng=np.random.default_rng(20261209);y0=.003*rng.normal(size=O.sz)
    def physical_target(e):
        v,u,j=O.apply(test.w[ids],test.v[ids],test.j[ids],e*y0)
        a=H.speed.speed(v);c=H.circle.evaluate(v,H.coeff)
        frame=np.stack((a,c),axis=1)[:,:,None]*j
        return frame.swapaxes(1,2)@frame
    a=H.speed.speed(test.w[ids]);c=H.circle.evaluate(test.w[ids],H.coeff)
    F=np.stack((a,c),axis=1)[:,:,None]*test.j[ids];inv=np.linalg.inv(F);dt=1.e-5
    fd=inv.swapaxes(1,2)@((physical_target(dt)-physical_target(-dt))/(2*dt))@inv
    analytic=np.einsum("nijk,k->nij",O.column_rows(test.w[ids],test.v[ids]),y0)
    fd_err=float(np.max(abs(fd-analytic)))
    if fd_err>2e-7:raise ArithmeticError(("actual moving-target derivative",fd_err))
    maps_y=[];bounds=[];rec=dict(complete=False,parent=48307147322,positive_chart_parent=48300291857,
        physical_parent_stats=original["held"],full_gauss=H.circle.interval_proof(H.coeff),
        physical_metric_linearization_error=fd_err,parent_frame_agreement=agree,nr=O.n,harmonics=O.k,accepted=0,history=[])
    def save():
        np.savez_compressed(OUT+"-checkpoint.npz",controls=np.asarray(maps_y),whole_squared_lipschitz_bounds=np.asarray(bounds),
            parent_world=x,parent_circumference=H.coeff,grid=O.n,harmonics=O.k,radial_interval=np.array([O.a,O.b]))
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
    trust=.009
    for it in range(30):
        before=maxstats([v.price() for v in banks]);dy,info=maps.step(O,banks,trust)
        row=dict(before=before,linear=info,trials=[]);rec["history"].append(row)
        if it==0:rec["parent_stats"]=before;save()
        if dy is None:
            trust*=.55
            if trust<.00015:break
            continue
        L=O.bound(dy);maxalpha=min(1.,.78/max(1.e-10,L));best=None
        for f in (1.,.70,.45,.25,.125,.0625,.03125):
            alpha=f*maxalpha;y=alpha*dy
            stats=maxstats([v.price(v.trial(y)) for v in banks])
            row["trials"].append(dict(alpha=alpha,**stats))
            score=stats["peak"]+.12*stats["rms"]
            if score<before["peak"]+.12*before["rms"]-8.e-7 and (best is None or score<best[0]):
                best=(score,alpha,y,stats)
        if best is None:
            trust*=.53;save()
            if trust<.00015:break
            continue
        _,alpha,y,stats=best;exact=O.exact_squared_bound(y)
        for v in banks:v.accept(y)
        maps_y.append(y);bounds.append(exact);rec["accepted"]+=1;row.update(alpha=alpha,actual=stats,bound_sq=exact)
        print("ACCEPTED ACTUAL RADIAL AND ANGULAR MATERIAL MAP",it,alpha,json.dumps(stats),flush=True)
        trust=min(.016,trust*(1.18 if alpha>.30 else .90));save()
    # Inspect all angles, including the anchored two-mirror rays, on a genuinely independent sampling.
    nodes=p.d.nodes;rad=np.unique(np.r_[(3*nodes[:-1]+nodes[1:])/4,(nodes[:-1]+3*nodes[1:])/4,
        np.linspace(0,p.D,147),.565068493,2.58267123,.728938356,p.D,p.total-.38*p.ri]);rad=rad[rad<p.total]
    nu=512;peak=[-1.e50,-1.e50];loc=np.zeros((2,2));ssum=0.;num=0;minjac=np.inf
    for i in range(0,len(rad),8):
        B=regular(O,H,W,x,rad[i:i+8],nu,True)
        for y in maps_y:B.accept(y)
        _,_,logs=B.price(full=True);sides=np.c_[-logs[:,0],logs[:,1]]
        for k in (0,1):
            j=int(np.argmax(sides[:,k]))
            if sides[j,k]>peak[k]:peak[k]=float(sides[j,k]);loc[k]=[B.s[j],B.u[j]]
        ssum+=float(np.sum(logs**2));num+=logs.size;minjac=min(minjac,float(np.linalg.det(B.j).min()))
    rec["held"]=dict(radial=len(rad),angular=nu,relative_log_branches=peak,sites=loc.tolist(),rms=float(np.sqrt(ssum/num)),
            minimum_sampled_J=minjac,minimum_jacobian_of_all_layers=float(H.chart.low*np.prod((1-np.sqrt(bounds))**2)))
    rec.update(complete=True,seconds=time.perf_counter()-begin);save()
    print("COMPLETE TWO-COORDINATE CAP MATERIAL REGISTRATION",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
