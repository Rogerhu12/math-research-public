"""Use all marked time pairs and all material directions on the actual physical torus."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
from textwrap import dedent
import json
import numpy as np
from flint import ctx
import r940_take_a_strictly_convex_full_integral_and_extremal_world_vector_step_on_the_genuine_registered_torus as first

field=first.field;base=first.base;joint=first.joint;critical=first.critical
OUT="all-time-pair-and-three-gram-physical-world-torus-after-the-first-integral-step"

def all_pairs(w):
    T=w[:,:,1:3];G=T@base.transpose(T);det=np.linalg.det(G)
    if not np.all(det>0):raise ArithmeticError("singular actual material metric")
    # Determinant-one parts form the unit hyperboloid. An unordered pair costs
    # half the hyperbolic separation plus half the absolute log area ratio.
    norm=np.sqrt(det);P=G/norm[:,:,None,None];la=np.log(norm)
    n=len(det[0]);top=np.zeros(n);low=np.zeros(n,int);high=low.copy();js=np.arange(n)
    for i in range(1,len(G)):
        v=P[i];g=P[:i]
        hyp=(g[:,:,0,0]*v[None,:,1,1]+g[:,:,1,1]*v[None,:,0,0]-2*g[:,:,0,1]*v[None,:,0,1])/2
        dif=la[i]-la[:i];D=(abs(dif)+np.arccosh(np.maximum(1.,hyp)))/2
        j=np.argmax(D,axis=0);cost=D[j,js];take=(cost>top)
        ihi=(dif[j,js]>=0)
        low[take]=np.where(ihi,j,i)[take];high[take]=np.where(ihi,i,j)[take];top[take]=cost[take]
    Lo=G[low,js];Hi=G[high,js]
    L=np.linalg.inv(np.linalg.cholesky(Lo));v,U=np.linalg.eigh(L@Hi@base.transpose(L))
    ray=np.einsum("pij,pi->pj",L,U[:,:,1]);direct=np.log(v[:,1])/2
    if np.max(abs(direct-top))>1e-7:raise ArithmeticError("supremizing ray mismatch")
    lo=np.einsum("pi,pij,pj->p",ray,Lo,ray);hi=np.einsum("pi,pij,pj->p",ray,Hi,ray)
    center=(np.log(lo)+np.log(hi))/2
    return direct,low,high,ray,center

def ray_cost(w,table):
    _,low,high,ray,_=table;idx=np.arange(len(ray));T=w[:,:,1:3]
    v=np.einsum("pi,pic->pc",ray,T[high,idx]);u=np.einsum("pi,pic->pc",ray,T[low,idx])
    return .5*np.log(np.sum(v*v,axis=1)/np.sum(u*u,axis=1))

def ray_rows(model,table,ids):
    gaps,low,high,ray,_=table;out=np.zeros((len(ids),model.nw))
    for j,p in enumerate(ids):
        for i,sign in ((low[p],-1),(high[p],1)):
            T=model.w[i,p,1:3];v=ray[p]@T
            for k,a in field.knot_pair(model.t[i],model.knots):
                b,y=field.jets(model.w[i,p:p+1,0],model.centers[k],model.width)
                out[j,model.kcols[k]]+=sign*a*np.outer(b[0]*(y[0]@v),v).ravel()/(v@v)
    return out

def describe(table):
    g,lo,hi,d,_=table;p=int(np.argmax(g))
    return dict(half_log=float(g[p]),necessary_epsilon=float(np.tanh(g[p])),site=p,
                low_time=int(lo[p]),high_time=int(hi[p]),ray=d[p].tolist())

def main():
    ctx.prec=160;r,W,H,z,t,knots,ep=first.source()
    if r["accepted"]!=1:raise ValueError("the exact accepted integrated parent is required")
    rad=float(Q(ep["diameter_upper"])/10);base.RADIUS=critical.R=rad;base.geometric_pairs=critical.critical_pairs
    model=field.FullWorld(W,H,z,t,knots,rad);lr,fc,o,x=base.extrema(W,H);baseline=base.stats(lr,fc,o,x)
    exact=all_pairs(W);approx=field.marked.pair_rays(W,H,z)[0];gap=exact[0]
    if (gap-approx).min() < -2e-10:raise ArithmeticError("complete pair maximum is smaller than sampled rays")
    # Keep the strongest signed pairs regardless of angular spacing, with a
    # dispersed second set so neighboring narrow peaks cannot crowd the bank.
    ids=np.unique(np.r_[np.argsort(gap)[-135:],base.top_sites(gap,z,115,.029)]).astype(int)
    rows=ray_rows(model,exact,ids);wt=np.exp((gap[ids]-max(gap))/.008);wt/=wt.sum()
    objective=first.pressure.IntegralPressure(model);objective.gradient[:model.nw]+=.9*wt@rows
    # Audit the two-time physical derivative independently of the shared tensor.
    rng=np.random.default_rng(237612);co=rng.normal(size=model.centers.shape)*.03
    def cost(sign):
        vals=[]
        for p in ids[:6]:
            terms=[]
            for i in (exact[1][p],exact[2][p]):
                w=W[i,p:p+1];d=np.zeros_like(w)
                for k,a in field.knot_pair(t[i],knots):
                    d+=a*field.global_field.unit_field(w,model.centers[k],co[k],model.width)
                v=exact[3][p]@(w[0,1:3]+sign*2e-5*d[0,1:3]);terms.append(np.log(v@v))
            vals.append((terms[1]-terms[0])/2)
        return np.asarray(vals)
    fd=float(np.max(abs((cost(1)-cost(-1))/4e-5-rows[:6]@co.ravel())))
    if fd>2e-7:raise ArithmeticError(("complete-pair physical derivative",fd))
    # One bank keeps the actual common-tensor peak objective. The second
    # independently bounds the pair diameter at every chosen material.
    src=dedent(getsource(field.FullWorld.solve))
    a="marked.pair_rays(self.w,self.h,self.z)";b="for j in take_sites(gaps,120):"
    c='rows.add(ids,values,-gaps[j]);counts["cross_time"]+=1'
    if any(src.count(q)!=1 for q in (a,b,c)):raise ArithmeticError("unexpected parent solver source")
    src=src.replace(a,"exact_table").replace(b,"for j in pair_sites:").replace(c,c+'\n        rows.add(ids[:-1],values[:-1],pair_cap-gaps[j])')
    scope=dict(field.__dict__,exact_table=exact,pair_sites=ids,pair_cap=float(max(gap))+1e-8,linprog=objective.solve)
    exec(src,scope)
    result=dict(complete=False,accepted=0,base=baseline,exact_parent=describe(exact),site_rows=len(ids),
        pair_FD=fd,maximum_angular_undershoot=float(np.max(gap-approx)),integrated=objective.report,history=[])
    def save():Path(OUT+".json").write_text(json.dumps(result,separators=(",",":")))
    print("ALL ACTUAL TIME PAIRS AND ALL DIRECTIONS",result["exact_parent"],result["maximum_angular_undershoot"],fd,flush=True)
    save();extra={};choice=None
    for attempt in range(2):
        co,info=scope["solve"](model,o,x,extra,attempt)
        rec=dict(info=info,trials=[]);result["history"].append(rec);save()
        print("ALL-TIME-PAIR WORLD RESPONSE",info,flush=True)
        if co is None:break
        v,q=co;dw=model.direction(v);dh=joint.delta_metric(model.basis,q)
        np.savez_compressed(OUT+"-proposal-"+str(attempt)+".npz",v=v,q=q,centers=model.centers,width=model.width,knots=knots)
        budget=field.directed_budget(ep,model.centers,v,model.width)
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            cert=budget(alpha)
            if not cert["certified"] or joint.positive(alpha*q)<=0:
                rec["trials"].append(dict(a=alpha,macro=False));continue
            rr=float(Q(cert["D0_upper"])/10);base.RADIUS=critical.R=rr
            y=W+alpha*dw;h=H+alpha*dh;ll,ff,oo,xx=base.extrema(y,h);val=base.stats(ll,ff,oo,xx)
            oldray=ray_cost(y,exact);rdata=dict(a=alpha,held=val,original_ray_floor=float(max(oldray)),macro=cert["display"])
            field.exchange_rows(extra,model,ll,ff,oo,xx,baseline["peak"],rr)
            if max(val[g] for g in ("focal","rolling","opposite"))<=1 and val["peak"]<baseline["peak"]-2e-7 and oldray.max()<gap.max()-2e-7:
                other=all_pairs(y);rdata["full_new_pair"]=describe(other)
                if other[0].max()<gap.max()-2e-7:
                    score=val["peak"]+float(other[0].max())
                    if choice is None or score<choice[0]:choice=(score,alpha,v,q,cert,val,rdata["full_new_pair"])
            rec["trials"].append(rdata);save();print("TRUE METRIC AND INDEPENDENT PAIR TRIAL",rdata,flush=True)
        if choice is not None:break
    if choice is not None:
        _,a,v,q,cert,val,pair=choice
        result.update(accepted=1,selected=val,full_pair=pair,endpoint_certificate=cert,selected_alpha=a)
        np.savez_compressed(OUT+".npz",final_six=W+a*model.direction(v),final_common_two=H+joint.delta_metric(model.basis,a*q),
            material=z,phases=t,real_knot_times=knots,world_centers=model.centers,complete_vectors=a*v,
            gaussian_width=model.width,shared_basis_material=model.metric_idx,shared_coefficients=a*q)
    result["complete"]=True;save()
    print("FINAL SIMULTANEOUS ALL-PAIR AND SHARED METRIC UPDATE",result["accepted"],result.get("selected"),result.get("full_pair"),flush=True)
if __name__=="__main__":main()
