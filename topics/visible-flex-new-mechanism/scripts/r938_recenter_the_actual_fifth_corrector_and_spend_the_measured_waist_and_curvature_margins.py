"""Continue the fourth accepted physical fifth-level state on its own measured geometry.

The old transverse secant lost sensitivity on four measured steps. The new
one is a normed current fifth gradient after removing the cubic and selected
active geometry rows. Actual physical correctors/inequalities are tested on
each coefficient independently at two tolerances. Prior root searches are
never repeated. The waist test uses the sampled antipodal chord and an analytic
minimum over angular triangle widths on the specified terminal oval.
"""
import argparse
import json
from pathlib import Path
import time
import traceback
from numpy.polynomial import Polynomial
import numpy as np
from scipy.optimize import linprog,brentq
from scipy.integrate import cumulative_trapezoid
import r938_track_the_measured_conditional_fifth_zero_and_repair_the_old_waist_window as prev

ref=prev.ref
PARENT="305ef8aa55dff9e9b0651ab90b88e4f32041e38e068a34e2612a992e2857fb7f"
LAST="21f755ab0b6653ed22d521e5f805391327bd731123ff2e7789b74cd77e001713"
# The established conditional old waist lower bound .718175 can only support
# D < .718175/.3 on this route. Preserve some numerical room for the true D.
DCAP=2.391
WINDOW_MARGIN=.00035


def stations(m,sub):
    return np.concatenate([np.linspace(p[0],p[1],sub+1)[int(i!=0):] for i,p in enumerate(m.parts)])


