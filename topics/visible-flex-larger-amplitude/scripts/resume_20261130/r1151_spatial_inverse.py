"""Whole-grid exchange Gauss--Newton on a fixed F0. Every trial is a real field."""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import solve
from r1151_thick_dwell_sphere import World as Donor
from r1151_spatial_channel_words import Plan,World
from r1151_whole_gram_response import phases,scan,selected,directional_rows

def physical_score(report,penalty):
    a=report["extrema"]
    k=a["principal"]["value"]
    ar=a["area_ratio"]["value"]
    return (a["operator"]["value"]+penalty*max(0.,k/1.01-1.)**2+
            penalty*max(0.,.98-ar)**2)


def evaluate(plan,z,sp,target,training=True):
    w=World(plan,z,sp["order"])
    ts=phases(sp["training_phases"] if training else sp["validation_phases"])
    nr,nq=sp["radial"],sp["angular"]
    a,sec,hits,n=scan(w,target,ts,nr,nq,second=True,
                      collect=(sp["per_chart"] if training else 0),
                      keep_sections=not training)
    return w,{"extrema":a,"charts":sec,"sample_count":n,"phase_count":len(ts)},hits


def directions(w,target,hits,sp):
    rows,res,J,f=directional_rows(w,target,selected(hits,sp["active_stations"]))
    peak=max(float(np.max(np.abs(f))),1.e-12)
    scale=np.sqrt(np.max(rows**2,axis=0)+1.e-30)
    impact=np.abs(J.T@(np.sign(f)*(np.abs(f)/peak)**5))
    # The scale floor retains physical units on weak columns.
    score=impact/np.maximum(scale,1.e-7)
    active=np.argsort(-score)[:min(sp["active_controls"],w.plan.n)]
    active=np.unique(np.r_[active,0])
    scales=np.maximum(scale[active],peak*.02)
    jj=J[:,active]/scales[None,:]
    rr=rows[:,active]/scales[None,:]
    # Unknown y has units of relative Gram divided by current peak.
    normalized=f/peak
    count=len(active)
    lim=np.minimum(1.5,sp["coefficient_step"]*scales/peak)
    bound=[(-float(b),float(b)) for b in lim]
    ep=np.ones((len(f),1))
    mat=np.vstack((np.column_stack((jj,-ep)),np.column_stack((-jj,-ep))))
    opt=linprog(np.r_[np.zeros(count),1.],A_ub=mat,
                b_ub=np.r_[-normalized,normalized],bounds=bound+[(0.,None)],method="highs")
    ds=[]
    if opt.success and np.all(np.isfinite(opt.x)):
        d=np.zeros(w.plan.n); d[active]=opt.x[:-1]*peak/scales
        ds.append(("spectral-exchange",d))
    # An independent damped normal equation retains the whole mixed row
    # even at a repeated eigenvalue or after an unsuccessful exchange solve.
    weight=.025+np.minimum(1.,np.abs(res/peak))**2
    weighted=rr*np.sqrt(weight)[:,None]
    lhs=weighted.T@weighted+sp["ridge"]*np.eye(count)
    rhs=-(weighted.T@(np.sqrt(weight)*res/peak))
    try:
        y=solve(lhs,rhs,assume_a="pos")
    except np.linalg.LinAlgError:
        y=np.linalg.lstsq(lhs,rhs,rcond=1.e-12)[0]
    dz=np.zeros(w.plan.n)
    dz[active]=peak*np.clip(y,-lim,lim)/scales
    ds.append(("all-three-physical-rows",dz))
    return ds,{"chosen_real_columns":active.astype(int).tolist(),
               "actual_control_count":w.plan.n,"active_matrix_rows":int(rows.shape[0]),
               "spatial_exchange":str(opt.message),"linear_peak":peak}


def solve_stage(plan,z,sp,callback=None):
    target=Donor(sp["order"])
    w,report,hits=evaluate(plan,z,sp,target)
    score=physical_score(report,sp["curvature_penalty"])
    history=[]
    for it in range(sp["iterations"]):
        ds,stat=directions(w,target,hits,sp)
        best=(score,None,None,None,None,None)
        trials=[]
        for name,dz in ds:
            for rate in sp["line_steps"]:
                v=np.clip(z+rate*dz,-sp["coefficient_bound"],sp["coefficient_bound"])
                vw,vr,vh=evaluate(plan,v,sp,target)
                vs=physical_score(vr,sp["curvature_penalty"])
                trials.append({"method":name,"rate":float(rate),"score":float(vs),
                               "gram":vr["extrema"]["operator"]["value"],
                               "principal":vr["extrema"]["principal"]["value"]})
                if vs<best[0]:
                    best=(vs,v,vw,vr,vh,(name,float(rate)))
                if vs<score*(1.-.001): break
        stat.update({"iteration":it,"start":score,"selected":best[5],"actual_trials":trials})
        history.append(stat)
        if callback: callback(stat)
        if best[1] is None:
            # Keep the physical incumbent. Continue the original iteration budget
            # with another set of true off-axis columns by varying active coverage.
            sp=dict(sp)
            sp["active_controls"]=min(plan.n,sp["active_controls"]+12)
            sp["active_stations"]+=17
            continue
        score,z,w,report,hits=best[:5]
    w,validation,_=evaluate(plan,z,sp,target,training=False)
    return z,{"initial_target":target.identity(),
              "independent_whole_grid":validation,"training":report,
              "score":score,"iterations":history}
