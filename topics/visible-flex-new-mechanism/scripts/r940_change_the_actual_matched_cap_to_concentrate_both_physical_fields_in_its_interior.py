"""Change the actual matched cap to seek interior field concentration.

The true 512-layer tail is fixed. This objective prices complete physical
Fourier fields in the variable platform against their actual cut fields.
Every proposed profile and true backtracking result is retained. This is
a numerical shape continuation, not a directed nonlinear family.
"""
import hashlib,importlib.util,json,math,sys,time,warnings
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,quad,IntegrationWarning
from scipy.optimize import minimize,brentq
from scipy.special import logsumexp
spec=importlib.util.spec_from_file_location("matched_physical_cap",
    Path(__file__).with_name("r940_match_the_actual_regular_cap_to_the_physical_filter_with_feasible_true_steps.py"))
parent=importlib.util.module_from_spec(spec);spec.loader.exec_module(parent)
match=parent.match
def emit(tag,row):print("ACTUAL_LOCALIZED_CAP_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

class PhysicalPrice:
    def __init__(self,s,cfg):
        self.s=s;self.cfg=cfg;self.key=None
        self.cutrows=[];self.horizrows=[]
        for i,j in enumerate((2,3)):
            m=j*j
            def rhs(r,y):
                n,d=s.nu(r,np.zeros(s.nc));k=r*d/(n*(1-n*n))
                M=np.array([[0,1],[m*k,1-k]])/r
                return (M@y.reshape(2,2)).ravel()
            sol=solve_ivp(rhs,[s.u,s.cut],np.eye(2).ravel(),method="DOP853",
                rtol=2e-13,atol=2e-13,max_step=1/8192)
            assert sol.success
            M=sol.y[:,-1].reshape(2,2)
            n,_=s.base_nu(s.u);w=n/math.sqrt(1-n*n)
            P=w*s.u**(2*m-1)/s.p0[i]
            T=s.u**m*np.array([[1.,0.],[float(m),1/P]])
            C=M@T;ncut,_=s.base_nu(s.cut);wc=ncut/math.sqrt(1-ncut*ncut)
            self.cutrows.append(C[0]);self.horizrows.append(-wc*(C[1]-m*C[0])/(m-1))
        self.cutrows=np.array(self.cutrows);self.horizrows=np.array(self.horizrows)
    def node(self,r,v,dv):
        m=self.s.modes
        cf=r**m;ca=-self.s.p0*r**(1-m)/(m-1)
        f=cf*v[:,0];A=ca*v[:,1]
        df=cf[:,None]*dv[:,0,:];dA=ca[:,None]*dv[:,1,:]
        y2=f*f+A*A;dy2=2*(f[:,None]*df+A[:,None]*dA)
        return y2,dy2
    def finish(self,v,dv,E,dE):
        f=np.einsum("ij,ij->i",self.cutrows,v);A=np.einsum("ij,ij->i",self.horizrows,v)
        df=np.einsum("ij,ijk->ik",self.cutrows,dv);dA=np.einsum("ij,ijk->ik",self.horizrows,dv)
        cut2=f*f+A*A;dcut=2*(f[:,None]*df+A[:,None]*dA)
        logg=.125*np.log(E)-.5*np.log(cut2)
        dg=.125*dE/E[:,None]-.5*dcut/cut2[:,None]
        beta=self.cfg["smooth_min_beta"];cost=logsumexp(-beta*logg)/beta
        weights=np.exp(-beta*logg-logsumexp(-beta*logg));gradient=-weights@dg
        norm=np.linalg.norm(v,axis=1);unit=v/norm[:,None]
        du=(dv-unit[:,:,None]*np.einsum("ij,ijk->ik",unit,dv)[:,None,:])/norm[:,None,None]
        right=self.s.right
        residual=unit[:,0]*right[:,1]-unit[:,1]*right[:,0]
        jac=du[:,0,:]*right[:,1,None]-du[:,1,:]*right[:,0,None]
        return dict(cost=float(cost),gradient=gradient,log_gain=logg,gain=np.exp(logg),
                    residual=residual,jacobian=jac,cut_field_squared=cut2)
    def working(self,a):
        key=(self.s.N,np.asarray(a).tobytes())
        if key==self.key:return self.value
        s=self.s;n=s.bn+s.B@a
        clipped=(n<=1e-8)|(n>=1-1e-12);n=np.clip(n,1e-8,1-1e-12)
        w=n/np.sqrt(1-n*n);P=w[:,None]*s.rpower
        dl=s.B/(n*(1-n*n))[:,None];dl[clipped]=0
        v=s.left.copy();dv=np.zeros((2,2,s.nc))
        E=np.zeros(2);dE=np.zeros((2,s.nc))
        for k in range(s.N):
            b=s.si/(s.k*P[k]);d=-s.k*P[k]*s.si
            f,z=v[:,0].copy(),v[:,1].copy()
            df,dz=dv[:,0,:].copy(),dv[:,1,:].copy()
            v=np.array([s.co*f+b*z,d*f+s.co*z]).T
            dv=np.stack([s.co[:,None]*df+b[:,None]*dz-(b*z)[:,None]*dl[k],
                         d[:,None]*df+s.co[:,None]*dz+(d*f)[:,None]*dl[k]],axis=1)
            r=math.exp(s.yl+(k+1)*s.h)
            y2,dy2=self.node(r,v,dv);weight=s.dr[k]/(s.u-s.l)
            E+=weight*y2**4;dE+=weight*4*y2[:,None]**3*dy2
        ans=self.finish(v,dv,E,dE);ans["invalid_working_nodes"]=int(clipped.sum())
        self.key=key;self.value=ans;return ans
    def true(self,a,divisor):
        s=self.s;res,J,sol=s.exact_transfer(a,divisor)
        y=np.linspace(s.yl,s.yu,4097);r=np.exp(y)
        states=sol.sol(y).reshape(2,2,1+s.nc,len(y))
        E=np.zeros(2);dE=np.zeros((2,s.nc));sample=[]
        for k in range(len(y)):
            v=states[:,:,0,k];dv=states[:,:,1:,k]
            y2,dy2=self.node(float(r[k]),v,dv)
            sample.append((y2,dy2))
        ys=np.array([z[0] for z in sample]);dys=np.array([z[1] for z in sample])
        E=np.trapezoid(ys**4,r,axis=0)/(s.u-s.l)
        dE=np.trapezoid(4*ys[:,:,None]**3*dys,r,axis=0)/(s.u-s.l)
        ans=self.finish(states[:,:,0,-1],states[:,:,1:,-1],E,dE)
        ans["maximum_platform_to_cut"]=np.sqrt(ys.max(axis=0)/ans["cut_field_squared"])
        assert np.max(abs(ans["residual"]-res))<1e-10
        return ans

def summary(v):
    return {k:(x.tolist() if isinstance(x,np.ndarray) else x) for k,x in v.items()
            if k not in ("gradient","jacobian")}

def physical(s,a,cfg):
    n=s.cn[:,0]+s.cb@a;d=s.cn[:,1]+s.cdb@a
    critical=[];dc=d
    for k in range(len(s.cr)-1):
        if dc[k]*dc[k+1]<0:
            root=brentq(lambda x:s.nu(float(x),a)[1],s.cr[k],s.cr[k+1],xtol=5e-15)
            critical.append(float(root))
    extrema=[s.nu(x,a)[0] for x in critical]
    nmin=min([float(n.min())]+extrema);nmax=max([float(n.max())]+extrema)
    points=sorted(set([s.l,s.u]+critical+[x for x in
        (s.base.rl-s.base.blend,s.base.rl,s.base.rr,s.base.rr+s.base.blend) if s.l<x<s.u]))
    if nmin<=0 or nmax>=1:
        return dict(feasible=False,nu_min=nmin,nu_max=nmax,critical_radii=critical,whole_height=None)
    h=s.outside_h;err=0.
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error",IntegrationWarning)
            for l,u in zip(points[:-1],points[1:]):
                hh,ee=quad(lambda r:s.height_integrand(r,a),l,u,epsabs=2e-11,epsrel=2e-11,limit=150)
                h+=hh;err+=ee
    except (ValueError,OverflowError,IntegrationWarning):
        return dict(feasible=False,nu_min=nmin,nu_max=nmax,critical_radii=critical,whole_height=None)
    margins=[s.cfg["nu_max"]-nmax,nmin-s.cfg["nu_min"],s.cfg["height_cap"]-h,
        s.cfg["meridian_curvature_cap"]-float(abs(d).max()),cfg["coefficient_bound"]-float(abs(a).max())]
    return dict(feasible=bool(min(margins)>=-2e-10),nu_min=nmin,nu_max=nmax,
        critical_radii=critical,whole_height=float(h),height_quadrature_error=float(err),
        working_meridian_curvature=float(abs(d).max()),minimum_margin=float(min(margins)))

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=path.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    s,_=match.configure(cfg,path.parent);a=np.array(cfg["actual_start_coefficients"],dtype=float)
    assert len(a)==s.nc
    price=PhysicalPrice(s,cfg);records=[];proposals=(out/"every-localization-proposal.jsonl").open("w")
    first=price.true(a,1024);emit("INITIAL",dict(coefficients=a.tolist(),geometry=physical(s,a,cfg),price=summary(first)))
    # This derivative check exercises the independent physical objective,
    # its cut transfer, and all profile sensitivities before shape changes.
    s.make_grid(cfg["working_stages"][0][0]);v=price.working(a)
    rng=np.random.default_rng(2026120918);checks=[]
    for k in range(3):
        direction=rng.normal(size=s.nc);direction/=np.linalg.norm(direction);h=2e-7
        fp=price.working(a+h*direction);fm=price.working(a-h*direction)
        fd=(fp["cost"]-fm["cost"])/(2*h);ad=float(v["gradient"]@direction)
        rd=(fp["residual"]-fm["residual"])/(2*h);ra=v["jacobian"]@direction
        err=max(abs(fd-ad)/(1+abs(ad)),float(np.max(abs(rd-ra)/(1+abs(ra)))))
        checks.append(dict(cost_fd=fd,cost_derivative=ad,relative_combined_error=err))
        assert err<2e-4
    emit("VARIATION_CHECK",checks)
    evaluations=0
    for N,iterations in cfg["working_stages"]:
        s.make_grid(N);before=price.true(a,1024)
        def objective(b):
            nonlocal evaluations
            v=price.working(b);evaluations+=1
            n=s.bn+s.B@b;dd=s.cn[:,1]+s.cdb@b
            row=dict(evaluation=evaluations,panels=N,coefficients=b.tolist(),
                price=summary(v),working_height=float(s.height_and_gradient(b)[0]),
                working_nu_min=float(n.min()),working_nu_max=float(n.max()),
                working_curvature=float(abs(dd).max()))
            proposals.write(json.dumps(row,allow_nan=False)+"\n");proposals.flush()
            return v["cost"],v["gradient"]
        equality=dict(type="eq",fun=lambda b:price.working(b)["residual"],
                      jac=lambda b:price.working(b)["jacobian"])
        opt=minimize(objective,a,jac=True,method="SLSQP",
            constraints=s.constraints()+[equality],bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
            options=dict(maxiter=iterations,ftol=1e-11,disp=False))
        old=a.copy();trials=[];accepted_fraction=0.
        before_merit=before["cost"]+cfg["true_residual_penalty"]*float(before["residual"]@before["residual"])
        for k in range(25):
            fraction=2.**(-k);candidate=old+fraction*(opt.x-old)
            geo=physical(s,candidate,cfg);row=dict(fraction=fraction,coefficients=candidate.tolist(),geometry=geo)
            if not geo["feasible"]:trials.append(row);continue
            try:actual=price.true(candidate,1024)
            except (ValueError,OverflowError,AssertionError):row["true_integration_failed"]=True;trials.append(row);continue
            row["price"]=summary(actual);trials.append(row)
            merit=actual["cost"]+cfg["true_residual_penalty"]*float(actual["residual"]@actual["residual"])
            if merit<before_merit-1e-10:
                a=candidate;accepted_fraction=fraction;break
        row=dict(panels=N,iterations=int(opt.nit),optimizer_success=bool(opt.success),message=str(opt.message),
            proposed_coefficients=opt.x.tolist(),proposed_price=summary(price.working(opt.x)),
            proposed_geometry=physical(s,opt.x,cfg),true_trials=trials,
            accepted_fraction=accepted_fraction,accepted_coefficients=a.tolist(),
            true_price=summary(price.true(a,1536)),geometry=physical(s,a,cfg))
        records.append(row);emit("STAGE",row)
        (out/"actual-localization-partial.json").write_text(json.dumps(records,indent=2,allow_nan=False)+"\n")
    # Report the complete polar cap rather than renormalizing to its platform.
    independent=price.true(a,2048);geo=physical(s,a,cfg)
    fields,arrays=match.price_upper(s,a,cfg)
    rr=np.unique(np.r_[np.linspace(0,s.cut,32769),np.linspace(s.l,s.u,32769),geo.get("critical_radii",[])])
    vals=np.array([s.nu(float(x),a) for x in rr])
    state=out/"actual-localized-cap-and-complete-fields.npz";np.savez_compressed(state,**arrays)
    final=dict(coefficients=a.tolist(),true_price=summary(independent),geometry=geo,complete_cap_fields=fields,
        independent_meridian_curvature=float(abs(vals[:,1]).max()),independent_nu_max=float(vals[:,0].max()),
        actual_true_tail_line_centers=cfg["actual_wide_tail_cut_lines"],
        continuous_geometry=False,directed_root=False,nonlinear_family=False)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),stages=records,independent=final,
        variation_checks=checks,evaluations=evaluations,wall_seconds=time.perf_counter()-began)
    result=out/"actual-cap-interior-localization.json";result.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    proposals.close();emit("INDEPENDENT",final)
    emit("SUMMARY",dict(report_sha256=digest(result),config_sha256=report["config_sha256"],
        history_sha256=digest(out/"every-localization-proposal.jsonl"),array_sha256=digest(state),
        array_bytes=state.stat().st_size,evaluations=evaluations,wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
