"""Continue actual regular polar double shooting while localizing both fields.

All controls change the real normal-slope profile. The endpoint remains an
explicit positive-cut target. Full-tail kernels and nonlinear isometries are
not asserted. The old shooting coefficients are frozen inside the baseline.
"""
import hashlib,importlib.util,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq,minimize,LinearConstraint
BASE_NAME="r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core.py"
spec=importlib.util.spec_from_file_location("actual_high_excess_base",Path(__file__).with_name(BASE_NAME))
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def emit(name,obj):print("ACTUAL_REGULAR_POLAR_"+name,json.dumps(obj,allow_nan=False),flush=True)

class Shooting:
    def __init__(self,cfg,parent):
        self.cfg=cfg;self.base=base.Profile(parent);self.modes=np.array([4.,9.])
        self.frequency_count=4;self.nc=9+cfg["outer_bumps"]
        self.reference_coeff=np.array(cfg["reference_coefficients"],dtype=float)
        self.eps=cfg["center_paraboloid_slope"];self.scale=cfg["control_scale"]
        self.l=self.base.peakleft+1e-5;self.u=cfg["control_right"]
        self.yl=math.log(self.l);self.yu=math.log(self.u)
        self.p0=self.base.w0*self.base.r0**(2*self.modes-1)
        self.cut=brentq(lambda r:self.nu(r,np.zeros(self.nc))[0]/
            math.sqrt(1-self.nu(r,np.zeros(self.nc))[0]**2)-cfg["positive_cut_slope"],
            self.base.right-self.base.eps,self.base.right-1e-10,xtol=2e-15)
        self.start=cfg["polar_start_radius"]
        self.left=[];self.right=[];self.prefix=[];self.suffix=[]
        for j in (2,3):
            def rhs(r,v):
                n,d=self.nu(r,np.zeros(self.nc));k=r*d/(n*(1-n*n))
                return [v[1]/r,((1-k)*v[1]+j*j*k*v[0])/r]
            a=solve_ivp(rhs,[self.start,self.l],[1.,float(j)],
                rtol=3e-12,atol=1e-13,max_step=0.0002,method="DOP853",dense_output=True)
            b=solve_ivp(rhs,[self.cut,self.u],[1.,float(j*j)],
                rtol=3e-12,atol=1e-13,max_step=0.0002,method="DOP853",dense_output=True)
            assert a.success and b.success
            self.prefix.append(a);self.suffix.append(b)
            self.left.append(self.fp_to_vz(self.l,a.y[:,-1],j))
            self.right.append(self.fp_to_vz(self.u,b.y[:,-1],j))
        self.left=np.array(self.left);self.right=np.array(self.right)
        f_back=np.array([v.y[0,-1] for v in self.suffix])
        self.log_cut_constants=self.modes*math.log(self.u/self.l)+np.log(abs(self.right[:,0]/self.left[:,0]/f_back))
        self.boundary_report=[dict(j=j,regular_state_at_control_start=self.prefix[i].y[:,-1].tolist(),
            outer_target_backpropagated_state=self.suffix[i].y[:,-1].tolist(),
            regular_control_unit_vector=self.left[i].tolist(),
            outer_control_unit_vector=self.right[i].tolist())
            for i,j in enumerate((2,3))]
        points=sorted(set([0.,.02,.03,.04,self.l,self.u,self.base.R]+self.base.breakpoints))
        self.outside_h=0.
        for a,b in zip(points[:-1],points[1:]):
            if b<=self.l or a>=self.u:
                self.outside_h+=quad(lambda r:self.height_integrand(r,np.zeros(self.nc)),a,b,
                                      epsabs=3e-12,epsrel=3e-12,limit=160)[0]
        self.make_grid(cfg["working_panels"])
        rr=np.linspace(self.l,self.u,cfg["constraint_points"])
        self.cr=rr;self.cn=np.array([self.nu(r,np.zeros(self.nc)) for r in rr])
        self.cb,self.cdb=self.basis(rr)
        self.nu_lower=np.where(rr<=self.base.peakright,cfg["platform_nu_min"],cfg["outer_nu_min"])
        # Every linear inequality is checked on a denser independent grid later.
        matrix=np.vstack([self.cb,-self.cb,self.cdb,-self.cdb])
        upper=np.r_[cfg["nu_max"]-self.cn[:,0],self.cn[:,0]-self.nu_lower,
                    cfg["meridian_curvature_cap"]-self.cn[:,1],
                    cfg["meridian_curvature_cap"]+self.cn[:,1]]
        self.linear=LinearConstraint(matrix,np.full(len(upper),-np.inf),upper)
        self.last_key=None
    def base_nu(self,r):
        n,d=self.base.at(float(r))
        if r<.04:
            h=math.sqrt(1+(self.eps*r)**2);v=self.eps*r/h;vp=self.eps/h**3
            if r<=.03:c,cp=1.,0.
            else:c=1-base.step((r-.03)/.01);cp=-base.stepp((r-.03)/.01)/.01
            n+=c*v;d+=c*vp+cp*v
        if self.base.peakleft+1e-5<r<self.base.peakright-1e-5:
            b,db=self.short_basis(r)
            n+=float(b[0]@self.reference_coeff);d+=float(db[0]@self.reference_coeff)
        return n,d
    def short_basis(self,r):
        rr=np.atleast_1d(np.asarray(r,dtype=float))
        l=self.base.peakleft+1e-5;u=self.base.peakright-1e-5
        t=(rr-l)/(u-l);delta=.1
        L=base.step(t/delta);R=base.step((1-t)/delta);E=L*R
        dE=(base.stepp(t/delta)*R-L*base.stepp((1-t)/delta))/delta
        terms=[np.ones_like(t)];ders=[np.zeros_like(t)]
        for k in range(1,5):
            v=2*math.pi*k
            terms.extend([np.cos(v*t),np.sin(v*t)])
            ders.extend([-v*np.sin(v*t),v*np.cos(v*t)])
        M=np.array(terms).T;D=np.array(ders).T
        return .005*E[:,None]*M,.005*(dE[:,None]*M+E[:,None]*D)/(u-l)
    def basis(self,r):
        rr=np.atleast_1d(np.asarray(r,dtype=float));B,D=self.short_basis(rr)
        centers=np.linspace(self.cfg["outer_first_center"],self.cfg["outer_last_center"],self.cfg["outer_bumps"])
        half=self.cfg["outer_half_width"];width=self.cfg["outer_window_width"]
        tl=(rr-self.base.peakright)/width;tr=(self.u-rr)/width
        L=base.step(tl);R=base.step(tr);window=L*R
        dw=(base.stepp(tl)*R-L*base.stepp(tr))/width
        columns=[];ders=[]
        for center in centers:
            t=(rr-center+half)/(2*half);q=base.step(t)
            v=4*q*(1-q);vp=4*base.stepp(t)*(1-2*q)/(2*half)
            columns.append(self.cfg["outer_control_scale"]*window*v)
            ders.append(self.cfg["outer_control_scale"]*(window*vp+dw*v))
        return np.column_stack([B,*columns]),np.column_stack([D,*ders])
    def nu(self,r,a):
        n,d=self.base_nu(r)
        if self.l<r<self.u and np.any(a):
            b,db=self.basis(r);n+=float(b[0]@a);d+=float(db[0]@a)
        return n,d
    def height_integrand(self,r,a):
        n,_=self.nu(r,a)
        return n/math.sqrt(1-n*n)
    def fp_to_vz(self,r,fp,j):
        n,_=self.base_nu(r);w=n/math.sqrt(1-n*n);P=w*r**(2*j*j-1)/self.p0[0 if j==2 else 1]
        out=np.array([fp[0],P*(fp[1]-j*j*fp[0])])
        return out/np.linalg.norm(out)
    def make_grid(self,N):
        self.N=N;edge=np.linspace(self.yl,self.yu,N+1);self.mid=np.exp((edge[:-1]+edge[1:])/2)
        self.h=(self.yu-self.yl)/N
        self.dr=np.diff(np.exp(edge))
        self.bn=np.array([self.base_nu(float(r))[0] for r in self.mid])
        self.B,self.dB=self.basis(self.mid)
        self.rpower=self.mid[:,None]**(2*self.modes[None,:]-1)/self.p0
        self.k=np.sqrt(self.modes*(self.modes-1))
        self.co=np.cos(self.k*self.h);self.si=np.sin(self.k*self.h)
        self.last_key=None
    def height_and_gradient(self,a):
        n=self.bn+self.B@a
        if np.any(n>=1) or np.any(n<=0):return 1e6,np.zeros(self.nc)
        den=np.sqrt(1-n*n);w=n/den
        return self.outside_h+float(self.dr@w),(self.dr/den**3)@self.B
    def transfer(self,a):
        key=np.asarray(a).tobytes()
        if key==self.last_key:return self.last_value
        n=self.bn+self.B@a
        # Invalid trial points have an explicit penalty and are never accepted.
        n=np.clip(n,1e-5,1-1e-8)
        w=n/np.sqrt(1-n*n);P=w[:,None]*self.rpower
        dlog=self.B/(n*(1-n*n))[:,None]
        v=self.left.copy();dv=np.zeros((2,2,self.nc));lognorm=np.zeros(2);loggrad=np.zeros((2,self.nc))
        for i in range(self.N):
            b=self.si/(self.k*P[i]);d=-self.k*P[i]*self.si
            f,z=v[:,0].copy(),v[:,1].copy()
            df,dz=dv[:,0,:].copy(),dv[:,1,:].copy()
            nv=np.array([self.co*f+b*z,d*f+self.co*z]).T
            nd=np.stack([self.co[:,None]*df+b[:,None]*dz-
                         (b*z)[:,None]*dlog[i],
                         d[:,None]*df+self.co[:,None]*dz+
                         (d*f)[:,None]*dlog[i]],axis=1)
            norm=np.linalg.norm(nv,axis=1);v=nv/norm[:,None]
            contraction=np.einsum("ij,ijk->ik",v,nd)
            loggrad+=contraction/norm[:,None]
            dv=(nd-v[:,:,None]*contraction[:,None,:])/norm[:,None,None]
            lognorm+=np.log(norm)
        res=v[:,0]*self.right[:,1]-v[:,1]*self.right[:,0]
        jac=dv[:,0,:]*self.right[:,1,None]-dv[:,1,:]*self.right[:,0,None]
        self.last_key=key;self.last_value=(res,jac,lognorm,loggrad)
        return self.last_value
    def objective(self,a):
        r,J,ln,LJ=self.transfer(a);values=ln+self.log_cut_constants
        beta=2.;maximum=float(values.max());weights=np.exp(beta*(values-maximum))
        weights/=weights.sum()
        objective=maximum+math.log(np.exp(beta*(values-maximum)).sum())/beta
        regularizer=self.cfg["control_regularizer"]
        return float(objective+regularizer*(a@a)),weights@LJ+2*regularizer*a
    def constraints(self):
        return [self.linear,dict(type="ineq",
          fun=lambda a:self.cfg["height_cap"]-self.height_and_gradient(a)[0],
          jac=lambda a:-self.height_and_gradient(a)[1]),
          dict(type="eq",fun=lambda a:self.transfer(a)[0],jac=lambda a:self.transfer(a)[1])]
    def feasible(self,a,tol=0.):
        n=self.cn[:,0]+self.cb@a;d=self.cn[:,1]+self.cdb@a
        return (np.max(n)<=self.cfg["nu_max"]+tol and np.min(n-self.nu_lower)>=-tol
          and np.max(abs(d))<=self.cfg["meridian_curvature_cap"]+tol
          and self.height_and_gradient(a)[0]<=self.cfg["height_cap"]+tol)
    def exact_transfer(self,a,max_step_divisor=256):
        nc=self.nc;initial=np.zeros((2,2,1+nc));initial[:,:,0]=self.left
        def rhs(y,state):
            r=math.exp(y);n,_=self.nu(r,a);w=n/math.sqrt(1-n*n)
            B,_=self.basis(r);dl=B[0]/(n*(1-n*n))
            P=w*r**(2*self.modes-1)/self.p0
            s=state.reshape(2,2,1+nc);out=np.empty_like(s)
            out[:,0,:]=s[:,1,:]/P[:,None]
            out[:,1,:]=-self.k[:,None]**2*P[:,None]*s[:,0,:]
            out[:,0,1:]-=(s[:,1,0]/P)[:,None]*dl
            out[:,1,1:]+=(-self.k**2*P*s[:,0,0])[:,None]*dl
            return out.ravel()
        sol=solve_ivp(rhs,[self.yl,self.yu],initial.ravel(),method="DOP853",rtol=2e-11,atol=1e-12,
                      max_step=(self.yu-self.yl)/max_step_divisor,dense_output=True)
        assert sol.success
        raw=sol.y[:,-1].reshape(2,2,1+nc);v=raw[:,:,0];der=raw[:,:,1:]
        norm=np.linalg.norm(v,axis=1);v=v/norm[:,None]
        der=(der-v[:,:,None]*np.einsum("ij,ijk->ik",v,der)[:,None,:])/norm[:,None,None]
        residual=v[:,0]*self.right[:,1]-v[:,1]*self.right[:,0]
        jac=der[:,0,:]*self.right[:,1,None]-der[:,1,:]*self.right[:,0,None]
        return residual,jac,sol
    def exact_height(self,a):
        h=quad(lambda r:self.height_integrand(r,a),self.l,self.u,epsabs=2e-11,epsrel=2e-11,
               points=[self.base.rl-self.base.blend,self.base.rl,self.base.rr,self.base.rr+self.base.blend],
               limit=250)[0]
        return self.outside_h+h
    def independent(self,a):
        rr=np.unique(np.r_[np.linspace(0,1,self.cfg["independent_profile_points"]),
                  np.linspace(self.l,self.u,self.cfg["independent_control_points"]),self.base.breakpoints,.03,.04])
        val=np.array([self.nu(float(r),a) for r in rr]);n,d=val[:,0],val[:,1]
        assert np.max(n)<1 and np.min(n)>=0
        w=n/np.sqrt(1-n*n)
        par=np.divide(n,rr,out=np.full_like(rr,self.eps),where=rr>0)
        h=self.exact_height(a);R=1.;rho=.4;eta=.001;H0=.01
        rho=.35
        # This upper bound assumes the continuous constraints, which are only
        # sampled in this optimization and require a subsequent directed run.
        kr=2.4;start=.021;plateau_min=.95;wp=plateau_min/math.sqrt(1-plateau_min**2)
        c=self.base.peakleft;d=self.base.peakright
        hc=h-(1-math.sqrt(1-self.base.p**2))/kr;hd=hc-wp*(d-c)
        cross=max(rho+1/kr+math.hypot(R+eta+start,h+rho+H0-1/kr),
          rho+math.hypot(c+R+eta,hc+rho+H0),
          rho+math.hypot(d+R+eta,hd+rho+H0),
          rho+math.hypot(2*R+eta,hd+rho+H0))
        D=max(math.hypot(2*R,h),2*rho+math.hypot(2*(R+eta),H0),cross)
        res,J,sol=self.exact_transfer(a,512)
        row=dict(coefficients=a.tolist(),whole_height_quadrature=h,
                 conditional_sharper_closed_diameter_formula_at_that_height=D,
                 changed_shell_normal_radius=.35,
                 independent_nu_min=float(n.min()),independent_nu_max=float(n.max()),
                 independent_meridian_curvature_max=float(abs(d).max()),
                 independent_parallel_curvature_max=float(abs(par).max()),
                 independent_ode_projective_residual=res.tolist(),
                 residual_jacobian_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
                 positive_cut_radius=self.cut,positive_cut_slope=self.cfg["positive_cut_slope"],
                 endpoint_target_p_over_f=[4,9],true_flat_tail_included=False,
                 continuous_interval_geometry_certificate=False,nonlinear_isometry=False)
        return row,dict(r=rr,nu=n,nu_r=d,w=w,coefficients=a)
