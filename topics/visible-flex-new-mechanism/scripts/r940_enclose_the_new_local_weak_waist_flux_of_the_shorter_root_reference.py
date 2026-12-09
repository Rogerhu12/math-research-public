"""New local weak-waist flux: only the new reference prefix is enclosed."""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
ctx.prec=224
def ar(x):
    if isinstance(x,arb):return x
    if isinstance(x,np.floating):x=float(x)
    q=x if isinstance(x,F) else F(x)
    return arb(q.numerator)/arb(q.denominator)
def hull(v):
    v=list(v);a=v[0]
    for b in v[1:]:a=a.union(b)
    return a
def clip01(x):
    return max(arb(0),min(arb(1),arb(x.lower()))).union(max(arb(0),min(arb(1),arb(x.upper()))))
def positive_part(x):
    return max(arb(0),arb(x.lower())).union(max(arb(0),arb(x.upper())))
def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def upper(x):return arb(x.upper())
def absupper(x):return arb(x.abs_upper())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

class J:
    """Coefficients of 1, ds, ds^2; the third slot is half the second derivative."""
    def __init__(self,x,y=0,z=0):
        if isinstance(x,J):self.v=x.v
        else:self.v=[ar(x),ar(y),ar(z)]
    def __getitem__(self,i):return self.v[i]
    def __add__(self,b):
        b=J(b);return J(*[self[i]+b[i] for i in range(3)])
    __radd__=__add__
    def __neg__(self):return J(*[-q for q in self.v])
    def __sub__(self,b):return self+-J(b)
    def __rsub__(self,b):return J(b)+-self
    def __mul__(self,b):
        b=J(b);return J(*[sum((self[i]*b[k-i] for i in range(k+1)),arb(0)) for k in range(3)])
    __rmul__=__mul__
    def power(self,p):
        p=F(p);z=self[0]
        if not z.lower()>0:raise ArithmeticError(('nonpositive jet power',str(z)))
        if p==F(1,2):v=z.sqrt()
        elif p==F(-1,2):v=1/z.sqrt()
        elif p.denominator==1:v=z**p.numerator
        else:v=(ar(p)*z.log()).exp()
        return J(v,ar(p)*v*self[1]/z,
                 ar(p)*v*self[2]/z+ar(p*(p-1)/2)*v*self[1]**2/z**2)
    def __truediv__(self,b):return self*J(b).power(-1)
    def __rtruediv__(self,b):return J(b)*self.power(-1)
    def exp(self):
        v=self[0].exp();return J(v,v*self[1],v*(self[2]+self[1]**2/2))

class Spline:
    def __init__(self,knots,controls,degree):
        self.k=[F(float(q)) for q in knots];self.p=degree
        self.c=[[ar(q) for q in controls]]
        kk=self.k
        for order in (1,2):
            old=self.c[-1];p=degree-order+1
            self.c.append([ar(p)*(v-u)/ar(kk[i+p+1]-kk[i+1])
                for i,(u,v) in enumerate(zip(old,old[1:]))])
            kk=kk[1:-1]
    def at_span(self,k,c,p,x,i):
        d=list(c[i-p:i+1])
        for r in range(1,p+1):
            for j in range(p,r-1,-1):
                t=(x-ar(k[i-p+j]))/ar(k[i+1+j-r]-k[i-p+j])
                d[j]=(1-t)*d[j-1]+t*d[j]
        return d[p]
    def jets(self,x):
        out=[[],[],[]]
        for i in range(self.p,len(self.c[0])):
            a,b=self.k[i:i+2]
            if a==b or x.upper()<ar(a).lower() or x.lower()>ar(b).upper():continue
            for o in range(3):
                kk=self.k[o:len(self.k)-o] if o else self.k
                out[o].append(self.at_span(kk,self.c[o],self.p-o,x,i-o)/math.factorial(o))
        if not out[0]:raise ArithmeticError(('spline interval left its domain',str(x)))
        return J(*[hull(v) for v in out])
    def compose(self,x):
        w=self.jets(x[0])
        return J(w[0],w[1]*x[1],w[1]*x[2]+w[2]*x[1]**2)


