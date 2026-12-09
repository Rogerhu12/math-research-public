"""Recover the joined physical cap and price complete positive radial and angular material charts."""
from pathlib import Path
import json,time
import numpy as np
from scipy.interpolate import BPoly
import r940_build_two_positive_cumulative_cap_coordinates_with_exact_periods_fixed_boundary_neighborhoods_and_all_inverse_two_jets as clocks
import r940_combine_the_saved_37th_world_and_the_actual_common_arclength_axis_positions_as_one_clamped_cap_with_all_six_derivatives as shapes

OUT="positive-material-clocks-on-the-complete-joined-cap"
JOIN="joined-actual-arc-cap-and-37-world-with-released-radial-metric"
cap=shapes.cap


def restore():
    [m]=list(Path("actual-joined").rglob(JOIN+"-canonical-base.npz"))
    [xfile]=list(Path("actual-joined").rglob(JOIN+"-checkpoint.npz"))
    [report]=list(Path("actual-joined").rglob(JOIN+".json"))
    r=json.loads(report.read_text())
    if not r["complete"]:raise ValueError("the joined parent did not complete")
    with np.load(m) as f:
        settings=json.loads(str(f["settings_json"]));target=BPoly(f["metric_bernstein"],f["metric_nodes"])
    with np.load(xfile) as f:
        x=f["accepted_coefficients"];count=int(f["new_steps"])
    if count!=r["accepted"]:raise ValueError("the complete parent and its actual coefficients disagree")
    return shapes.MixedParent(shapes.Merger(),settings,target,x),r


def field(points,x,s,u):
    out=[]
    for i in range(0,len(s),64):
        sl=slice(i,i+64)
        out.append(points.value(points.fields(s[sl],u[sl]),x)[0])
    return np.concatenate(out)


def solve_angle_speeds(obj,points,base,alpha):
    gs,gu=base.radial_nodes,base.angle_nodes
    nw=len(gu);wr,_=obj.physical(gs,nw)
    vr=np.linalg.norm(wr[:,:,1],axis=-1)
    scale=np.exp(np.log(vr).mean(axis=1))[:,None]
    raw=(vr/scale)**alpha
    first=clocks.PositiveClocks(base,raw,np.ones_like(raw))
    sig=np.repeat(gs,nw);u=np.tile(gu,len(gs))
    orig=first.inverse_r(sig,u)
    sw,ds,du=first.eval_r(orig,u)
    w=field(points,obj.x,orig,u)
    wt=w[:,2]-w[:,1]*((du/ds)[:,None])
    circum=np.linalg.norm(wt,axis=1).reshape(len(gs),nw)
    if min(circum.ravel())<=1e-9:raise ArithmeticError("a material ring has lost rank")
    return raw,circum/np.exp(np.log(circum).mean(axis=1))[:,None]


class Physical:
    def __init__(self,p,s,nu):
        self.s=np.repeat(s,nu);self.u=np.tile(2*np.pi*np.arange(nu)/nu,len(s));self.S=p.total
        self.nu=nu;self.p=p
        self.w=np.concatenate([p.physical(s[i:i+6],nu)[0] for i in range(0,len(s),6)]).reshape(-1,6,3)
        self.hard_R=1.01

    def tangents(self,clock):
        sig,q,J,_=clock.full(self.s,self.u)
        inv=np.linalg.inv(J)
        w=np.einsum("nia,nic->nac",inv,self.w[:,1:3])
        w[:,1]/=(self.S-sig)[:,None]
        return sig,w@np.swapaxes(w,-1,-2)

    def price(self,clock,fit=None):
        sig,g=self.tangents(clock)
        if fit is None:
            nodes=np.linspace(0,self.p.D,57)
            edges=(nodes[:-1]+nodes[1:])/2
            ix=np.digitize(sig,edges)
            group=[]
            for i,si in enumerate(nodes):
                sample=g[ix==i]
                if not len(sample):sample=g[np.argsort(abs(sig-si))[:self.nu]]
                group.append(sample)
            fit=shapes.smooth_target(nodes,group,self.p.d)
        h=fit(np.minimum(sig,self.p.D));h[sig>=self.p.D]=np.log(self.p.flat)
        sc=np.exp(-h);gg=sc[:,:,None]*g*sc[:,None,:]
        w=np.log(np.linalg.eigvalsh(gg))
        j,k=np.unravel_index(np.argmax(abs(w)),w.shape)
        return dict(peak=float(abs(w[j,k])),rms=float(np.sqrt(np.mean(w*w))),side=int(k),
            material_old=[float(self.s[j]),float(self.u[j])],material_radial_new=float(sig[j]),
            determinant_lower=clock.low), fit


