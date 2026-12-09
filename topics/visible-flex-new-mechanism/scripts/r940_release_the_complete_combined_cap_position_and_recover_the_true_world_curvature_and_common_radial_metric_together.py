"""Select and continue actual combinations of the two returned full caps."""
from pathlib import Path
import json,time
import numpy as np
import r940_combine_the_saved_37th_world_and_the_actual_common_arclength_axis_positions_as_one_clamped_cap_with_all_six_derivatives as shapes
import r940_repair_the_intergrid_curvature_failures_of_the_actual_twenty_five_step_cap_by_extremum_exchange_and_full_world_trials as exchange
old=shapes.old;cap=old.cap
OUT="joined-actual-arc-cap-and-37-world-with-released-radial-metric"


def guess(W,s,S):
    v=old.previous.geom(W,S-s)
    if v is None:return None
    G,n,k,rank=v
    diag=np.diagonal(G,axis1=2,axis2=3)
    h=.25*np.log(diag.max(axis=1)*diag.min(axis=1))
    a=np.exp(-h)
    log=np.log(np.linalg.eigvalsh(a[:,None,:,None]*G*a[:,None,None,:]))
    return dict(peak=float(abs(log).max()),rms=float(np.sqrt(np.mean(log*log))),focal=float(1.01*abs(k).max()),
            diameter=float(2*np.linalg.norm(W[:,:,0],axis=-1).max()),min_rank=float(rank.min()))


def shape_score(r):
    return 3.0*max(0.,r["focal"]-.989)+r["peak"]+.65*r["rms"]+10*max(0.,r["diameter"]-10.069)


def make():
    bank=shapes.Merger();p=bank.p
    s=np.unique(np.r_[p.d.nodes[:-1],np.linspace(0,p.D,82),p.total-p.ri/2]);s=s[s<p.total]
    nu=128;W25,W37=bank.combine_grid(s,nu)
    ss=np.repeat(s,nu);uu=np.tile(2*np.pi*np.arange(nu)/nu,len(s))
    rec=[]
    programs=list(dict.fromkeys((bank.tested["program"],0,min(3,len(bank.profiles)-1))))
    for j in programs:
        profile=bank.profiles[j]
        for drop,width in ((1.,1.25),(1.,1.85),(.65,1.25)):
            A=profile.correction(ss,uu,W25.reshape(-1,6,3),drop,width).reshape(W25.shape)
            for alpha in (.32,.50,.66,.75,.88,1.):
                for beta in (0.,.25,.5,.75,1.):
                    W=W25+alpha*A+beta*(W37-W25);r=guess(W,s,p.total)
                    if r is not None and r["diameter"]<=10.095:
                        rec.append((shape_score(r),dict(program=j,drop=drop,width=width,alpha=alpha,beta=beta),r))
    if not rec:raise ArithmeticError("no complete regular candidate in the physical diameter window")
    rec.sort(key=lambda q:q[0]);short=rec[:6]
    for a in (.5,.75,1.):
        rows=[v for v in rec if v[1]["alpha"]==a]
        if rows and rows[0] not in short:short.append(rows[0])
    selected=None;actuals=[]
    fit=np.linspace(0,p.D,67);qp=old.Sample(p,s,nu)
    tip25=float(p.physical(np.array([p.total]),4)[0][0,0,0,1])
    p.x=bank.parent37
    try:tip37=float(p.physical(np.array([p.total]),4)[0][0,0,0,1])
    finally:p.x=bank.parent25
    for _,cfg,cheap in short:
        j=cfg["program"];a=cfg["alpha"];b=cfg["beta"];dr=cfg["drop"];wd=cfg["width"]
        W=bank.combined_parent(s,nu,bank.profiles[j],a,b,dr,wd)
        wf=bank.combined_parent(fit,nu,bank.profiles[j],a,b,dr,wd)
        g=old.previous.geom(wf,p.total-fit)[0]
        target=shapes.smooth_target(fit,g,p.d)
        tf=target(np.minimum(s,p.D));tf[s>=p.D]=np.log(p.flat)
        sh=cap.shell(W,tf,s,p.total)
        tip=tip25+b*(tip37-tip25)+a*(bank.profiles[j].record["height"]-tip25)
        q,_=qp.exact(W,tip)
        q.update(actual_target_peak=float(abs(sh["log"]).max()),actual_target_rms=float(np.sqrt(np.mean(sh["log"]**2))))
        q["score"]=4*max(0,max(q[k] for k in ("focal","ordinary","opposite"))-.995)+q["actual_target_peak"]+.45*q["actual_target_rms"]
        actuals.append(dict(settings=cfg,whole=q))
        if q["diameter"]<=10.095 and (selected is None or q["score"]<selected[0]):
            selected=(q["score"],cfg,q,target)
    if selected is None:raise ArithmeticError("no true complete cap was in the diameter guard")
    _,cfg,q,target=selected
    orig=bank.parent25+cfg["beta"]*(bank.parent37-bank.parent25);orig[p.d.nw:]=0.
    meta=dict(source_parents=[48295763007,48296948425],number_of_admissible_combinations=len(rec),
        selected=cfg,selected_actual=q,shortlisted=actuals,common_radial_target_count=len(fit))
    Path(OUT+"-canonical-base.json").write_text(json.dumps(meta,separators=(",",":")))
    np.savez_compressed(OUT+"-canonical-base.npz",settings_json=json.dumps(cfg),original_coefficients=orig,
        metric_nodes=target.x,metric_bernstein=target.c,timed_profile_json=json.dumps(bank.profiles[cfg["program"]].record))
    print("ACTUAL TWO-PARENT COMPLETE POSITION AND ONE RADIAL METRIC",json.dumps({k:v for k,v in meta.items() if k!="shortlisted"}),flush=True)
    return shapes.MixedParent(bank,cfg,target,orig)


if __name__=="__main__":
    exchange.OUT=OUT
    exchange.main(parent_factory=make,steps=12,carry_held_rolling=True)
