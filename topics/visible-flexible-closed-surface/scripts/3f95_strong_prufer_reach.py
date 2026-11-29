"""Compose native slope and PVA enclosures on the full D3 material disk."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path


def local(name):
    path=Path(__file__).with_name(name)
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fpp_enclosure():
    # Native maximum uses n=0. For both terms the n-to-n+1 factor is
    # bounded by q^3/13 times the log boost 1+2 log(q)/log(1/d0^2).
    d=Q(".018");q=Q(3,2);e=Q("8e-11");k=Q("8.486")
    # exp(8.04)>1/d^2, exp(.41)>1.5, exp(8)<1/d^2; see exact checks below.
    from math import factorial
    def exp_lower(x,n):
        return sum(x**j/factorial(j) for j in range(n+1))
    exp8_upper=exp_lower(Q(8),40)+Q(8)**41/factorial(41)/(1-Q(8,42))
    assert exp_lower(Q("8.04"),40)>1/d**2 and exp_lower(Q(".41"),6)>q and exp8_upper<1/d**2
    assert q**3/13*(1+2*Q(".41")/8)<1 and k*k>72
    native=e*k*Q(".30")*(17/d+k/d**2*Q("1.875")*Q("8.04")/(2*d))
    macro=e*k*17*Q("1.35")**7
    assert max(native,macro)<Q(".00224")
    return native,macro


def certify(data,coeff):
    native_fpp,macro_fpp=fpp_enclosure()
    slope=local('3f95_strong_prufer_slope.py').slope_enclosure()
    cc=local('3f95_strong_prufer_coefficients.py').coefficient_bounds(data,coeff)
    gram=local('2ecf-prufer-macro-harmonic-certificate.py').bound(data,coeff,1.35)
    assert max(slope['finite_max'],slope['deep_bound'])<3.178 and cc['pass_budget'] and gram['certified_less_than_2e_9']
    expected={
        9: ("dd9760d2ea6b8e311660474e6ec725de37f717a6bef8f236a10659f49fb2ad38",
            "7733e0772628604a5e7161fd7336e60a290d4302cfc393d17977dc3451ba0ed6",
            "f65fa87b9efc186149df7e02bf03821c95bd22661e5d65801a6357041e4d5e2d",
            "e3b7acfd7257c94384bae98e01147b27d5a6cfb4712e24309d5baec93cd7438b"),
        15: ("1088e72efd4c0c430a03fd3d4dae6b7875a8b227b3ae725f6f6028a6bf2c76cf",
             "d5f358acd72fa0481304edfcf88202f10dbf0991a668d8618b1b655b8254f28d",
             "749a493f0596b8d5abff01dedb1d682ee286a6f1472195354bcc48cc40223508",
             "1724aff6d280f13688fbe7575529513cc53f56290d772e6389400ff4cd8ddc2c")}
    actual=tuple(gram["hashes"][key] for key in ("radius","position","first","second"))
    if actual != expected[gram["maximum_true_angular_order"]]:
        raise ValueError("Different R329 radial mesh or field")
    # Required joint horizontal first-derivative contribution from the
    # additional Cartesian field, from the same all-span Gram certificate.
    assert sum(gram["derivative"][:2])+sum(gram["angular_over_radius"][:2])<1e-9
    # Fixed rational upper bounds of the native analytic terms, in R units.
    r=Q('.838'); rmax=Q('1.35'); w=Q('.0011'); rr=Q('3.178'); ratio=Q('.678'); wover=Q('.854');t=220*Q('8e-11')
    f_over_rw=Q('.00476');u_over_rw=Q('1.42e-9');fpp=Q('.00224');upp=9*rr*t
    gu=Q(32,9);gf=Q(9,2);eu=Q(5,9)
    # h'=((1-y)/sqrt(1-x)); propagate its stable difference from one divided by w.
    x_over_w=(gu*u_over_rw+gf*f_over_rw)*t
    y_over_w=(gu*t+gf*ratio)*t
    yabs=Q('8.06')*t**2
    ap_over_w=(x_over_w+2*y_over_w+yabs*y_over_w)/((1-Q('8.06')*t*t)*(2-20*t*t))
    half_gpp_over_w=gu*(t*t+rmax*u_over_rw*upp)+gf*(t*ratio+rmax*f_over_rw*fpp)
    app_over_w=((2+20*t*t)*ap_over_w+half_gpp_over_w)/(r*(1-5*t*t))
    half_ep_over_w=eu*t*upp+ratio*fpp/2
    Wprime=(rr+half_ep_over_w+(1+20*t*t)*app_over_w)/wover
    assert Wprime<Q('3.723') and upp<Q('5.1e-7') and app_over_w*w<Q('1e-7')
    # The material Cartesian Hessian in the radial and unit angular directions.
    # Horizontal estimates sum the absolute coefficient norms. The radial vector of
    # the h-R term has frequency one in fixed coordinates; the U terms have <=4.
    ah=5*t*t*rmax;dh=20*t*t;uh=rmax*t;du=w*t
    J0=ah+2*uh;J1=dh+2*du;J2=app_over_w*w+2*upp
    jac=J1+4*J0/r+Q('1e-8')
    hrr=J2+2*Q('1e-8')
    hru=4*J1/r+4*J0/r**2+2*Q('1e-8')
    huu=16*J0/r**2+J1/r+2*Q('1e-8')
    # R329 gives stronger |F|/R<=t, used separately to avoid spurious near-cuff loss.
    zrr=Wprime+fpp+Q('.03')
    zru=6*t/r+Q('1e-7')
    zuu=9*t/r+Q('.002')/r+Q('1e-7')
    Hess=max(hrr,huu)+hru+max(zrr,zuu)+zru
    assert jac<Q('1e-6') and Hess<Q('3.76')
    reach=Q('.5')*(1-Q('1e-6'))**2/Q('3.76')
    assert reach>Q('.1329')
    return dict(native_fpp_upper=str(native_fpp),macro_fpp_upper=str(macro_fpp),slope=slope,coefficient_hessian=cc,field=gram['hashes'],horizontal_lipschitz=float(jac),
                normalized_Hessian=float(Hess),physical_reach_strictly_above=.1329)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('data');ap.add_argument('coeff');a=ap.parse_args()
    print(json.dumps(certify(a.data,a.coeff),indent=2))
