"""Continue the saved complete Enneper bridge with genuine radial length and all-phase lower-cap distances."""
import argparse,hashlib,importlib.util,json,math,shutil,time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import r940_solve_a_complete_nonanalytic_Enneper_cap_to_a_true_vertical_circular_waist as base
import r940_collapse_every_phase_and_azimuth_of_the_broad_static_oblique_bowl_to_one_true_normal_angle as bowl


class Model(base.Model):
    def __init__(self,cfg,x,u,weights,length_weights):
        super().__init__(cfg,"enneper-to-vertical-waist",x,u,weights)
        self.qweight=np.repeat(length_weights/self.na,self.na)
        beta=np.linspace(0,np.pi,cfg["bowl_meridians"]+1)
        r=cfg["target_reach"]
        self.tables={s:bowl.arc_table(beta,s) for s in (-r,0.,r)}
        self.pairs=((r,0.,r),(-r,0.,r),(0.,r,r),(0.,-r,r),
                    (r,-r,2*r),(-r,r,2*r))

    def evaluate(self,z):
        d=super().evaluate(z)
        if d.get("additional_real_constraints"):return d
        r=self.cfg["target_reach"]
        h=np.sqrt(np.maximum(d["me"]-d["mf"]**2/d["mg"],1e-100))
        length=float(np.dot(self.qweight,h))
        ball=[];minimum=[]
        for shift,other,target in self.pairs:
            y=d["j"][0]+shift*d["N"]
            distance,station,gradient=bowl.extremal_distances(y,self.tables[other])
            gap=distance-target
            ball.append(dict(shift=shift,target=target,gap=gap,gradient=gradient,station=station))
            minimum.append(float(gap.min()))
        norm=np.linalg.norm(d["j"][0],axis=1)
        norm_gap=norm-self.cfg["origin_norm_budget"]
        chunks=[self.cfg["ball_weight"]*self.weight*np.maximum(0,-v["gap"])/r for v in ball]
        chunks.append(self.cfg["norm_budget_weight"]*self.weight*np.maximum(0,norm_gap))
        length_gap=max(0.,self.cfg["required_radial_length"]-length)
        d["base_residual"]=d["res"]
        d["res"]=np.r_[d["res"],*chunks,self.cfg["length_weight"]*length_gap]
        d.update(additional_real_constraints=True,radial_speed=h,length=length,
                 balls=ball,norm=norm,norm_gap=norm_gap,length_gap=length_gap)
        d["report"].update(weighted_cost=float(np.dot(d["res"],d["res"])/2),
                           true_radial_gauss_length=length,length_deficit=length_gap,
                           sampled_full_phase_lower_ball_gaps=minimum,
                           origin_norm_excess=float(max(0,norm_gap.max())))
        return d

    def length_derivative(self,d):
        U,V=d["j"][1:3];f=d["mf"]/d["mg"]
        T=U-f[:,None]*V
        weight=self.qweight/d["radial_speed"]
        spatial=[(weight*T[:,c])@(self.B[1]-f[:,None]*self.B[2]) for c in range(3)]
        phase=np.sum(weight*np.einsum("ni,ni->n",T,d["phase"][1]-f[:,None]*d["phase"][2]))
        return np.r_[*spatial,phase]

    def normal_direction(self,d,du,dv):
        U,V=d["j"][1:3]
        cross=np.cross(du,V)+np.cross(U,dv)
        return (cross-d["N"]*np.einsum("ni,ni->n",cross,d["N"])[:,None])/d["area"][:,None]

    def jac(self,z):
        old=super().jac(z);d=self.evaluate(z);X,U,V=d["j"][:3];N=d["N"]
        r=self.cfg["target_reach"];blocks=[]
        phaseN=self.normal_direction(d,d["phase"][1],d["phase"][2])
        for item in d["balls"]:
            gradient=item["gradient"];shift=item["shift"]
            normal_dual=(gradient-N*np.einsum("ni,ni->n",gradient,N)[:,None])/d["area"][:,None]
            ux=np.cross(V,normal_dual);uv=np.cross(normal_dual,U)
            columns=[gradient[:,c,None]*self.B[0]+shift*(ux[:,c,None]*self.B[1]+uv[:,c,None]*self.B[2]) for c in range(3)]
            phase=np.einsum("ni,ni->n",gradient,d["phase"][0]+shift*phaseN)
            block=np.column_stack((*columns,phase))
            factor=-self.cfg["ball_weight"]*self.weight*(item["gap"]<0)/r
            blocks.append(factor[:,None]*block)
        unit=X/np.maximum(d["norm"],1e-100)[:,None]
        columns=[unit[:,c,None]*self.B[0] for c in range(3)]
        phase=np.einsum("ni,ni->n",unit,d["phase"][0])
        blocks.append((self.cfg["norm_budget_weight"]*self.weight*(d["norm_gap"]>0))[:,None]*np.column_stack((*columns,phase)))
        row=-self.cfg["length_weight"]*self.length_derivative(d) if d["length_gap"]>0 else np.zeros(len(z))
        return np.vstack((old,*blocks,row))

    def save(self,z,path):
        super().save(z,path)
        data=dict(np.load(path));data["radial_length_weights"]=self.qweight.reshape(self.nr,self.na).sum(axis=1)
        data["required_radial_length"]=self.cfg["required_radial_length"]
        d=self.evaluate(z)
        data["sampled_lower_phase_gaps"]=np.array([item["gap"] for item in d["balls"]])
        data["sampled_lower_phase_beta"]=np.array([item["station"] for item in d["balls"]])
        np.savez_compressed(path,**data)