def geometry_and_windows(m,paths,d,dd,sub):
    """Use the same one physical path and grid as the authenticated reference.

    Keep the original five-bound fields for a direct archive cross-check. The
    diameter/width-normalized window below drives every new finite comparison.
    """
    n=m.family.n
    chi=np.sqrt(d)
    dc=dd/(2*chi)
    coords=[];states=[];qq=[];jj=[]
    for i,part in enumerate(m.parts):
        l,r,w,q,*_=part
        tt=np.linspace(0.,1.,sub+1)
        if i:tt=tt[1:]
        for t in tt:
            coords.append(l+(r-l)*t);states.append(paths[i](t))
            qq.append(q(t));jj.append(ref.qjac(part,t))
    s=np.asarray(coords)
    state=np.asarray(states)
    y,v=state[:,:2].T
    u,up=state[:,ref.local.SIZE:ref.local.SIZE+2].T
    q=np.asarray(qq);jq=np.asarray(jj)
    a,b,c=state[:,ref.local.SIZE+2:].reshape(-1,3,n).transpose(1,0,2)
    if min(y)<=0 or not np.isfinite(state).all():
        raise ValueError("Lost a positive regular inverse core")
    dy=u[:,None]*a-y[:,None]*b
    dv=up[:,None]*a-v[:,None]*b
    du=u[:,None]*b-y[:,None]*c
    p=1/y;dp=-dy/y[:,None]**2
    z=ref.HEIGHT+chi*u/y
    dz=(u/y)[:,None]*dc+chi*(du/y[:,None]-(u/y**2)[:,None]*dy)
    vel=d+v*v;dvel=dd+2*v[:,None]*dv
    kc=chi*y/np.sqrt(vel)
    dkc=kc[:,None]*(dc/chi+dy/y[:,None]-.5*dvel/vel[:,None])
    factor=chi*y**3/vel**1.5
    kr=q*factor
    dkr=kr[:,None]*(dc/chi+3*dy/y[:,None]-1.5*dvel/vel[:,None])+factor[:,None]*jq
    radius=np.hypot(p,z)
    dr=(p[:,None]*dp+z[:,None]*dz)/radius[:,None]
    pole=z[-1]+(1-v[-1]/y[-1])/chi
    dpole=(dz[-1]-(dv[-1]/y[-1]-v[-1]*dy[-1]/y[-1]**2)/chi
           -(1-v[-1]/y[-1])*dc/d)
    radius=np.r_[radius,abs(pole),np.hypot(1.,ref.HEIGHT)]
    dr=np.vstack((dr,np.sign(pole)*dpole,np.zeros(n)))
    curvature=np.r_[kc,kr,-kr,chi,1.]
    dk=np.vstack((dkc,dkr,-dkr,dc,np.zeros(n)))
    use=np.flatnonzero(s>=m.family.floor-1e-14)
    x=s[use]
    if abs(x[0]-m.family.floor)>2e-13:
        raise ArithmeticError("First physical weak-window label is absent")
    def integ(values):
        return cumulative_trapezoid(values,x,axis=0,initial=0.)
    speed=np.sqrt(vel)/y**2
    dspeed=speed[:,None]*(.5*dvel/vel[:,None]-2*dy/y[:,None])
    J=integ((p*speed)[use])
    dJ=integ((dp*speed[:,None]+p[:,None]*dspeed)[use])
    g=speed[use]/p[use]**2
    dg=dspeed[use]/p[use,None]**2-2*g[:,None]*dp[use]/p[use,None]
    Xi=integ(J*g)
    dXi=integ(dJ*g[:,None]+J[:,None]*dg)
    TV=integ((abs(v)/y**2)[use])
    dTV=integ((np.sign(v[:,None])*dv/y[:,None]**2-
               2*abs(v[:,None])*dy/y[:,None]**3)[use])
    wc=d*y**3/(5*vel**2)
    lhs=wc*q
    dlhs=wc[:,None]*jq+lhs[:,None]*(dd/d+3*dy/y[:,None]-2*dvel/vel[:,None])
    excess=lhs[use]-.040625-5*TV-20*Xi/.60**2
    de=dlhs[use]-5*dTV-20*dXi/.60**2
    im=int(np.argmax(excess))
    ic=int(np.argmin(abs(x-m.family.old_cut)))
    if abs(x[ic]-m.family.old_cut)>2e-12:
        raise ArithmeticError("Old one-fifth shoulder window is missing")
    surf=dict(D=2*max(radius),kappa=max(curvature),thickness_product=2*max(radius)*max(curvature)/10,
              conditional_old_oval_lower=.718175/(2*max(radius)),
              max_old_waist_weak_excess=float(excess[im]),max_excess_s=float(x[im]),
              old_one_fifth_excess=float(excess[ic]),physical_old_cut=float(integ(speed[use])[ic]),
              worst_window=dict(q=float(q[use[im]]),pK_over_5=float(lhs[use[im]]),
                                variation=float(TV[im]),Xi=float(Xi[im])),
              old_window=dict(q=float(q[use[ic]]),pK_over_5=float(lhs[use[ic]]),
                              variation=float(TV[ic]),Xi=float(Xi[ic])),
              min_Y=min(y),pole=pole,canonical_nodes=len(s),negative_K_prefix=float(min(q[use[:ic+1]])))
    # Use B=10/d0, with an actual sampled chord d0=2*max(radius).
    # Differentiating at fixed radius first keeps ties in the diameter visible.
    tau=float(np.max(radius))
    if tau<1:raise ArithmeticError("The unit waist diameter has disappeared")
    B=5/tau
    a_oval,b_oval=1.10,.035
    C=2*b_oval/a_oval
    P=4*B*Xi/a_oval**2
    if np.any(P<0):raise ArithmeticError("Negative physical two-Codazzi kernel")
    disc=np.sqrt(P*(P+2*C))
    F=.5*(P+C+disc)
    Fp=np.zeros_like(P)
    pos=P>0
    Fp[pos]=.5*(1+(P[pos]+C)/disc[pos])
    # On the inlet P and its material derivative are identically zero.
    if np.any(~pos & (x!=x[0])) or np.any(dXi[~pos]!=0):
        raise ArithmeticError("Unexpected zero or moving origin in the angular primitive")
    opt=tau*lhs[use]-B*TV-F
    dopt_fixed=tau*dlhs[use]-B*dTV-(Fp*(4*B/a_oval**2))[:,None]*dXi
    dopt_dtau=lhs[use]+B*TV/tau+Fp*P/tau
    old_at_D=tau*lhs[use]-.040625-B*TV-4*B*Xi/.60**2
    old_from_receipt=(tau-1/tau)*lhs[use]+(excess+.040625)/tau-.040625
    if np.max(abs(old_at_D-old_from_receipt)/(1+abs(old_at_D)))>2e-12:
        raise ArithmeticError("The diameter reconstruction of the archived test changed")
    if np.any(opt+2e-12*(1+abs(old_at_D))<old_at_D+.040625-.0347):
        raise ArithmeticError("The optimized oval test lost its fixed-width comparison")
    top=int(np.argmax(opt))
    def at(k):
        # h=1-sqrt(1-(omega/a)^2); omega tends to zero at the inlet.
        h=2*P[k]/(P[k]+disc[k]) if P[k]>0 else 0.
        return dict(s=float(x[k]),omega=float(a_oval*np.sqrt(h*(2-h))),
                    pK=float(5*lhs[use[k]]),TV=float(TV[k]),Xi=float(Xi[k]),
                    B=B,P=float(P[k]),optimized=float(opt[k]),old_B5=float(excess[k]),
                    old_at_sampled_diameter=float(old_at_D[k]))
    surf.update(diameter_weak_max=float(opt[top]),diameter_weak_s=float(x[top]),
                diameter_weak_at_old_cut=float(opt[ic]),B_from_sample_D=B,
                optimized_triangle=at(top),optimized_at_old_worst=at(im),
                diameter_active_indices=np.flatnonzero(radius==tau).tolist(),
                sampled_diameter_threshold=True)
    return surf,(radius,dr,curvature,dk,opt,dopt_fixed,dopt_dtau)


