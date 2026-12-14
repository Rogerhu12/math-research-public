"""R873 exact central mass/vector reserve and uniquely tilted full positive residual density."""
import numpy as np
from scipy.optimize import minimize,least_squares
import density_lip_moment as base
import mixed_type_lip_waypoints as shape


dot=base.dot


class Density(base.Density):
    def __init__(self,T,log_base,speed,w,D,theta,radius,theta_ref,central_length,curve):
        self.w=w[:,None];self.log=log_base
        self.axis=np.array([1.,1.,1/np.sin(theta_ref)])
        self.S=np.broadcast_to(T*self.axis,log_base.shape+(3,))
        self.goal=D*self.axis;self.radius=radius
        self.m0=np.broadcast_to(radius*speed,log_base.shape)
        self.exact_reserved_length=curve.full_mass
        self.exact_reserved_moment=curve.full_vector
        mass=central_length-self.exact_reserved_length
        self.M=mass
        self.mu=(self.goal-self.exact_reserved_moment*self.axis)/mass[:,None]
        if np.min(mass)<=0:raise ArithmeticError("actual five-arc curvature reservation exhausts the central length")
        self.remaining_margin=self.M*shape.hull_margin(curve.vertices*self.axis,self.mu)
        if np.min(self.remaining_margin)<=0:
            raise ArithmeticError("actual residual vector is outside the complete six-waypoint scaled hull: %g"%np.min(self.remaining_margin))
        self.lam=np.ones(len(D));self.m=self.m0
        c=np.zeros_like(D)
        for _ in range(70):
            P,mean,cov,cost=self.stats(c)
            err=mean-self.mu
            done=np.linalg.norm(err,axis=1)<2e-12
            if np.all(done):break
            step=np.linalg.solve(cov+np.eye(3)*1e-13,err[...,None])[...,0]
            amp=np.where(done,0.,1.)
            assertive=dot(err,step)
            chosen=c.copy()
            for j in range(20):
                trial=c-amp[:,None]*step
                pn,mn,_,value=self.stats(trial,False)
                improve=(value<=cost-.0001*amp*assertive)|(np.linalg.norm(mn-self.mu,axis=1)<.75*np.linalg.norm(err,axis=1))
                take=(amp>0)&improve
                chosen[take]=trial[take]
                amp[take]=0.;amp[~take]*=.5
                if not np.any(amp>0):break
            c=chosen
        # Convex global recovery on exactly the failed physical moment,
        # including all original directions and their quadrature masses.
        _,test,_,_=self.stats(c,False)
        bad=np.flatnonzero(np.linalg.norm((test-self.mu)*self.M[:,None]/self.axis,axis=1)>2e-11)
        self.recovered_angles=len(bad)
        for k in bad:
            S=self.S[:,k];log=self.log[:,k];want=self.mu[k];w=self.w[:,0]
            def packet(x):
                a=log+S@x;top=np.max(a);v=w*np.exp(a-top);total=v.sum();prob=v/total
                mean=prob@S;u=S-mean
                return top+np.log(total)-x@want,mean-want,u.T@(prob[:,None]*u)
            starts=[c[k].copy(),np.zeros(3)]
            best=starts[0];score=np.linalg.norm(packet(best)[1])
            for seed in starts:
                result=minimize(lambda x:packet(x)[0],seed,jac=lambda x:packet(x)[1],
                     hess=lambda x:packet(x)[2],method="trust-exact",options={"gtol":8e-13,"maxiter":320})
                for init in (result.x,seed):
                    fine=least_squares(lambda x:packet(x)[1],init,jac=lambda x:packet(x)[2],
                           xtol=2e-14,ftol=2e-14,gtol=2e-14,max_nfev=420,x_scale="jac")
                    error=np.linalg.norm(packet(fine.x)[1])
                    if np.isfinite(error) and error<score:best=fine.x;score=error
                    if score<8e-12:break
                if score<8e-12:break
            c[k]=best
        self.c=c;self.P,mean,self.cov,_=self.stats(c)
        self.C=self.S-self.mu[None,:,:]
        self.residual_density=mass[None,:]*self.P
        self.p=self.m0+self.residual_density
        if np.any(~np.isfinite(self.p)) or np.any(self.p<=0):
            raise ArithmeticError("positive physical five-arc density is not representable at a genuine arclength node")
        self.error=float(np.max(np.linalg.norm((mean-self.mu)*mass[:,None]/self.axis,axis=1)))
        if self.error>1e-8:raise ArithmeticError("finite fixed-trace covariance solve did not reach the real endpoint")
        self.minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov)))
        self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov/self.axis[None,:,None]/self.axis[None,None,:])))

    def forward(self,dT,dlog,dspeed):
        # T, physical radius and phase-specific incident endpoints are fixed when
        # differentiating the fitted word. A free constant column would cancel.
        prob=self.w*self.P
        v=np.einsum("nq,nqi->qi",prob*dlog,self.C,optimize=True)
        dc=-np.linalg.solve(self.cov,v[...,None])[...,0]
        return self.residual_density*(dlog-np.sum(prob*dlog,axis=0)+np.einsum("nqi,qi->nq",self.C,dc,optimize=True))

    def transpose(self,force):
        centered=self.P*(force-self.w*np.sum(self.P*force,axis=0))
        v=np.einsum("nq,nqi->qi",centered,self.C,optimize=True)
        dual=np.linalg.solve(self.cov,v[...,None])[...,0]
        log=self.M[None,:]*(centered-self.w*self.P*np.einsum("nqi,qi->nq",self.C,dual,optimize=True))
        return np.zeros_like(self.S),log,np.zeros_like(log)

    def parameter_column(self,Ttheta,dm,dv):
        dS=Ttheta*self.axis
        q=self.w*self.P
        prof=np.einsum("nqi,qi->nq",dS,self.c,optimize=True)
        target=(-dv*self.axis-dm[:,None]*self.mu)/self.M[:,None]
        rhs=target-np.sum(q[...,None]*(dS+self.C*prof[...,None]),axis=0)
        dc=np.linalg.solve(self.cov,rhs[...,None])[...,0]
        score=prof+np.einsum("nqi,qi->nq",self.S,dc,optimize=True)
        return dm[None,:]*self.P+self.residual_density*(score-np.sum(q*score,axis=0))


