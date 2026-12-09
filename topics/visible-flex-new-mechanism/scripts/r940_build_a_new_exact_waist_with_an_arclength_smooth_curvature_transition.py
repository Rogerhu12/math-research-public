"""A new closed convex waist with a curvature transition specified in arclength.

The exact curve is defined by its arclength curvature, an exact quarter turn,
and two reflections. Directed monotone trigonometric sums enclose its complete
quarter primitives. The numerical evaluator is only used by subsequent true
position-jet computations and is not the definition of the exact curve.
"""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.special import betainc,betaln
from numpy.polynomial.legendre import leggauss
from flint import arb,ctx
ctx.prec=224

def ar(x):
    if isinstance(x,arb):return x
    q=x if isinstance(x,F) else F(x)
    return arb(q.numerator)/q.denominator
def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def beta_moment(k):
    return F(math.factorial(17)*sum(math.factorial(j+k)//math.factorial(j) for j in range(9)),math.factorial(18+k))
def beta_cdf(u,a,b):
    n=a+b-1
    return sum((math.comb(n,j)*u**j*(1-u)**(n-j) for j in range(a,n+1)),arb(0))
def beta_integral(u):
    return u*beta_cdf(u,9,9)-beta_cdf(u,10,9)/2
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

class NewCircularSeatWaist:
    """Compatibility name; this input uses a new arclength curvature law."""
    def __init__(self,p):
        self.p=p;self.rw=float(F(p["weak_circle_radius"]));self.rs=float(F(p["strong_circle_radius"]))
        self.kw=1/self.rw;self.ks=1/self.rs;self.d=float(F(p["arclength_transition_width"]))
        self.w=float(F(p["weak_half_arclength"]));self.ts=np.pi/2-self.w*self.kw-self.d*(self.ks+self.kw)/2
        self.strong=self.ts/self.ks;self.transition_end=self.strong+self.d
        self.q=self.transition_end+self.w;self.period=4*self.q;self.R=2*self.q/np.pi
        self.tw=np.pi/2-self.w*self.kw;self.nodes,self.weights=leggauss(64)
        si,co=self.transition_integrals(np.array([1.]))
        self.Sstrong=(1-np.cos(self.ts))/self.ks;self.Cstrong=np.sin(self.ts)/self.ks
        self.Str=float(si[0]);self.Ctr=float(co[0])
        self.A=self.Sstrong+self.Str+np.cos(self.tw)/self.kw
        self.B=self.Cstrong+self.Ctr+(1-np.sin(self.tw))/self.kw
    def moment(self,k,u):
        answer=np.zeros_like(np.asarray(u,float))
        for j in range(9):
            answer+=math.comb(17,j)*math.exp(float(betaln(j+k+1,18-j)))*betainc(j+k+1,18-j,u)
        return answer
    def transition_theta(self,u):
        return self.ts+self.d*(self.ks*u-(self.ks-self.kw)*(u*betainc(9,9,u)-.5*betainc(10,9,u)))
    def transition_integrals(self,u):
        u=np.asarray(u,float);x=u[:,None]*(self.nodes[None,:]+1)/2
        th=self.transition_theta(x)
        return self.d*u/2*(np.sin(th)@self.weights),self.d*u/2*(np.cos(th)@self.weights)
    def quarter(self,s):
        s=np.clip(np.asarray(s,float),0,self.q);strong=s<=self.strong;weak=s>=self.transition_end;middle=~(strong|weak)
        theta=np.empty_like(s);kap=np.empty_like(s);S=np.empty_like(s);C=np.empty_like(s)
        theta[strong]=self.ks*s[strong];kap[strong]=self.ks
        S[strong]=2*np.sin(theta[strong]/2)**2/self.ks;C[strong]=np.sin(theta[strong])/self.ks
        if np.any(middle):
            u=(s[middle]-self.strong)/self.d;theta[middle]=self.transition_theta(u)
            kap[middle]=self.ks-(self.ks-self.kw)*betainc(9,9,u)
            si,co=self.transition_integrals(u);S[middle]=self.Sstrong+si;C[middle]=self.Cstrong+co
        theta[weak]=self.tw+self.kw*(s[weak]-self.transition_end);kap[weak]=self.kw
        S[weak]=self.Sstrong+self.Str+(np.cos(self.tw)-np.cos(theta[weak]))/self.kw
        C[weak]=self.Cstrong+self.Ctr+(np.sin(theta[weak])-np.sin(self.tw))/self.kw
        X=np.c_[self.A-S,C];T=np.c_[-np.sin(theta),np.cos(theta)]
        TT=np.c_[-kap*np.cos(theta),-kap*np.sin(theta)]
        return X,T,TT
    def __call__(self,s):
        s=np.mod(np.asarray(s,float),self.period);q=np.minimum((s/self.q).astype(int),3)
        local=np.where(q==0,s,np.where(q==1,2*self.q-s,np.where(q==2,s-2*self.q,4*self.q-s)))
        raw=self.quarter(local)
        signs=np.column_stack((np.where((q==1)|(q==2),-1.,1.),np.where(q>=2,-1.,1.)))
        ds=np.where((q==0)|(q==2),1.,-1.);result=[]
        for order,v in enumerate(raw):
            v=v*signs
            if order==1:v*=ds[:,None]
            out=np.zeros((len(s),3));out[:,0]=v[:,0];out[:,2]=v[:,1];result.append(out)
        return tuple(result)

def directed_geometry(p):
    rw=ar(F(p["weak_circle_radius"]));rs=ar(F(p["strong_circle_radius"]));kw=1/rw;ks=1/rs
    d=ar(F(p["arclength_transition_width"]));w=ar(F(p["weak_half_arclength"]));pi=arb.pi()
    ts=pi/2-w*kw-d*(ks+kw)/2;strong=ts/ks;tw=pi/2-w*kw
    q=strong+d+w;R=2*q/pi
    count=p["directed_transition_cells"];step=d/count
    sinlo=arb(0);sinhi=arb(0);coslo=arb(0);coshi=arb(0)
    def theta(j):
        u=arb(j)/count
        return ts+d*(ks*u-(ks-kw)*beta_integral(u))
    left=theta(0)
    for j in range(count):
        right=theta(j+1)
        if not (left.lower()>0 and right.upper()<pi.lower()/2 and left.upper()<right.lower()):
            raise ArithmeticError(("new monotone angle cell failed",j,str(left),str(right)))
        sinlo+=step*left.sin();sinhi+=step*right.sin()
        coslo+=step*right.cos();coshi+=step*left.cos();left=right
    Si=sinlo.union(sinhi);Co=coslo.union(coshi)
    A=(1-ts.cos())/ks+Si+tw.cos()/kw
    B=ts.sin()/ks+Co+(1-tw.sin())/kw
    h=ar(F(p["central_half_height"]));r=ar(F(p["requested_normal_radius"]));D=ar(F(p["future_complete_diameter_budget"]))
    width=ar(F(p["dent_radius"]));alpha=ar(F(p["dent_depth"]));gap=ar(F(p["second_phase_gap"]))
    fullD=2*(A*A+B*B+h*h).sqrt();support=B-r;focal=r*ks
    sweep=2*w-q-2*width;macro=A-B-gap;macro_margin=macro-3*D/10
    mass=pi*width**2*(alpha/5-alpha**2/(18*rw))
    inertia=4*mass*(rw-D)**2*((q-gap)/(2*rw)).sin()*(gap/(4*rw)).sin()
    bumpk=(8*alpha/width**2+1/rw+16*alpha/(width*rw))/(1-alpha/rw)**2
    normalchange=8*alpha/(width*(1-alpha/rw));losssupport=alpha+normalchange*((A*A+B*B+h*h).sqrt()+2*r)
    for name,z in (("strong length",strong),("weak sweep",sweep),("waist support",support),
                   ("material reserve",macro_margin),("inertia",inertia),("decorated support",support-losssupport)):
        if not z.lower()>0:raise ArithmeticError((name,str(z)))
    if not(fullD.upper()<D.lower() and focal.upper()<1 and (r*bumpk).upper()<1 and h.lower()>width.upper()):
        raise ArithmeticError("The new arclength-smooth exact curve failed its whole waist geometry gate")
    return dict(A=bounds(A),B=bounds(B),quarter_period=bounds(q),equivalent_radius=bounds(R),
        strong_arclength=bounds(strong),transition_arclength=p["arclength_transition_width"],
        weak_half_arclength=p["weak_half_arclength"],directed_transition_cells=count,
        full_product_diameter_upper=bounds(fullD)[1],full_waist_focal_ratio_upper=bounds(focal)[1],
        full_isotropic_waist_support_lower=bounds(support)[0],requested_normal_radius=p["requested_normal_radius"],
        future_complete_diameter_budget=p["future_complete_diameter_budget"],
        open_weak_sweep_margin=bounds(sweep)[0],same_two_phase_material_motion_lower=bounds(macro)[0],
        material_motion_above_three_tenths_budget=bounds(macro_margin)[0],
        removed_mass=bounds(mass),two_phase_inertia_difference_lower=bounds(inertia)[0],
        new_decorated_seat_absolute_curvature_upper=bounds(bumpk)[1],
        new_decorated_seat_isotropic_support_lower=bounds(support-losssupport)[0],
        primitive_enclosures_are_directed_monotone_sums_not_quadrature_errors=True,
        exact_curve_is_C10_by_its_C8_arclength_curvature_and_two_reflections=True,
        strict_global_waist_tube_uses_monotone_curvature_radius_and_positive_parallel_curve_support=True,
        macro_statements_require_a_new_complete_bare_carrier_and_its_isometric_material_action=True,
        no_old_curve_geometry_or_complete_cap_proof_inherited=True)

def main():
    parameter,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);start=time.perf_counter()
    p=json.loads(parameter.read_text());report=directed_geometry(p);curve=NewCircularSeatWaist(p)
    for name in ("A","B"):
        lo,hi=report[name]
        if not lo<getattr(curve,name)<hi:raise ArithmeticError(("new numerical primitive is outside its exact enclosure",name))
    s=np.linspace(0,curve.period,4097);X,T,TT=curve(s)
    audits=dict(unit_speed=float(np.max(abs(np.sum(T*T,axis=1)-1))),
        first_second_jet_orthogonality=float(np.max(abs(np.sum(T*TT,axis=1)))),
        exact_half_turn_formula_float_residual=float(np.max(abs(curve(s+2*curve.q)[0]+X))))
    if max(audits.values())>1e-11:raise ArithmeticError(("new reflected evaluator failed",audits))
    report.update(status="the_new_arclength_smooth_exact_waist_has_whole_waist_geometry_and_conditional_macro_reserves",
        evaluator_audits=audits,parameter_sha256=sha(parameter),wall_seconds=time.perf_counter()-start)
    path=out/"new-arclength-smooth-waist-directed-geometry.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n");report["summary_sha256"]=sha(path)
    print("ACTUAL_NEW_ARCLENGTH_SMOOTH_WAIST_RESULT",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
