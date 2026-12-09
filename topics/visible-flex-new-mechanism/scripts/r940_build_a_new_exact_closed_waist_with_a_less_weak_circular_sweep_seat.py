"""A genuinely new closed waist with a less weak exact circular sweep seat.

Define the radius of curvature in normal angle, integrate by exact finite
beta moments, and close by two exact reflections. This changes the input
curve; no old nineteenth-waist geometry is inherited.
"""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.special import betainc,betaln
from flint import arb,ctx
ctx.prec=224
def ar(q):
    if isinstance(q,arb):return q
    q=q if isinstance(q,F) else F(q)
    return arb(q.numerator)/arb(q.denominator)
def hull(a,b):return ar(a).union(ar(b))
def bounds(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def beta_moment(k):
    # Integral_0^1 u^k sum_{j=0}^8 binom(17,j)u^j(1-u)^(17-j) du.
    return F(math.factorial(17)*sum(math.factorial(j+k)//math.factorial(j) for j in range(9)),math.factorial(18+k))
def directed_transition_integrals(a,b,order=24):
    even=arb(0);odd=arb(0)
    for k in range(order+1):
        term=ar(beta_moment(k))*b**k/math.factorial(k)
        if k%2:odd+=(-1)**((k-1)//2)*term
        else:even+=(-1)**(k//2)*term
    error=b**(order+1)*ar(beta_moment(order+1))/math.factorial(order+1)
    c=a.cos()*even-a.sin()*odd
    s=a.sin()*even+a.cos()*odd
    return c+arb(0,error.abs_upper()),s+arb(0,error.abs_upper())

class NewCircularSeatWaist:
    def __init__(self,p):
        self.p=p;self.rw=float(F(p["weak_circle_radius"]));self.rs=float(F(p["strong_circle_radius"]))
        self.a=float(F(p["weak_half_normal_angle"]));self.b=float(F(p["normal_transition_width"]))
        self.delta=self.rw-self.rs
        self.q=self.rs*np.pi/2+self.delta*(self.a+self.b/2)
        self.period=4*self.q;self.R=2*self.q/np.pi
        self.weak_end=self.rw*self.a
        self.transition_end=self.weak_end+self.b*(self.rs+self.delta/2)
        self.maximum_arclength_inverse_residual=0.
        ic,isn=self.weighted_integrals(np.array([1.]))
        self.A=float(self.rs+self.delta*(np.sin(self.a)+self.b*ic[0]))
        self.B=float(self.rs+self.delta*(2*np.sin(self.a/2)**2+self.b*isn[0]))
    def moment(self,k,u):
        answer=np.zeros_like(np.asarray(u,float))
        for j in range(9):
            answer+=math.comb(17,j)*math.exp(float(betaln(j+k+1,18-j)))*betainc(j+k+1,18-j,u)
        return answer
    def weighted_integrals(self,u):
        u=np.asarray(u,float);even=np.zeros_like(u);odd=np.zeros_like(u)
        for k in range(19):
            term=self.b**k*self.moment(k,u)/math.factorial(k)
            if k%2:odd+=(-1)**((k-1)//2)*term
            else:even+=(-1)**(k//2)*term
        return np.cos(self.a)*even-np.sin(self.a)*odd,np.sin(self.a)*even+np.cos(self.a)*odd
    def radius(self,u):
        return self.rs+self.delta*betainc(9,9,1-np.asarray(u,float))
    def inverse_quarter(self,s):
        s=np.clip(np.asarray(s,float),0,self.q);psi=np.empty_like(s)
        weak=s<=self.weak_end;strong=s>=self.transition_end;middle=~(weak|strong)
        psi[weak]=s[weak]/self.rw
        psi[strong]=self.a+self.b+(s[strong]-self.transition_end)/self.rs
        if np.any(middle):
            wanted=s[middle];u=(wanted-self.weak_end)/(self.transition_end-self.weak_end)
            lo=np.zeros_like(u);hi=np.ones_like(u)
            for iteration in range(50):
                val=self.weak_end+self.b*(self.rs*u+self.delta*self.moment(0,u))-wanted
                positive=val>0;hi=np.where(positive,u,hi);lo=np.where(~positive,u,lo)
                if np.max(abs(val),initial=0)<4e-15:break
                candidate=u-val/(self.b*self.radius(u))
                u=np.where((candidate<lo)|(candidate>hi)|~np.isfinite(candidate),(lo+hi)/2,candidate)
            error=float(np.max(abs(self.weak_end+self.b*(self.rs*u+self.delta*self.moment(0,u))-wanted),initial=0))
            self.maximum_arclength_inverse_residual=max(self.maximum_arclength_inverse_residual,error)
            if error>1e-12:raise ArithmeticError(("The new exact curve inverse failed",error))
            psi[middle]=self.a+self.b*u
        return psi
    def quarter(self,s):
        psi=self.inverse_quarter(s);u=np.clip((psi-self.a)/self.b,0,1)
        weak=psi<=self.a;strong=psi>=self.a+self.b;middle=~(weak|strong)
        sinint=self.rs*(2*np.sin(psi/2)**2)
        cosint=self.rs*np.sin(psi)
        sinint[weak]+=self.delta*2*np.sin(psi[weak]/2)**2
        cosint[weak]+=self.delta*np.sin(psi[weak])
        if np.any(middle):
            ic,isn=self.weighted_integrals(u[middle])
            sinint[middle]+=self.delta*(2*np.sin(self.a/2)**2+self.b*isn)
            cosint[middle]+=self.delta*(np.sin(self.a)+self.b*ic)
        sinint[strong]+=self.B-self.rs
        cosint[strong]+=self.A-self.rs
        X=np.column_stack((self.B-sinint,cosint))
        T=np.column_stack((-np.sin(psi),np.cos(psi)))
        rho=self.radius(u);rho[weak]=self.rw;rho[strong]=self.rs
        TT=np.column_stack((-np.cos(psi)/rho,-np.sin(psi)/rho))
        return X,T,TT
    def __call__(self,s):
        # Rotate and shift the normal-angle origin so s=0 is a long-axis mark.
        s=np.mod(np.asarray(s,float)+self.q,self.period)
        quadrant=np.minimum((s/self.q).astype(int),3)
        local=np.where(quadrant==0,s,np.where(quadrant==1,2*self.q-s,np.where(quadrant==2,s-2*self.q,4*self.q-s)))
        raw=self.quarter(local)
        signs=np.column_stack((np.where((quadrant==1)|(quadrant==2),-1.,1.),np.where(quadrant>=2,-1.,1.)))
        ds=np.where((quadrant==0)|(quadrant==2),1.,-1.)
        result=[]
        for order,value in enumerate(raw):
            value=value*signs
            if order==1:value*=ds[:,None]
            out=np.zeros((len(s),3));out[:,0]=value[:,1];out[:,2]=-value[:,0]
            result.append(out)
        return tuple(result)

def main():
    parameter,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);start=time.perf_counter()
    p=json.loads(parameter.read_text());rw=ar(F(p["weak_circle_radius"]));rs=ar(F(p["strong_circle_radius"]))
    a=ar(F(p["weak_half_normal_angle"]));b=ar(F(p["normal_transition_width"]));delta=rw-rs
    ic,isn=directed_transition_integrals(a,b)
    A=rs+delta*(a.sin()+b*ic);B=rs+delta*(1-a.cos()+b*isn)
    quarter=rs*arb.pi()/2+delta*(a+b/2);R=2*quarter/arb.pi()
    h=ar(F(p["central_half_height"]));r=ar(F(p["requested_normal_radius"]));D=ar(F(p["future_complete_diameter_budget"]))
    width=ar(F(p["dent_radius"]));alpha=ar(F(p["dent_depth"]));phase_delta=ar(F(p["second_phase_gap"]))
    weak_length=2*rw*a;open_sweep_margin=weak_length-quarter-2*width
    macro=A-B-phase_delta;macro_margin=macro-3*D/10
    whole_product_D=2*(A*A+B*B+h*h).sqrt()
    waist_support=B-r;waist_focal=r/rs
    mass=arb.pi()*width**2*(alpha/5-alpha**2/(18*rw))
    axis_separation=rw-D
    inertia=4*mass*axis_separation**2*((quarter-phase_delta)/(2*rw)).sin()*(phase_delta/(4*rw)).sin()
    bump_curvature=(8*alpha/width**2+1/rw+16*alpha/(width*rw))/(1-alpha/rw)**2
    normal_change=8*alpha/(width*(1-alpha/rw))
    support_loss=alpha+normal_change*((A*A+B*B+h*h).sqrt()+2*r)
    for key,q in (("sweep",open_sweep_margin),("macro",macro_margin),("waist support",waist_support),
                  ("new bump support",waist_support-support_loss),("nonrigid invariant",inertia)):
        if not q.lower()>0:raise ArithmeticError(("The new input failed",key,str(q)))
    if not(whole_product_D.upper()<D.lower() and waist_focal.upper()<1 and (r*bump_curvature).upper()<1 and h.lower()>width.upper()):
        raise ArithmeticError("The entire new waist or small moving seat failed a physical gate")
    curve=NewCircularSeatWaist(p)
    bank=np.unique(np.r_[np.linspace(0,curve.period,4097),curve.q+np.array([-3.1,-2.,0,2.,3.1])])
    X,T,TT=curve(bank)
    unit=float(np.max(abs(np.sum(T*T,axis=1)-1)))
    ortho=float(np.max(abs(np.sum(T*TT,axis=1))))
    symmetry=float(np.max(abs(curve(bank+2*curve.q)[0]+X)))
    if max(unit,ortho,symmetry)>1e-10:raise ArithmeticError("The new numeric evaluator does not retain the exact curve identities")
    if not (float(A.lower())-2e-13<curve.A<float(A.upper())+2e-13 and float(B.lower())-2e-13<curve.B<float(B.upper())+2e-13):
        raise ArithmeticError("The new numerical primitive disagrees with its analytic beta moments")
    report=dict(status="a_new_exact_closed_weak_seat_waist_has_strict_geometry_and_simultaneous_macro_reserves",
        weak_radius_exact=p["weak_circle_radius"],strong_radius_exact=p["strong_circle_radius"],
        A=bounds(A),B=bounds(B),quarter_period=bounds(quarter),equivalent_radius=bounds(R),
        weak_open_arc_length=bounds(weak_length),open_sweep_margin=bounds(open_sweep_margin),
        whole_product_diameter_upper=bounds(whole_product_D)[1],
        requested_normal_radius=p["requested_normal_radius"],
        full_waist_focal_ratio_upper=bounds(waist_focal)[1],
        full_isotropic_waist_offset_support_lower=bounds(waist_support)[0],
        future_complete_diameter_budget=p["future_complete_diameter_budget"],
        same_two_phase_material_motion_lower=bounds(macro)[0],
        material_motion_above_three_tenths_budget=bounds(macro_margin)[0],
        removed_mass=bounds(mass),two_phase_inertia_difference_lower=bounds(inertia)[0],
        new_decorated_seat_absolute_curvature_upper=bounds(bump_curvature)[1],
        new_decorated_seat_isotropic_support_lower=bounds(waist_support-support_loss)[0],
        complete_curve_is_C10_and_strictly_convex=True,closure_by_exact_two_reflections=True,
        true_waist_definition_uses_a_monotone_degree_17_Bernstein_tail=True,
        position_integrals_use_exact_rational_beta_moments_and_a_directed_Taylor_remainder=True,
        numeric_evaluator_unit_speed_error=unit,numeric_evaluator_orthogonal_second_jet_error=ortho,
        numeric_evaluator_half_turn_symmetry_error=symmetry,
        numeric_arclength_inverse_residual=curve.maximum_arclength_inverse_residual,
        macro_and_dent_require_a_new_complete_bare_carrier_and_its_isometric_material_action=True,
        old_nineteenth_waist_and_old_cap_certificates_are_not_inherited=True,
        no_new_complete_sphere_common_metric_or_completion_claimed=True,
        fixed_input_sha256=sha(parameter),wall_seconds=time.perf_counter()-start)
    path=out/"new-circular-seat-waist-and-macro-reserves.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n");report["summary_sha256"]=sha(path)
    print("ACTUAL_NEW_CIRCULAR_SEAT_WAIST_RESULT",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