# Shared formulas receive the calling model and its original dependencies.
def shared_density_init(cone, positive, prior, self, s, w, T, W, speed, goal, parameters, central, theta_ref, active):
    self.s=s;self.w=w;self.active=active
    self.prior=None;self.data=None;ns,nq=W.shape
    self.c=np.zeros((nq,3));self.lam=np.ones(nq)
    self.recovered_angles=0;self.error=0.
    reserve=cone.R
    self.remaining_margin=np.empty(nq);self.residual_density=np.empty_like(W)
    self.exact_reserved_length=np.empty(nq)
    self.minimum_window_mass=None;self.minimum_window_scale=None;self.minimum_free_fraction=None
    self.physical_minimum_singular=np.inf;self.minimum_singular=np.inf
    if np.any(active):
        a=active;trace=cone.Trace(parameters[a])
        p,d=positive(s,w,T[:,a],W[:,a],goal[a],trace,central,True)
        self.data=d;self.residual_density[:,a]=p
        self.exact_reserved_length[a]=trace.full_mass
        mass=central-trace.full_mass;target=(goal[a]-trace.full_vector)/mass[:,None]
        axis=np.array((1.,1.,1/np.sin(theta_ref)))
        self.remaining_margin[a]=mass*cone.original.hull_margin(trace.vertices*axis,target*axis)
        result=np.einsum("n,nq,nqi->qi",w,p,d["F"],optimize=True)
        residual=result-np.column_stack((mass,goal[a]-trace.full_vector))
        self.error=float(np.max(np.linalg.norm(residual,axis=-1)))
        if self.error>1.e-8:raise ArithmeticError("four residual nodal moments did not close to finite accuracy")
        self.minimum_window_mass=float(np.min(d["corner_mass"]))
        self.minimum_window_scale=float(np.min(d["broadening"]))
        self.minimum_free_fraction=float(np.min(d["alpha"]))
        # Actual residual covariances under the physical positive density.
        weights=w[:,None]*p/mass;center=T[:,a]-target[None,:,:]
        cov=np.einsum("nq,nqi,nqj->qij",weights,center,center,optimize=True)
        self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(cov)))
        self.minimum_singular=float(np.min(np.linalg.eigvalsh(cov*axis[:,None]*axis[None,:])))
    if np.any(~active):
        a=~active;tr=cone.Trace(parameters[a])
        old=prior.Density(T[:,a],W[:,a],speed[:,a],w,goal[a],parameters[a,0],reserve,theta_ref,central,tr)
        self.prior=old;self.c[a]=old.c;self.recovered_angles=old.recovered_angles
        self.error=max(self.error,old.error);self.minimum_singular=min(self.minimum_singular,old.minimum_singular)
        self.physical_minimum_singular=min(self.physical_minimum_singular,old.physical_minimum_singular)
        self.exact_reserved_length[a]=tr.full_mass
        self.residual_density[:,a]=old.residual_density;self.remaining_margin[a]=old.remaining_margin
    if np.min(self.remaining_margin)<=0:raise ArithmeticError("the actual six-waypoint residual hull is nonpositive")
    self.p=reserve*speed+self.residual_density


