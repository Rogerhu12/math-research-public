"""Continuous geometry and actual field prices for the returned polar lid.

Only the reference normal pipe is certified. The two linear modes still
meet a positive-cut target, not a claimed full flat-tail kernel.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from flint import arb,ctx
SHOOT="r940_shoot_regular_polar_modes_through_physically_constrained_high_excess_lids.py"
spec=importlib.util.spec_from_file_location("actual_polar_shooting",Path(__file__).with_name(SHOOT))
shoot=importlib.util.module_from_spec(spec);spec.loader.exec_module(shoot)
def ar(x):
    if isinstance(x,arb):return x
    q=x if isinstance(x,F) else F(str(x))
    return arb(q.numerator)/q.denominator
def sym(x):return arb(0,x.abs_upper())
def bd(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def ev(c,h,N):
    y=arb(0)
    for i in range(N,-1,-1):y=y*h+c[i]
    return y
def require(value,why):
    if not value:raise ArithmeticError(why)
def step_point(t):
    if t.upper()<=0:return arb(0)
    if t.lower()>=1:return arb(1)
    return 1/(1+(1/t-1/(1-t)).exp())
def step(t):
    return step_point(arb(t.lower())).union(step_point(arb(t.upper())))
def stepp(t):
    if t.upper()<=0 or t.lower()>=1:return arb(0)
    if t.upper()<=ar("1/4").lower():
        b=arb(t.upper())
        z=(ar("4/3")-1/b).exp()*(1/(b*b)+ar("16/9"))
        return arb(0).union(z)
    if t.lower()>=ar("3/4").upper():return stepp(1-t)
    if t.lower()>0 and t.upper()<1:
        s=step(t);v=s*(1-s)*(1/(t*t)+1/((1-t)*(1-t)))
        return v.intersection(arb(0).union(arb(5)))
    return arb(0).union(arb(5))

class Core:
    def __init__(self,order):
        self.N=order;self.a=ar("18/5").sqrt();self.A=ar("7/5")
        self.r0=ar("51/100");self.v0=ar("7/2")*self.r0
        self.count=0
    def series(self,x,R,V):
        N=self.N;c=[R,V]
        for n in range(N+2):
            u=2*self.a*(n+1)*c[n+1]+(x*x-self.A)*c[n]
            if n>=1:u+=2*x*c[n-1]
            if n>=2:u+=c[n-2]
            c.append(u/((n+1)*(n+2)))
        return c,[(j+1)*c[j+1] for j in range(N+2)]
    def tube(self,x,R,V,h):
        X=x.union(x+h);gamma=arb(X.abs_upper())+3
        K=arb(max(gamma.upper(),((X*X-self.A).abs_upper()/gamma+2*self.a).upper()))
        M=arb(max(R.abs_upper(),(V/gamma).abs_upper()))
        change=M*((K*arb(h.abs_upper())).exp()-1)
        rb=R+sym(change);vb=V+sym(gamma*change)
        require(rb.lower()>0 and vb.lower()>0,"Strict positive core tube")
        return X,rb,vb
    def take(self,x,R,V,h):
        N=self.N;X,rb,vb=self.tube(x,R,V,h)
        rp,vp=self.series(x,R,V);rw,vw=self.series(X,rb,vb)
        er=sym(rw[N+1]*arb(h.abs_upper())**(N+1))
        evv=sym(vw[N+1]*arb(h.abs_upper())**(N+1))
        t=arb(0).union(h)
        self.count+=1
        return ev(rp,h,N)+er,ev(vp,h,N)+evv,(X,ev(rp,t,N)+er,ev(vp,t,N)+evv)
    def point(self,x,step_size):
        target=F(x);unit=F(step_size)*(1 if target>=0 else -1)
        R,V=self.r0,self.v0;t=F(0)
        while abs(target-t)>abs(unit):
            R,V,_=self.take(ar(t),R,V,ar(unit));t+=unit
        if target!=t:R,V,_=self.take(ar(t),R,V,ar(target-t))
        return R,V

def directed(cfg,coeff):
    ctx.prec=cfg["arb_precision_bits"];c=Core(cfg["taylor_order"])
    h=F(cfg["x_step"]);extent=F(cfg["x_extent"])
    rl,_=c.point("-1/50",h);rr,_=c.point("1/50",h)
    p=ar("199/200");k=ar("12/5");epsilon=ar("1/1000")
    l=ar("1/50")+p/k+epsilon+ar("1/100000")
    u=ar("499/500")-p/k-epsilon-ar("1/100000")
    blend=ar("1/250");scale=ar("1/200");w0=p/(1-p*p).sqrt();lam=w0/c.v0
    aa=[ar(v) for v in coeff];N=int(2*extent/h)
    require(N*h==2*extent,"Exact cell count")
    R,V=c.point(-extent,h);height=arb(0);selected=0
    numax=arb(0);curvmax=arb(0);parmax=arb(0)
    def profile(X,rb,vb):
        w=lam*(-2*c.a*X).exp()*vb
        wc_r=lam*(-2*c.a*X).exp()*(X*X-c.A)*rb/vb
        root=(1+w*w).sqrt();nc=w/root;dc=wc_r/(root**3)
        tl=(rb-(rl-blend))/blend;tr=(rr+blend-rb)/blend
        sl=step(tl);sr=step(tr);chi=sl*sr
        dchi=(stepp(tl)*sr-sl*stepp(tr))/blend
        n=p+chi*(nc-p);dn=chi*dc+dchi*(nc-p)
        t=(rb-l)/(u-l);left=step(10*t);right=step(10*(1-t));E=left*right
        dE=10*(stepp(10*t)*right-left*stepp(10*(1-t)))
        C=aa[0];dC=arb(0)
        for j in range(1,5):
            angle=2*arb.pi()*j*t
            cs=angle.cos();sn=angle.sin()
            C+=aa[2*j-1]*cs+aa[2*j]*sn
            dC+=2*arb.pi()*j*(-aa[2*j-1]*sn+aa[2*j]*cs)
        n+=scale*E*C;dn+=scale*(dE*C+E*dC)/(u-l)
        return n,dn
    for i in range(N):
        x=-ar(extent)+i*ar(h)
        oldR,oldV=R,V
        Rnext,Vnext,(X,rb,vb)=c.take(x,R,V,ar(h));R,V=Rnext,Vnext
        if rb.upper()<l.lower() or rb.lower()>u.upper():continue
        selected+=1
        n,dn=profile(X,rb,vb)
        Rm,Vm,_=c.take(x,oldR,oldV,ar(h)/2)
        nm,_=profile(x+ar(h)/2,Rm,Vm)
        n=n.intersection(nm+sym(arb(dn.abs_upper())*arb((rb-Rm).abs_upper())))
        require(n.lower()>0 and n.upper()<1,("Entire controlled slope unresolved",i,str(X),str(n),str(dn)))
        numax=arb(max(numax.upper(),n.upper()))
        curvmax=arb(max(curvmax.upper(),dn.abs_upper()))
        parmax=arb(max(parmax.upper(),(n/rb).abs_upper()))
        height+=n/(1-n*n).sqrt()*vb*ar(h)
    # Selected X cells cover the entire control interval. Their two end cells
    # may extend beyond it; positivity makes the overcount safe.
    outside=2*((1-(1-p*p).sqrt())/k+epsilon*w0)+2*ar("1/100000")*w0+ar("1/10000000")
    height+=outside
    outside_curv=k+ar("21/100000")
    whole_k=arb(max(curvmax.upper(),outside_curv.upper(),parmax.upper()))
    rho=ar("2/5");radius=arb(1);eta=ar("1/1000");H0=ar("1/100")
    dtop=(4*radius*radius+height*height).sqrt()
    dshell=2*rho+(4*(radius+eta)**2+H0*H0).sqrt()
    dcross=rho+((2*radius+eta)**2+(height+rho+H0)**2).sqrt()
    diameter=arb(max(dtop.upper(),dshell.upper(),dcross.upper()))
    require((rho*whole_k).upper()<1,"Strict whole-lid curvature budget")
    require((rho-diameter/10).lower()>0,"Strict complete reference reach ratio")
    return dict(control_cells=selected,all_validated_core_cells=c.count,core_left_radius=bd(rl),
      core_right_radius=bd(rr),control_left_radius=bd(l),control_right_radius=bd(u),
      whole_control_nu_upper=bd(numax)[1],whole_control_meridian_curvature_upper=bd(curvmax)[1],
      whole_control_parallel_curvature_upper=bd(parmax)[1],whole_reference_curvature_upper=bd(whole_k)[1],
      whole_reference_height_upper=bd(height)[1],whole_complete_reference_diameter_upper=bd(diameter)[1],
      whole_complete_reference_normal_radius="2/5",
      whole_complete_reference_reach_over_diameter_lower=bd(rho/diameter)[0],
      whole_complete_reference_reach_minus_tenth_diameter_lower=bd(rho-diameter/10)[0],
      whole_reference_focal_product_upper=bd(rho*whole_k)[1],taylor_order=c.N,
      arb_precision_bits=ctx.prec,x_step=cfg["x_step"],
      validated_midpoint_mean_value_slope_enclosures=True,full_profile_is_new=True,positive_cut_lines_only=True,nonlinear_isometry=False)

def field_prices(cfgpath,cfg,a,out):
    parentdir=cfgpath.parent
    shotcfg=json.loads((parentdir/cfg["shooting_config_name"]).read_bytes())
    parent=json.loads((parentdir/shotcfg["parent_config_name"]).read_bytes())
    s=shoot.Shooting(shotcfg,parent)
    grid=np.unique(np.r_[np.geomspace(s.start,s.cut,4097),np.linspace(s.l,s.u,8193),
                        np.linspace(s.u,s.cut,4097),s.start,s.l,s.u,s.cut])
    arrays={};rows=[]
    for j in (2,3):
        def ode(r,v):
            n,d=s.nu(r,a);kap=r*d/(n*(1-n*n))
            return [v[1]/r,((1-kap)*v[1]+j*j*kap*v[0])/r]
        sol=solve_ivp(ode,[s.start,s.cut],[1.,float(j)],method="DOP853",rtol=1e-12,
            atol=1e-12,max_step=1/16384,dense_output=True)
        assert sol.success
        f,p=sol.sol(grid);val=np.array([s.nu(float(r),a) for r in grid]);nu=val[:,0]
        w=-nu/np.sqrt(1-nu*nu);A=w*(p-j*j*f)/(j*j-1)
        Y=np.sqrt(A*A+f*f);normalizer=float(Y.max());der=f*0+p/grid
        theta=np.sqrt(A*A*(j-1/j)**2+(j*f)**2)/grid
        arrays["j"+str(j)+"_f"]=f/normalizer;arrays["j"+str(j)+"_p"]=p/normalizer
        arrays["j"+str(j)+"_A"]=A/normalizer
        rows.append(dict(j=j,unscaled_whole_field_max=normalizer,
            radius_of_field_max=float(grid[np.argmax(Y)]),
            normalized_height_max=float(np.max(abs(f))/normalizer),
            normalized_horizontal_max=float(np.max(abs(A))/normalizer),
            normalized_outer_cut_height=float(f[-1]/normalizer),
            normalized_outer_cut_horizontal=float(A[-1]/normalizer),
            normalized_inner_start_height=float(f[0]/normalizer),
            physical_unit_meridian_first_derivative_upper_from_actual_field=float(np.max(abs(der))/normalizer),
            physical_unit_angular_first_derivative_max=float(theta.max()/normalizer),
            independent_forward_cut_p_over_f=float(p[-1]/f[-1]),
            target_cut_p_over_f=j*j,exact_flat_tail=False))
    state=out/"actual-regular-polar-whole-cut-mode-fields.npz"
    np.savez_compressed(state,r=grid,coefficients=a,**arrays)
    return rows,dict(array_bytes=state.stat().st_size,
      array_sha256=hashlib.sha256(state.read_bytes()).hexdigest())

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);began=time.perf_counter()
    proof=directed(cfg,cfg["coefficients"])
    print("ACTUAL_POLAR_WHOLE_REFERENCE_DIRECTED",json.dumps(proof,allow_nan=False),flush=True)
    prices,arr=field_prices(cfgpath,cfg,np.array(cfg["coefficients"],dtype=float),out)
    print("ACTUAL_POLAR_FULL_MODE_PRICES",json.dumps(dict(rows=prices),allow_nan=False),flush=True)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),directed=proof,
        numerical_whole_cut_fields=prices,**arr,wall_seconds=time.perf_counter()-began,
        scope="The complete changed reference has a continuous normal pipe. Mode prices concern the positive-cut fields, not a claimed infinite flat tail or nonlinear family.")
    target=out/"actual-regular-polar-whole-reference-and-field-prices.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_POLAR_WHOLE_REFERENCE_SUMMARY",json.dumps(dict(
        output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],**arr)),flush=True)
if __name__=="__main__":main()