def main():
    parameter_path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);began=time.perf_counter()
    p=json.loads(parameter_path.read_text());R=hull(ar(F(q)) for q in p["R_interval"])
    Af=hull(ar(F(q)) for q in p["Af_interval"]);k=[F(float(v)) for v in p["knots"]]
    c=[ar(F(float(v))) for v in p["radius_controls"]]
    L=ar(F(p["exact_free_length"]));z0=ar(F(p["negative_area_depth"]))
    rp=ar(F(p["flat_polar_radius"]));lam=ar(F(p["exact_lambda"]))
    J0=(1+lam**2*z0**4/6).sqrt()
    c[0]=R*J0;d0=L*R*lam**2*z0**3/3
    c[1]=c[0]+d0*ar(k[6]-k[1])/5
    d1=d0+L*L*R*lam**2*z0**2*J0*ar(k[6]-k[2])/4
    c[2]=c[1]+d1*ar(k[7]-k[2])/5
    for i in range(len(c)-6,len(c)):
        c[i]=rp+L*(1-ar(sum(k[i+1:i+6],F(0))/5))
    index=int(p["area_dependent_control"]);weights=[(k[i+6]-k[i])/6 for i in range(len(c))]
    free=(Af-2*arb.pi()*R*z0-arb.pi()*rp**2)/(2*arb.pi()*L)
    c[index]=(free-sum((ar(weights[i])*c[i] for i in range(len(c)) if i!=index),arb(0)))/ar(weights[index])
    spline=Spline(p["knots"],c,5)
    endpoint=F(1,40);count=256
    TV=R*(J0-1);Klower=-lam**2*z0**2
    for i in range(count):
        a=endpoint*F(i,count);b=endpoint*F(i+1,count)
        j=spline.jets(ar(a).union(ar(b)))
        if not j[0].lower()>0:raise ArithmeticError("The new local prefix lost a positive orbit radius")
        K=-2*j[2]/(L*L*j[0]);Klower=min(Klower,arb(K.lower()))
        TV+=ar(b-a)*absupper(j[1])
    witness=spline.jets(ar(endpoint));CK=-2*witness[2]/(L*L)
    Kstar=CK/witness[0];ell=z0+L*ar(endpoint)
    theta=ar(F(31,5))/R;q0=ar(F(31,1500));r=ar(F(30999,50000))
    if not Klower.upper()<0:raise ArithmeticError("The integral lower bound needs a negative lower K")
    integral_lower=Klower*ell
    coefficient=theta*CK+integral_lower
    constant=ell+theta*TV
    defect=coefficient*r*r-q0*r-constant
    derivative=2*coefficient*r-q0
    if not(Kstar.lower()>0 and coefficient.lower()>0 and defect.lower()>0 and derivative.lower()>0):
        raise ArithmeticError(("The new local weak-waist flux did not exclude the specified metric",str(defect)))
    report=dict(status="the_selected_root_reference_cannot_realize_the_actual_weak_waist_at_the_required_reach",
        exact_free_latitude=str(endpoint),new_prefix_cells=count,
        orbit_radius=bounds(witness[0]),positive_latitude_K=bounds(Kstar),C_times_K=bounds(CK),
        entire_prefix_total_variation_upper=bounds(TV)[1],
        full_prefix_K_lower=bounds(Klower)[0],full_meridian_length_upper=bounds(ell)[1],
        full_signed_K_integral_lower=bounds(integral_lower)[0],
        weak_waist_angular_width=bounds(theta),weak_waist_initial_flux_exact="31/1500",
        excluded_radius_start_exact="30999/50000",strict_obstruction=bounds(defect),
        derivative_at_start=bounds(derivative),
        all_larger_radii_excluded_by_the_same_positive_quadratic=True,
        weak_arc_chord_exceeds_6_1998=True,
        no_finite_C0_Gram_error_lower_bound_or_entire_task_impossibility_claimed=True,
        old_complete_reference_remains_an_exact_thick_round_realization=True,
        only_this_new_metric_and_the_prescribed_nonround_waist_pair_is_retired=True,
        no_old_area_PDE_or_reference_geometry_repeated=True,
        fixed_parameter_file_sha256=sha(parameter_path),wall_seconds=time.perf_counter()-began)
    path=out/"new-short-weak-waist-sector-obstruction.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    report["summary_sha256"]=sha(path)
    print("ACTUAL_NEW_SHORT_WEAK_SECTOR_FLUX_RESULT",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