def shared_density_parameter_change(cone, positive, self, shifted, Tc, W, goal, central, increment):
    a=self.active;ans=np.empty_like(W)
    if self.data is not None:
        tr=cone.Trace(shifted[a]);t=Tc[:,a]
        ans[:,a]=positive(self.s,self.w,t,W[:,a],goal[a],tr,central).imag/increment
    if self.prior is not None:
        tr=cone.Trace(shifted[~a])
        ans[:,~a]=self.prior.parameter_column(Tc[:,~a].imag/increment,-tr.full_mass.imag/increment,
                                               tr.full_vector.imag/increment)
    return ans


# Shared formulas receive the calling model and its original dependencies.
def shared_stage(exception, field, finite_record, point, probe, sha, stat, time, write, job, family, prm, sp, design, z, parent, num):
    start=time.monotonic();out=job["out"];errors=[];fit=None;actual=None;macro=None
    w=field.World(sp,family,design,z)
    coeff=stat.rotation.lift(None if parent is None else parent["flow"],sp)
    w.flow_coeff=coeff;w.flow_offsets=sp["flow_audit_offsets"]
    phases=np.linspace(0.,1.,sp["intervals"]+1)
    try:
        opt=stat.Problem(w,sp)
        z,coeff,fit=opt.optimize(z,coeff);w.z=z;w.flow_coeff=coeff
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="two true same-label initial Gram rows on the entire period and every physical optimization phase",**exception(e)))
    full_phases=np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),phases])
    def independently(where,fn):
        try:return fn()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            errors.append(dict(where=where,**exception(e)))
            return None
    w.stored_prefix=independently("independent finite donor and sleeves",lambda:probe.independent_prefix_and_collars(w,full_phases,sp["probe_angles"]))
    w.stored_endpoint_domain=independently("whole-material CK endpoint bound and physical nodal moments",lambda:probe.endpoint_moment_domain(w,full_phases,sp["probe_angles"]))
    actual=independently("complete whole-world angular and temporal probe",lambda:probe.measure(w,full_phases,sp["probe_radial"],sp["probe_angles"]))
    macro=independently("separate analytic model scope",lambda:probe.certificate(w))
    pk,idx=point(job,family,sp,design,z,coeff)
    fn=out/("stage-%02d-field.npz"%num);np.savez(fn,static_and_temporal_words=z,physical_phase_knots=phases,shared_world_rotating_coefficients=coeff)
    ex={}
    if actual is not None:
        ar=np.array(actual["rows"])
        for key,j,fnc in (("gram",1,np.argmax),("curvature",2,np.argmax),("area",3,np.argmin),("normal_ball",4,np.argmax)):
            i=int(fnc(ar[:,j]));ex[key]=[float(ar[i,j]),float(ar[i,0])]
    score=1e8 if actual is None else (3*actual["maximum_gram"]+max(0.,actual["maximum_curvature"]/sp["inverse_radius"]-1)+
                  .45*max(0.,actual["maximum_normal_chord"]/sp["inverse_radius"]-1)+4*max(0.,.60-actual["minimum_area"]))
    if macro is not None and macro["held_ratio_lower"] is not None:score+=max(0.,.2-macro["held_ratio_lower"]["value"])
    if actual is not None and "shared_world_rotating_flow" in actual:
        rotation=actual["shared_world_rotating_flow"]
        least=min(rotation[str(i)]["whole_piece"]["minimum_normalized"]["value"] for i in range(4))
        score+=sp["flow_rank_weight"]*max(0.,sp["flow_training_margin"]-least)
    rec=dict(stage=num,family=family,level=sp["level"],design="seed-%s"%design["seed"],
          status="numerical_failure" if errors else "complete",error=errors or None,
          score=score,history=fit,actual=actual,analytic_bounds=macro,extrema=ex,
          separate_actual_prefix_and_collars=getattr(w,"stored_prefix",None),independent_endpoint_domain=getattr(w,"stored_endpoint_domain",None),
          returned_gc_periods=[dict(side=k[0],phase=k[1],**v) for k,v in sorted(w.gc_reports.items())],
          failed_gc_periods=[dict(side=k[0],phase=k[1],message=v) for k,v in sorted(w.gc_failures.items())],
          point_shape=list(z.shape),point_sha256=idx["frozen_words"],closed_point_sha256=pk,identity=idx,
          parent=None if parent is None else parent["point"],phase_knots=phases.tolist(),
          phase_rows=[] if actual is None else actual["rows"],phase_columns=[] if actual is None else actual["columns"],
          field_npz_bytes=fn.stat().st_size,field_npz_sha256=sha(fn.read_bytes()),elapsed_seconds=time.monotonic()-start)
    rec,invalid=finite_record(rec)
    if invalid:
        rec["nonfinite_numerical_fields"]=invalid
        errors.append(dict(where="actual fitted or independently measured numeric field",type="NonFiniteMeasurement",
                          message="Unrepresentable entries are individually null with original path and IEEE class."))
        rec["status"]="numerical_failure";rec["error"]=errors
        rec["score"]=score=1.e8
        for name in list(rec["extrema"]):
            if rec["extrema"][name][0] is None:del rec["extrema"][name]
    report=write(out/("stage-%02d-return.json"%num),rec)
    short={k:rec[k] for k in ("stage","level","family","design","status","error","score","extrema",
                 "point_shape","point_sha256","closed_point_sha256","parent")}
    short["report"]=report
    return short,dict(point=pk,z=z,flow=coeff,spec=sp,design=design,score=score,identity=idx)