def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw)
    parentpath=cfgpath.parent/cfg["parent_config_name"];parent=json.loads(parentpath.read_bytes())
    began=time.perf_counter();s=Shooting(cfg,parent)
    zero=np.zeros(s.nc);baseline=s.transfer(zero)
    emit("LOCALIZATION_INITIAL",dict(boundary_lines=s.boundary_report,
       actual_old_profile_in_new_basis=True,line_residual=baseline[0].tolist(),
       outer_height_over_control_start=np.exp(baseline[2]+s.log_cut_constants).tolist(),
       actual_height=s.height_and_gradient(zero)[0],controls=s.nc))
    history=[];best=zero.copy();best_value=s.objective(best)[0];callback_count=0
    def checkpoint(a,kind):
        nonlocal best,best_value,callback_count
        r,J,ln,LJ=s.transfer(a);val=s.objective(a)[0]
        feasible=bool(s.feasible(a,3e-8));line_ok=float(np.max(abs(r)))<3e-7
        if feasible and line_ok and val<best_value:
            best=a.copy();best_value=val
        row=dict(kind=kind,callback=callback_count,objective=val,line_residual=r.tolist(),
            outer_height_over_control_start=np.exp(np.minimum(ln+s.log_cut_constants,700)).tolist(),
            height=s.height_and_gradient(a)[0],feasible=feasible,line_ok=line_ok,
            coefficients=a.tolist())
        history.append(row)
        (out/"actual-localization-checkpoint.json").write_text(json.dumps(dict(best_coefficients=best.tolist(),
            best_objective=best_value,last=row),indent=2,allow_nan=False)+"\n")
        emit("LOCALIZATION_RETURN",row)
    def callback(a):
        nonlocal callback_count
        callback_count+=1
        if callback_count%10==0:checkpoint(a,"accepted_optimizer_iterate")
    # A finite-difference derivative check prices the analytic normalized
    # transfer sensitivities used by this different objective.
    direction=np.random.default_rng(cfg["seed"]).normal(size=s.nc)
    direction/=np.linalg.norm(direction);eps=1e-6
    fd=(s.objective(zero+eps*direction)[0]-s.objective(zero-eps*direction)[0])/(2*eps)
    exact=float(s.objective(zero)[1]@direction)
    emit("LOCALIZATION_DERIVATIVE",dict(analytic=exact,centered_finite_difference=fd,
                                       absolute_difference=abs(fd-exact)))
    result=minimize(lambda a:s.objective(a),zero,jac=True,method="SLSQP",
      constraints=s.constraints(),bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
      callback=callback,options=dict(maxiter=cfg["iterations"],ftol=2e-12,disp=False))
    checkpoint(result.x,"last_optimizer_return")
    optimizer=dict(iterations=result.nit,success=bool(result.success),message=str(result.message))
    a=best.copy();refinements=[]
    for panels in cfg["refinement_panels"]:
        s.make_grid(panels);before=s.transfer(a)[0]
        result=minimize(lambda v:s.objective(v),a,jac=True,method="SLSQP",constraints=s.constraints(),
          bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
          options=dict(maxiter=cfg["refinement_iterations"],ftol=3e-12,disp=False))
        rr=s.transfer(result.x)[0]
        if s.feasible(result.x,5e-8) and np.max(abs(rr))<3e-7:a=result.x
        refinements.append(dict(panels=panels,before=before.tolist(),after=s.transfer(a)[0].tolist(),
              actual_outer_height_over_start=np.exp(s.transfer(a)[2]+s.log_cut_constants).tolist(),
              iterations=result.nit,coefficients=a.tolist()))
        emit("LOCALIZATION_REFINEMENT",refinements[-1])
    true_updates=[]
    for k in range(8):
        r,J,_=s.exact_transfer(a)
        if np.max(abs(r))<2e-10:break
        delta=-J.T@np.linalg.solve(J@J.T,r);accepted=False
        for power in range(15):
            candidate=a+delta*2**(-power)
            if not s.feasible(candidate,1e-7):continue
            cr,_,_=s.exact_transfer(candidate)
            if np.linalg.norm(cr)<np.linalg.norm(r):
                a=candidate;accepted=True;true_updates.append(dict(step=k,alpha=2**(-power),
                    before=r.tolist(),after=cr.tolist()))
                emit("LOCALIZATION_TRUE_ODE_UPDATE",true_updates[-1]);break
        if not accepted:break
    independent,arrays=s.independent(a);res,J,sol=s.exact_transfer(a,512)
    final=sol.y[:,-1].reshape(2,2,1+s.nc)[:,:,0]
    independent["independent_actual_outer_height_over_control_start"]=np.exp(np.log(np.linalg.norm(final,axis=1))+s.log_cut_constants).tolist()
    state=out/"actual-regular-polar-localized-profile-and-controls.npz";np.savez_compressed(state,**arrays)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),optimizer=optimizer,
       actual_optimizer_history=history,refinements=refinements,true_ode_updates=true_updates,
       independent=independent,array_sha256=hashlib.sha256(state.read_bytes()).hexdigest(),
       array_bytes=state.stat().st_size,wall_seconds=time.perf_counter()-began,
       scope="Actual changed physical profiles and localization at two positive-cut target lines only. A continuous geometry certificate, true flat tail and nonlinear isometry are still required.")
    target=out/"actual-regular-polar-localization-summary.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("LOCALIZATION_INDEPENDENT",independent)
    emit("LOCALIZATION_SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
       array_sha256=report["array_sha256"],array_bytes=report["array_bytes"],
       wall_seconds=report["wall_seconds"],config_sha256=report["config_sha256"]))
if __name__=="__main__":main()
