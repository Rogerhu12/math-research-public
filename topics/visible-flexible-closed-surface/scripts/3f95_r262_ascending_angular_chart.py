"""Fit a globally invertible angular material chart to the actual nonzero ascending crown."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog


def radial(t,spans,order):
    k=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
    selector=np.eye(spans+5)[:,3:-3]
    return BSpline(k,selector,5,extrapolate=False)(t,nu=order)


def arclength_chart(fixed,build,x,spans,modes,length):
    """Project normalized arclength and its true meridional derivative onto clamped angular modes."""
    # The 4096 midpoint angles cover a native half-sector. This is a proposal;
    # the geometric circumference and its projection receive a separate interval check.
    u=(np.arange(4096)+.5)*np.pi/(3*4096)
    t=np.unique(np.r_[np.linspace(0,1,4*spans+1),.8734899475524476])
    freq=3*np.arange(1,modes+1)
    C=np.cos(u[:,None]*freq)
    values=[];slopes=[];circ=[]
    for points in np.array_split(t,max(1,(len(t)+7)//8)):
        m=build(points,u)
        _,_,U,_,B,_=fixed.physical(m,x)
        speed=np.linalg.norm(U,axis=-1)
        speed_s=np.einsum("...k,...k->...",U,B)/speed
        avg=np.mean(speed,axis=1,keepdims=True)
        avg_s=np.mean(speed_s,axis=1,keepdims=True)
        W=speed/avg
        S=(speed_s-W*avg_s)/avg
        values.append((2/len(u))*((W-1)@C))
        slopes.append((2/len(u))*(S@C))
        circ.extend((avg[:,0]**2/m["g"][:,1]-1.).tolist())
    v,ds=np.concatenate(values),np.concatenate(slopes)
    R=radial(t,spans,0);Rs=radial(t,spans,1)/length
    proposals=[]
    for scale in (.15,.6):
        control=np.zeros((spans-1,modes))
        for k in range(modes):
            # b_s uses c_s/(3m). Both traces use the same endpoint-clamped space.
            a=scale/freq[k]
            control[:,k]=np.linalg.lstsq(np.r_[R,a*Rs],np.r_[v[:,k],a*ds[:,k]],rcond=1e-12)[0]
        proposals.append((f"normalized-ring-arclength-{scale:g}",control))
    return proposals,dict(radial_rows=len(t),halfsector_angular=len(u),circle_mismatch=max(map(abs,circ)),
                          maximum_projected_derivative=float(np.max(abs(ds))))


def search(fixed,models,x,base,field,coefficient,target,length,out,steps=10,spans=16,modes=10,build=None,normalized_length=False):
    arc=fixed.load("3f95_short_arc_material_angular_map")
    eig=fixed.load("3f95_short_arc_frozen_spectral").spectral
    if len(models) not in (9,10) or steps<1 or spans not in (8,16,32) or not 1<=modes<=32:
        raise ValueError("Expected nine or ten true material grids and a supported chart")
    tables=[]
    for m in models:
        V,U=fixed.physical(m,x)[1:3]
        lattice=arc.Lattice(m["t"],m["u"],spans,modes,length,radial)
        tables.append((lattice,V,U,m["g"]))
    xsha=hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
    if xsha!=coefficient:raise ValueError("Different actual physical coefficients")
    c=np.zeros((spans-1,modes))
    obs=arc.observations(tables,c,eig)
    original=[k["peak"] for k in obs];history=[]
    schur=[]
    for _,V,U,g in tables:
        E,F,G=arc.product(V,V),arc.product(V,U),arc.product(U,U)
        schur.append(float(np.max(abs((E-F*F/G)/g[:,0,None]-1))))
    def check(d):
        before=max(v["peak"] for v in obs);best=None
        for a in (1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125):
            y=c+a*d
            if arc.positivity(y)>=1:continue
            nxt=arc.observations(tables,y,eig)
            val=max(v["peak"] for v in nxt)
            if val<before*(1-2e-10) and (best is None or val<best[0]):
                best=val,a,y,nxt
        return best
    for stage in range(steps):
        old=max(v["peak"] for v in obs)
        if stage==0:
            trial=check(arc.least_squares(tables));label="angular-one-form"
            if normalized_length:
                if build is None:raise ValueError("Normalized length needs actual physical positions")
                directions,rings=arclength_chart(fixed,build,x,spans,modes,length)
                exact_trials=[]
                for name,direction in directions:
                    attempt=check(direction)
                    exact_trials.append([name,None if attempt is None else attempt[0]])
                    if attempt is not None and (trial is None or attempt[0]<trial[0]):
                        trial,label=attempt,name
                fixed.source.emit("actual_arclength_chart_proposals",physical=field,target=target,
                                  true_training_peaks=exact_trials,**rings)
        else:trial=None
        for trust in (.003,.0008,.0002):
            if trial:break
            pool={};zero=np.zeros_like(c)
            arc.constraints(tables,obs,[old]*len(tables),zero,24,pool,0)
            for round_id in range(5):
                if not pool:break
                A=np.stack([q[0] for q in pool.values()]);b=np.asarray([q[1] for q in pool.values()])
                lp=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.c_[A,-np.ones(len(A))],b_ub=b,
                           bounds=[(-trust,trust)]*c.size+[(0.,1.000001)],method="highs",
                           options={"time_limit":15.})
                if not lp.success or lp.x is None:break
                d=lp.x[:-1].reshape(c.shape)
                trial=check(d)
                if trial:label="absolute-angular-minimax";break
                if arc.positivity(c+d)>=1:break
                linearization=arc.observations(tables,c+d,eig)
                arc.constraints(tables,linearization,[old]*len(tables),d,24,pool,round_id+1)
        if trial is None:break
        p,a,c,obs=trial
        history.append(dict(step=stage+1,method=label,alpha=a,union=p,
                            each=[v["peak"] for v in obs],derivative_norm=arc.positivity(c)))
        fixed.source.emit("true_ascending_angular_chart_step",**history[-1])
    csha=hashlib.sha256(np.asarray(c,dtype="<f8").tobytes()).hexdigest()
    out=Path(out)
    np.savez(out,normalized_angular_coefficients=c,space=np.array([spans,modes]),length=length,
             physical_field=field,base_field=base,physical_coefficient=coefficient,
             chart_coefficient=csha,target=target,representation="ascending-inverse-angle-v1")
    if build is None:raise ValueError("Canonical material verification needs the complete physical source")
    angles=np.r_[0.,(np.arange(41)+.31)*np.pi/(3*41),np.pi/3]
    before=after=inverse_error=0.
    for tm in (.08,.16,.27,.40,.54,.68,.83,.95):
        t=np.array([tm]);times=radial(t,spans,0)@c;freq=3*np.arange(1,modes+1)
        def material(w):return w+np.sin(w[:,None]*freq)@(times[0]/freq)
        left=np.zeros_like(angles);right=np.full_like(angles,np.pi/3)
        for _ in range(58):
            mid=(left+right)/2;lo=material(mid)<angles
            left=np.where(lo,mid,left);right=np.where(lo,right,mid)
        inverse=(left+right)/2
        inverse_error=max(inverse_error,float(np.max(abs(material(inverse)-angles))))
        both=np.r_[angles,inverse];model=build(t,both)
        V,U=fixed.physical(model,x)[1:3];n=len(angles)
        raw=eig(V[:,:n],U[:,:n],model["g"])
        l=arc.Lattice(t,inverse,spans,modes,length,radial)
        _,bs,bu=l.jets(c);vn,un=arc.new_jets(V[:,n:],U[:,n:],bs,bu)
        changed=eig(vn,un,model["g"])
        before=max(before,*[float(v[0].max()) for v in raw])
        after=max(after,*[float(v[0].max()) for v in changed])
    if inverse_error>3e-14:raise ArithmeticError("The physical inverse of prescribed material samples failed")
    result=dict(canonical_points=8*len(angles),canonical_before=before,canonical_after=after,
                inverse_residual=inverse_error,physical=field,base=base,coefficient=coefficient,chart_coefficient=csha,
                target=target,chart_sha=hashlib.sha256(out.read_bytes()).hexdigest(),
                steps=len(history),parent_grids=original,final_grids=[q["peak"] for q in obs],
                sample_angular_schur_floor=schur,global_angular_derivative_bound=arc.positivity(c))
    fixed.source.emit("selected_true_ascending_angular_chart",**result)
    out.with_suffix(".json").write_text(json.dumps(result,allow_nan=False)+"\n")
    return result


def main(o):
    # Reuse the original complete model grid constructor and historical ninth
    # model. This command consumes a real, already selected physical position.
    import importlib.util
    p=Path(__file__).with_name("3f95_r262_ascending_released_curvature_repair.py")
    spec=importlib.util.spec_from_file_location("original_crown",p)
    guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
    doc=json.loads((o.work/"guarded-result.json").read_bytes())
    if doc["base"]!=guard.BASE or len(doc["history"])<13:raise ValueError("Missing true 32+64 physical history")
    rows=[v for v in doc["history"] if v["field"]==o.physical and v["coefficient"]==o.coefficient]
    if len(rows)!=1:raise ValueError("Expected one exact physical position")
    row=rows[0];x,_=guard.load_row(o.work,row);base_path=Path(doc["base_path"])
    if guard.quad.digest(base_path)!=doc["base"]:raise ValueError("Different genuine 32-span position")
    with np.load(base_path,allow_pickle=False) as z:base_x=z["x"].copy()
    _,meta,models,_=guard.quad.inspect_source(o.manifest,o.warm,True)
    L=meta["design"][3];guard.quad.set_space(models,(32,16),L)
    for m in models:m["base"]=guard.fixed.physical(m,base_x)
    guard.quad.set_space(models,guard.SPACE,L)
    models+=guard.tail.exterior_models(models)
    family=guard.fixed.family(o.manifest,None)
    models.append(guard.latitude_grid(family,meta,base_x,doc["history"][:13]))
    expected=row["observations"]+row["tail_observations"]+[row["dense_latitudes"]]
    actual=guard.observed(models,x)
    if len(expected)!=9 or max(abs(a["gram"]-b["gram"]) for a,b in zip(expected,actual,strict=True))>1e-13:
        raise ArithmeticError("The nine physical material grids differ")
    if o.exchange_grid:
        ex=guard.fixed.load("3f95_r262_ascending_exchanged_peak")
        extra=ex.exchange(family,meta,base_x,doc["parent_peak_proposals"]["radial_proposals"])
        ten=guard.observed([extra],x)[0]
        if "exchange_latitudes" in row and abs(ten["gram"]-row["exchange_latitudes"]["gram"])>1e-13:
            raise ArithmeticError("The tenth physical training grid differs")
        models.append(extra)
    search(guard.fixed,models,x,doc["base"],row["field"],row["coefficient"],row["target"],L,
           o.out,steps=o.steps,spans=o.spans,modes=o.modes,
           build=lambda t,u:guard.physical_grid(family,meta,base_x,t,u),normalized_length=o.normalized_length)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","warm","work","out"):p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--normalized-length",action="store_true");p.add_argument("--exchange-grid",action="store_true")
    p.add_argument("--steps",default=10,type=int);p.add_argument("--spans",default=16,type=int)
    p.add_argument("--modes",default=10,type=int);p.add_argument("--physical",required=True)
    p.add_argument("--coefficient",required=True);main(p.parse_args())