def shared_evaluate_frozen(exception, finite_record, probe, raw, sha, world, times, nx, nq, x, q, ref_times):
    failures=[]
    def measured(label,call):
        try:return call()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            failures.append(dict(where=label,**exception(e)))
            return None
    world.stored_prefix=measured("independent actual prefix and collars",
        lambda:probe.independent_prefix_and_collars(world,times,nq))
    world.stored_endpoint_domain=measured("whole-angular physical endpoint moment domain",
        lambda:probe.endpoint_moment_domain(world,times,nq))
    data=measured("independent fixed-field Cartesian six-jets",
        lambda:np.stack([world.read(x,q,t) for t in ref_times]))
    actual=measured("full measured frozen field on the requested physical phase grid",
        lambda:probe.measure(world,times,nx,nq))
    row=dict(success=data is not None and actual is not None,phase_count=len(times),errors=failures,
             director=world.donor.material,actual_stencil_step=world.step,
             consistent_prefix_and_stencil=world.stored_prefix,positive_endpoint_domain=world.stored_endpoint_domain)
    if data is not None:row["sampled_sixjet_sha256"]=sha(raw(data))
    if actual is not None:
        keep=("maximum_gram","independent_closed_lip_rows","density_moments","full_second_form",
              "unpaid_normal_pairs","signed_normal_flow","physical_sections","central_height_transport",
              "full_width_curvature_transport","shared_world_rotating_flow","positive_packet_period",
              "true_cauchy_collars","cartesian_collar_against_prescribed_metric","initial_angular_dependence_and_K",
              "maximum_endpoint_quadrature_residual","minimum_observed_endpoint_matrix_singular",
              "hard_transverse_metric_relative","maximum_curvature","maximum_normal_chord","minimum_area")
        row.update({key:actual[key] for key in keep})
        row["actual_pieces"]=actual["pieces"]
    clean,invalid=finite_record(row)
    if invalid:
        clean.update(success=False,nonfinite_numerical_fields=invalid)
    return clean,data


