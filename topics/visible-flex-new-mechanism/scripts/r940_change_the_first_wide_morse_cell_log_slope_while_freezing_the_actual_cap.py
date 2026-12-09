"""Change the actual first wide Morse cell while freezing the actual last cap.

The physical slope is w=lambda*s*V*exp(q), with q supported strictly inside
the first positive-radius cell core. Endpoint germs and the whole subsequent
tail are unchanged. Every evaluated control and every accepted transition is
retained. Numerical shooting and sample gates are not interval certificates.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize,LinearConstraint
from scipy.special import expit
from numpy.polynomial.legendre import leggauss

def module(name,filename):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(filename))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result);return result
wide=module("first_cell_exact_definitions","r940_compute_the_wide_first_morse_cell_and_its_actual_physical_tail.py")
matcher=module("actual_frozen_polar_cap","r940_match_the_actual_wide_morse_head_on_the_regular_polar_lid.py")
old=wide.old
def emit(tag,row):print("ACTUAL_FIRST_CELL_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def step(t):
    x=np.asarray(t,dtype=float);ans=np.zeros_like(x);ans[x>=1]=1
    mask=(x>0)&(x<1);z=x[mask];ans[mask]=expit(-1/z+1/(1-z))
    return ans
def stepp(t):
    x=np.asarray(t,dtype=float);ans=np.zeros_like(x);mask=(x>0)&(x<1)
    z=x[mask];v=step(z);ans[mask]=v*(1-v)*(1/z**2+1/(1-z)**2)
    return ans
def unit(v):
    v=np.asarray(v,dtype=float);return v/np.linalg.norm(v)
def finite(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    raise TypeError(type(v).__name__)

class ControlledCell:
    def __init__(self,cfg,folder,out):
        self.cfg=cfg;self.out=out;mp.mp.dps=cfg["decimal_precision"]
        self.freq=cfg["frequency_count"];self.nc=1+2*self.freq
        self.cell=wide.Cell(1,cfg);c=self.cell
        cut=mp.mpf(".985");ell=mp.mpf(".0001");germ=wide.straight_falling_germ(cut)
        c.scale=(cut+ell)/c.ri;c.lam=germ(cut)[0]/(c.scale*c.vi)
        self.s=float(c.scale);self.lam=float(c.lam);self.A=float(c.A);self.B=float(c.B)
        self.xi=float(c.xi);self.xr=float(c.xr);self.xo=float(c.xo)
        self.length=self.xr-self.xi;self.mid=float(cfg["interior_matching_X"])
        self.rho=lambda x:self.A*(np.exp(-x)-np.exp(-2*x))-self.B
        self.radius_solution=solve_ivp(lambda x,y:[y[1],-self.rho(x)*y[0]],
            [self.xr,self.xi],[1.,float(c.epsilon*c.A**5)],
            method="DOP853",rtol=2.3e-14,atol=1e-15,max_step=1/128,dense_output=True)
        assert self.radius_solution.success
        errors=[]
        for x in np.linspace(self.xi,self.xr,65):
            reference=np.array([float(z) for z in c.radius(mp.mpf(float(x)))])
            got=self.rv(x);errors.append(float(np.max(abs(got-reference))))
        self.radius_error=max(errors)
        assert self.radius_error<2e-12
        capcfg=json.loads((folder/cfg["frozen_cap_config"]).read_bytes())
        self.cap,_=matcher.configure(capcfg,folder)
        cap_a=np.array(cfg["frozen_actual_cap_coefficients"],dtype=float)
        self.cap_height=self.cap.exact_height(cap_a)-capcfg["directed_tail_height_upper"]
        self.cap_lines=[]
        for j in (2,3):
            def rhs(r,v):
                n,d=self.cap.nu(r,cap_a);k=r*d/(n*(1-n*n))
                return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
            sol=solve_ivp(rhs,[self.cap.start,self.cap.cut],[1.,float(j)],method="DOP853",
                rtol=2e-13,atol=2e-13,max_step=1/32768)
            assert sol.success
            self.cap_lines.append(float(sol.y[1,-1]/sol.y[0,-1]))
        self.boundary_records=[];self.left=[];self.right=[]
        entry=old.Join("frozen_straight_falling_cut",1,cut,cut+ell,germ,
                       lambda r:c.physical(r,"left"))
        for panels in cfg["entry_panels"]:
            left=[];right=[];rows=[]
            for index,j in enumerate((2,3)):
                lp=wide.forward_join(entry,j,mp.matrix([1,mp.mpf(self.cap_lines[index])]),panels)
                lv=mp.matrix([lp[0],c.vi/c.ri*lp[1]])
                tp=wide.forward_join(entry,j,mp.matrix([1,mp.mpf(cfg["old_actual_tail_cut_lines"][index])]),panels)
                tv=mp.matrix([tp[0],c.vi/c.ri*tp[1]])
                rv=c.matrix(j,c.xr)*old.inverse_unimodular(c.matrix(j,c.xi))*tv
                left.append(unit([float(v) for v in lv]))
                right.append(unit([float(v) for v in rv]))
                rows.append(dict(j=j,left_line=left[-1].tolist(),right_line=right[-1].tolist()))
            self.boundary_records.append(dict(panels=panels,rows=rows))
            self.left=np.array(left);self.right=np.array(right)
        self.gx=np.linspace(self.xi,self.xr,cfg["constraint_points"])
        self.gb,self.gdb=self.basis(self.gx);gr,gv=self.rv(self.gx)
        self.gw=self.lam*self.s*gv;self.gb0=-self.rho(self.gx)*gr/gv
        self.linear=LinearConstraint(self.gb,np.full(len(self.gx),cfg["minimum_log_multiplier"]),
            np.log(cfg["slope_cap"]/self.gw))
        z,w=leggauss(cfg["height_gauss_order"]);edges=np.linspace(self.xi,self.xr,cfg["height_subintervals"]+1)
        self.hx=np.concatenate([(a+b)/2+(b-a)*z/2 for a,b in zip(edges[:-1],edges[1:])])
        hw=np.concatenate([(b-a)*w/2 for a,b in zip(edges[:-1],edges[1:])])
        hr,hv=self.rv(self.hx);self.hb,_=self.basis(self.hx)
        self.hweights=hw*self.lam*self.s**2*hv*hv
        self.cache={};self.evaluation_count=0
        self.proposal_file=(out/"every-evaluated-first-cell-control.jsonl").open("w")
        emit("FIXED_INPUT",dict(actual_cap_parent=cfg["actual_cap_parent_run"],
            frozen_cap_coefficients=cap_a.tolist(),reintegrated_cap_cut_lines=self.cap_lines,
            numerical_cap_height_to_cut=self.cap_height,first_cell_scale=self.s,
            first_lambda=self.lam,X_i=self.xi,X_R=self.xr,X_o=self.xo,
            numerical_radius_check_max_error=self.radius_error,
            actual_boundary_comparisons=self.boundary_records,
            fixed_tail_source_run=cfg["tail_source_run"],
            unmodified_remainder_height_charge=cfg["outside_controlled_core_height_upper"]))
    def rv(self,x):return self.radius_solution.sol(x)
    def basis(self,x):
        xx=np.atleast_1d(np.asarray(x,dtype=float));t=(xx-self.xi)/self.length
        a=self.cfg["support_inner_fraction"];d=self.cfg["envelope_transition_fraction"]
        L=step((t-a)/d);R=step((1-a-t)/d);E=L*R
        dE=(stepp((t-a)/d)*R-L*stepp((1-a-t)/d))/d
        columns=[np.ones_like(t)];derivatives=[np.zeros_like(t)]
        for k in range(1,self.freq+1):
            omega=2*math.pi*k
            columns.extend([np.cos(omega*t),np.sin(omega*t)])
            derivatives.extend([-omega*np.sin(omega*t),omega*np.cos(omega*t)])
        C=np.array(columns).T;D=np.array(derivatives).T
        return E[:,None]*C,(dE[:,None]*C+E[:,None]*D)/self.length
    def heights(self,a):
        e=np.exp(self.hb@a);terms=self.hweights*e
        height=self.cap_height+self.cfg["outside_controlled_core_height_upper"]+float(terms.sum())
        return height,terms@self.hb
    def geometric_values(self,a):
        q=self.gb@a;qx=self.gdb@a;e=np.exp(q)
        w=self.gw*e;wr=self.lam*e*(self.gb0+qx)
        height,_=self.heights(a)
        return dict(height=height,sampled_slope_max=float(w.max()),
            sampled_raw_slope_derivative_max=float(abs(wr).max()),
            log_multiplier_min=float(q.min()),log_multiplier_max=float(q.max()),
            coefficient_absolute_max=float(abs(a).max()),
            minimum_margin=float(min(self.cfg["height_cap"]-height,
                self.cfg["slope_cap"]-w.max(),self.cfg["raw_derivative_cap"]-abs(wr).max(),
                q.min()-self.cfg["minimum_log_multiplier"],self.cfg["coefficient_bound"]-abs(a).max())))
    def constraints(self):
        def vals(a):
            q=self.gb@a;qx=self.gdb@a;wr=self.lam*np.exp(q)*(self.gb0+qx)
            return np.r_[self.cfg["raw_derivative_cap"]-wr,self.cfg["raw_derivative_cap"]+wr]
        def jac(a):
            q=self.gb@a;qx=self.gdb@a
            D=self.lam*np.exp(q)[:,None]*(self.gb*(self.gb0+qx)[:,None]+self.gdb)
            return np.r_[-D,D]
        return [self.linear,dict(type="ineq",fun=vals,jac=jac),
            dict(type="ineq",fun=lambda a:self.cfg["height_cap"]-self.heights(a)[0],
                 jac=lambda a:-self.heights(a)[1])]
    def integrate(self,a,initial,endpoints,tolerance,maximum_step,dense=False):
        start=np.zeros((2,2,self.nc+1));start[:,:,0]=initial;m=np.array([4.,9.])
        def rhs(x,flat):
            y=flat.reshape(2,2,self.nc+1);B,Bx=self.basis(x);d=Bx[0]
            qx=float(d@a);r,v=self.rv(x);factor=m*(-self.rho(x)+qx*v/r)
            z=np.empty_like(y);z[:,0,:]=y[:,1,:]
            z[:,1,:]=factor[:,None]*y[:,0,:]-qx*y[:,1,:]
            z[:,1,1:]+=(m*v/r*y[:,0,0]-y[:,1,0])[:,None]*d
            return z.ravel()
        sol=solve_ivp(rhs,endpoints,start.ravel(),method="DOP853",rtol=tolerance,
            atol=tolerance*.03,max_step=maximum_step,dense_output=dense)
        if not sol.success:raise ArithmeticError(sol.message)
        return sol
    def mode(self,a,tolerance=2e-10,maximum_step=.06,record=True):
        a=np.asarray(a,dtype=float);key=(a.tobytes(),tolerance,maximum_step)
        if key in self.cache:return self.cache[key]
        L=self.integrate(a,self.left,[self.xi,self.mid],tolerance,maximum_step)
        R=self.integrate(a,self.right,[self.xr,self.mid],tolerance,maximum_step)
        def normalize(sol):
            v=sol.y[:,-1].reshape(2,2,self.nc+1)
            n=np.linalg.norm(v[:,:,0],axis=1);u=v[:,:,0]/n[:,None]
            D=(v[:,:,1:]-u[:,:,None]*np.einsum("ij,ijk->ik",u,v[:,:,1:])[:,None,:])/n[:,None,None]
            return u,D
        l,dl=normalize(L);r,dr=normalize(R)
        res=l[:,0]*r[:,1]-l[:,1]*r[:,0]
        J=dl[:,0,:]*r[:,1,None]-dl[:,1,:]*r[:,0,None]+l[:,0,None]*dr[:,1,:]-l[:,1,None]*dr[:,0,:]
        ans=(res,J,l,r);self.cache[key]=ans
        if len(self.cache)>12:self.cache.pop(next(iter(self.cache)))
        if record:
            self.evaluation_count+=1
            row=dict(evaluation=self.evaluation_count,coefficients=a.tolist(),residual=res.tolist(),
                geometry=self.geometric_values(a),ode_tolerance=tolerance,max_X_step=maximum_step)
            self.proposal_file.write(json.dumps(row,allow_nan=False)+"\n");self.proposal_file.flush()
        return ans
    def objective(self,a,tolerance,maximum_step):
        r,J,_,_=self.mode(a,tolerance,maximum_step)
        return float(r@r),2*r@J
    def independent(self,a):
        x=np.linspace(self.xi,self.xr,self.cfg["independent_points"])
        B,Bx=self.basis(x);q=B@a;qx=Bx@a;r,v=self.rv(x)
        w=self.lam*self.s*v*np.exp(q);wr=self.lam*np.exp(q)*(-self.rho(x)*r/v+qx)
        rr,J,_,_=self.mode(a,2e-13,.015)
        finer_z,finer_w=leggauss(2*self.cfg["height_gauss_order"])
        edges=np.linspace(self.xi,self.xr,2*self.cfg["height_subintervals"]+1)
        h=0.
        for l,u in zip(edges[:-1],edges[1:]):
            xx=(l+u)/2+(u-l)*finer_z/2;_,vv=self.rv(xx);b,_=self.basis(xx)
            h+=(u-l)/2*float(finer_w@(self.lam*self.s**2*vv*vv*np.exp(b@a)))
        total=self.cap_height+self.cfg["outside_controlled_core_height_upper"]+h
        row=dict(coefficients=a.tolist(),true_interior_residual=rr.tolist(),
            true_jacobian_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
            sampled_slope_max=float(w.max()),sampled_raw_derivative_max=float(abs(wr).max()),
            sampled_meridian_curvature_max=float(np.max(abs(wr)/(1+w*w)**1.5)),
            sampled_parallel_curvature_max=float(np.max(w/np.sqrt(1+w*w)/(self.s*r))),
            controlled_core_height=h,conservative_numerical_whole_height=total,
            original_quadrature_difference=total-self.heights(a)[0],
            minimum_log_multiplier=float(q.min()),maximum_log_multiplier=float(q.max()),
            sampled_physical_gate=bool(total<=self.cfg["height_cap"]+1e-10 and
                w.max()<=self.cfg["slope_cap"]+1e-10 and
                abs(wr).max()<=self.cfg["raw_derivative_cap"]+1e-10),
            numerical_root=bool(np.max(abs(rr))<self.cfg["true_residual_target"]),
            directed_root=False,changed_cap_and_core_continuous_geometry=False,
            nonlinear_family=False)
        array=self.out/"actual-first-cell-physical-profile.npz"
        np.savez_compressed(array,X=x,radius=self.s*r,slope=w,slope_derivative=wr,
                            log_multiplier=q,coefficients=a)
        row["array_sha256"]=digest(array);row["array_bytes"]=array.stat().st_size
        return row

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    c=ControlledCell(cfg,cfgpath.parent,out);a=np.array(cfg["initial_log_controls"],dtype=float)
    stages=[];corrections=[];initial=c.mode(a,2e-13,.02)[0]
    emit("INITIAL",dict(residual=initial.tolist(),geometry=c.geometric_values(a)))
    initial_J=c.mode(a,2e-13,.02)[1];checks=[]
    for k in (1,2,3):
        direction=np.cos(np.arange(c.nc)+k);direction/=np.linalg.norm(direction);h=1e-5
        fd=(c.mode(a+h*direction,2e-13,.02)[0]-c.mode(a-h*direction,2e-13,.02)[0])/(2*h)
        analytic=initial_J@direction;error=float(np.max(abs(fd-analytic)))
        checks.append(dict(direction=direction.tolist(),analytic=analytic.tolist(),
                           finite_difference=fd.tolist(),absolute_error=error))
        assert error<1e-6
    emit("TRUE_DERIVATIVE_CHECK",dict(rows=checks))
    for stage in cfg["stages"]:
        before=c.mode(a,2e-13,.02)[0]
        result=minimize(lambda b:c.objective(b,stage["tolerance"],stage["max_step"]),a,
            jac=True,method="SLSQP",constraints=c.constraints(),
            bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*c.nc,
            options=dict(maxiter=stage["iterations"],ftol=1e-20,disp=False))
        proposal=np.array(result.x);proposed_res=c.mode(proposal,2e-13,.02)[0]
        proposal_geometry=c.geometric_values(proposal);old_a=a.copy();accepted=0.
        for k in range(cfg["maximum_backtracking_halvings"]):
            fraction=2.**(-k);candidate=old_a+fraction*(proposal-old_a)
            geo=c.geometric_values(candidate)
            if geo["minimum_margin"]<-1e-10:continue
            rr=c.mode(candidate,2e-13,.02)[0]
            if np.linalg.norm(rr)<np.linalg.norm(before):
                a=candidate;accepted=fraction;break
        final=c.mode(a,2e-13,.02)[0]
        row=dict(settings=stage,iterations=int(result.nit),optimizer_success=bool(result.success),
            optimizer_message=str(result.message),proposed_coefficients=proposal.tolist(),
            proposed_true_residual=proposed_res.tolist(),proposed_geometry=proposal_geometry,
            accepted_fraction=accepted,accepted_coefficients=a.tolist(),
            accepted_true_residual=final.tolist(),accepted_geometry=c.geometric_values(a))
        stages.append(row);emit("STAGE",row)
        (out/"actual-first-cell-partial.json").write_text(json.dumps(stages,indent=2)+"\n")
        if np.max(abs(final))<cfg["true_residual_target"]:break
    for iteration in range(cfg["maximum_true_corrections"]):
        r,J,_,_=c.mode(a,2e-13,.015)
        if np.max(abs(r))<cfg["true_residual_target"]:break
        delta=-J.T@np.linalg.solve(J@J.T,r);accepted=False;trials=[]
        for k in range(cfg["maximum_backtracking_halvings"]):
            fraction=2.**(-k);b=a+fraction*delta;geo=c.geometric_values(b)
            trial=dict(fraction=fraction,coefficients=b.tolist(),geometry=geo)
            if geo["minimum_margin"]<-1e-11:trials.append(trial);continue
            rr=c.mode(b,2e-13,.015)[0];trial["residual"]=rr.tolist();trials.append(trial)
            if np.linalg.norm(rr)<np.linalg.norm(r):
                a=b;accepted=True;break
        row=dict(iteration=iteration,accepted=accepted,trials=trials,
                 accepted_coefficients=a.tolist())
        corrections.append(row);emit("CORRECTION",row)
        if not accepted:break
    independent=c.independent(a);emit("INDEPENDENT",independent)
    c.proposal_file.close()
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),initial_residual=initial.tolist(),
        fixed_boundaries=c.boundary_records,stages=stages,true_corrections=corrections,
        independent=independent,evaluations=c.evaluation_count,
        proposal_history_sha256=digest(out/"every-evaluated-first-cell-control.jsonl"),
        wall_seconds=time.perf_counter()-began)
    path=out/"actual-first-cell-log-slope-matching.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(output_sha256=digest(path),config_sha256=report["config_sha256"],
        proposal_history_sha256=report["proposal_history_sha256"],evaluations=c.evaluation_count,
        wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
