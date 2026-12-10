"""Enclose the literal actual chiral cap's Cartesian polar two-jet.

Only the immutable saved coefficients enter the directed scalar. No fitted
small-radius limit and no certificate from a different physical cap is used.
"""
import hashlib,json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_price_the_actual_complete_angular_mean_as_a_new_rotational_initial_reference as mean

ctx.prec=192

def exact(v):
    p,q=float(v).as_integer_ratio()
    return arb(p)/q

def emit(k,v):
    print(k+" "+json.dumps(v,allow_nan=False),flush=True)

def midpoint(v):
    return float(v.mid())

def pair_add(A,B,m,sine,axis,co,dco,radial_kind,sb=None):
    # A is the two by two horizontal Cartesian first derivative; B is the
    # vertical constant/cos(2u)/sin(2u) radial second derivative.
    if m==0:
        if axis!=2:raise ArithmeticError("unexpected zero harmonic axis")
        if radial_kind=="paired":B[0]+=4*(dco-co)
        elif radial_kind=="trace":B[0]+=4*(dco-2*co)
        elif radial_kind=="physical":B[0]+=2*dco/sb
        else:raise ArithmeticError("unknown radial formula")
    elif m==1:
        if axis not in (0,1):raise ArithmeticError("unexpected first harmonic axis")
        gain=arb(2).sqrt() if radial_kind!="physical" else 1/sb.sqrt()
        A[axis][sine]+=gain*co
    elif m==2:
        if axis!=2:raise ArithmeticError("unexpected second harmonic axis")
        B[1+sine]+=(4 if radial_kind!="physical" else 2/sb)*co

