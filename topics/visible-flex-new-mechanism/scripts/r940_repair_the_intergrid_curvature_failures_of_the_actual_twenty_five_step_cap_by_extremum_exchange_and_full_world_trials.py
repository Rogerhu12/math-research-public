"""Repair actual fine-grid focal violations of the complete cap, retaining hard traces and the free radial tensor."""
from pathlib import Path
import json,time
import numpy as np
import r940_extend_the_two_physical_equal_length_axis_profiles_over_the_entire_current_shoulder_cap_and_reprice_its_free_radial_metric as original
import r940_evaluate_the_actual_twenty_five_step_cap_between_nodes_and_exchange_the_genuine_extreme_focal_sites as between

local = original.local
solve = local.solve
cap = local.cap
OUT = "whole-cap-after-exchanging-the-original-off-grid-curvature-maxima"


def combined(*stats):
    r = dict(stats[0])
    for s in stats[1:]:
        for k,v in s.items():
            if k in ("focal","ordinary","opposite","peak","rms","diameter"):
                r[k] = max(r.get(k,0.),v)
    return r


def envelope(mx):
    return dict(focal=max(mx[0][0],mx[1][0]),peak=max(mx[2][0],mx[3][0]))


def jets_stats(sh,pts):
    return dict(focal=float(1.01*abs(sh["k"]).max()),peak=float(abs(sh["log"]).max()),
                rms=float(np.sqrt(np.mean(sh["log"]**2))),diameter=float(2*np.linalg.norm(sh["w"][:,0],axis=1).max()),
                minimum_rank=float(sh["rank"].min()))


def score(r):
    return (18*max(0.,solve.risk(r)-.993)+6*max(0.,r["diameter"]-10.075)
            +.55*r["peak"]+.3*r["rms"])


def refined(dense,points,sh,x):
    raw = dense.centers(sh)
    s,u=points.refine(raw[:,0],raw[:,1],raw[:,2].astype(int),x,.018,np.pi/256,7)
    return s,u


def unique(s,u):
    idx = np.unique(np.round(np.stack((s,u)),decimals=9),axis=1,return_index=True)[1]
    return s[idx],u[idx]