def twojet_check(p,points,clock):
    s=np.array([.017,.114,.387,.749,1.213,1.684,2.233,3.177,p.D+.12]);u=np.array([.23,.32,1.14,1.74,4.01,.99,2.25,5.17,.87])
    w=field(points,p.x,s,u)
    w2,ss,th,J=clock.transformed_six(w,s,u)
    # True principal curvatures in both coordinate systems at identical physical points.
    a=cap.shell(w[:,None],np.zeros((len(s),2)),s,p.total)
    b=cap.shell(w2[:,None],np.zeros((len(s),2)),ss,p.total)
    errs=[float(abs(a["k"]-b["k"]).max()),float(abs(a["N"]-b["N"]).max())]
    direction=np.column_stack((.4*np.cos(u),.6*np.sin(s)))
    h=2e-5
    def dJ(t):
        st=s+t*direction[:,0];ut=u+t*direction[:,1]
        return clock.full(st,ut)[2]
    exact=np.einsum("nkij,nj->nki",clock.full(s,u)[3],direction)
    errs.append(float(abs((dJ(h)-dJ(-h))/(2*h)-exact).max()))
    if max(errs)>2e-6:raise ArithmeticError(("physical curvature or chart Hessian disagreement",errs))
    return errs


def main():
    t0=time.perf_counter()
    p,old=restore();points=shapes.between.Points(p.d)
    base=clocks.Basis(.065,p.D,22,32)
    q=np.unique(np.r_[np.linspace(0,p.D,113),np.linspace(1.61,1.77,17),p.total-p.ri*.51])
    work=Physical(p,q,64)
    rec=dict(complete=False,physical_parent=48298172390,parent_additional_updates=old["accepted"],trials=[])
    controls={};best=None
    for alpha in (0.,.2,.45,.7,1.,1.25):
        raw,circ=solve_angle_speeds(p,points,base,alpha)
        for beta in (-.15,0.,.25,.55,.8,1.,1.3):
            ch=clocks.PositiveClocks(base,raw,circ**beta)
            stats,target=work.price(ch)
            rec["trials"].append(dict(alpha=alpha,beta=beta,**stats))
            if alpha==0 and beta==0:rec["identity_with_free_fitted_target"]=stats
            score=stats["peak"]+.18*stats["rms"]
            controls[(alpha,beta)]=(ch,target)
            if best is None or score<best[0]:best=(score,alpha,beta)
    chosen=sorted(rec["trials"],key=lambda r:r["peak"]+.18*r["rms"])[:4]
    if not any(x["alpha"]==0 and x["beta"]==0 for x in chosen):
        chosen.append(next(x for x in rec["trials"] if x["alpha"]==0 and x["beta"]==0))
    fine=np.unique(np.r_[p.d.nodes[:-1],np.linspace(0,p.D,218),p.total-p.ri*.37]);fine=fine[fine<p.total]
    held=Physical(p,fine,256);ind=[]
    best=None
    for config in chosen:
        key=config["alpha"],config["beta"];ch,target=controls[key]
        z,_=held.price(ch,target);ind.append(dict(alpha=key[0],beta=key[1],**z))
        score=z["peak"]+.18*z["rms"]
        if best is None or score<best[0]:best=(score,key,z)
    _,key,z=best;ch,target=controls[key]
    rec.update(complete=True,independent=ind,selected=key,selected_actual=z,
        whole_position_and_normal_invariance=twojet_check(p,points,ch),
        future_reconstruction="apply the two strictly monotone normalized B-spline clocks to the exact restored parent",
        independent_material_sites=len(held.s),wall_seconds=time.perf_counter()-t0)
    np.savez_compressed(OUT+".npz",radial_speed_coefficients=ch.rho,angular_speed_coefficients=ch.nu,
        radial_range=[base.a,base.b],basis_shape=[22,32],target_knots=target.x,target_bernstein=target.c,selected_parameters=key)
    Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
    print("COMPLETE POSITIVE MATERIAL CLOCKS AND TRUE TENSOR ON INDEPENDENT CAP",json.dumps({k:v for k,v in rec.items() if k!="trials"}),flush=True)


if __name__=="__main__":
    main()