def where_curvature(s,geometry_rows):
    rad,dr,kap,dk,w,dw,wr=geometry_rows
    i=int(np.argmax(kap));n=len(s)
    typ,k=divmod(i,n)
    source=("parallel","signed_meridian_positive","signed_meridian_negative")[typ] if typ<3 else ("sphere" if i==3*n else "waist")
    return dict(type=source,s=float(s[k]) if typ<3 else None,index=i,value=float(kap[i]),radius=float(max(rad)))


class AddedRates:
    """Retain all physical old columns, add two-to-three truly compact return-controlled rates."""
    def __init__(self,base,pulses):
        self.floor,self.old_cut,self.nodes=base.floor,base.old_cut,base.nodes.copy()
        self.pulses=np.array(pulses,float);self.n=base.n+len(pulses);self.blocks=[]
        self.gain=np.zeros(self.n)
        for a,b,w,cols in base.blocks:
            xs=np.unique(np.r_[a,self.pulses[(self.pulses>a+2e-14)&(self.pulses<b-2e-14)],b])
            for l,r in zip(xs,xs[1:]):
                u=Polynomial([(l-a)/(b-a),(r-l)/(b-a)]);s=Polynomial([l,r-l]);mid=(l+r)/2
                cc=np.zeros((self.n,6))
                for j,oldrow in enumerate(cols):
                    z=Polynomial(oldrow)(u).coef;cc[j,:len(z)]=z
                for j,(l0,l1,r0,r1) in enumerate(self.pulses,base.n):
                    if l0<mid<l1:z=ref.STEP((s-l0)/(l1-l0))
                    elif l1<=mid<=r0:z=Polynomial([1.])
                    elif r0<mid<r1:z=1-ref.STEP((s-r0)/(r1-r0))
                    else:continue
                    cc[j,:len(z.coef)]=z.coef
                self.blocks.append((l,r,w(u),cc))
                self.gain-=2*(r-l)*(cc@(1/np.arange(1,7)))
        if max(abs(base.gain-self.gain[:base.n]))>4e-9:raise ValueError("The former angle amplitude family changed")
    def point(self,c):
        return ref.Material(self,np.asarray(c))


