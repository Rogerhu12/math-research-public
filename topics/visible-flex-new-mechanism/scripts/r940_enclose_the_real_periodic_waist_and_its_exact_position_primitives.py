"""Enclose the exact closed waist associated with the retained nineteenth field.

The four actual binary angular controls are retained. Position is defined by
exact primitives and two reflections, instead of regarding an ODE interpolant
as an exact closed curve. The Cartesian core remains exactly unchanged.
"""
import ast,hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from flint import arb,arb_series,ctx

def ex(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d

def hull(a,b):
    lo=min(a.lower(),b.lower());hi=max(a.upper(),b.upper())
    return arb((lo+hi)/2,(hi-lo)/2)

def symmetric(a):
    return arb(0,a.abs_upper())

def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]

def sha(path):
    with Path(path).open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()

def evaluate(c,h,order=0):
    value=arb(0)
    for n in range(len(c)-1,order-1,-1):
        value=value*h+c[n]*math.factorial(n)/math.factorial(n-order)
    return value

class ExactWaist:
    def __init__(self,controls,degree):
        self.N=degree
        self.pi=arb.pi();self.k0=arb(1)/300;self.width=arb(3)/25
        self.strong=(self.pi-arb(31)/5*self.k0-self.width*(1+self.k0))/2
        self.quarter=self.strong+self.width+arb(31)/10
        self.period=4*self.quarter;self.R=self.period/(2*self.pi)
        self.controls=list(map(ex,controls))
        self.delta=arb(1)/256
        self.terminal_theta=self.strong+self.width*(1+self.k0)/2
        self.pieces=[]
        cuts=[arb(0),arb(4)/25,arb(9)/25,arb(12)/25,arb(63)/100,
              arb(3)/4,arb(28)/25,arb(6)/5,self.strong]
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            self.pieces.append((lo,hi,"strong",float((lo+hi)/2)))
        self.pieces.extend([
            (self.strong,self.strong+self.width*self.delta,"transition_left",0.),
            (self.strong+self.width*self.delta,self.strong+self.width*(1-self.delta),"transition_middle",0.),
            (self.strong+self.width*(1-self.delta),self.strong+self.width,"transition_right",0.),
            (self.strong+self.width,self.quarter,"weak",0.)])

    def theta_strong(self,s,mid):
        theta=s*(1-arb(2)/25*(1-(s/self.strong)**2)**6)
        a,b,c,d=self.controls
        if mid<.48:theta+=a*s*(1-(s/(arb(12)/25))**2)**8
        if .36<mid<1.12:
            u=(s-arb(9)/25)/(arb(19)/25);q=4*u*(1-u)
            theta+=b*q**8*(arb(1)/5)*(2*u-1)
        if .16<mid<.63:
            u=(s-arb(4)/25)/(arb(47)/100);theta+=c*(4*u*(1-u))**8
        if .75<mid<1.20:
            u=(s-arb(3)/4)/(arb(9)/20);theta+=d*(4*u*(1-u))**8
        return theta

    def kappa(self,x,kind,mid):
        n=self.N
        z=arb_series([x,arb(1)],prec=n+2)
        if kind=="strong":
            return self.theta_strong(z,mid).derivative()
        if kind=="weak":
            return arb_series([self.k0],prec=n+1)
        if kind in ("transition_left","transition_right"):
            # On 0<u<=delta, the complex disk |z-u|<=u/2 gives
            # |logistic(1/(1-z)-1/z)| <= 2 exp(2-2/(3u)).
            # Cauchy gives its nth Taylor coefficient <= M(2/u)^n.
            # These bounds increase up to delta for all used n.
            M=2*(2-arb(2)/(3*self.delta)).exp()
            coeff=[arb(0)]*(n+1)
            eps=(1-self.k0)*M
            if kind=="transition_left":coeff[0]=hull(1-eps,arb(1))
            else:coeff[0]=hull(self.k0,self.k0+eps)
            for j in range(1,n+1):
                coeff[j]=symmetric((1-self.k0)*M*(2/(self.delta*self.width))**j)
            return arb_series(coeff,prec=n+1)
        u=(z-self.strong)/self.width
        # Evaluate the small logistic tail on either side. Its denominator
        # stays near one, even when an interval exp(+large) loses a positive
        # lower endpoint in midpoint-radius representation.
        reverse=float(u[0].mid())>.5
        v=1-u if reverse else u
        small=(-1/v+1/(1-v)).exp()
        f=small/(1+small)
        if reverse:f=1-f
        return 1-(1-self.k0)*f

    def theta_at(self,x,kind,mid,carried):
        if kind=="strong":return self.theta_strong(x,mid)
        if kind=="weak":return self.terminal_theta+(x-self.strong-self.width)*self.k0
        return carried

    def step(self,a,b,kind,mid,theta_a,X_a,Z_a):
        n=self.N;h=b-a;whole=hull(a,b)
        theta_a=self.theta_at(a,kind,mid,theta_a)
        kp=self.kappa(a,kind,mid);kw=self.kappa(whole,kind,mid)
        if kind=="strong":
            pointtheta=self.theta_strong(arb_series([a,arb(1)],prec=n+2),mid)
            wholetheta=self.theta_strong(arb_series([whole,arb(1)],prec=n+2),mid)
        elif kind=="weak":
            pointtheta=arb_series([theta_a,self.k0],prec=n+2)
            wholetheta=arb_series([self.theta_at(whole,kind,mid,None),self.k0],prec=n+2)
        else:
            theta_range=theta_a+kw[0]*arb(h/2,h/2)
            pointtheta=arb_series([theta_a]+[kp[j-1]/j for j in range(1,n+2)],prec=n+2)
            wholetheta=arb_series([theta_range]+[kw[j-1]/j for j in range(1,n+2)],prec=n+2)
        fp=(-pointtheta.sin(),pointtheta.cos())
        fw=(-wholetheta.sin(),wholetheta.cos())
        p=[];rem=[]
        for initial,f,g in zip((X_a,Z_a),fp,fw):
            c=[initial]+[f[j-1]/j for j in range(1,n+1)]
            B=g[n].abs_upper()
            errors=[B*math.factorial(n)/math.factorial(n+1-j)*h.abs_upper()**(n+1-j) for j in range(4)]
            p.append(c);rem.append(errors)
        theta_error=kw[n].abs_upper()*h.abs_upper()**(n+1)/(n+1)
        theta_b=theta_a+sum(kp[j]*h**(j+1)/(j+1) for j in range(n))+symmetric(theta_error)
        if kind=="strong":theta_b=self.theta_strong(b,mid)
        if kind=="weak":theta_b=self.theta_at(b,kind,mid,None)
        ends=[evaluate(c,h)+symmetric(e[0]) for c,e in zip(p,rem)]
        return dict(a=a,b=b,kind=kind,mid=mid,polynomials=p,remainder=rem,
            kappa=kw[0],theta_b=theta_b,X_b=ends[0],Z_b=ends[1])

    def integrate(self,max_step,jet_remainder_limit,maximum_leaves):
        theta=arb(0);X=arb(0);Z=arb(0);leaves=[];visited=0
        for lo,hi,kind,mid in self.pieces:
            count=max(1,int(math.ceil(float((hi-lo).upper())/max_step)))
            if kind.startswith("transition"):count=max(count,32 if kind=="transition_middle" else 1)
            todo=[(lo+(hi-lo)*k/count,lo+(hi-lo)*(k+1)/count,0) for k in range(count-1,-1,-1)]
            while todo:
                a,b,depth=todo.pop();visited+=1
                try:
                    leaf=self.step(a,b,kind,mid,theta,X,Z)
                    err=max(float(q.abs_upper()) for row in leaf["remainder"] for q in row)
                except (ValueError,ZeroDivisionError,OverflowError):
                    if depth>=24:raise
                    m=(a+b)/2;todo.append((m,b,depth+1));todo.append((a,m,depth+1));continue
                if err>jet_remainder_limit:
                    if depth>=24:raise ArithmeticError(("Exact primitive Taylor remainder unresolved",kind,bounds(a),bounds(b),err))
                    m=(a+b)/2;todo.append((m,b,depth+1));todo.append((a,m,depth+1));continue
                theta,X,Z=leaf["theta_b"],leaf["X_b"],leaf["Z_b"]
                leaves.append(leaf)
                if len(leaves)>maximum_leaves:raise ArithmeticError("The exact waist primitive requires a larger genuine partition")
        # The complete turn is exact by the transition symmetry; the propagated
        # interval is also retained as a check on that explicit identity.
        if not theta.overlaps(self.pi/2):raise ArithmeticError("The exact quarter turn was lost")
        A=-X;B=Z
        for leaf in leaves:leaf["polynomials"][0][0]+=A
        self.leaves=leaves;self.A=A;self.B=B;self.integral_visits=visited
        return leaves

    def jets(self,leaf,s,order=3):
        h=s-leaf["a"]
        return [[evaluate(c,h,j)+symmetric(e[j]) for j in range(order+1)]
                for c,e in zip(leaf["polynomials"],leaf["remainder"])]

    def waist_certificate(self,radius,diameter,height,ray,max_visits):
        r,D,h=map(ex,(radius,diameter,height));a=list(map(ex,ray))
        pending=[(i,z["a"],z["b"],0) for i,z in enumerate(self.leaves)]
        visited=0;passed=[];minimum=[arb(100),arb(100),arb(100)]
        while pending:
            idx,lo,hi,depth=pending.pop();leaf=self.leaves[idx];visited+=1
            s=hull(lo,hi);j=self.jets(leaf,s);x,z=j[0][0],j[1][0]
            nx,nz=j[1][1],-j[0][1]
            k=self.kappa(s,leaf["kind"],leaf["mid"])[0]
            focal=1-r*k.abs_upper()
            support=nx*a[0]*(x-r*nx)+nz*a[2]*(z-r*nz)
            point=D**2/4-h*h-x*x-z*z
            if focal>0 and support>0 and point>0:
                passed.append((idx,bounds(lo),bounds(hi)))
                for q,v in enumerate((focal,support,point)):minimum[q]=min(minimum[q],v.lower())
                continue
            if depth>=24 or visited>=max_visits:
                pending.append((idx,lo,hi,depth));break
            m=(lo+hi)/2;pending.extend([(idx,m,hi,depth+1),(idx,lo,m,depth+1)])
        return dict(visited=visited,passed=len(passed),unresolved=len(pending),
            full_closed_product_waist_certified=not pending,
            one_minus_r_abs_kappa_lower=float(minimum[0]),positive_flow_support_lower=float(minimum[1]),
            centered_squared_ball_reserve_lower=float(minimum[2]),
            all_four_quadrants_and_both_height_endpoints_included=True),passed,pending

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes())
    out.mkdir(exist_ok=True,parents=True);ctx.prec=cfg["precision_bits"];ctx.cap=cfg["taylor_degree"]+3
    started=time.perf_counter();parent=root/cfg["parent_member"]
    if sha(parent)!=cfg["parent_parameter_sha256"]:raise ArithmeticError("A different physical parent was supplied")
    with np.load(parent,allow_pickle=False) as p:
        P=float(p["period"]);params=np.asarray(p["waist_parameters"]);r=float(p["radius"]);D=float(p["diameter_bound"]);h=float(p["h"])
        if int(p["total_joint_steps"])!=19 or params.shape!=(2,):raise ArithmeticError("The actual nineteenth endpoint is required")
    from released_waist_shoulders import _AngleFamily
    angle=_AngleFamily(P,*params);controls=np.asarray(angle.coef,float)
    curve=ExactWaist(controls,cfg["taylor_degree"])
    leaves=curve.integrate(cfg["maximum_primitive_step"],cfg["maximum_third_jet_remainder"],cfg["maximum_primitive_leaves"])
    ray=np.asarray(cfg["actual_positive_ray_numerators"],float)/2**20
    result,passed,unresolved=curve.waist_certificate(r,D,h,ray,cfg["maximum_waist_visits"])
    # Only a consistency audit against the old ODE evaluator. The proof above
    # concerns the explicit exact integral definition and its full Taylor cover.
    from actual_closed_waist import restored_gamma
    old=restored_gamma(root,P,dict(waist_parameters=params.tolist()))
    ids=np.linspace(0,len(leaves)-1,min(len(leaves),160),dtype=int)
    ss=np.array([float((leaves[i]["a"]+leaves[i]["b"])/2) for i in ids])
    reference=old(ss);audit=[]
    for i,s in zip(ids,ss):
        jets=curve.jets(leaves[i],ex(s))
        xx=np.array([[float(jets[c][j].mid()) for c in range(2)] for j in range(3)])
        audit.append(xx)
    audit=np.asarray(audit);wanted=np.stack([a[:,[0,2]] for a in reference],axis=1)
    interface_error=float(np.max(abs(audit-wanted)))
    if interface_error>cfg["maximum_original_waist_interface_difference"]:
        raise ArithmeticError(("The exact closed-waist interpretation differs from the actual parent",interface_error))
    enddata=np.asarray([[bounds(z["a"]),bounds(z["b"])] for z in leaves],float)
    coefficients=np.asarray([[[bounds(v) for v in row] for row in z["polynomials"]] for z in leaves],float)
    remainder=np.asarray([[[math.nextafter(float(v.abs_upper()),math.inf) for v in row] for row in z["remainder"]] for z in leaves],float)
    np.savez_compressed(out/"exact-closed-waist-primitives-for-the-nineteenth-cartesian-field.npz",
        endpoints=enddata,coefficients=coefficients,remainder=remainder,period=bounds(curve.period),R=bounds(curve.R),
        quarter=bounds(curve.quarter),A=bounds(curve.A),B=bounds(curve.B),degree=cfg["taylor_degree"],
        actual_four_angular_controls=controls,actual_free_waist_parameters=params,
        radius=r,diameter=D,height=h,positive_ray_diagonal=ray)
    table=out/"exact-closed-waist-primitives-for-the-nineteenth-cartesian-field.npz"
    definition=dict(quarter="(pi-(31/5)/300-(3/25)*(1+1/300))/2+3/25+31/10",
        exact_strong_theta="s*(1-(2/25)*(1-(s/strong)^2)^6) plus the four retained compact polynomial angles",
        transition_curvature="1-(299/300)/(1+exp(1/u-1/(1-u))), u=(s-strong)/(3/25)",
        weak_curvature="1/300",exact_positions="(A-integral_0^s sin(theta), integral_0^s cos(theta)); A=integral_0^quarter sin(theta); extend by two reflections",
        four_actual_binary_controls_hex=[float(x).hex() for x in controls],
        approximate_compensating_angle_residual=angle.closure_error.tolist(),
        no_approximate_ODE_interpolant_assumed_to_be_an_exact_curve=True,
        exact_C2_closed_boundary_used_for_future_annulus=True,
        Cartesian_polynomial_core_unchanged=True)
    (out/"exact-waist-definition.json").write_text(json.dumps(definition,indent=2)+"\n")
    result.update(status="completed",parent_parameter_sha256=sha(parent),primitive_table_sha256=sha(table),
        exact_period=bounds(curve.period),exact_quarter_axes=[bounds(curve.A),bounds(curve.B)],
        original_runtime_period=P,angular_controls=controls.tolist(),primitive_leaves=len(leaves),
        primitive_visits=curve.integral_visits,taylor_degree=cfg["taylor_degree"],precision_bits=cfg["precision_bits"],
        maximum_primitive_third_jet_remainder=float(max(v.abs_upper() for z in leaves for row in z["remainder"] for v in row)),
        independent_actual_waist_points=len(ss),actual_waist_interface_difference=interface_error,
        whole_cap_annulus_not_yet_certified=True,whole_closed_surface_reach_claimed=False,
        original_world_optimization_KD_or_PDE_repeated=False,completion_claimed=False,seconds=time.perf_counter()-started)
    (out/"summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    (out/"waist-unresolved-intervals.json").write_text(json.dumps([(i,bounds(a),bounds(b),d) for i,a,b,d in unresolved])+"\n")
    (out/"waist-passed-intervals.json").write_text(json.dumps(passed)+"\n")
    print("ACTUAL_NINETEENTH_EXACT_CLOSED_WAIST_PRIMITIVES",json.dumps(result,allow_nan=False),flush=True)

if __name__=="__main__":main()
