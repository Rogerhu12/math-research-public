"""Directed postprocessing of one clamped inverse material on every meridian and angular test.

The geometric flow is the two-column linear system of the published inverse
certificate. This module never evaluates a polar jet, fits a coefficient, or
integrates a fifth-order field. The caller must authenticate the primary
material controls; physical primitives are composed over the rationals.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction as R
from math import comb
import r938_rigorous_normal_tube_on_the_actual_inverse_materials as val

I,iv=val.I,val.iv
ZERO,ONE=val.ZERO,val.ONE


def fraction(x):
    return x if isinstance(x,R) else R(float(x))


def clean(x):
    x=list(x)
    while len(x)>1 and not x[-1]:x.pop()
    return x


def affine(f,a,b):
    return clean([sum(f[j]*comb(j,k)*a**(j-k)*b**k for j in range(k,len(f))) for k in range(len(f))])


def add(f,g):
    return clean([(f[j] if j<len(f) else 0)+(g[j] if j<len(g) else 0) for j in range(max(len(f),len(g)))])


def multiply(f,g):
    out=[R(0)]*(len(f)+len(g)-1)
    for j,x in enumerate(f):
        for k,y in enumerate(g):out[j+k]+=x*y
    return clean(out)


def signed(f,c):
    return clean([a*c for a in f])


def derivative(f):
    return [j*f[j] for j in range(1,len(f))] or [R(0)]


def ramp(lo,hi):
    d=hi-lo
    return [lo,0,0,10*d,-15*d,6*d]


class ExactInverse:
    """Use the primary generator, never coefficients expanded with float arithmetic."""
    def __init__(self,parameters,signed_controls,centers,radii,amplitudes,nodes,pulses,controls):
        a,b,c,i,j,k,h,pl=map(fraction,parameters)
        pieces=[]
        full=R(0)
        lengths=[fraction(.006),i,pl,j,k,h]
        if min(lengths)<=0:raise ValueError("A primary entrance interval is empty")
        for dt,lo,hi in zip(lengths,[0,0,a,a,b,c],[0,a,a,b,c,1],strict=True):
            pieces.append((full,full+dt,ramp(lo,hi)));full+=dt
        self.end=full
        self.floor=lengths[0]
        floor=fraction(.00601)
        # Original exact inverse uses binary64 support fractions and the sum of
        # the six physical widths, as in the initial 112-bit certificate.
        for amp,(aa,bb,kind) in zip(signed_controls,val.SUPPORTS,strict=True):
            l,r=[floor+fraction(t)*(full-floor) for t in (aa,bb)]
            base=[0,0,0,64,-192,192,-64]
            if kind:base=multiply(base,[-1,2])
            pieces.append((l,r,signed(derivative(base),-fraction(amp)/(2*(r-l)))))
        for center,radius,amp in zip(centers,radii,amplitudes,strict=True):
            u,rad,v=map(fraction,(center,radius,amp))
            if not self.floor<u-rad<u+rad<full:raise ValueError("A frozen signed bump left the true shoulder")
            pieces.append((u-rad,u+rad,signed(affine([0,1,0,-2,0,1],-1,2),105*v/(32*rad**2))))
        xs=list(map(fraction,nodes))
        # The initial and terminal nodes are the two ends of the nodal family.
        # Interior nodal and all subsequently sampled pulse locations are the
        # actual stored binary64 labels. The final node denotes the end of the
        # exact sum of the six original widths, up to roundoff in its archive.
        if xs[0]!=self.floor or abs(xs[-1]-full)>R(1,10**14):
            raise ValueError("Nodal shoulder endpoints disagree with the primary material")
        xs[-1]=full
        co=list(map(fraction,controls));nn=len(xs)-2
        if nn<1 or nn+len(pulses)!=len(co) or any(x>=y for x,y in zip(xs,xs[1:])):
            raise ValueError("Wrong nodal and compact physical rate controls")
        nodal=[R(0),*co[:nn],R(0)]
        for l,r,L,U in zip(xs[:-1],xs[1:],nodal[:-1],nodal[1:],strict=True):
            pieces.append((l,r,ramp(L,U)))
        for edges,amp in zip(pulses,co[nn:],strict=True):
            p,q,r,s=map(fraction,edges)
            if not self.floor<=p<q<=r<s<=full:raise ValueError("Compact physical adjustment leaves the core")
            pieces.extend([(p,q,ramp(R(0),amp)),(r,s,ramp(amp,R(0)))])
            if q<r:pieces.append((q,r,[amp]))
        self.edges=sorted({t for l,r,_ in pieces for t in (l,r)})
        self.pieces=[];last=None
        for l,r in zip(self.edges[:-1],self.edges[1:],strict=True):
            mid=(l+r)/2;w=[R(0)]
            for a,b,f in pieces:
                if a<mid<b:w=add(w,affine(f,(l-a)/(b-a),(r-l)/(b-a)))
            ws=derivative(w);jet=(w[0],ws[0]/(r-l))
            if last is not None and jet!=last:raise ValueError("The physical generator lost C1 continuity")
            last=(sum(w),sum(ws)/(r-l))
            q=add(multiply(w,w),signed(ws,-1/(2*(r-l))))
            self.pieces.append([iv(x) for x in q])
        if last!=(1,0):raise ValueError("The exact regular spherical seam was not retained")

    def local(self,a,b):
        i=bisect_right(self.edges,(a+b)/2)-1
        l,r=self.edges[i:i+2]
        if not l<=a<b<=r:raise ValueError("Flow cell crosses a material cut")
        return val.compose(self.pieces[i],iv((a-l)/(r-l)),iv((b-a)/(r-l)))


def band(lo,hi):return I(lo.l,hi.h)


def absolute(x):
    return I(0 if x.l<=0<=x.h else min(abs(x.l),abs(x.h)),x.absmax())


def positive(x):
    if x.h<0:raise ArithmeticError("A nonnegative value was enclosed strictly below zero")
    return I(max(0,x.l),x.h)


def atan_small(x):
    """Alternating series with its signed first omitted term, x exact in [0,1/4]."""
    if not 0<=x<=R(1,4):raise ValueError("Insufficient angular panel subdivision")
    z=iv(x);z2=z.square();power=z;total=ZERO
    for j in range(35):
        term=power/(2*j+1)
        if term.h<=2:
            return total+(I(0,term.h) if j%2==0 else I(-term.h,0))
        total=total+term if j%2==0 else total-term
        power=power*z2
    raise ArithmeticError("Arctangent remainder was not resolved")


class TrueOval:
    """Directed optimal all-test bound. The angle table is independent of the material."""
    def __init__(self,N):
        if N<512:raise ValueError("At least 512 quadrature panels required")
        b=R(7,200);d=R(6,25)
        self.L=8*atan_small(R(1,5))-2*atan_small(R(1,239))
        self.theta=[ZERO];self.E=[ZERO];self.q=[ZERO]
        Rmoment=ZERO
        def point(j):
            u=R(j,N);cs=(1-u*u)/(1+u*u);sn=2*u/(1+u*u)
            e=(iv(cs).square()+iv(b*sn).square()).root()
            return u,cs,b*sn,e
        u0,c0,s0,e0=point(0)
        for j in range(1,N+1):
            u1,c1,s1,e1=point(j)
            dpsi=2*atan_small((u1-u0)/(1+u0*u1))
            dt=atan_small((c0*s1-s0*c1)/(c0*c1+s0*s1))
            t0=self.theta[-1];t1=t0+dt
            # h=e^3/b and dx/dtheta=.24+c_e h.  -dh is a positive measure.
            dh=positive((e0-e1)*(e0.square()+e0*e1+e1.square())/b)
            q=self.q[-1]+dt*Rmoment+I(0,(dt*t1*dh).h)
            self.q.append(q)
            Rmoment=Rmoment+band(t0,t1)*dh
            self.theta.append(t1)
            self.E.append(self.E[-1]+dpsi*band(e1,e0))
            u0,c0,s0,e0=u1,c1,s1,e1
        if self.theta[-1].h<self.L.l or self.theta[-1].l>self.L.h:
            raise ArithmeticError("The directed ellipse quarter angle did not reach pi/2")
        self.ce=(1-d)*self.L/self.E[-1]
        self.k0=ONE/(d+self.ce/b)
        self.f=[self.k0];self.ql=[];self.qh=[]
        for j,(t,e,q) in enumerate(zip(self.theta,self.E,self.q,strict=True)):
            z=q*self.ce;self.ql.append(z.l);self.qh.append(z.h)
            if j:self.f.append(t/(d*t+self.ce*e))
        self.f[-1]=ONE
        if any(a>b for a,b in zip(self.ql,self.ql[1:])) or any(a>b for a,b in zip(self.qh,self.qh[1:])):
            raise ArithmeticError("The directed monotone area-work bounds lost their order")
        self.N=N

    def bound(self,A):
        z=4*positive(A)
        lo=min(self.N,max(0,bisect_right(self.qh,z.l)-1))
        hi=min(self.N,bisect_left(self.ql,z.h))
        # Beyond the last root the exact optimal normalized mean is one.
        return I(max(self.k0.l,self.f[lo].l),min(val.S,self.f[hi].h))


def describe(x):
    return dict(numerators=x.dump(),approximate=[float(R(x.l,val.S)),float(R(x.h,val.S))])


def full_material(profile,oval,nper,h0=R(1,200)):
    """Prove an upper/lower bound on the supremum over the entire physical core.

    Dminus is witnessed by actual antipodal pairs. Dplus bounds the whole
    initial rotational surface, including its round tail and central belt.
    """
    cells=[]
    def advance(a,b,start):
        try:
            end,span,q=val.flow(profile,a,b,start)
        except OverflowError:
            c=(a+b)/2;mid=advance(a,c,start);return advance(c,b,mid)
        cells.append((a,b,start,end,span,q));return end
    v0=(ONE,ZERO,ZERO,ONE)
    for l,r in zip(profile.edges[:-1],profile.edges[1:],strict=True):
        # Resolving the exact narrow smooth controls costs only the 2x2 linear
        # fundamental matrix. No measured lower/upper pole trajectory is repeated.
        for j in range(nper):
            v0=advance(l+(r-l)*j/nper,l+(r-l)*(j+1)/nper,v0)
    Y,V,U,_=v0
    d=Y.square()-V.square()
    if d.l<=0:raise ArithmeticError("Positive canonical scale not enclosed")
    chi=d.root()
    pole=iv(h0)+chi*U/Y+(ONE-V/Y)/chi
    belt=(ONE+iv(h0).square()).root()
    def radius(z):
        Y,V,U,_=z
        if Y.l<=0:raise ArithmeticError("The positive reference column was not enclosed")
        p=ONE/Y;h=iv(h0)+chi*U/Y
        return (p.square()+h.square()).root()
    rad_lo=max(belt.l,absolute(pole).l);rad_hi=max(belt.h,absolute(pole).h)
    i_lo=("central belt" if rad_lo==belt.l else "round pole")
    i_hi=("central belt" if rad_hi==belt.h else "round pole")
    kap_lo=max(chi.l,val.S);kap_hi=max(chi.h,val.S)
    for a,b,left,right,span,q in cells:
        lo=radius(right).l
        if lo>rad_lo:rad_lo=lo;i_lo=str(b)
        hi=radius(span).h
        if hi>rad_hi:rad_hi=hi;i_hi=[str(a),str(b)]
        Y,V,U,_=span;den=d+V.square();E=den.root()
        k0=chi*Y/E;k1=chi*Y.square()*Y*absolute(q)/(den*E)
        kap_hi=max(kap_hi,k0.h,k1.h)
        kap_lo=max(kap_lo,k0.l,k1.l)
    D=2*I(rad_lo,rad_hi);B=10/D
    if B.l<=0:raise ArithmeticError("Positive reciprocal diameter not enclosed")
    if chi.h>B.l:
        raise ArithmeticError("Sphere curvature exceeds the conservative budget; the tail monotonicity test is unresolved")
    # The Q,F physical time primitives start at the end of the exact flat inlet.
    J=ZERO;X=ZERO;T=ZERO;entry=-oval.k0;peak_lo=entry.l;peak_hi=entry.h
    low_site=high_site=dict(scope="exact flat inlet",excess=describe(entry))
    witnesses=[];last=None
    def excess(pK,T,X,B):
        if B.l!=B.h:raise ValueError("Choose one directed bound on B")
        return pK/B-B*T-oval.bound(B*X)
    def record(a,b,scope,W,tv,Xs,pK):
        return dict(canonical_cell=[str(a),str(b)],scope=scope,excess=describe(W),
                    TV=describe(tv),Xi=describe(Xs),pK=describe(pK))
    for a,b,left,right,span,q in cells:
        if b<=profile.floor:continue
        if a<profile.floor:raise ArithmeticError("A certificate cell crosses the true flat inlet")
        Y,V,U,_=span;den=d+V.square();speed=den.root()
        j1=speed/(Y.square()*Y);t1=absolute(V)/Y.square()
        h=iv(b-a)
        Xnew=X+h*speed*(J+h*j1/2)
        Jnew=J+h*j1
        Tnew=T+h*t1
        tv=band(T,Tnew);Xi=band(X,Xnew)
        pK=d*q*Y.square()*Y/den.square()
        # For positive K, W decreases as B increases. At nonpositive K
        # positivity of T,X,F rules out violation directly. For a uniform
        # upper bound replace the signed upper pK by max(pK,0).
        finite=excess(I(max(0,pK.l),max(0,pK.h)),tv,Xi,I(B.l,B.l))
        if peak_hi is None or finite.h>peak_hi:
            peak_hi=finite.h;high_site=record(a,b,"whole meridian cell",finite,tv,Xi,pK)
        ye,ve,_,_=right
        qe=val.polyval(profile.local(a,b),ONE)
        pk=d*qe*ye.square()*ye/(d+ve.square()).square()
        # A positive lower excess is valid only on the positive branch. A
        # negative lower diagnostic may include a nonpositive-curvature node;
        # compute with the entire B interval then, to enclose the actual value.
        bound_for_lower=I(B.h,B.h) if pk.l>0 else None
        if bound_for_lower is None:
            end=pk/B-B*Tnew-oval.bound(B*Xnew)
        else:end=excess(pk,Tnew,Xnew,bound_for_lower)
        if peak_lo is None or end.l>peak_lo:
            peak_lo=end.l;low_site=record(b,b,"witnessed physical meridian",end,Tnew,Xnew,pk)
        if end.l>0 and len(witnesses)<3:witnesses.append(record(b,b,"positive curvature witness",end,Tnew,Xnew,pk))
        J,X,T=Jnew,Xnew,Tnew
        last=end
    if peak_lo is None or last is None:raise ValueError("The curved core is empty")
    if peak_lo>peak_hi:raise ArithmeticError("Inconsistent outward bounds on the area-work window")
    # On the spherical tail pK=chi^2 p. Even when p first increases,
    # (chi^2 p/B-B TV)'<=0 whenever chi<=B. Xi,F are nondecreasing.
    # The core endpoints include the spherical seam.
    return dict(material_pieces=len(profile.pieces),linear_flow_cells=len(cells),
                radial_panels_per_piece=nper,oval_panels=oval.N,dyadic_shift=val.P,
                radius_witness=i_lo,radius_upper_cell=i_hi,diameter=describe(D),
                kappa=describe(I(kap_lo,kap_hi)),D_kappa_over_10=describe(D*I(kap_lo,kap_hi)/10),
                chi=describe(chi),curvature_budget=describe(B),oval_semiaxis=describe(oval.ce),
                largest_tested_weak_excess=describe(I(peak_lo,peak_hi)),lower_witness=low_site,
                upper_bound_cell=high_site,first_positive_witnesses=witnesses,
                strictly_excludes_specified_oval=bool(peak_lo>0),
                all_positive_mixed_waist_tests_checked=bool(peak_hi<=0),
                round_tail_cannot_raise_the_maximum=True,regular_spherical_seam=describe(last))


def main():
    import argparse
    import hashlib
    import json
    from pathlib import Path
    import time
    import traceback
    import numpy as np

    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config",type=Path,required=True)
    ap.add_argument("--received",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    cfg=json.loads(args.config.read_bytes())
    out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    report=dict(status="initializing",validated_linear_profiles=[],polar_integrations=0,
                new_material_fits=0,old_angular_or_meridian_cauchy_solves=0)
    def save():
        report["inner_ns"]=time.perf_counter_ns()-start
        q=out/"summary.tmp";q.write_text(json.dumps(report,allow_nan=False,indent=2)+"\n")
        q.replace(out/"summary.json")
    def sha(data):return hashlib.sha256(data).hexdigest()
    def read(key,which):
        e=cfg["artifacts"][key]
        if which=="summary":
            p=args.received/(key+".json");wanted=e["summary_sha256"]
        else:
            rec=e["state"];p=args.received/rec["name"];wanted=rec["sha256"]
        if sha(p.read_bytes())!=wanted:raise ValueError("Changed stored input: "+key+"/"+which)
        return p
    save()
    try:
        src=Path(__file__).read_bytes();report["source_sha256"]=sha(src)
        signed=json.loads(read("signed","summary").read_bytes())
        original,=[q for q in signed["branches"] if q["name"]=="2336" and q["status"]=="complete"]
        if original["checkpoint"]["sha256"]!=cfg["artifacts"]["signed"]["state"]["sha256"]:
            raise ValueError("Different 2336 signed column")
        leaf=json.loads(read("leaf","summary").read_bytes())
        accepted,=[row for row in leaf["attempts"] if row.get("checkpoint",{}).get("sha256")==cfg["artifacts"]["leaf"]["state"]["sha256"]]
        if not accepted["resolution_comparison"]["both_functionals_decrease_at_two_tolerances"]:
            raise ValueError("The original signed finite step differs")
        parent=json.loads(read("terminal","summary").read_bytes())
        item=parent["accepted"][-1]
        if len(parent["accepted"])!=2 or len(parent["samples"])!=108 or item["state"]["sha256"]!=cfg["artifacts"]["terminal"]["state"]["sha256"]:
            raise ValueError("Not the second accepted recentered field")
        with np.load(read("signed","state"),allow_pickle=False) as z:
            pars=z["parameters"].copy();sc=z["controls"].copy()
            if not np.array_equal(pars,original["parameters"]) or not np.array_equal(sc,original["fixed_controls"]):
                raise ValueError("The 2336 primary inputs differ from their stored physical receipt")
        with np.load(read("leaf","state"),allow_pickle=False) as z:
            centers=z["centers"].copy();radii=z["radii"].copy();ampl=z["amplitudes"].copy()
            if not np.array_equal(z["parameters"],pars) or not np.array_equal(z["base_controls"],sc) or not np.array_equal(ampl,accepted["amplitudes"]):
                raise ValueError("The frozen signed source does not descend from these primary inputs")
        with np.load(read("terminal","state"),allow_pickle=False) as z:
            nodes=z["old_nodes"].copy();pulses=z["pulse_supports"].copy();co=z["coefficients"].copy()
            expected=np.vstack((parent["former_pulse_supports"],parent["added_pulse_supports"]))
            if not np.array_equal(pulses,expected):raise ValueError("Saved terminal pulse supports differ from their selected physical locations")
        profile=ExactInverse(pars,sc,centers,radii,ampl,nodes,pulses,co)
        def hexlist(a):return np.vectorize(lambda x:float(x).hex())(a).tolist()
        report.update(status="validating exact closed reference",
            recipes_as_stored_binary64={tag:hexlist(a) for tag,a in [
                ("original_parameters",pars),("original_signed",sc),("local_centers",centers),("local_radii",radii),
                ("local_amplitudes",ampl),("old_nodes",nodes),("pulse_supports",pulses),("final_coefficients",co)]},
            numerical_origin=item["physical"],material_checkpoint=item["state"],
            exact_primary_width_sum=str(profile.end),normalization="true round waist perimeter 2*pi; initial reflected cylinder halfwidth 1/200")
        save()
        for n,nang in cfg["resolutions"]:
            t0=time.perf_counter_ns()
            oval=TrueOval(nang)
            result=full_material(profile,oval,n)
            result["elapsed_ns"]=time.perf_counter_ns()-t0
            report["validated_linear_profiles"].append(result);save()
        report["status"]="completed directed complete-angular, entire-meridian comparison";save()
    except Exception as exc:
        report.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