def select_pulses(s,site,cur,bad,grows,family):
    """Local q changes plus a remote return in a truly measured low-curvature zone."""
    rad,dr,kap,dk,W,dW,wr=grows;n=len(s)
    kline=np.max(np.abs(np.reshape(kap[:3*n],(3,n))),axis=0)
    lo=family.floor;hi=family.blocks[-1][1];span=hi-lo
    centers=[site]
    for val in (cur,bad):
        if val["type"].startswith("signed_meridian") and lo+.008*span<val["s"]<hi-.008*span:
            if all(abs(val["s"]-x)>.014*span for x in centers):centers.append(val["s"])
    pulses=[]
    for z in centers:
        width=min(.016*span,.36*(z-lo),.10*(hi-z))
        if width<=0:continue
        poss=np.flatnonzero((s>=z+3*width)&(s<=hi-3*width))
        if len(poss):
            # Favor a genuinely broad and low baseline curvature band for the return.
            def cost(i):
                width2=min(.06*span,hi-s[i],s[i]-z-2*width)
                nearby=abs(s-s[i])<=width2
                return float(max(kline[nearby]))/(1+3*width2/span)
            i=min(poss[::max(1,len(poss)//80)],key=cost);mid=s[i]
            width2=min(.06*span,hi-mid,mid-z-2*width)
        else:mid=(z+width+hi)/2;width2=(hi-z-width)/3
        if width2>0:pulses.append([z-width,z+width,mid-width2,mid+width2])
    if not pulses:raise ValueError("No actual interior rate can address the returned hot spot")
    return pulses


def unit_transverse(values,Ji,gain,grows):
    """Maximize the true fifth slope under bounded coefficient size.

    Lock the current cubic, A2 and the highest W, curvature, and radius rows
    whenever the physical system leaves a transverse direction. Do not infer
    surjectivity from a normalized singular value.
    """
    rad,dr,k,dk,W,dW,wr=grows;n=len(gain);J=Ji[1]
    iw=int(np.argmax(W)); ir=int(np.argmax(rad))
    # The transverse predictor uses a named active witness. The joint plan
    # below includes every radius majorant and finite reads reselect the true max.
    physical=[Ji[0],gain,dW[iw]+wr[iw]*dr[ir],dk[np.argmax(k)],dr[ir]]
    logs=[]
    for count in (5,4,3,2,1,0):
        raw=np.asarray(physical[:count]).reshape(count,n)
        keep=np.linalg.norm(raw,axis=1)>1e-11
        E=raw[keep]
        if len(E):E=E/np.linalg.norm(E,axis=1)[:,None]
        fit=linprog(-J/max(1,np.max(abs(J))),A_eq=E if len(E) else None,
                    b_eq=np.zeros(len(E)) if len(E) else None,bounds=[(-1.,1.)]*n,method="highs")
        if not fit.success:logs.append([count,fit.message]);continue
        slope=float(J@fit.x);logs.append([count,slope])
        if slope>max(20.,.02*np.max(abs(J))):
            return fit.x,dict(slope=slope,selected_W_and_radius_indices=[iw,ir],physical_rows_requested=count,nonzero_locked_row_indices=np.flatnonzero(keep).tolist(),stages=logs,
                actual_derivatives=[float(v@fit.x) for v in physical],norm=float(max(abs(fit.x))))
    raise ArithmeticError("No adequately transverse measured physical direction: "+str(logs))


def plan(values,Ji,gain,A2,grows,target_window,keep_zero=True):
    rad,dr,kap,dk,W,dW,wr=grows;n=len(gain);rw=max(rad);kw=max(kap)
    R32=values[2];jr=-Ji[0]/A2-R32*gain;rr=[];bb=[];labels=[]
    def add(name,rows,ar=0.,ak=0.,pay=0.,cost=0.,bound=0.):
        mat=np.atleast_2d(rows);z=len(mat);cols=[np.broadcast_to(x,z) for x in (ar,ak,pay,cost)]
        rr.append(np.column_stack((mat,*cols)));bb.extend(np.broadcast_to(bound,z));labels.extend([name]*z)
    # Independent p^0I3 and true Robin amplitudes must both descend. Relaxing
    # the previous numerical design D=2.38 still preserves the conditional macro lower.
    for z,dj in [(values[0],Ji[0]),(R32,jr)]:
        scale=max(.02,abs(z));add("signed cubic",dj/scale,pay=1.,bound=1-z/scale)
        add("signed cubic",-dj/scale,pay=1.,bound=1+z/scale)
    slack=max(W)
    # ar upper-bounds the relative increase of every sampled radius. For a
    # negative partial tau derivative the first current maximizing chord is a
    # lower bound instead. This remains conservative at ties in the linear model.
    ir=int(np.argmax(rad))
    Wbase=dW+np.minimum(wr,0)[:,None]*dr[ir]
    add("optimized witnessed-diameter weak waist",Wbase,ar=rw*np.maximum(wr,0),bound=target_window-W)
    add("positive radius majorant",dr/rw,ar=-1,bound=1-rad/rw)
    add("absolute curvature majorant",dk/kw,ak=-1,bound=1-kap/kw)
    zero=np.zeros(n)
    add("curvature diameter AM-GM",zero,ar=1,ak=1,bound=2*(np.sqrt(.998/(2*rw*kw/10))-1))
    add("conditional macro D",zero,ar=1,bound=DCAP/(2*rw)-1)
    add("rate size",np.eye(n),cost=-1);add("rate size",-np.eye(n),cost=-1)
    if not keep_zero:
        width=max(1.,.1*abs(values[0]))
        j5=Ji[1];j52=-j5/A2-values[3]*gain
        for val,dv,budget in [(values[1],j5,width),(values[3],j52,width/A2)]:
            add("released conditional fifth budget",dv,bound=budget-val)
            add("released conditional fifth budget",-dv,bound=budget+val)
    UB=np.vstack(rr);rhs=np.array(bb);a=Ji[1]/max(1.,np.linalg.norm(Ji[1]))
    eq=np.r_[a,np.zeros(4)][None] if keep_zero else None
    box=[(-.8,.8)]*n+[(-.15,.2),(-.15,.2),(0,1.),(0,.8)]
    def go(obj,bx):
        return linprog(obj,A_ub=UB,b_ub=rhs,A_eq=eq,b_eq=[0.] if keep_zero else None,bounds=bx,method="highs")
    r=go(np.r_[np.zeros(n+2),-1,0],box)
    if not r.success:return None,dict(status=r.message,target_window=target_window)
    best=float(r.x[-2]);box[-2]=(.86*best,1.)
    fit=go(np.r_[np.zeros(n+3),1],box)
    if not fit.success:return None,dict(status=fit.message,target_window=target_window,best=best)
    jc=np.asarray(r.ineqlin.marginals);inds=np.argsort(abs(jc))[-12:][::-1]
    return fit.x[:n],dict(status=fit.message,target_window=target_window,best_cubic_fraction=best,
        chosen_cubic_fraction=float(fit.x[-2]),fifth_row_dual=float(r.eqlin.marginals[0]) if keep_zero else None,
        active_dual=[[labels[i],int(i),float(jc[i])] for i in inds],max_rate=float(fit.x[-1]),
        predicting_weak=float(max(W+dW@fit.x[:n]+wr*(max(rad+dr@fit.x[:n])-rw))),origin_weak=float(slack))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("signed","state","leaf","new","parent","bundle","out"):
        ap.add_argument("--"+n,type=Path,required=True)
    ap.add_argument("--steps",type=int,default=4);a=ap.parse_args()
    out=a.out;out.mkdir(exist_ok=True,parents=True)
    tick=time.perf_counter_ns()
    doc=dict(source_sha256=ref.old.sha(Path(__file__)),archived_root_searches_repeated=0,
             archived_finite_steps_repeated=0,samples=[],iterations=[],accepted=[])
    def save():
        doc["science_ns"]=time.perf_counter_ns()-tick;q=out/"summary.tmp"
        q.write_text(ref.encoded(doc)+"\n");q.replace(out/"summary.json")
    def put(tag,x):
        f=out/(tag+".json");tmp=f.with_suffix(".tmp");tmp.write_text(ref.encoded(x)+"\n");tmp.replace(f)
        return dict(name=f.name,bytes=f.stat().st_size,sha256=ref.old.sha(f))
    def snap(tag,**arrays):
        f=out/(tag+".npz");tmp=out/(tag+".tmp.npz")
        np.savez_compressed(tmp,**arrays);tmp.replace(f)
        return dict(name=f.name,bytes=f.stat().st_size,sha256=ref.old.sha(f))
    def get(info):
        path=a.bundle/info["name"];ref.authenticated(path,info["sha256"])
        if path.stat().st_size!=info["bytes"]:raise ValueError("Archived physical field size changed")
        return path
    def archived(item):
        return tuple(json.loads(get(item[k]).read_bytes()) for k in ("lower","upper"))
    oldH=ref.ports.WAIST;save()
    try:
        ref.ports.WAIST=ref.HEIGHT
        ref.authenticated(a.parent,PARENT);parent=json.loads(a.parent.read_bytes())
        if len(parent["accepted"])!=4 or len(parent["samples"])!=133:raise ValueError("Different actual fourth finite state")
        item=parent["accepted"][-1];mark=item["state"]
        if mark["sha256"]!=LAST:raise ValueError("Different final fifth-level state")
        with np.load(get(mark),allow_pickle=False) as z:
            c0=z["coefficients"].copy();old_nodes=z["old_nodes"].copy();old_pulses=z["pulse_supports"].copy()
        inp=ref.local.fixed_case(a.signed,a.state,ref.old.SIGNED,"2336")
        orig=ref.Family(ref.old.Restored(inp,a.leaf,a.new))
        base=prev.Enriched(orig,parent["actual_worst_s"])
        if not np.array_equal(base.nodes,old_nodes) or not np.array_equal(base.pulses,old_pulses):
            raise ValueError("Changed predecessor nodes or true support intervals")
        if c0.shape!=(base.n,):raise ValueError("Wrong old coefficients")
        # Match archive entries by their original numeric pole values, then
        # separately compare the full coefficient arrays; names alone never determine g.
        terminal=item["physical"]["four"]
        attempt=parent["iterations"][2]
        badtrial,=[r for r in attempt["tries"] if r["fraction"]==1.]
        ad=attempt["adjoint"]
        if ad["sha256"]!="44391bcb5e5619f375100bc3509df88c83a20325c240506d4a92cdd46fde5e6f" or badtrial["trial"]["passed"]:
            raise ValueError("The previously rejected third predictor changed")
        with np.load(get(ad),allow_pickle=False) as z:
            guess=z["controls"]+badtrial["fraction"]*z["predictor"]
            expected_bad=guess+badtrial["root"]["alpha"]*z["transverse"]
        badfour=badtrial["trial"]["physical"]["four"]
        recs={};bad=None;restored_marks={}
        for s in parent["samples"]:
            if "four" not in s:continue
            if abs(s["four"][0]-terminal[0])<2e-7:
                with np.load(get(s["state"]),allow_pickle=False) as z:
                    match=np.array_equal(z["coefficients"],c0)
                if match:
                    mm=[s["lower"]["sha256"],s["upper"]["sha256"]]
                    if s["stage"] in restored_marks and restored_marks[s["stage"]]!=mm:
                        raise ValueError("Two different physical pole fields for the same prior state and accuracy")
                    recs[s["stage"]]=archived(s);restored_marks[s["stage"]]=mm
            if s["stage"]=="trial" and np.array_equal(s["four"],badfour):
                with np.load(get(s["state"]),allow_pickle=False) as z:bc=z["coefficients"].copy()
                if np.array_equal(bc,expected_bad):
                    if bad is not None and bad[2]["sha256"]!=s["state"]["sha256"]:
                        raise ValueError("Multiple archived materials for the designated rejected predictor")
                    bad=(bc,archived(s),s["state"])
        if set(recs)!={"trial","frozen"} or bad is None:raise ValueError("Missing actual accepted and rejected physical comparisons")
        if not np.array_equal(ref.objectives(*recs["frozen"]),terminal):raise ValueError("True frozen pole trace fields differ")
        def remeasure(family,c,rec,tol,sub,need):
            low,high=rec;m=family.point(c)
            paths,dd,dx,Ji,au=prev.resolved_rows(m,low,high,tol,need)
            geo,gd=geometry_and_windows(m,paths,low["D0"],dd,sub)
            return geo,gd,Ji,au,stations(m,sub)
        before,g0,_,_,s0=remeasure(base,c0,recs["frozen"],1.5e-12,149,False)
        if abs(before["thickness_product"]-item["physical"]["geometry"]["thickness_product"])>2e-8:
            raise ValueError("The accepted physical core was not reproduced")
        badc,badpole,binfo=bad
        badgeometry,bg,_,_,bs=remeasure(base,badc,badpole,1.2e-11,79,False)
        if abs(badgeometry["thickness_product"]-1.0478750071876146)>3e-7:raise ValueError("The measured curvature overshoot was not reproduced")
        kc=where_curvature(s0,g0);kb=where_curvature(bs,bg)
        pulses=select_pulses(s0,before["diameter_weak_s"],kc,kb,g0,base);fam=AddedRates(base,pulses)
        c=np.r_[c0,np.zeros(len(pulses))]
        initial=c.copy()
        doc.update(material_from=mark,restored_same_state_fields=restored_marks,former_pulse_supports=old_pulses.tolist(),added_pulse_supports=pulses,
                   old_strongest_curvature=kc,rejected_comparison=dict(state=binfo,geometry=badgeometry,curvature=kb),
                   former_weak_site=before["max_excess_s"],optimized_weak_site=before["diameter_weak_s"],restored_geometry=before,old_Dcap=2.38,new_trial_Dcap=DCAP)
        save();cache={(initial.tobytes(),st):v for st,v in recs.items()}
        def pole(c,stage,reason):
            key=c.tobytes(),stage
            if key in cache:return cache[key]
            j=len(doc["samples"])+1;tag=f"new-{j:03d}";it=dict(purpose=reason,stage=stage,
                state=snap(tag,coefficients=c,old_nodes=fam.nodes,all_pulse_supports=np.vstack((base.pulses,fam.pulses))))
            doc["samples"].append(it);save()
            def wr(k,x):
                it[k]=put(tag+"-"+k,x);save()
            tol,nang=(1.2e-11,56) if stage=="trial" else (1.5e-12,80)
            both=ref.measured(fam.point(c),tol,nang,wr);it["four"]=ref.objectives(*both).tolist();save()
            cache[key]=both;return both
        def physical(c,stage,reason,need=False):
            both=pole(c,stage,reason);tol,sub=(1.2e-11,87) if stage=="trial" else (1.5e-12,171)
            geo,gd,Ji,au,s=remeasure(fam,c,both,tol,sub,need)
            return dict(four=ref.objectives(*both).tolist(),geometry=geo,A2=both[0]["A2"],d=au["d"],x=au["x"],
                        H2=both[0]["H2"],read_gap=au["independent_I_absolute_gap"],curvature=where_curvature(s,gd),
                        pass_reference=bool(max(both[0]["kappa_D_over_10"],geo["thickness_product"])<.999 and
                           max(both[0]["Dsample"],geo["D"])<DCAP and abs(both[0]["H2"])<2e-7*(1+abs(both[0]["A2"])))),Ji,gd
        def correct(guess,h,deriv,stage,why):
            # Estimate the scale from this actual predictor's true fifth
            # and the NEW independent transverse derivative. Every nonlinear
            # crossing below is re-read on the actual new pole.
            def val(a):
                return float(pole(guess+float(a)*h,stage,why)[1]["I5"])
            y=val(0.);memo={0.:y}
            if abs(y)<=2e-5:return guess,dict(a=0.,bracket=[0.,0.],I5=y,slope=deriv,actual=1)
            step=max(1e-6,min(.15,abs(y/deriv)))
            for width in list(dict.fromkeys([step,min(.22,2*step),min(.28,5*step),.14,.28,.45])):
                for z in (-width,width):
                    if z not in memo:memo[z]=val(z)
                pts=sorted(memo);pairs=[(l,r) for l,r in zip(pts,pts[1:]) if memo[l]*memo[r]<=0]
                if pairs:break
            if not pairs:raise ArithmeticError("No true physical fifth bracket on the recentered bounded line; "+str(memo))
            l,r=min(pairs,key=lambda x:max(map(abs,x)))
            def at(z):
                if z not in memo:memo[z]=val(z)
                return memo[z]
            t=float(brentq(at,l,r,xtol=3e-13,rtol=1e-12,maxiter=30));y=at(t)
            if abs(y)>prev.ROOT_TOL:raise ArithmeticError("Unresolved fifth at nonlinear corrector")
            return guess+t*h,dict(a=t,bracket=[l,r],I5=y,slope=deriv,actual=len(memo))
        def passes(info,old):
            a=np.array(info["four"]);b=np.array(old["four"])
            w0=old["geometry"]["diameter_weak_max"];w=info["geometry"]["diameter_weak_max"]
            return bool(info["pass_reference"] and max(abs(a[1]),abs(a[3])*info["A2"])<prev.ROOT_TOL and
                 all(abs(a[i])<=(1-2e-4)*abs(b[i]) for i in (0,2)) and
                 (w<=max(-1e-7,w0*.985) if w0>0 else w<=0))
        for j in range(a.steps):
            cur,Ji,gd=physical(c,"frozen","accepted current",True)
            if j==0:
                trial,_,_=physical(c,"trial","geometry cross-check on original frozen coefficients")
                doc["initial_frozen_same_coefficients"]=cur;doc["initial_trial_same_coefficients"]=trial;save()
            h,trans=unit_transverse(cur["four"],Ji,fam.gain,gd)
            if abs(trans["slope"])<20:raise ArithmeticError("The new physical transverse estimate is unresolved")
            W=cur["geometry"]["diameter_weak_max"]
            targets=list(dict.fromkeys([-WINDOW_MARGIN,min(-.00002,W) if W<=0 else -.00002,0. if W<=0 else .5*W,0. if W<=0 else .9*W]))
            row=dict(iteration=j,transverse=trans,plans=[],trials=[]);doc["iterations"].append(row)
            for target in targets:
                dp,read=plan(cur["four"],Ji,fam.gain,cur["A2"],gd,target)
                row["plans"].append(read);save()
                if dp is not None and read["chosen_cubic_fraction"]>8e-4:break
            else:
                doc["stop"]="No useful sampled joint tangent at any directly tested W target";break
            row["state"]=snap(f"new-tangent-{j}",origin=c,J=Ji,predictor=dp,
                transverse=h,log_gain=fam.gain,pulse_supports=np.vstack((base.pulses,fam.pulses)),old_nodes=fam.nodes)
            save();accepted=False
            for frac in (1.,.5,.25,.125,.0625,.03125):
                it=dict(fraction=frac);row["trials"].append(it);save()
                try:
                    guess=c+frac*dp;cc,root=correct(guess,h,trans["slope"],"trial","actual fifth correction")
                    it["trial_root"]=root
                    tr,_,_=physical(cc,"trial","independent trial fields")
                    it["trial"]=tr;save()
                    if not passes(tr,cur):continue
                    fr,_,_=physical(cc,"frozen","fixed amplified physical comparisons");it["frozen"]=fr;save()
                    if abs(fr["four"][1])>=prev.ROOT_TOL:
                        cc,rt=correct(cc,h,trans["slope"],"frozen","fixed precision recorrection")
                        it["frozen_root"]=rt
                        tr,_,_=physical(cc,"trial","recheck the same recorrected material")
                        fr,_,_=physical(cc,"frozen","same recorrected material")
                        it.update(trial=tr,frozen=fr);save()
                    if passes(tr,cur) and passes(fr,cur):
                        c=cc;mark=snap(f"accepted-material-{j}",coefficients=c,old_nodes=fam.nodes,
                            pulse_supports=np.vstack((base.pulses,fam.pulses)))
                        doc["accepted"].append(dict(iteration=j,state=mark,physical=fr))
                        it["state"]=mark;accepted=True;save();break
                except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
                    it["stop"]=repr(exc);save()
            if not accepted:
                doc["stop"]="No real new coefficient satisfied fifth, cubic, common geometry and the optimized diameter-normalized waist window";break
        # If the conditional-zero route never crosses the physical weak window,
        # compare one honestly different coupled plan instead of extending the
        # same transverse search. Its results have their own material and scope.
        last=doc["accepted"][-1]["physical"] if doc["accepted"] else doc.get("initial_frozen_same_coefficients",{})
        if last.get("geometry",{}).get("diameter_weak_max",0.)>0:
            now,Ji,gd=physical(c,"frozen","terminal coupled comparison",True)
            dp,model=plan(now["four"],Ji,fam.gain,now["A2"],gd,-WINDOW_MARGIN,False)
            cp=dict(model=model,trials=[],conditional_fifth_zero_required=False);doc["separate_coupled_comparison"]=cp;save()
            if dp is not None and model["best_cubic_fraction"]>.001:
                cp["tangent"]=snap("separate-coupled-tangent",coefficients=c,predictor=dp,J=Ji);save()
                for fa in (1.,.5,.25):
                    cc=c+fa*dp;item=dict(fraction=fa);cp["trials"].append(item);save()
                    try:
                        for stage in ("trial","frozen"):
                            cur,_,_=physical(cc,stage,"separate finite coupled comparison")
                            z=cur["four"];z0=now["four"];width=max(1.,.1*abs(z0[0]))
                            ok=bool(cur["pass_reference"] and cur["geometry"]["diameter_weak_max"]<=0.
                                and max(abs(z[1]),abs(z[3])*cur["A2"])<=width
                                and all(abs(z[i])<(1-.001)*abs(z0[i]) for i in (0,2)))
                            item[stage]=dict(passed=ok,physical=cur);save()
                            if not ok:break
                        else:
                            item["state"]=snap("separate-coupled-candidate",coefficients=cc,old_nodes=fam.nodes,
                                pulse_supports=np.vstack((base.pulses,fam.pulses)));save();break
                    except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
                        item["stop"]=repr(exc);save()
        doc["status"]="completed finite recentered fifth, curvature and waist comparisons";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:ref.ports.WAIST=oldH


if __name__=="__main__":main()