def shared_refine(eq, evaluate_frozen, exception, field, probe, write, cur, family, dest, cfg):
    sp=cur["spec"];words=cur["z"];rows=[];sampled=[];final=None
    x,q=np.meshgrid((np.arange(41)+.27)*4/41,2*np.pi*(np.arange(53)+.18)/53,indexing="ij")
    ref_times=(0.,.271,.5,.763,1.)
    for n,(mult,count) in enumerate(zip(cfg["director_multipliers"],cfg["fixed_phase_counts"])):
        times=np.linspace(0.,1.,count)
        def evaluate(resolution,stencil_scale):
            try:
                world=field.World(sp,family,cur["design"],words,level=resolution)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                return dict(success=False,phase_count=count,errors=[dict(where="construct physical field",**exception(e))]),None,None
            world.step/=stencil_scale;world.flow_coeff=cur["flow"];world.flow_offsets=cfg["frozen_flow_offset_counts"][n]
            row,data=evaluate_frozen(world,times,cfg["fixed_radial"][n],cfg["fixed_angles"][n],x,q,ref_times)
            return row,data,world
        entry,a,world=evaluate(1.,mult)
        # The terminal receives this real fixed word and standard physical
        # representation, independently of every optional quadrature/probe result.
        if n==len(cfg["fixed_phase_counts"])-1:final=world
        sampled.append(a)
        if mult==1:
            alternate=dict(entry);b=a
        else:
            alternate,b,_=evaluate(mult,1.)
        compared=dict(director_multiplier=mult,complete_phases=count,success=alternate["success"],
                errors=alternate.get("errors"),positive_endpoint_domain=alternate.get("positive_endpoint_domain"),
                consistent_prefix_and_stencil=alternate.get("consistent_prefix_and_stencil"))
        for new,old in (("maximum_own_initial_metric","maximum_gram"),("actual_five_sections","physical_sections"),
                        ("complete_sixjet_sha256","sampled_sixjet_sha256"),("maximum_curvature","maximum_curvature"),
                        ("maximum_normal_chord","maximum_normal_chord"),("minimum_area","minimum_area"),
                        ("nonfinite_numerical_fields","nonfinite_numerical_fields")):
            if old in alternate:compared[new]=alternate[old]
        if b is not None and a is not None:
            try:
                diff=b-a
                compared.update(position_difference_to_frozen=float(np.max(np.linalg.norm(diff[...,0,:],axis=-1))),
                                sixjet_difference_to_frozen=float(np.max(np.linalg.norm(diff,axis=-1))),
                                maximum_initial_Gram_difference=float(np.max(eq.rel(eq.quantities(b[0])[0],eq.quantities(a[0])[0]))))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                compared["comparison_error"]=exception(e)
        entry["level"]=n;entry["original_complete_rediscretization"]=compared;rows.append(entry)
    if sampled[-1] is not None:
        for a,row in zip(sampled,rows):
            if a is None:continue
            try:
                g0=eq.quantities(sampled[-1][0])[0];offset=a-sampled[-1]
                row.update(maximum_position_difference=float(np.max(np.linalg.norm(offset[...,0,:],axis=-1))),
                     maximum_sixjet_difference=float(np.max(np.linalg.norm(offset,axis=-1))),
                     maximum_gram_vs_finest_real_F0=max(float(np.max(eq.rel(eq.quantities(j)[0],g0))) for j in a))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                row["cross_refinement_error"]=exception(e)
    if final is None:
        # A fresh original-resolution construction is the only available
        # terminal input if even the last primary evaluator failed to construct.
        try:
            final=field.World(sp,family,cur["design"],words,level=1.)
            final.flow_coeff=cur["flow"];final.flow_offsets=cfg["frozen_flow_offset_counts"][-1]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            rows[-1]["terminal_construction_error"]=exception(e)
    record=write(dest/"fixed-field-refinement.json",dict(family=family,point=cur["point"],
           shared_ambient_rotation=probe.identity(cur["flow"]),fixed_inverse_metric=cur["identity"]["frozen_initial_metric"],
           frozen_words=cur["identity"]["frozen_words"],phase_angles=ref_times,evaluations=rows,
           interpretation="Each fixed evaluation and original physical rediscretization has its own actual phase-zero reference and independent diagnostic outcomes. The complete 69-phase physical terminal always attempts the actual frozen level-one field from its word."))
    return final,record