def main(parent_factory=original.Parent,steps=12,carry_held_rolling=False):
    t0=time.perf_counter()
    p=parent_factory()
    d=p.d
    initial_coefficients=p.x.copy()
    x=initial_coefficients.copy()
    state=p.front[1]
    grid=solve.Grid(d,state,np.unique(np.r_[np.linspace(0,d.stop,51),np.linspace(0,1.65,37),
        np.linspace(1.65,1.695,9),d.S-d.ri/2]),64)
    grid.tip+=getattr(p,"tip_bias",0.)
    local.install(grid)
    ordinary_extra=grid.additional_rows
    balls=solve.Grid(d,state,np.unique(np.r_[np.linspace(0,d.stop,38),np.linspace(1.60,1.72,10),d.S-d.ri/2]),128)
    balls.tip+=getattr(p,"tip_bias",0.)
    held_balls=None
    if carry_held_rolling:
        held_balls=solve.Grid(d,state,np.unique(np.r_[np.linspace(0,d.stop,69),np.linspace(1.54,1.79,16),d.S-d.ri*.31]),128)
        held_balls.tip+=getattr(p,"tip_bias",0.)
    points=between.Points(d)
    s=np.unique(np.r_[d.nodes[:-1],(d.nodes[:-1]+d.nodes[1:])/2,np.linspace(0,d.stop,113),
                      np.linspace(0,1.65,72),np.linspace(1.65,1.695,15),d.S-d.ri/2])
    s=s[s<d.S]
    dense=between.Dense(p,s,256)
    probe_s=np.array([.137,.758,1.65,1.671,2.34,d.stop,d.S-d.ri/2])
    probe_i=np.array([0,13,3,9,21,16,4])
    W,h=p.physical(probe_s,64)
    f=points.fields(probe_s,probe_i*np.pi/32);ww,hh=points.value(f,x)
    err=np.max(abs(W[np.arange(len(W)),probe_i]-ww),axis=(0,2))
    if err.max()>2e-6 or abs(h-hh).max()>2e-10:
        raise ArithmeticError(("actual Fourier and compact physical parent disagreement",err.tolist()))
    rec=dict(complete=False,parent_run=getattr(p,"parent_run",48293064464),parent_steps=getattr(p,"parent_steps",25),accepted=0,history=[],
             independent_pair_evaluation_world_jet_max_errors=err.tolist(),retained_previous_actual_features=len(d.feature),
             original_dense_radial_points=len(s),original_dense_angular_stations=256,old_target_coefficients_locked=False)
    reta=np.empty((0,2));trust=.032
    def save():
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",accepted_coefficients=x,original_coefficients=initial_coefficients,
               exact_local_features=p.features,new_steps=rec["accepted"],retained_extreme_pairs=reta)
    for it in range(steps):
        sh,cl,pair,st=grid.geometry(x)
        bs,bc,bp,bt=balls.geometry(x)
        ww,hh=dense.value(x)
        ch=dense.shell((ww,hh))
        a,b=refined(dense,points,ch,x)
        a,b=unique(np.r_[a,reta[:,0]],np.r_[b,reta[:,1]])
        bank,rows,mx=between.to_rows(points,a,b,x)
        shsummary=jets_stats(ch,dense)
        held_extras=[]
        if held_balls is not None:
            hs,hc,hp,ht=held_balls.geometry(x)
            held_extras=[(cap.foot_row(d,hs,held_balls.B,hc,y),1,y[0]) for fam in hp for y in fam[:32]]
            bt=combined(bt,ht)
        st=combined(st,bt,shsummary,envelope(mx))
        if not it:
            rec.update(initial=st,initial_maxima_rates_depths_angles=mx,retained_global_start=local.measures(grid,sh))
            print("TRUE PARENT BEFORE OFF-GRID FOCAL REPAIR",st,mx,flush=True)
        # Keep the strongest newly localized and older peaks of both signs and both spectral directions.
        pv=points.costs(a,b,x)
        keep=np.unique(np.concatenate([np.argsort(pv[:,k])[-28:] for k in range(4)]))
        reta=np.stack((a[keep],b[keep]),axis=1)
        further=[(cap.foot_row(d,bs,balls.B,bc,y),1,y[0]) for fam in bp for y in fam[:24]]
        grid.additional_rows=lambda part:ordinary_extra(part)+rows+further+held_extras
        dx,solver=solve.propose(grid,x,sh,cl,pair,st,trust)
        row=dict(solver=solver,old=st,old_maxima=mx,trials=[]);rec["history"].append(row);save()
        if dx is None:
            trust*=.55
            if trust<.003:break
            continue
        W1,H1=dense.value(x+dx);dW,dH=W1-ww,H1-hh
        w0,h0=points.value(bank,x);w1,h1=points.value(bank,x+dx)
        found=[]
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=dict(alpha=alpha)
            row["trials"].append(trial)
            try:
                qt=dense.shell((ww+alpha*dW,hh+alpha*dH))
                site=cap.shell((w0+alpha*(w1-w0))[:,None],h0+alpha*(h1-h0),a,d.S)
                site_stats=jets_stats(site,None)
                env=combined(jets_stats(qt,dense),{k:site_stats[k] for k in ("focal","peak")})
                trial["fine_focal"]=env["focal"];trial["fine_peak"]=env["peak"]
                if env["focal"]>st["focal"]+.002 or env["peak"]>st["peak"]+.12:continue
                nxt=x+alpha*dx
                work=grid.geometry(nxt)[-1];finer=balls.geometry(nxt)[-1]
                if held_balls is not None:finer=combined(finer,held_balls.geometry(nxt)[-1])
                merged=combined(work,finer,env)
                trial["full_work"]=merged
                if merged["diameter"]>10.0999 or solve.risk(merged)>solve.risk(st)+.001:continue
                if score(merged)<score(st)-2e-5:
                    found.append((score(merged),alpha,merged))
            except (ArithmeticError,np.linalg.LinAlgError) as e:trial["failure"]=str(e)
        accepted=None
        for _,alpha,merged in sorted(found):
            nxt=x+alpha*dx
            qt=dense.shell((ww+alpha*dW,hh+alpha*dH))
            na,nb=refined(dense,points,qt,nxt)
            qq=points.costs(na,nb,nxt)
            peaks=[[float(qq[j,k]),float(na[j]),float(nb[j])] for k,j in enumerate(qq.argmax(axis=0))]
            actual=combined(merged,envelope(peaks))
            if actual["diameter"]<=10.0999 and solve.risk(actual)<=solve.risk(st)+.001 and score(actual)<score(st)-2e-5:
                accepted=(alpha,nxt,actual,peaks)
                break
        if accepted is None:
            trust*=.5;save()
            if trust<.003:break
            continue
        alpha,x,actual,peaks=accepted
        rec["accepted"]+=1
        row.update(actual_alpha=alpha,actual=actual,new_maxima=peaks)
        print("ACCEPTED AFTER FRESH OFF-GRID FOCAL SEARCH",it,alpha,actual,peaks,flush=True)
        trust=min(.07,trust*(1.2 if alpha>=.25 else .86));save()
    del dense,balls
    p.x=x
    held_s=np.unique(np.r_[d.nodes[:-1],(3*d.nodes[:-1]+d.nodes[1:])/4,
        (d.nodes[:-1]+3*d.nodes[1:])/4,np.linspace(0,d.stop,181),d.S-d.ri*.31])
    held_s=held_s[held_s<d.S]
    best=np.array([-1.]*4)
    who=np.zeros((4,2));maxD=0.;minA=float("inf");sumlog=0.;nn=0
    for j in range(0,len(held_s),11):
        sub=held_s[j:j+11];w,h=p.physical(sub,512)
        form=cap.shell(w,h,sub,d.S)
        val=np.c_[1.01*abs(form["k"]),-form["log"][:,0],form["log"][:,1]]
        jj=np.argmax(val,axis=0)
        for k,i in enumerate(jj):
            if val[i,k]>best[k]:
                best[k]=val[i,k];who[k]=[sub[i//512],2*np.pi*(i%512)/512]
        maxD=max(maxD,2*np.linalg.norm(w[:,:,0],axis=-1).max());minA=min(minA,form["rank"].min())
        sumlog+=np.sum(form["log"]**2);nn+=form["log"].size
    fh=solve.Grid(d,state,np.unique(np.r_[np.linspace(0,d.stop,69),np.linspace(1.54,1.79,16),d.S-d.ri*.31]),128)
    fh.tip+=getattr(p,"tip_bias",0.)
    held=fh.geometry(x)[-1]
    rec.update(complete=True,independent_full_angle=512,independent_radial=len(held_s),
       independent_focal_both_and_log_both=best.tolist(),independent_extreme_points=who.tolist(),
       independent_rms=float(np.sqrt(sumlog/nn)),independent_full_sample_D=float(maxD),
       independent_min_rank=float(minA),independent_rolling_and_comparison=held,
       final_true_global_measures=local.measures(grid,grid.geometry(x,False)[0]),wall_seconds=time.perf_counter()-t0)
    save();print("COMPLETE INDEPENDENT CURVATURE EXCHANGE",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