def directed_jet(seed,physical,cfg):
    p=seed.old.map.parent
    core=p.core
    A=[[arb(2).sqrt(),arb(0)],[arb(0),arb(2).sqrt()]]
    # Exact h_tt(0)=-5 from mass(0)=5/2, and
    # [-polar_drop*(1-s)^3]_tt(0)=12*polar_drop, s_tt(0)=4.
    B=[arb(-5)+12*exact(cfg["polar_drop"]),arb(0),arb(0)]
    receipts=[]
    for bank_number,(spl,groups) in enumerate(core.banks):
        if int(spl.k)!=3 or float(spl.t[0])!=0:raise ArithmeticError("changed paired spline")
        first=exact(spl.t[spl.k+1])
        for m,sine,coeff in groups:
            if m>2:continue
            for axis in ((2,) if m%2==0 else (0,1)):
                c0,c1=map(exact,coeff[:2,axis])
                dc=3*(c1-c0)/first
                pair_add(A,B,m,int(sine),axis,c0,dc,"paired")
        receipts.append(dict(kind="paired",bank=bank_number,degree=int(spl.k),
                             first_knot=str(first),groups=len(groups)))
    # Installed fourth waist trace is identically zero near y=1.
    if not 0<float(p.first.width[1])<1:raise ArithmeticError("waist correction reaches the pole")
    # Trace-preserving fields have cutoff exactly one in a polar neighborhood.
    if not float(p.d.freeze)+.13<1:raise ArithmeticError("trace cutoff has no constant polar neighborhood")
    if int(p.d.spline.k)!=3:raise ArithmeticError("changed trace spline")
    first=exact(p.d.spline.t[p.d.spline.k+1])
    n=int(p.d.nb)
    if len(p.z)!=len(p.d.keys)*n:raise ArithmeticError("trace coefficient count")
    for i,(m,tag,axis) in enumerate(p.d.keys):
        if tag>=2:
            if m<3:raise ArithmeticError("nonpolynomial angular field may affect the polar jet")
            continue
        if m>2:continue
        c0,c1=map(exact,p.z[i*n:i*n+2])
        dc=3*(c1-c0)/first
        pair_add(A,B,m,int(tag),axis,c0,dc,"trace")
    receipts.append(dict(kind="trace",first_knot=str(first),groups=len(p.d.keys)))
    d=physical.d
    sb=exact(d.sb)
    if not sb>0:raise ArithmeticError("nonpositive physical radial normalization")
    first=exact(d.spline.t[d.spline.k+1])
    if len(physical.z)!=len(d.keys)*d.free:raise ArithmeticError("physical coefficient count")
    for i,(m,tag,axis) in enumerate(d.keys):
        if m>2:continue
        c0,c1=map(exact,physical.z[i*d.free:i*d.free+2])
        dc=int(d.degree)*(c1-c0)/first
        pair_add(A,B,m,int(tag),axis,c0,dc,"physical",sb)
    receipts.append(dict(kind="physical",degree=int(d.degree),sb=str(sb),
                         first_knot=str(first),groups=len(d.keys),free=int(d.free)))
    a0=sum(x*x for row in A for x in row)/2
    detA=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    detg=detA*detA
    c=B[0]*B[0]-B[1]*B[1]-B[2]*B[2]
    if not a0>0 or not detg>0 or not c>0:
        raise ArithmeticError(("literal polar positivity",str(a0),str(detg),str(c)))
    curvature=-c.sqrt()/a0
    return A,B,dict(a0=str(a0),detg=str(detg),c_star=str(c),
                   actual_gauss_curvature=str(c/detg),
                   mean_signed_pole_curvature=str(curvature),
                   mean_absolute_pole_focal_ratio_at_radius_0286=str(exact(.286)*abs(curvature)),
                   coefficient_extraction=receipts)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter()
    seed,physical,material,layers,identity=mean.restore(cfg,root)
    # The outer spectral replacement is identically the literal old position
    # for y>=end. The physical increment is the explicitly saved 2e7b field.
    if not 0<float(seed.end)<1:raise ArithmeticError("no unchanged polar neighborhood")
    A,B,directed=directed_jet(seed,physical,cfg)
    raw=mean.material.parent.World(seed,physical.d,physical.z)
    u=np.array([0.,np.pi/2,np.pi/4,1.713,4.919])
    F=raw.jets(np.zeros(len(u)),u)
    if not np.isfinite(F).all():raise ArithmeticError("literal polar interface is nonfinite")
    af=np.array([[midpoint(v) for v in row] for row in A])
    bf=np.array([midpoint(v) for v in B])
    expected_first=np.column_stack((np.column_stack((np.cos(u),np.sin(u)))@af.T,np.zeros(len(u))))
    expected_second=np.column_stack((np.zeros((len(u),2)),bf[0]+bf[1]*np.cos(2*u)+bf[2]*np.sin(2*u)))
    first_error=float(np.max(abs(F[1]-expected_first)))
    second_error=float(np.max(abs(F[3]-expected_second)))
    pole_spread=float(np.max(abs(F[0]-F[0,0])))
    if max(first_error,second_error,pole_spread)>2e-10:
        raise ArithmeticError(("literal versus coefficient polar jet",first_error,second_error,pole_spread))
    # This is a new finite local consistency check, separate from the directed
    # coefficient result. It does not assert any uniform radius for Q>0.
    local=[]
    ucheck=2*np.pi*(np.arange(257)+.317)/257
    for t in [2.**-k for k in (5,7,9,11)]:
        data=raw.jets(np.full(len(ucheck),t),ucheck).astype(np.longdouble)
        dot=lambda a,b:np.mean(np.sum(a*b,axis=1,dtype=np.longdouble),dtype=np.longdouble)
        E=dot(data[1],data[1]);cross=dot(data[1],data[2]);G=dot(data[2],data[2])
        Gt=2*dot(data[2],data[4])
        Q=E-cross*cross/G-Gt*Gt/(4*G)
        local.append(dict(t=t,Q_over_t_squared=float(Q/(t*t))))
    report=dict(identity=identity,precision_bits=ctx.prec,
                cartesian_first_horizontal=[[str(v) for v in row] for row in A],
                radial_second_vertical=[str(v) for v in B],directed=directed,
                literal_jet_check=dict(first=first_error,second=second_error,pole_spread=pole_spread),
                independent_local_samples=local,unchanged_spectral_polar_end=float(seed.end),
                material_layers=len(layers),
                scope="One actual 2e7b Cartesian polar two-jet and its complete angular mean. "
                      "The three certified O(r^5) material displacements preserve it. "
                      "Positive c_star proves local C2 completion by the explicit mean-pole lemma; "
                      "no whole-radius positivity, whole-reference tube or fixed-g movie is claimed.",
                seconds=time.perf_counter()-started)
    (out/"actual-second-jet-polar-coefficient.json").write_text(json.dumps(report,indent=2)+"\n")
    emit("DIRECTED_ACTUAL_POLE",report)

if __name__=="__main__":
    main()