def gauss_nodes(panels,order):
    g,w=np.polynomial.legendre.leggauss(order)
    x=np.concatenate([(j+(g+1)/2)/panels for j in range(panels)])
    return x,np.tile(w/(2*panels),panels)


def layout(panels,order,extra):
    gx,gw=gauss_nodes(panels,order)
    x=np.unique(np.r_[gx,extra,0.,1.])
    qw=np.zeros_like(x);qw[np.searchsorted(x,gx)]=gw
    edges=np.r_[0.,(x[:-1]+x[1:])/2,1.]
    return x,np.diff(edges),qw

def main(cfg,inp,out):
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    accepted=np.load(inp/cfg["accepted_field"]["name"])
    independent=np.load(inp/cfg["independent_field"]["name"])
    z=np.r_[accepted["coefficients"].T.reshape(-1),float(accepted["phase"])]
    old=base.Model(cfg,"enneper-to-vertical-waist",accepted["radial"],accepted["angle"],
                   np.ones(len(accepted["radial"]))/len(accepted["radial"]))
    replay,_=old.fields(z)
    names=("world","dx","du","dxx","dxu","duu")
    errors={name:float(np.max(np.abs(a-accepted[name]))) for name,a in zip(names,replay)}
    if max(errors.values())>1e-11:raise AssertionError(("Saved actual field replay mismatch",errors))
    print("SAVED_WHOLE_ENNEPER_FIELD_REPLAY",json.dumps(dict(errors=errors,bare_old_fits=0)),flush=True)
    curv=np.abs(independent["curvatures"]).max(axis=1).reshape(len(independent["radial"]),len(independent["angle"])).max(axis=1)
    selected=np.argsort(curv)[-cfg["hot_radial_rows"]:]
    hot=independent["radial"][selected]
    x,weights,qw=layout(cfg["panels"],cfg["length_gauss_order"],hot)
    u=2*np.pi*(np.arange(cfg["continuation_angles"])+.117)/cfg["continuation_angles"]
    model=Model(cfg,x,u,weights,qw)
    first=model.evaluate(z);model.save(z,out/"new-constrained-initial-complete-field.npz")
    print("NEW_TRUE_LENGTH_AND_LOWER_BALL_INITIAL",json.dumps(first["report"]),flush=True)

    rng=np.random.default_rng(940621)
    direction=rng.normal(size=len(z));direction/=np.linalg.norm(direction)
    step=2e-7
    d0=model.evaluate(z);J=model.jac(z)
    dp=model.evaluate(z+step*direction);dm=model.evaluate(z-step*direction)
    base_size=len(d0["base_residual"])
    analytic=(J@direction)[base_size:]
    finite=(dp["res"][base_size:]-dm["res"][base_size:])/(2*step)
    masks=[]
    for v,p,m in zip(d0["balls"],dp["balls"],dm["balls"]):
        masks.append(((v["gap"]<0)==(p["gap"]<0)) & ((v["gap"]<0)==(m["gap"]<0))
                     & (v["station"]==p["station"]) & (v["station"]==m["station"]))
    masks.append(((d0["norm_gap"]>0)==(dp["norm_gap"]>0)) & ((d0["norm_gap"]>0)==(dm["norm_gap"]>0)))
    stable=np.r_[*masks,True]
    err=float(np.linalg.norm((analytic-finite)[stable])/max(1.,np.linalg.norm(analytic[stable])))
    Lanalytic=float(model.length_derivative(d0)@direction)
    Lfinite=(dp["length"]-dm["length"])/(2*step)
    check=dict(step=step,additional_stable_rows=int(stable.sum()),additional_unstable_rows=int((~stable).sum()),
               additional_direction_error=err,length_analytic=Lanalytic,length_finite=float(Lfinite),
               length_absolute_error=float(abs(Lanalytic-Lfinite)))
    print("NEW_PHYSICAL_CONSTRAINT_DERIVATIVE",json.dumps(check),flush=True)
    if err>2e-5 or abs(Lanalytic-Lfinite)>2e-7:raise AssertionError(check)

    traces=[];history=[]
    def callback(v):
        d=model.evaluate(v);row=dict(step=len(history)+1,**d["report"])
        traces.append(row);history.append(v.copy())
        model.save(v,out/"new-constrained-latest-complete-field.npz")
        np.savez_compressed(out/"all-accepted-complete-parameters.npz",parameters=np.array(history),
                            radial_knots=model.knots,harmonics=np.array(model.harmonics))
        base.write_json(out/"actual-constrained-trace.json",traces)
        print("ACTUAL_LENGTH_BALL_BRIDGE_STEP",json.dumps(row),flush=True)
    limit=np.tile(np.repeat(np.array([cfg["coefficient_bound"]/(1+k/2) for k in model.harmonics])[None,:],
                            model.ns,axis=0).reshape(-1),3)
    lower=np.r_[-limit,-2*np.pi];upper=np.r_[limit,2*np.pi]
    if not (np.all(z>lower)&np.all(z<upper)):raise AssertionError("Saved field is outside the new declared bounds")
    sol=least_squares(model.fun,z,jac=model.jac,bounds=(lower,upper),method="trf",tr_solver="lsmr",
                      tr_options=dict(atol=2e-5,btol=2e-5,maxiter=160),x_scale=1.,
                      max_nfev=cfg["continuation_evaluations"],ftol=2e-9,xtol=2e-9,gtol=2e-9,
                      callback=callback,verbose=0)
    model.save(sol.x,out/"new-constrained-accepted-complete-field.npz")
    final=model.evaluate(sol.x)["report"]
    fx,fw,fq=layout(cfg["panels"],2*cfg["length_gauss_order"],np.r_[np.linspace(0,1,193),hot])
    fu=2*np.pi*(np.arange(cfg["held_angles"])+.371)/cfg["held_angles"]
    fine=Model(cfg,fx,fu,fw,fq);held=fine.evaluate(sol.x)["report"]
    fine.save(sol.x,out/"new-constrained-independent-complete-field.npz")
    files=[]
    for path in sorted(out.iterdir()):
        if path.is_file():
            data=path.read_bytes();files.append(dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
    summary=dict(scientific_seconds=time.perf_counter()-start,saved_replay=errors,derivative=check,
                 initial=first["report"],accepted=final,independent=held,
                 status=int(sol.status),message=sol.message,nfev=int(sol.nfev),njev=int(sol.njev),
                 accepted_parameter_records=len(history),hot_radial_rows=hot.tolist(),files=files,
                 scope="A new actual constrained continuation from the complete retained bridge. Static azimuth and phase are eliminated exactly; finite lower meridians and upper rows are not a continuous reach certificate. No fixed-g refinement is claimed.")
    base.write_json(out/"summary.json",summary)
    print("NEW_REAL_LENGTH_AND_BALL_CONTINUATION_FINISHED",json.dumps(summary),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",type=Path,required=True)
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    main(json.loads(args.config.read_text()),args.input,args.out)
