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
            b=solve_ivp(rhs,[self.cut,self.u],[1.,float(cfg["target_p_over_f"][0 if j==2 else 1])],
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
    def blended_linear_step(self,t):
        t=np.asarray(t,dtype=float);e=self.cfg["outer_smoothing_fraction"]
        T=np.zeros_like(t);Tp=np.zeros_like(t);T[t>=1]=1
        first=(t>0)&(t<e);middle=(t>=e)&(t<=1-e);last=(t>1-e)&(t<1)
        if np.any(first):
            z=t[first]/e
            T[first]=e*self.base.primitive.sol(z)[0]/(1-e)
            Tp[first]=base.step(z)/(1-e)
        T[middle]=(t[middle]-e/2)/(1-e);Tp[middle]=1/(1-e)
        if np.any(last):
            z=(1-t[last])/e
            T[last]=1-e*self.base.primitive.sol(z)[0]/(1-e)
            Tp[last]=base.step(z)/(1-e)
        return T,Tp
    def basis(self,r):
        rr=np.atleast_1d(np.asarray(r,dtype=float));B,D=self.short_basis(rr)
        count=self.cfg["outer_bumps"];knots=np.linspace(self.base.peakright,self.u,count+2)
        values=np.zeros((len(rr),count));derivatives=np.zeros_like(values)
        for k in range(count+1):
            width=knots[k+1]-knots[k]
            mask=(rr>=knots[k])&(rr<=knots[k+1])
            if not np.any(mask):continue
            t=(rr[mask]-knots[k])/width;T,Tp=self.blended_linear_step(t)
            if k>=1:
                values[mask,k-1]+=1-T;derivatives[mask,k-1]-=Tp/width
            if k<count:
                values[mask,k]+=T;derivatives[mask,k]+=Tp/width
        # At a shared knot the two identical contributions have zero derivative;
        # use half-open cells except the last interval to avoid double values.
        for k in range(1,len(knots)-1):
            exact=(rr==knots[k])
            if np.any(exact):
                values[exact,:]=0;values[exact,k-1]=1;derivatives[exact,:]=0
        return np.column_stack([B,self.cfg["outer_control_scale"]*values]),np.column_stack([D,self.cfg["outer_control_scale"]*derivatives])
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
        c=self.base.peakleft;plateau_right=self.base.peakright
        hc=h-(1-math.sqrt(1-self.base.p**2))/kr;hd=hc-wp*(plateau_right-c)
        cross=max(rho+1/kr+math.hypot(R+eta+start,h+rho+H0-1/kr),
          rho+math.hypot(c+R+eta,hc+rho+H0),
          rho+math.hypot(plateau_right+R+eta,hd+rho+H0),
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
                 endpoint_target_p_over_f=self.cfg["target_p_over_f"],true_flat_tail_included=False,
                 continuous_interval_geometry_certificate=False,nonlinear_isometry=False)
        return row,dict(r=rr,nu=n,nu_r=d,w=w,coefficients=a)

    def physical_linear_constraints(self,a):
        h,dh=self.height_and_gradient(a)
        A=np.vstack([self.linear.A,dh[None,:]])
        upper=np.r_[self.linear.ub-self.linear.A@a,self.cfg["height_cap"]-h]
        return A,upper
    def project_lines(self,a,max_iterations=10):
        a=np.asarray(a,dtype=float).copy()
        weight=np.r_[np.ones(9),np.full(self.nc-9,.05)]
        for iteration in range(max_iterations):
            r,J,_,_=self.transfer(a)
            if np.max(abs(r))<self.cfg["projective_tolerance"]:return a,True,iteration
            C=(J*weight)@J.T
            if np.linalg.cond(C)>1e16:return a,False,iteration
            delta=-weight*(J.T@np.linalg.solve(C,r))
            if np.linalg.norm(delta)>1:delta/=np.linalg.norm(delta)
            accepted=False
            for k in range(12):
                trial=a+2**(-k)*delta
                # Projection is allowed within the physical outer inequalities;
                # final acceptance always checks every physical inequality.
                n=self.bn+self.B@trial
                if np.min(n)<=0 or np.max(n)>=1:continue
                tr=self.transfer(trial)[0]
                if np.linalg.norm(tr)<np.linalg.norm(r):
                    a=trial;accepted=True;break
            if not accepted:return a,False,iteration
        return a,bool(np.max(abs(self.transfer(a)[0]))<self.cfg["projective_tolerance"]),max_iterations

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    parent=json.loads((cfgpath.parent/cfg["parent_config_name"]).read_bytes())
    s=Shooting(cfg,parent);history=[];a,matched,_=s.project_lines(np.zeros(s.nc),20)
    assert matched and s.feasible(a,1e-8),"The actual target lines have no feasible projected starting point"
    best=a.copy();best_value=s.objective(a)[0];accepted=0
    def save(kind,coef,extra=None):
        nonlocal best,best_value
        r,J,ln,LJ=s.transfer(coef);value=s.objective(coef)[0]
        feasible=bool(s.feasible(coef,1e-8));matched=bool(np.max(abs(r))<5e-9)
        row=dict(kind=kind,working_panels=s.N,accepted_actual_steps=accepted,
            objective=value,line_residual=r.tolist(),
            outer_height_over_incoming_height=np.exp(np.minimum(ln+s.log_cut_constants,700)).tolist(),
            full_height=s.height_and_gradient(coef)[0],feasible=feasible,matched=matched,
            coefficients=coef.tolist(),**(extra or {}))
        if feasible and matched and value<best_value:best=coef.copy();best_value=value
        history.append(row)
        checkpoint=dict(best_coefficients=best.tolist(),last_actual_coefficients=coef.tolist(),last=row)
        (out/"actual-projected-localization-checkpoint.json").write_text(json.dumps(checkpoint,indent=2)+"\n")
        emit("PROJECTED_LOCALIZATION_RETURN",row)
    save("actual_new_tail_target_start",a,dict(target_cut_p_over_f=cfg["target_p_over_f"],
        exact_infinite_tail_certificate=False))
    knots=np.linspace(s.base.peakright,s.u,s.nc-9+2)[1:-1]
    corner=cfg["seed_corner"];strength=cfg["seed_fall_slope_change"]
    seed=np.where(knots<=corner,-strength*(knots-s.base.peakright),
        -strength*(corner-s.base.peakright)*(s.u-knots)/(s.u-corner))/cfg["outer_control_scale"]
    for stage in range(1,cfg["physical_seed_steps"]+1):
        target=a.copy();target[9:]=seed*(stage/cfg["physical_seed_steps"])
        moved=False
        for halving in range(12):
            candidate=a+2**(-halving)*(target-a)
            candidate,okay,_=s.project_lines(candidate,12)
            if okay and s.feasible(candidate,1e-9):
                a=candidate;accepted+=1;moved=True
                save("actual_falling_profile_seed_step",a,dict(seed_stage=stage,alpha=2**(-halving)))
                break
        if not moved:break
    failures=[];working_pairs=list(zip(cfg["working_panel_stages"],cfg["stage_iterations"]))
    for stage_index,(panels,iterations) in enumerate(working_pairs):
        if panels!=s.N:
            s.make_grid(panels);moved=False
            for beta in [1.,.999,.99,.975,.95,.9,.8,.6,.4,.2,0.]:
                candidate,okay,_=s.project_lines(beta*a,20)
                if okay and s.feasible(candidate,1e-9):
                    a=candidate;moved=True
                    save("actual_profile_retarget_on_finer_equations",a,dict(retained_fraction=beta))
                    break
            if not moved:break
        trust=cfg["initial_step_bound"]
        for iteration in range(iterations):
            r,J,ln,LJ=s.transfer(a);value,gradient=s.objective(a)
            normal=J.T@np.linalg.solve(J@J.T,J@gradient)
            tangent=gradient-normal;tangent_norm=float(np.linalg.norm(tangent))
            if tangent_norm<1e-12:
                failures.append(dict(stage=stage_index,iteration=iteration,reason="zero actual tangent gradient"))
                break
            desired=-cfg["direction_norm"]*tangent/tangent_norm
            A,upper=s.physical_linear_constraints(a)
            linear=LinearConstraint(A,np.full(len(upper),-np.inf),upper)
            equal=LinearConstraint(J,-r,-r)
            qp=minimize(lambda d:(float(np.dot(d-desired,d-desired))/2,d-desired),
                np.zeros(s.nc),jac=True,method="SLSQP",constraints=[linear,equal],
                bounds=[(-trust,trust)]*s.nc,options=dict(maxiter=60,ftol=1e-13,disp=False))
            delta=qp.x;moved=False
            if np.linalg.norm(delta)<1e-11:
                failures.append(dict(stage=stage_index,iteration=iteration,reason="constrained tangent step vanished",
                                     qp_message=str(qp.message)))
                break
            for halving in range(15):
                alpha=2**(-halving)
                candidate,okay,corrections=s.project_lines(a+alpha*delta,12)
                if not okay or not s.feasible(candidate,1e-9):continue
                new_value=s.objective(candidate)[0]
                if new_value<value-1e-9*alpha:
                    a=candidate;accepted+=1;moved=True
                    save("actual_feasible_equality_projected_descent",a,dict(stage=stage_index,
                         iteration=iteration,alpha=alpha,projection_corrections=corrections,
                         actual_tangent_gradient_norm=tangent_norm,qp_success=bool(qp.success)))
                    trust=min(cfg["initial_step_bound"],trust*1.2)
                    break
            if not moved:
                trust*=.35
                failures.append(dict(stage=stage_index,iteration=iteration,reason="no physical matched decrease",
                    step_bound=trust,qp_message=str(qp.message)))
                if trust<1e-5:break
    # Keep the last genuine physical state, and explicitly re-evaluate the
    # previously best state on these current equations before choosing it.
    candidate,okay,_=s.project_lines(best,20)
    if okay and s.feasible(candidate,1e-9) and s.objective(candidate)[0]<s.objective(a)[0]:a=candidate
    exact_updates=[]
    for k in range(12):
        r,J,_=s.exact_transfer(a,512)
        if np.max(abs(r))<3e-10:break
        weight=np.r_[np.ones(9),np.full(s.nc-9,.05)]
        delta=-weight*(J.T@np.linalg.solve((J*weight)@J.T,r));moved=False
        for halving in range(18):
            candidate=a+2**(-halving)*delta
            if not s.feasible(candidate,1e-8):continue
            cr,_,_=s.exact_transfer(candidate,512)
            if np.linalg.norm(cr)<np.linalg.norm(r):
                a=candidate;moved=True;exact_updates.append(dict(step=k,alpha=2**(-halving),
                    before=r.tolist(),after=cr.tolist(),coefficients=a.tolist()))
                emit("PROJECTED_LOCALIZATION_TRUE_ODE_UPDATE",exact_updates[-1]);break
        if not moved:break
    independent,arrays=s.independent(a)
    r,J,sol=s.exact_transfer(a,1024);end=sol.y[:,-1].reshape(2,2,1+s.nc)[:,:,0]
    independent["independent_second_ode_line_residual"]=r.tolist()
    independent["actual_cut_height_over_incoming_height"]=np.exp(
        np.log(np.linalg.norm(end,axis=1))+s.log_cut_constants).tolist()
    mask=(arrays["r"]>=s.base.peakleft)&(arrays["r"]<=s.base.peakright)
    independent["independent_platform_normal_slope_min"]=float(arrays["nu"][mask].min())
    independent["actual_accepted_physical_steps"]=accepted
    state=out/"actual-projected-localization-physical-profile.npz";np.savez_compressed(state,**arrays)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),actual_history=history,
       rejected_or_stationary_directions=failures,independent=independent,
       actual_true_ode_corrections=exact_updates,
       array_sha256=hashlib.sha256(state.read_bytes()).hexdigest(),array_bytes=state.stat().st_size,
       wall_seconds=time.perf_counter()-began,
       scope="New physical outer-profile basis and equality-projected actual mode localization. The boundary targets are actual finite Morse-prefix lines; infinite tail, full continuous geometry and nonlinear bending remain separately required.")
    target=out/"actual-projected-localization-summary.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("PROJECTED_LOCALIZATION_INDEPENDENT",independent)
    emit("PROJECTED_LOCALIZATION_SUMMARY",dict(output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
       config_sha256=report["config_sha256"],array_sha256=report["array_sha256"],
       array_bytes=report["array_bytes"],actual_accepted_physical_steps=accepted,
       wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
